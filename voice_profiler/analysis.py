import json
import subprocess
import sys
import tempfile

from .citations import cite, problems, sources_section
from .labels import INDUSTRIES, LABELS, LEVELS, TRAITS, TYPES, label_problems

SECTIONS = {
    "audience": "Audience and relationship to the reader",
    "context": "Where this voice appears",
    "patterns": "Recurring copy patterns and when to use them",
    "rhythm": "Sentence rhythm and length",
    "person": "Person and pronouns",
    "vocabulary": "Vocabulary, signature words and words to avoid",
    "tone": "Tone and emotional temperature",
    "benefits": "Benefits and features",
    "syntax": "Fragments, imperatives, questions and restraint",
    "specificity": "Concrete and abstract language",
    "rules": "Positive rules",
    "constraints": "Negative constraints",
    "caveats": "Notes and promotional bias",
}


def record(properties):
    return {"type": "object", "properties": properties, "required": list(properties),
            "additionalProperties": False}


STRING = {"type": "string", "minLength": 1}
SCHEMA = record({
    **dict.fromkeys(("brand", "summary", *SECTIONS), STRING),
    "industry": {"enum": list(INDUSTRIES)},
    "type": {"enum": list(TYPES)},
    "traits": {"type": "array", "minItems": 2, "maxItems": 3, "items": {"enum": list(TRAITS)}},
    "levels": record(dict.fromkeys(LEVELS, {"type": "integer", "minimum": 1, "maximum": 5})),
    "excerpts": {"type": "array", "minItems": 3, "maxItems": 6,
                 "items": record({"text": STRING, "url": STRING, "reading": STRING})},
    "worked_examples": {"type": "array", "minItems": 2, "maxItems": 4,
                        "items": record({"brief": STRING, "copy": STRING, "rationale": STRING})},
})


class UsageLimit(RuntimeError):
    """The plan's limit is reached, or Claude Code has started to use paid extra usage."""


def claude(args, cwd, prompt=None):
    result = subprocess.run(["claude", *args], cwd=cwd, input=prompt or "",
                            text=True, capture_output=True, timeout=1800)
    if "stream-json" in args:
        events = [json.loads(line) for line in result.stdout.splitlines() if line.startswith("{")]
        for event in events:
            limit = event.get("rate_limit_info", {})
            if limit.get("status") == "rejected" or limit.get("isUsingOverage"):
                raise UsageLimit("Your Claude usage limit is reached. Run the same command again after it resets.")
            if limit.get("utilization"):
                print(f"Claude usage: {limit['utilization']:.0%} of the {limit['rateLimitType'].replace('_', '-')} limit",
                      file=sys.stderr)
        final = next((event for event in events if event.get("type") == "result"), None)
        if final:
            return final
    if result.returncode:
        raise ValueError((result.stderr or result.stdout or "Claude Code failed").strip()[:1500])
    return json.loads(result.stdout)


def check_login(cwd):
    status = claude(["auth", "status"], cwd)
    if not (status.get("loggedIn") and status.get("authMethod") == "claude.ai"
            and status.get("apiProvider") == "firstParty" and status.get("subscriptionType")):
        raise ValueError("Select your subscription with 'claude auth login' and clear API billing overrides.")


def analyze(brand, pages, model, effort, prompt_path, correction=None):
    with tempfile.TemporaryDirectory() as cwd:
        check_login(cwd)
        prompt = prompt_path.read_text() + "\n" + json.dumps({
            "brand": brand, "pages": [{"url": url, "text": text} for url, text in pages.items()],
            **(correction or {})
        }, ensure_ascii=False)
        result = claude(["-p", "--model", model, "--effort", effort, "--output-format", "stream-json", "--verbose",
                         "--json-schema", json.dumps(SCHEMA), "--tools", "",
                         "--strict-mcp-config", "--setting-sources", "", "--disable-slash-commands",
                         "--no-session-persistence"], cwd, prompt)
    if result.get("is_error"):
        raise ValueError(str(result.get("result", "Claude generation failed")))
    data = result.get("structured_output")
    if not isinstance(data, dict) or any(not isinstance(data.get(k), str) or not data[k].strip()
                                         for k in ("brand", "summary", *SECTIONS)):
        raise ValueError("Claude returned an incomplete profile. Retry generation.")
    if any(key not in data for key in LABELS) or label_problems(data):
        raise ValueError("Claude returned incomplete library labels. Retry generation.")
    excerpts = data.get("excerpts")
    if not isinstance(excerpts, list) or not 3 <= len(excerpts) <= 6:
        raise ValueError("Expected 3–6 illustrative excerpts.")
    examples = data.get("worked_examples")
    if not isinstance(examples, list) or not 2 <= len(examples) <= 4:
        raise ValueError("Expected 2–4 original worked examples.")
    for items, names in ((examples, ("brief", "copy", "rationale")), (excerpts, ("text", "url", "reading"))):
        for item in items:
            if not isinstance(item, dict) or any(not isinstance(item.get(k), str) or not item[k].strip() for k in names):
                raise ValueError("Claude returned an incomplete example or excerpt. Retry generation.")
    return data


def markdown(data, record, pages):
    """Write the guide, with a citation on every quotation that matches a source page."""
    summary = cite(data["summary"], pages)
    fields = {"brand": data["brand"], "generated_at": record["generated_at"], "summary": summary,
              **{key: data[key] for key in LABELS if key in data}}
    front = "\n".join(k + ": " + json.dumps(v, ensure_ascii=False) for k, v in fields.items())
    sections = [f"# {data['brand']}", summary]
    for key, heading in SECTIONS.items():
        sections.extend(["## " + heading, cite(data[key], pages)])
    sections.append("## Illustrative excerpts")
    for item in data["excerpts"]:
        sections.extend(["> " + " ".join(item["text"].split()), "Source: " + item["url"],
                         "What to notice: " + cite(item["reading"], pages)])
    sections.append("## Worked examples · original illustrations")
    for example in data["worked_examples"]:
        sections.extend(["Brief: " + cite(example["brief"], pages), "> " + cite(example["copy"], pages),
                         "Why it fits: " + cite(example["rationale"], pages)])
    return "---\n" + front + "\n---\n\n" + "\n\n".join(sections) + "\n\n" + sources_section(record)


def write_guide(brand, pages, record, prompt_path, effort):
    """Return a guide and its remaining problems. Claude gets one chance to correct a rejected draft."""
    correction = None
    for _ in range(2):
        data = {**analyze(brand, pages, record["model"], effort, prompt_path, correction), "brand": brand}
        text = markdown(data, record, pages)
        excerpts = [" ".join(item["text"].split()) for item in data["excerpts"]]
        found = [f'the excerpt "{quote[:80]}" is longer than 12 words' for quote in excerpts
                 if len(quote.split()) > 12]
        if len(set(excerpts)) < len(excerpts):
            found.append("two excerpts are the same")
        found += problems(text, record, pages)
        if not found:
            break
        correction = {"rejected_draft": data, "problems_to_fix": found}
    return text, found
