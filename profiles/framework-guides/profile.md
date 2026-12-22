---
brand: "Framework guides"
generated_at: "2026-12-20T04:29:56.527574+00:00"
summary: "Framework's guides read like a careful technician talking to a capable owner. The copy is mostly plain imperatives and almost never promotional. Each instruction names the exact part and tool. Warnings come with the reason behind them, and the copy tells the reader what they will see, hear or feel when a step is going right or wrong. The release notes keep the same plainness but switch to a corporate \"we\"[^1] that states limits openly."
industry: "Devices"
type: "Docs and support"
traits: ["Calm", "Precise", "Procedural"]
levels: {"playful": 1, "warm": 2, "technical": 4, "promotional": 1}
---

# Framework guides

Framework's guides read like a careful technician talking to a capable owner. The copy is mostly plain imperatives and almost never promotional. Each instruction names the exact part and tool. Warnings come with the reason behind them, and the copy tells the reader what they will see, hear or feel when a step is going right or wrong. The release notes keep the same plainness but switch to a corporate "we"[^1] that states limits openly.

## Audience and relationship to the reader

The implied reader owns the laptop and is willing to open it, but isn't assumed to be a technician. The guides explain terms once, for example "The Mainboard ( aka motherboard )"[^2] and "SO-DIMM or LPCAMM2"[^2]. They take for granted that the reader knows what a Torx bit, a BIOS or BitLocker is. The release notes assume more knowledge. They expect readers who can run "fwupdmgr enable-remote lvfs-testing"[^3], format a FAT32 drive and boot with F12, and they offer no glossary. The relationship is collaborative and frank. The brand gives instructions without talking down ("You don't need to disconnect this cable to do most repairs"[^1]), explains why the instructions matter, and admits its own gaps: the release notes concede "we do not currently have a SLA"[^3] and that tracking issues on the forum had been "difficult"[^3]. It assumes the reader will be careful if told why, and does not reassure them with praise.

## Where this voice appears

The sample covers three pages on two surfaces. (1) Two step-by-step repair guides on guides.frame.work, built on a templated platform. Each has a metadata header (Difficulty, Steps, Time Required), an Introduction, Tools and Parts lists, then numbered steps. Each step has a short imperative title and a body. (2) One BIOS release-notes forum post on community.frame.work, followed by user comments. The comments are not brand voice: lines like "Dual Booters Beware"[^3] and "no joy"[^3] belong to community members, so don't imitate them. One short staff-style reply ("Thanks for catching the link, i updated the top post"[^3]) is more casual than the post itself, but its authorship is unclear. Between the surfaces, the guides address "you"[^1] almost entirely in the imperative and mention "we"[^1] only in the battery introduction. The release notes use "we"[^1] for company actions ("we have added a new feature"[^3]), bullet fragments for highlights, and per-OS procedures. The two guides also differ from each other. The older Battery guide (2025) is wordier, repeats "Framework Laptop"[^1] often and uses "Important:"[^1], "Warning:"[^1] and "Note:"[^1] labels. The revamped Mainboard guide (2026) is terser, says "your laptop"[^2], usually puts one action in each sentence and leaves out most labels. If you have to choose, follow the newer pattern. That preference is an inference from a single revision.

## Recurring copy patterns and when to use them

Repair step: a short imperative title ("Disconnect the Battery"[^1]) is followed by a body in a fixed order. The order is (a) a precondition or caution, (b) the action with its tool, (c) the sensory confirmation or expected result, and (d) what to do if it goes wrong. For example: "Use your Framework Screwdriver to loosen... The screw will make an audible "[^2]clicking" sound once it's fully loosened."[^2] Some steps are a single sentence, such as "Remove the Input Cover."[^1] The title and body may even repeat each other; silence and repetition are acceptable when the action is trivial. Branching uses an explicit condition plus a skip: "If you're removing a LPCAMM2 module, follow the next three steps. If you're removing SO-DIMM Memory modules, skip here."[^2] Guide introduction: one sentence says what the guide is for and when you need it, then come prerequisites as *If you're running X:* blocks. The Battery intro opens with a framing line ("How you handle the Framework Laptop battery matters."[^1]) and adds a short environmental note pointing to Call2Recycle. That is the only values language in the sample. Release notes: title and date, then "Highlights"[^3] as verb-led fragments ("Fixed two security vulnerabilities"[^3]). Next comes "Please note:"[^3] with a blocking constraint and its reason, a feature explanation, Downloads split by OS with numbered or sequenced steps, Enhancements/Fixes lists, Reporting Issues and Known Issues. Openings lead to action quickly. Either a precondition comes first (back up, suspend BitLocker, plug in a charger) or the first step is the action. Calls to action are functional ("Reach out to Framework Support for guidance"[^1], "please contact Framework Support"[^3]), never persuasive.

## Sentence rhythm and length

Most sentences are short to medium; very few run past about 25 words. Bare commands sit next to longer sentences that carry a reason. Short ones: "Remove the SSD."[^2] "Repeat the previous step for the right module."[^2] Longer ones explain a mechanism, as in "This is due to an issue that was found which can cause intermittent USB-PD failures during the update process."[^3] The revamped guide is noticeably clipped. The release notes run longer and more clause-heavy because they cover sequencing and edge cases. The sample uses no exclamation points in brand copy (one appears in a probable staff reply), no rhetorical questions and no fragments for effect, except the Highlights bullets.

## Person and pronouns

Guides use second person throughout, mostly as bare imperatives, plus "you'll"[^1], "your laptop"[^2] and "your Framework Screwdriver"[^2]. First-person plural shows up only for company intent or action: "We want to work with you to minimize the environmental impact"[^1] in the guides, and "we have added"[^3], "We hope"[^3], "we will be reviewing"[^3] in the release notes. First-person singular never appears in brand copy. The possessive "your"[^1] gives the reader ownership of both tools and parts ("your Framework Screwdriver"[^2], "your new Mainboard"[^2]).

## Vocabulary, signature words and words to avoid

Observed, and safe to reuse: part names capitalized as proper nouns (Mainboard, Input Cover, Bottom Cover, Touchpad Cable, Expansion Card, Battery connector, Interposer, eDP Cable). Capitalization is inconsistent for "battery"[^1]. Tool and hardware terms: T5 Torx, captive screws, fasteners, spudger end, finger loop, pull tab, ZIF connector, locking tab, socket, pins, alignment pegs. Manner adverbs that set force and direction: straight, gently, carefully, lightly, fully, directly upward. Caution verbs: avoid, make sure, be sure, double-check. Labels: Important:, Note:, Warning:, Please note:. In release notes: in sequence, version checked, by default, beta channel, promoted to stable, Known Issues. Words to avoid, as a recommendation (they are absent from the sample, and the tone would clash): effortless, seamless, simply, just snap, revolutionary, game-changing, empower, delightful, hassle-free, and any exclamation-driven hype. "Just"[^1] occurs once ("You can just flip the Input Cover over"[^1]), where it means "only"[^3]. Don't extend it to minimize risk. Also avoid "easy"[^1] as a selling word. The sample uses it only for danger: "This connector is easy to accidentally damage."[^1]

## Tone and emotional temperature

Calm, exact and protective without anxiety. The brand doesn't play down risk ("Be extremely careful... it is very easy to accidently bend the pins"[^1]), but it scales the warning to the danger. Strong intensifiers are reserved for fragile connectors and battery safety. Elsewhere the tone is matter-of-fact ("This might take some initial force"[^2]). The release notes are candid and slightly institutional. They name CVEs, say plainly that downgrading isn't possible, and admit what the company lacks. Warmth comes from being specific and from reassurance tied to fact ("You should not have to use any excessive force"[^1]), not from enthusiasm. The register shifts in three places: the values line in the battery intro, the corporate "we"[^1] of the release notes, and the more casual staff reply among the comments.

## Benefits and features

Benefits are stated as a mechanism followed by a practical consequence, usually in the same or the next sentence. They are almost never framed as selling points. Captive fasteners: "These fasteners will remain attached in the Bottom Cover so that you do not lose them."[^1] Here a design feature becomes *nothing goes missing*. The lifter fastener means the cover rises on its own, and the click tells you when to stop turning. With the Touchpad Cable, a skipped step means less work and less risk: "You don't need to disconnect this cable to do most repairs."[^1] The Battery Extender gets the fullest trace. The problem comes first (100% charge for long periods "can shorten the lifetime of the battery"[^3]), then the mechanism (charge is limited after 5 days on power, the timer resets after 30 minutes unplugged, cycling is reduced), then the outcome (preserved "battery longevity"[^3]), and finally the reader's control (it can be disabled, and the triggers can be adjusted). "Thunderbolt certified"[^3] is the one claim in the sample with no consequence attached. Treat it as a release-note bullet, not a model. Repairability as a value is implied by the guides existing at all, but the copy never states it as a benefit.

## Fragments, imperatives, questions and restraint

Imperatives often begin with the tool or the grip: "Using the T5 bit in the Framework Screwdriver, unscrew..."[^1], "Use your fingers to grip the edges of..."[^2]. Conditionals open sentences: "If you're having trouble, make sure..."[^2], "If the LEDs... are flashing, then your laptop is still powered on."[^2] Prohibitions are followed by a reason introduced with "as"[^1] or "or else"[^2]: "Do not use a powered tool for these steps, as this will likely result in damage to the fasteners."[^1] "...or else you risk bending the socket's pins."[^2] Temporal sequencing is explicit: "before continuing"[^2], "Once the Touchpad Cable is disconnected"[^1], "in reverse order from 3–1"[^2]. Parentheses carry orientation or glosses: "(circled in red)"[^1], "(keyboard side down)"[^1]. Colons introduce labels and OS conditions. Contractions are normal ("you'll"[^1], "don't"[^1], "it's"[^1]); the older guide also uses formal "Do not"[^1]. Bold or label prefixes mark severity, but the sample shows no shouting caps.

## Concrete and abstract language

Very high. The copy gives counts ("the 5 fasteners"[^1], "three fasteners"[^1]), sizes ("3.0 mm‑long T5 Torx screw"[^2]), angles ("around 120 degrees"[^1]), durations ("up to 30 seconds"[^1], "more than 5 days"[^3], "more than 30 minutes"[^3]), locations ("bottom right corner"[^1], "LEDs on the left and right sides"[^1]), keystrokes ("Win + I"[^2]), exact filenames and commands, and CVE IDs. Sensory cues stand in for measurement where measurement isn't practical: clicking sounds, resistance, flashing LEDs, a module that "pops up at a shallow angle"[^2]. If you don't have a specific fact, say less rather than inventing one.

## Positive rules

1. Title each step with a short imperative naming the part: "Disconnect the Speaker"[^2], not *Speaker connection*. 2. Name the tool and the grip before the motion ("Use your fingers to grip the edges of the..."[^2]). 3. Add a direction or force word whenever damage is possible: straight, gently, lightly, directly upward. 4. Give every warning a reason introduced with "as"[^1], "since"[^1] or "or else"[^2]. 5. Tell the reader how they'll know the step worked or failed: a sound, a light, a position, a feel. 6. Tell the reader when something is optional or skippable, and say which repairs actually need it. 7. Branch with "If you're [condition], ..."[^2] and name the skip target. 8. Capitalize Framework part names consistently once introduced, and gloss an unfamiliar one once ("aka motherboard"[^2]). 9. In release notes, lead with verb-first Highlights. Put blocking constraints under "Please note:"[^3] with the cause, separate procedures by OS, and list Known Issues plainly. 10. Use "we"[^1] only for company actions and admissions, and state limits directly ("it is not possible to downgrade"[^3]). 11. Prefer the revamped guide's one-action-per-sentence style over the older guide's run-on steps.

## Negative constraints

Don't use hype adjectives, exclamation points or rhetorical questions in brand copy. Don't call a risky step easy, quick or simple. Don't use "just"[^1] to play down force or fragility. Don't give a warning without its reason. Don't write vague quantities (*a few screws*, *some time*) when the count or duration is known. Don't invent specs, timings, certifications or compatibility claims. Don't copy community-comment voice (jokes, "Beware"[^3], personal narratives, lowercase "i"[^2]) into official copy. Don't put persuasive calls to action (*Upgrade today*) where the sample uses functional ones ("Reach out to Framework Support for guidance"[^1]). Don't add environmental or values messaging to steps; it appears only once, in one guide introduction. Don't reproduce source typos such as "accidently"[^1] or the extra space in "even further ."[^1].

## Notes and promotional bias

The sample is small (three pages) and almost entirely instructional and support material, with close to zero promotion. These guidelines will travel poorly to product launches, store pages, ads, social posts or brand storytelling, none of which appear here. Don't infer a marketing voice from them. The single values line ("We want to work with you to minimize the environmental impact"[^1]) and the "Thunderbolt certified"[^3] bullet are isolated, so don't treat them as patterns. The scrape repeats each step's text (once for the display, once for the comment widget) and includes platform UI strings ("Save to Favorites"[^1], "This guide is hidden from normal users"[^1]). Treat those as template chrome, not authored voice. The forum page mixes brand and user text, and authorship of the short replies is uncertain. Applying the step-and-warning style to software UI (tooltips, dialogs, error messages) is an inference: the sample has no UI microcopy, only the procedures in the release notes. The two guides differ in style, so *house style* is still evolving, and the preference for the 2026 revamp rests on one example.

## Illustrative excerpts

> How you handle the Framework Laptop battery matters.

Source: https://guides.frame.work/Guide/Battery+Replacement+Guide/85

What to notice: A rare framing sentence before the steps. Putting "you"[^1] first makes the reader's care the subject, so safety reads as the owner's responsibility rather than a legal disclaimer. Its short declarative form gives it weight without any hype.

> You'll hear this fastener start clicking as you rotate

Source: https://guides.frame.work/Guide/Battery+Replacement+Guide/85

What to notice: Uses a sound as the completion signal. Telling the reader what they'll hear swaps a vague 'unscrew enough' for a cue they can check, which heads off overtightening worries and the urge to force it.

> You don't need to disconnect this cable to do most repairs.

Source: https://guides.frame.work/Guide/Battery+Replacement+Guide/85

What to notice: This permission line marks a step as optional. Saying what not to do cuts work and handling risk, and "most repairs"[^1] is honest because it doesn't promise the step is never needed.

> Don't fully remove the Input Cover yet

Source: https://guides.frame.work/Guide/Mainboard+Replacement+for+Framework+Laptop+13/79

What to notice: "Yet"[^2] anticipates what the reader is about to do and stops it mid-motion. In the source the reason follows immediately (it's still attached by the Touchpad Cable), the pattern of a prohibition plus its cause.

> can shorten the lifetime of the battery

Source: https://community.frame.work/t/framework-laptop-13-intel-core-ultra-series-1-bios-3-04-release/59579

What to notice: The release note states the problem before the feature. A measured verb ("can shorten"[^3]) rather than an alarming one sets up the Battery Extender as a fix with a reason behind it, not a selling point.

> Please note that we do not currently have a SLA

Source: https://community.frame.work/t/framework-laptop-13-intel-core-ultra-series-1-bios-3-04-release/59579

What to notice: The company admits a limit in plain words. "Currently"[^3] leaves room for change without promising it, and the polite "Please note"[^3] keeps the admission courteous rather than defensive.

## Worked examples · original illustrations

Brief: Fictional repair step for a Display Bezel guide. Facts you may use: the bezel is held only by magnets (no screws); start at the bottom left corner with a fingernail and work along the bottom edge; a metal tool can scratch the display panel; only light force is needed; the webcam cable sits behind the top edge, so don't pull the top edge outward sharply.

> Step 3 Remove the Display Bezel
The Display Bezel is held on by magnets, so there are no screws to remove. Use a fingernail to lift the bezel at the bottom left corner, then work along the bottom edge. Don't use a metal tool here, as it can scratch the display. You should only need light force. When you reach the top edge, lift it gently rather than pulling it outward, since the Webcam Cable sits just behind it.

Why it fits: Follows the revamped guide's pattern: imperative title, mechanism first (as in "These fasteners will remain attached..."[^1]), a tool and starting point, then a prohibition with an "as"[^1] reason, a force cue modeled on "You should not have to use any excessive force"[^1], and a warning tied to a named part.

Brief: Fictional release-notes post for Driver Bundle 2.1 for a Framework laptop. Facts: fixes Wi-Fi dropping after resume from sleep; adds an option to set the fan to quiet mode in the companion app; installer must be run as administrator; Driver Bundle 2.0 must be uninstalled first or the installer will stop; known issue: fingerprint enrollment must be redone after installing.

> Driver Bundle 2.1 Release
Highlights
Fixed Wi-Fi disconnecting after resuming from sleep.
Added a quiet fan mode option.
Please note: You will need to uninstall Driver Bundle 2.0 before installing 2.1. The installer checks for the previous version and will stop if it is still present.
Installation
Uninstall Driver Bundle 2.0 from Settings > Apps.
Run the 2.1 installer as administrator.
Restart your system when prompted.
Known Issues
After installing, you will need to re-enroll your fingerprints.

Why it fits: Mirrors the BIOS post's structure: verb-first Highlights, a "Please note:"[^3] constraint with its cause (as with the 3.03→3.04 version check), sequenced steps, and a plain Known Issues line. No benefit inflation, because the fan option is stated as an option, not a promise.

Brief: Fictional in-app notice in a firmware updater (UI surface; this register is inferred, not observed). Facts: the update won't start on battery power; if the battery is at 100% with the charger attached, the update may still be blocked; discharging a few percent and reconnecting resolves it.

> Plug in a charger to continue.
The update can't start while your laptop is running on battery. If your battery is at 100% and the update still won't start, unplug the charger, let the battery drop a few percent, then plug it back in and try again.

Why it fits: Takes the LVFS workaround in the release notes ("discharge your battery a few percent, then plug in AC again"[^3]) and compresses it into an imperative headline plus a conditional fix. This applies observed procedural voice to UI, so it is inference. It keeps contractions and "your"[^1], and avoids apology or exclamation.

## Sources

All quotations are from these pages, read on 20 December 2026.

[^1]: https://guides.frame.work/Guide/Battery+Replacement+Guide/85
[^2]: https://guides.frame.work/Guide/Mainboard+Replacement+for+Framework+Laptop+13/79
[^3]: https://community.frame.work/t/framework-laptop-13-intel-core-ultra-series-1-bios-3-04-release/59579
