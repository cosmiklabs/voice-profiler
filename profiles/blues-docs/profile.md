---
brand: "Blues docs"
generated_at: "2026-12-20T04:26:51.340255+00:00"
summary: "Blues docs read like a precise engineer showing a peer how to do something. The writing is plain, uses second person, and is full of specifics: request names, thresholds, durations and firmware versions. Explanations of why something works the way it does usually follow the instruction. Tutorials are a little warmer. Troubleshooting and explainer pages are conditional and diagnostic. Release notes are clipped past-tense fragments. There is almost no promotional language. When it appears, it is mostly a short positioning line at the start of a tutorial."
industry: "Connected hardware"
type: "Docs and support"
traits: ["Calm", "Precise", "Technical"]
levels: {"playful": 1, "warm": 3, "technical": 5, "promotional": 1}
---

# Blues docs

Blues docs read like a precise engineer showing a peer how to do something. The writing is plain, uses second person, and is full of specifics: request names, thresholds, durations and firmware versions. Explanations of why something works the way it does usually follow the instruction. Tutorials are a little warmer. Troubleshooting and explainer pages are conditional and diagnostic. Release notes are clipped past-tense fragments. There is almost no promotional language. When it appears, it is mostly a short positioning line at the start of a tutorial.

## Audience and relationship to the reader

The implied reader is an embedded or IoT developer who has a Notecard on the desk or deployed in the field. They are comfortable with serial connections, JSON, microcontrollers, the Linux dialout group and terms like RSSI, SINR and OTA DFU, none of which get defined. Blues-specific terms do get defined once. The quickstart says that a Note is "a JSON object containing developer-provided content"[^1] and that a ProductUID is "the unique identifier you will use to associate a Notecard with a Notehub Project."[^1] After that, both are used without explanation. The relationship is collegial. The docs speak to the reader as a capable builder. They point out traps ahead of time ("not a charge-only cable"[^1]) and trust the reader with exact numbers, including inconvenient ones. The troubleshooting guide sorts readers by situation, not by skill: local access versus "deployed in the field and you have no physical access."[^2] Expect the reader to arrive with a symptom and an open terminal, not out of curiosity.

## Where this voice appears

The sample has four surfaces, all from the developer docs:
1. A step-by-step quickstart tutorial.
2. A support troubleshooting guide.
3. A support explainer on penalty boxes.
4. A firmware release-notes page.

There are no marketing, pricing or UI-only pages. What changes between them:
- The quickstart is the warmest. It sets a time estimate ("approximately 20-30 minutes"[^1]), states learning goals and lists prerequisites. It uses exclamation points at milestones and ends sections by pointing to the next one ("Next, you'll configure your Notecard to communicate with Notehub."[^1]).
- The troubleshooting page is procedural and branching. It is built from *Use X to Y:* lines, each followed by how to read the response.
- The penalty-box explainer is the most expository. It gives the reason for each behavior, exact timing formulas, worked number sequences and version requirements.
- Release notes drop the subject entirely: "Added the card.hibernate request."[^4], "Fixed a bug where..."[^4], "Improved ODFU reliability."[^4]

The only interface copy in the sample is a few button labels quoted inside the tutorial ("TRY IT"[^1], "Create Project"[^1], "USB Notecard"[^1]). Any guidance for UI microcopy is inferred from doc prose, not observed.

## Recurring copy patterns and when to use them

Recurring structures:
- **Tutorial arc.** Purpose and time estimate, then key concepts, then "Before You Begin"[^1] prerequisites, numbered physical or command steps, a validation step, praise, and a pointer to the next section. Section openers often start with "Now"[^1] to tie the step to the one before: "Now you're ready to send your first JSON request to the Notecard!"[^1], "Now that you know how to send requests to Notecard, let's next tell Notecard about your Notehub project."[^1]
- **Command plus interpretation.** "Use card.wireless to check the cellular radio status and signal quality:"[^2] introduces a code block (dropped by the scrape). A threshold rule follows ("If RSSI is below -85 dBm, the Notecard may struggle to maintain a connection."[^2]), then a remedy that starts with "Consider"[^2] or "Try"[^1], then a link to a deeper guide.
- **Bisection.** The text names both outcomes and says what each one means: "If it does not appear, the issue is between the Notecard and Notehub (connectivity). If it does appear, ... the issue is likely on the host MCU side."[^2]
- **Mechanism, then rationale.** The text describes a behavior, then explains it with "Therefore"[^1] or "This is deliberate:"[^3].
- **Exception or version gate at the end of a section.** For example: "This requires Notecard firmware v11.5.1 or later. Earlier firmware... "[^3], "Skip this step if you are using Notecard WiFi."[^1]
- **Release-note entry.** A verb in the past tense with no subject (Added, Fixed, Improved), the API name, then the behavior change, often marked with "now"[^1].

Punctuation:
- A colon introduces every code sample or list.
- Exclamation points appear at tutorial milestones and in one hard warning ("...if the same variable is defined in Notehub!"[^2]).
- Capitals mark requirements and negations: "MUST be specified"[^3], "is NOT made"[^3], "NOT included"[^4].
- Quotation marks flag a figurative term the first time it appears ("penalty box"[^2], "click"[^1]).
- Em dashes are rare and used for a qualifying aside.

What the docs leave unsaid matters too. There is no recap or sign-off at the end of a section. The text moves straight to the next heading.

## Sentence rhythm and length

Most sentences are short to medium. They are often a single clause that starts with an imperative or a condition: "Hit Enter and you'll see a response similar to the example output."[^1] Longer sentences carry exact mechanics, such as penalty-box formulas or lists of release conditions. Long series are usually broken into bullet lists instead of being run on. Very short sentences show up in two places: milestones ("Well done!"[^1]) and absolute statements ("A single failure does not put a Notecard in the penalty box."[^3]). Release notes are the tersest surface. Many entries are three or four words ("Improved NTN uplink reliability."[^4]). Others are one dense sentence naming the bug's exact trigger. The pacing alternates between instruction and explanation, and an explanation rarely goes more than two or three sentences before the next action.

## Person and pronouns

The docs use second person throughout: "you"[^1], "your Notecard"[^1], "your Notehub project"[^1]. Steps use the imperative ("Remove the screw"[^1], "Copy and paste the following request"[^1]). "We"[^1] and "our"[^1] appear sparingly and mean Blues as the guide. Examples: "which we call the In-Browser Terminal"[^1], "we recommend holding off"[^1], "In this guide we will look at"[^3], "our system-on-module"[^1]. "Let's"[^1] appears once, at a tutorial transition. In release notes, the subject disappears completely. The device is the grammatical actor in explanations ("Notecard stores your data locally"[^1], "Notecard will return a JSON object"[^1]). Use of the article varies: the quickstart mixes "Notecard"[^1] and "the Notecard"[^1], and the penalty-box page almost always says "the Notecard"[^1]. For new copy, prefer bare "Notecard"[^1] as the more recent-looking habit, and stay consistent within a page.

## Vocabulary, signature words and words to avoid

Vocabulary observed in the sample:
- **Product nouns**, capitalized: Notecard, Notecarrier, Notehub, Note, Notefile, ProductUID, In-Browser Terminal, Notecard CLI, Mojo, Starnote.
- **API requests**, written in code style exactly as typed: card.version, hub.set, hub.sync.status, card.wireless.penalty. Arguments appear as key:value fragments (reset:true, sync:true, "mode"[^1]:"continuous"[^1]).
- **Diagnostic verbs**: use, check, verify, confirm, validate, issue (a request), force (a sync), diagnose, retry.
- **Field and lifecycle terms**: deployed, fleet, host MCU, outbound/inbound, sync interval, fallback, trace log, audit trail.
- **Hedges**: may, typically, approximately, likely, potentially.
- **Light positioning words**, found only in the quickstart intro and the Notehub definition: simplifies, reduces the complexity, secure, reliable, ready for embedding, makes it easy.

Words and habits to avoid (recommendations, not observations):
- Hype such as seamless, effortless, revolutionary, powerful, magic, or best-in-class. None of it appears in the sample.
- *Simply* and *just* in front of steps. The sample avoids them even for trivial steps.
- Vague quantities (*a while*, *low signal*) where the docs would give a number.
- Renaming product terms (do not write *the module*, *the device cloud* or "messages"[^2] for Notes).

The sample uses "blacklist"[^3] once, in the carrier warning. If house inclusive-language rules exist, prefer *block*. This sample does not settle the question either way.

## Tone and emotional temperature

The tone is calm, exact and helpful without fuss. Encouragement is limited to tutorial milestones ("Well done!"[^1]) and is earned by a step the reader has just completed. Elsewhere the tone is matter-of-fact even about failure modes. Cautions are direct and name the consequence: "The cellular carrier may blacklist devices that it thinks are attempting to connect too frequently."[^3] The docs are candid about limitations and history. They say what does not work ("OTA DFU updates are not available in this mode"[^2], "the GPS penalty box has no manual reset request"[^3]), when binaries were withdrawn ("Critical bug fixes have been made since this release"[^4]), and when a parameter is deprecated. Occasional dry wit comes from figurative labels ("penalty box"[^2]) placed in quotes. The docs never joke, apologize or dramatize.

## Benefits and features

Benefits are stated as mechanisms that lead to an operational outcome, usually in the same sentence or the next one. Claims are almost never abstract. Traced examples:
- **Local storage → keeps collecting.** Onboard flash storage plus scheduled sync becomes "so your application keeps collecting through connectivity gaps."[^1]
- **Penalty box → battery life.** Repeated failed connections "can unnecessarily drain an attached battery. Therefore, the penalty box is set up to preserve battery life."[^3]
- **External-power exemption → clean start.** Exempting external power from the GPS penalty means "a device that you unplug later starts with no penalty."[^3]
- **hub.log → remote visibility.** It creates "a remotely visible audit trail"[^2] and is "especially useful for deployed devices where you cannot view local serial output."[^2]
- **doctor → triage.** The doctor command reports "which checks pass, which need a look, and which to fix first."[^2]
- **Release notes.** Here the outcome is compressed into a trailing purpose phrase ("as a power-saving optimization"[^4]) or a condition ("giving a transient Notehub or network problem a chance to clear"[^3]).

Pattern to reuse: name the feature, state what it does in concrete terms, then name the situation in which the reader benefits: in the field, on battery, during a gap, when you cannot reach the device.

## Fragments, imperatives, questions and restraint

Conditionals carry most of the content: *If X, Y.* comes first, and the remedy is a separate sentence. Imperatives open the steps. Requests are usually framed as "Use [request] to [purpose]:"[^1] followed by a colon and an example. Behavior is described in the present tense with the product as subject ("Notecard stays on the fallback transport for..."[^2]). Release notes use past-tense fragments with no subject, and "now"[^1] marks the change ("A journey now starts only after GPS confirms that the device moved."[^4]). Parentheses hold scope limits and defaults: "(3600 by default)"[^2], "(if you're using a Notecard Cellular or Notecard Cell+WiFi)"[^1], "(whichever is greater)"[^3]. Lists are introduced with a colon and are often run inline in the prose. Contractions are common in tutorials (you'll, don't, it's). They are also allowed in explainers and absent from capitalized requirements.

## Concrete and abstract language

Specificity is very high and is the defining trait of the voice. The docs give:
- exact thresholds ("below -85 dBm"[^2], "below 3.2V"[^2])
- durations and formulas ("multiplied by 1.25 + 15 minutes, up to a maximum of 3 days"[^3])
- worked number sequences ("15, 34, 57, 86, 123, 169, 226, and 298"[^3])
- firmware versions that gate behavior ("LTS firmware v10.4.1 or later, or Developer firmware v11.5.1 or later"[^3])
- the port names each OS will show
- part numbers ("Molex 213353"[^1])
- system Notefile names (_health.qo, _track.qo)

Approximations are labeled as such ("approximately 17 minutes (1,000 seconds)"[^3]). When writing new copy, include the number, version or field name wherever the reader would otherwise have to guess. If a fact is unknown, leave it out instead of inventing a plausible figure.

## Positive rules

1. Open each task or troubleshooting entry with the action and the request name: "Use hub.sync.status to see any pending outbound and/or inbound Notes:"[^2].
2. After every command, say how to read the result: which field to check, what value is normal, and what value signals trouble.
3. Give a number, version or field name whenever the behavior depends on one. Mark estimates with "approximately"[^1] or "typically"[^2].
4. Explain the reason for a surprising behavior in one or two sentences, using "Therefore"[^1] or "This is deliberate:"[^3].
5. State exceptions and firmware gates at the end of the paragraph they qualify, as their own sentence.
6. Define a Blues term the first time it appears on a page, in one plain sentence, then use it consistently.
7. In tutorials, end a validated milestone with brief praise and a "Next, you'll..."[^1] pointer. Use at most one exclamation point there.
8. In release notes, start with Added, Fixed, Improved or Increased. Name the exact trigger of a bug (*where X when Y*), and use "now"[^1] for new behavior.
9. Put a consequence in every warning ("will be overwritten"[^2], "may blacklist"[^3]).
10. Link out to deeper guides instead of expanding a tangent inline.

## Negative constraints

- No marketing adjectives in procedural or support copy. Positioning language is limited to a single sentence that introduces a product in a tutorial.
- Do not write *simply*, *just* or "easily"[^1] in front of a step. The sample's one "easily"[^1] is in a definition, not an instruction.
- Do not soften failure modes or hide limitations. If a mode disables a feature, say so.
- Do not paraphrase API names, arguments or Notefile names. Reproduce them in code style exactly.
- No exclamation points in troubleshooting text, except for a genuine hard warning. None in release notes.
- Use full capitals only for a strict requirement or a critical negation (MUST, NOT), at most once per section.
- Do not address the reader as a beginner, and do not over-explain general embedded concepts (USB, JSON, MCU).
- Do not invent thresholds, timings, version numbers or product capabilities to make copy feel specific.
- Do not close sections with summaries or sign-offs.

## Notes and promotional bias

The sample is four documentation pages, several of them truncated mid-sentence. The scrape removed code blocks, images, callout styling and response examples. That is why many sentences end in a colon followed by nothing, so the layout of code examples and admonition boxes cannot be described. Some paragraphs repeat in the scrape; this looks like a scraping artifact, not a style habit. The sample is very low on promotion. Only the quickstart intro and the Notehub definition use positioning words, so this guide will travel poorly to landing pages, ads, emails or social posts. Do not borrow that light positioning language and stretch it into a marketing voice. Guidance for UI microcopy, error messages or button labels is inferred from doc prose and three quoted button labels. Treat it as provisional. "Well done!"[^1] appears once; treat celebratory tone as a tutorial-only allowance, not a general habit. Use of "the Notecard"[^1] versus bare "Notecard"[^1] is inconsistent across pages, so confirm house style if possible.

## Illustrative excerpts

> so your application keeps collecting through connectivity gaps

Source: https://dev.blues.io/quickstart/notecard-quickstart/notecard-and-notecarrier-f/

What to notice: The benefit is a consequence clause attached to a mechanism (local flash plus scheduled sync). "Keeps collecting"[^1] names an ongoing behavior, not an abstract promise like "reliable"[^1], so the outcome feels operational, not promotional.

> Well done! You have properly set up, configured, and validated your hardware.

Source: https://dev.blues.io/quickstart/notecard-quickstart/notecard-and-notecarrier-f/

What to notice: Short praise followed by an exact list of the three things the reader just did. The praise is earned and specific, which is the tutorial-only warm register. It is not found on the support pages.

> Some cables are only capable of transferring power, not data.

Source: https://dev.blues.io/quickstart/notecard-quickstart/notecard-and-notecarrier-f/

What to notice: Explains a common failure plainly and without blaming the reader. The "power, not data"[^1] contrast gives the reason in four words, so the troubleshooting hint teaches as well as instructs.

> Rather than inferring a penalty box from a Notecard's silence

Source: https://dev.blues.io/support/understanding-notecard-penalty-boxes/

What to notice: Sets the reader's guesswork against a direct query. "Silence"[^3] is a rare figurative touch that names the frustration of a quiet device before giving the exact request that answers it.

> This is deliberate: a device parked deep inside a building

Source: https://dev.blues.io/support/understanding-notecard-penalty-boxes/

What to notice: The colon-led rationale heads off a 'that's a bug' reaction. A concrete scenario (a device indoors with no satellites) explains the design choice instead of simply asserting it.

> A journey now starts only after GPS confirms that the device moved.

Source: https://dev.blues.io/notecard/notecard-firmware-releases/

What to notice: A release note that uses "now"[^1] to mark changed behavior and "only after"[^4] to state the new condition exactly. Readers can predict what their device will do without opening the API reference.

## Worked examples · original illustrations

Brief: Fictional release note for firmware v11.6.1 (Developer). Facts: fixed a bug where the due field in the hub.sync.status response could show a negative number after a scheduled sync was skipped while the Notecard was in a penalty box. No other details are known.

> Fixed a bug where the due field of the hub.sync.status response could report a negative value if a scheduled sync was skipped while Notecard was in a penalty box.

Why it fits: This follows the observed release-note pattern: a "Fixed a bug where"[^4] fragment with no subject, the exact field and request names, and the precise trigger condition. No claims are added about impact or other improvements, because the brief gives none.

Brief: Fictional troubleshooting entry for a support page. Symptom: Notes reach Notehub later than expected on a device in periodic mode. Facts the writer may use: hub.get shows mode, outbound and inbound; hub.sync.status includes due (seconds until next scheduled sync, v11.5.1 or later); hub.sync forces an immediate sync.

> Use hub.get to confirm the device's sync cadence:

In periodic mode, outbound Notes wait for the next outbound interval, so a Note added just after a sync may not reach Notehub for the full interval. If the outbound value is longer than your application can tolerate, lower it with hub.set.

On Notecard firmware v11.5.1 or later, hub.sync.status also reports due, the estimated number of seconds until the next scheduled sync. To send pending Notes immediately, issue a hub.sync request.

Why it fits: It mirrors the 'Use X to Y:' opener followed by an interpretation, a conditional remedy, and a version gate placed at the end as its own sentence, all patterns from the troubleshooting page. The colon after the first line stands in for the code block, as the source does.

Brief: Fictional quickstart step for the same tutorial. The reader has just added a Note with note.add and forced a sync with hub.sync, and should see it in the Notehub Events tab. The next section covers routing data to a cloud app.

> Open your project in Notehub and select the Events tab. Your Note should appear within a few seconds of the sync completing, with your JSON body shown in the event details.

If it doesn't appear, run hub.sync.status in the In-Browser Terminal and check the status field for an error.

Nice work! You've sent data from Notecard all the way to the cloud. Next, you'll route that data to an external application.

Why it fits: This uses the tutorial register: imperative steps, a single-branch fallback with an exact request, then brief praise that names what was achieved and a "Next, you'll"[^1] pointer, modeled on the quickstart's milestone pattern. 'A few seconds' is deliberately vague because the brief gives no timing, so no invented figure is added.

Brief: Inferred UI microcopy (not observed in the sample): an inline message in the In-Browser Terminal when the user types a request before connecting a device. Facts: the connect button is labeled "USB Notecard"[^1]; charge-only cables are a known cause of failed connections.

> No Notecard connected. Click USB Notecard to choose a device. If your Notecard doesn't appear in the list, try a different USB cable; some cables carry power but not data.

Why it fits: This is an inference applying doc habits to UI. It states the situation, gives the exact button label, and anticipates the charge-only-cable trap the quickstart flags. There is no apology and no exclamation point, consistent with the calm troubleshooting register.

## Sources

All quotations are from these pages, read on 20 December 2026.

[^1]: https://dev.blues.io/quickstart/notecard-quickstart/notecard-and-notecarrier-f/
[^2]: https://dev.blues.io/support/troubleshooting-notecard/
[^3]: https://dev.blues.io/support/understanding-notecard-penalty-boxes/
[^4]: https://dev.blues.io/notecard/notecard-firmware-releases/
