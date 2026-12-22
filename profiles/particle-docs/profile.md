---
brand: "Particle docs"
generated_at: "2026-12-20T04:28:26.081033+00:00"
summary: "Particle docs are plain, practical technical guidance for people who build hardware. Most of the writing is conditional (\"If your device is blinking green…\"[^1]) or imperative (\"Put the Argon in DFU mode…\"[^3]). It names device states by LED colour, names models by part number, and says which hardware each statement covers. Small touches of warmth appear, but the writing is rarely promotional. Release notes are a separate, terse, engineer-to-engineer register."
industry: "Connected hardware"
type: "Docs and support"
traits: ["Candid", "Procedural", "Technical"]
levels: {"playful": 1, "warm": 3, "technical": 5, "promotional": 1}
---

# Particle docs

Particle docs are plain, practical technical guidance for people who build hardware. Most of the writing is conditional ("If your device is blinking green…"[^1]) or imperative ("Put the Argon in DFU mode…"[^3]). It names device states by LED colour, names models by part number, and says which hardware each statement covers. Small touches of warmth appear, but the writing is rarely promotional. Release notes are a separate, terse, engineer-to-engineer register.

## Audience and relationship to the reader

The implied reader is a developer or hardware integrator who has a Particle device on the desk or in the field and has a problem right now. The writer assumes this reader can open a terminal, run CLI commands, use cd, flash firmware and look at a PCB. The writer does not assume the reader knows Particle's own state model. LED colours are glossed every time ("blinking cyan (light blue)"[^1], "DFU mode (blinking yellow)"[^2]), and acronyms such as ICCID are explained in passing ("the identifier for your SIM Card"[^2]). Networking and RF terms like DHCP, RSRQ, dBm and WPA2 Enterprise are used with little or no explanation, so the reader is treated as technical but new to this platform. The relationship is a knowledgeable support engineer sitting beside the user. The writer is direct ("You must activate the SIM card"[^1]), sometimes reassuring ("This is normal."[^1]), and openly says when something will not work ("the device cannot be used"[^1]). Release notes assume a firmware engineer who already knows the codebase. They use subsystem tags, PR numbers and symbol names with no explanation.

## Where this voice appears

The sample covers four pages on three kinds of surface:

1. Reference/troubleshooting: the Status LED page. It is organised by symptom, and each heading is a state or failure ("SIM not activated"[^1], "Antenna problems"[^1]).
2. Guides: the cellular troubleshooting guide and the Argon/Boron USB setup how-to. These are task-ordered with numbered or sequential steps.
3. Release notes: Device OS on GitHub. These are changelog bullets grouped under FEATURES / ENHANCEMENTS / BUGFIXES.

How the register shifts:
- The LED page is the plainest and most consistent.
- The cellular guide opens in a warmer, more marketing-tinged voice ("empowers users like you"[^2], "Let's get started!"[^2]). In its support-ticket section it becomes stiff and formal ("In order to provide our support team the opportunity to address your request with optimal efficiency"[^2]). It also uses "please"[^1] far more than the other pages.
- The setup how-to is flat imperative and ends each path with an exclamatory success line.
- Release notes drop second person entirely.

There are no marketing pages, console UI strings or error messages in the sample. Any guidance applied to those surfaces is inference.

## Recurring copy patterns and when to use them

Reusable structures seen in the sample:

- **Symptom heading, then cause and fix.** A short noun-phrase heading ("No local carrier"[^1], "Battery required in some cases"[^1]) is followed by one to three sentences: what is happening, then what to do.
- **Condition first.** Sentences usually open with "If…"[^1] or "When…"[^1] and put the observable state before the instruction: "If your device is blinking magenta (red and blue at the same time), it is currently loading an app…"[^1]
- **State name plus gloss.** The LED behaviour is the user-visible name of a mode, glossed in parentheses: "listening mode (blinking dark blue)"[^1].
- **Step, then expected result.** Setup steps say what the reader should see next: "Plug the Argon into a USB port on your computer. It should begin blinking blue."[^3] Recovery for the likely failure sits right beside the step: "If the device goes out of blinking yellow after the first command, put it back into DFU mode."[^3]
- **Scope disclaimer.** Hardware-specific statements close with an explicit inclusion and exclusion list: "This only applies to the Photon 1 or P1, not the Photon 2, P2, or M-SoM."[^1] This recurs at least four times on the LED page.
- **Command inline.** CLI commands sit in the sentence or on their own line, followed by sample output when it helps verification.
- **Success line.** A guide path ends with "You have successfully set up your Boron!"[^3]
- **Changelog line.** In release notes, each bullet is a [Subsystem] tag, then a verb-led fragment, then the PR number: "[Cellular] Support the EG916Q-GL modem #2970"[^4].
- **Escalation order.** Troubleshooting goes from easiest to hardest: safe mode, wait, antenna, Device OS upgrade, then Cloud Debug, then antenna replacement, then a ticket.

Punctuation habits:
- Parentheses carry glosses and part numbers.
- A bare "This is normal."[^1] is the reassurance device.
- Exclamation marks are kept for success lines and the occasional opener. Do not use them in fault descriptions.

## Sentence rhythm and length

Most sentences are short to medium: one clause of instruction or one condition plus a result. Short declaratives often follow longer explanations to give a verdict: "You should wait at least 10 minutes."[^1] and "This is normal."[^1] Longer sentences appear when the writer lists model numbers or explains a causal chain, such as why the M404 still needs a battery. Steps are one action per sentence, sometimes two tightly linked ones ("Tap RESET and continue to hold down MODE."[^3]). Release-note bullets are fragments, often long, packed with symbol names and joined by semicolons or colons. Overall the pace is brisk. Paragraphs are rarely longer than three or four sentences on the docs pages.

## Person and pronouns

The docs pages use second person throughout ("your device"[^1], "you should"[^1], "you'll need"[^1]), with imperatives for steps. First person plural appears occasionally for recommendations and ownership ("We recommend…"[^2], "our support team"[^2], "our \"[^2]%\" metrics"[^2]). "Let's"[^2] appears only in the cellular guide's opener and is not a page-wide habit. The device is often the grammatical subject of a state (*your device is attempting to connect*), and it is once given a mood ("happily connected"[^1]). Release notes are impersonal: no "you"[^1] or "we"[^2], only verb-led fragments about the system.

## Vocabulary, signature words and words to avoid

**Observed, recurring terms.** Use these as the house terms:
- Device states: breathing cyan, blinking green, blinking dark blue, blinking magenta, fast blinking cyan, listening mode, DFU mode, safe mode.
- Actions and tools: flash, claim, activate, Device OS, Particle CLI, Particle console, Device Vitals, Cloud Debug.
- Hardware: ICCID, U.FL connector, LiPo battery, MODE and RESET (button names in capitals).
- Model names with part numbers in parentheses: "Boron LTE (BRN404X, BRN404, BRN402)"[^1].
- Hedges for typical behaviour: "typically"[^1], "generally"[^1], "normally"[^1], "may"[^1].
- Release notes add subsystem tags ([Cellular], [Gen 4], [system], [wiring]) and leading verbs: Support, Fix, Allow, Enable, Detect and recover.

**Isolated or campaign-tinged words.** Do not generalise these: "empowers"[^2], "the wonders of Web USB"[^2], "a world of difference"[^2], "spits out"[^2], "optimal efficiency"[^2], "telltale"[^2]. Each appears once, mostly in the cellular guide.

**Inconsistencies in the sample.** Do not copy these:
- "Wi-Fi"[^1] vs "WiFi"[^3]
- "Device OS"[^1] vs "DeviceOS"[^2]
- "U.FL"[^2] vs "uFL"[^2]
- "console"[^1] vs "Console"[^1]

Prefer the majority forms: Wi-Fi, Device OS, U.FL. Write "Particle console"[^1] in running text.

**Words I recommend avoiding.** These are recommendations, not observations: *empower*, *seamless*, *simply*, "easy"[^2] for steps that can fail, "optimal"[^2], *leverage*, "in order to"[^2], "please"[^1] more than once per section, and any hype adjective on a fault page.

## Tone and emotional temperature

The tone is calm, matter-of-fact and candid. The writer states limits flatly: "the device cannot be used"[^1], "2G/3G devices can no longer connect"[^1]. They set realistic waits ("This can take anywhere from a few seconds to several minutes."[^1]) and give small reassurances where users tend to worry ("This is normal."[^1]). Warmth comes in small, physical touches, such as "Give your SIM an extra little push"[^1] or "No need to press too hard"[^1]. Big claims are not used for warmth. The cellular guide's opener is the most promotional passage in the sample ("might seem intimidating at first, the Particle Platform empowers users like you"[^2]). Its ticket section is the most bureaucratic. Treat both as departures from the norm, not as models. Release notes have no visible tone, only precision.

## Benefits and features

Benefits are almost never stated as marketing outcomes. Instead, a feature is tied to a concrete thing the reader can now do or diagnose, usually in the same sentence or the next one:

- **Breathing cyan → you can act.** "When it is breathing cyan (light blue), your device is happily connected… you can call functions and flash code."[^1] The LED state becomes permission to proceed.
- **Device Vitals → a diagnosis.** "Cell Global Identity number… This is useful to ensure your device is connecting to the expected technology given acceptable local signal."[^2] Each metric is followed by what a bad value means: "Longer times here indicate a less than optimal signal."[^2] "High RAM usage can lead to device lock-up."[^2]
- **Rate-limit counter → a code change.** "If you see anything other than 0 here, you are attempting to publish to the cloud more than once a second. Implement code changes to avoid missing critical messages."[^2]
- **Release-note mechanism → a field consequence.** "Registration backoff for deactivated SIMs: after the first hour of failed registration attempts, retries space out to 1/2/4 hours with the radio off."[^4] The mechanism is spelled out, and the reader infers the battery saving. "Back-write the real module hash… so an ELF can be matched against the module hash a device reports"[^4] states the outcome with "so"[^2].

Pattern to reuse: feature or reading, then what it tells you or lets you do, then the threshold or action. Do not add adjectives about how powerful the feature is.

## Fragments, imperatives, questions and restraint

- **Conditionals.** "If [observable state], [cause or instruction]."[^1] Many conditionals end with consequence clauses: "…you could get stuck in blinking green."[^1]
- **Imperatives.** Steps are imperative and often chain buttons and LED cues: "Put the Argon in DFU mode (blinking yellow) by holding down MODE. Tap RESET and continue to hold down MODE."[^3]
- **Modals separate obligation from advice.** "must"[^1] is for hard requirements ("You must have the Particle CLI (version 1.47.0 or newer) installed"[^3]), "should"[^1] for recommendations, "may"[^1] and "could"[^1] for possibilities.
- **Parentheses** carry glosses, version floors and part numbers.
- **Scope clauses** use "only… not…"[^1].
- **Questions as checklist headings** appear in the Electron SIM section ("Is your SIM card fully inserted?"[^1]) and as one-line field explanations ("Is your battery charging or not?"[^2]).
- **Release-note bullets** are verb-first fragments, with a colon introducing the mechanism and semicolons separating sub-fixes.

The sample contains typos ("will be be stuck"[^1], "If you antenna"[^1], "you Argon"[^3]) and one copy-paste error: the "Could not reach cloud"[^1] paragraph repeats the "network but not the Internet"[^1] condition. These are errors, not style.

## Concrete and abstract language

The sample is highly specific:
- **Numbers:** exact durations ("at least 10 minutes"[^1]), thresholds ("higher than -85dBm"[^2], "0dB (highest quality) to -20dB"[^2]), version floors ("Device OS 0.7.0 or later"[^1], "version 1.47.0 or newer"[^3]), blink counts ("2 orange blinks"[^1], "3 orange blinks"[^1]) and network codes ("2,3 indicates your SIM card is being rejected"[^2]).
- **Names:** full SKU lists, real CLI commands with flags ("particle serial monitor --follow"[^2]) and sample output.
- **Physical details:** U.FL connector positions ("cellular (on the top), BT and NFC (on the bottom)"[^3]) and tools ("fine tweezers"[^1]).

Vagueness is limited to honest hedges about variable behaviour ("could take longer, especially if the device is currently blinking green"[^1]). A draft should name the exact LED pattern, model, version and command, and should never write *your device may experience issues* when a state can be named.

## Positive rules

Positive rules for revising a draft:

1. Open each troubleshooting item with the observable symptom, as an "If…"[^1] or "When…"[^1] clause that names the LED pattern or message.
2. Name every mode by its LED pattern and gloss non-obvious colours in parentheses, e.g. "listening mode (blinking dark blue)"[^1]. Keep this up even on repeat mentions within a page.
3. Write one action per step in the imperative. After any step whose result is visible, say what the reader should see ("It should begin blinking blue."[^3]).
4. Put recovery for the likely failure right next to the step it belongs to ("If you get a serial timed out error, just try the command again."[^3]).
5. Scope hardware claims explicitly with *This only applies to X, not Y.* List models by name and part number.
6. Use "must"[^1] only for hard requirements. Use "should"[^1] for recommendations and "may"[^1] or "could"[^1] for possibilities.
7. Give numbers wherever they exist: wait times, version floors, dBm ranges, blink counts.
8. Order troubleshooting from cheapest check to most involved, and end with escalation (Cloud Debug, then a support ticket).
9. Pair every metric or reading with what a bad value means and what to do.
10. When the behaviour is expected, say so plainly in a short sentence ("This is normal."[^1]).
11. In release notes, write [Subsystem] tag + verb-led fragment + mechanism + PR number. Use no second person.
12. End a completed guide path with one short success line. This is the only routine place for an exclamation mark.

## Negative constraints

Negative constraints:

- Do not open guides with platform praise ("empowers"[^2], "powerful"[^2], "the wonders of"[^2]). These appear once in the sample and read as off-voice.
- Do not use bureaucratic padding such as "In order to provide… optimal efficiency"[^2] or "supplement any and all"[^2]. Say *Include X in your ticket.*
- Do not use more than one "please"[^1] per section, and do not use "please"[^1] on ordinary steps.
- Do not describe a colour without the mode name, or a mode without the colour.
- Do not say a feature works on all devices unless the brief says so. Default to scoping.
- Do not write "easy"[^2] or *simply* in front of a step that has a known failure path.
- Do not use exclamation marks in fault, limitation or deprecation text.
- Do not mix term variants. Use Wi-Fi, Device OS and U.FL.
- Do not copy the sample's typos or duplicated conditions.
- Do not add benefit adjectives to release notes. State the mechanism and let the outcome follow from it.

## Notes and promotional bias

The sample is small, with three docs pages and one GitHub release page, and it is not promotional. Only the cellular guide's opener and a few idioms lean toward marketing. The guidance is therefore strong for troubleshooting, setup and changelog writing and weak for:
- product marketing, landing pages or launch announcements (no evidence);
- console UI microcopy, error dialogs and tooltips (no evidence, so any rule applied there is inference from the docs);
- conceptual or architectural overviews (not sampled).

The cellular guide may have a different author than the LED page. Its warmer opener and formal ticket section could be one writer's habits rather than house style. Release notes are written by engineers for engineers, so do not apply their fragment syntax to user-facing docs. The release page carries late-2026 dates. Version-specific facts quoted here, such as the setup-done flag being removed in Device OS 4.0, describe the sample, not current product truth.

## Illustrative excerpts

> your device is happily connected to the Particle cloud

Source: https://docs.particle.io/troubleshooting/led/

What to notice: "Happily"[^1] is the only emotional word in an otherwise technical state description. It marks breathing cyan as the goal state and reassures the reader without any hype. It is a single light touch, not a pattern to repeat.

> You should wait at least 10 minutes.

Source: https://docs.particle.io/troubleshooting/led/

What to notice: A short verdict that follows a vaguer range ("a few seconds to several minutes"[^1]). The concrete number turns uncertainty into an instruction and keeps readers from resetting too early.

> This only applies to the Photon 1, P1 and Argon

Source: https://docs.particle.io/troubleshooting/led/

What to notice: "Only applies to"[^1] followed by named models is the recurring scoping device. It stops readers with newer hardware from troubleshooting a limitation they don't have.

> Give your SIM an extra little push

Source: https://docs.particle.io/troubleshooting/led/

What to notice: Friendly, physical language ("extra little push"[^1]) makes a fiddly hardware check feel low-stakes. Warmth here comes from concrete action, not adjectives about the product.

> the Particle Platform empowers users like you

Source: https://docs.particle.io/troubleshooting/guides/connectivity-troubleshooting/cellular-connectivity-troubleshooting-guide/

What to notice: The most promotional phrase in the sample. "Empowers"[^2] and "users like you"[^2] read like campaign copy and contrast with the plain voice everywhere else. Treat it as an exception to avoid, not a model.

> retries space out to 1/2/4 hours with the radio off

Source: https://github.com/particle-iot/device-os/releases

What to notice: The release note states the exact mechanism (the backoff intervals and the radio state) and leaves the power-saving benefit for the engineer to infer. That is precision in place of promotion.

## Worked examples · original illustrations

Brief: Troubleshooting entry for a fictional accessory, the Relay Board. Facts: if the status LED blinks cyan and then gives 4 orange blinks, the cloud session check failed. This is most common after the board has been stored unpowered for several months, because its clock is wrong. Fix: leave it connected to the network for 5 minutes; if that doesn't work, press RESET. Applies only to the Relay Board, not the Relay Board Mini.

> Cloud session check failed

If your Relay Board blinks cyan followed by 4 orange blinks, it reached the network but could not set up a session with the Particle cloud. This is most common when the board has been stored unpowered for several months and its clock is wrong.

Leave the board connected to the network for at least 5 minutes. If it is still not breathing cyan, press RESET.

This only applies to the Relay Board, not the Relay Board Mini.

Why it fits: Follows the LED page's symptom heading → "If…"[^1] state → cause → fix pattern and its blink-count wording ("followed by 3 orange blinks"[^1]). It uses a concrete minimum wait like "at least 10 minutes"[^1] and ends with the 'This only applies to X, not Y' scope line.

Brief: Setup how-to step for a fictional Sensor Hub connected over USB. Facts: hold MODE until the LED blinks dark blue (listening mode). Run the CLI command `particle serial identify` to get the device ID. A timeout error is common; running the command again usually works. This is the last step of the guide.

> Hold down MODE until the status LED blinks dark blue. The Sensor Hub is now in listening mode.

Run the following command:

particle serial identify

Copy the device ID and keep it handy for claiming. If the command times out, run it again.

You have successfully set up your Sensor Hub!

Why it fits: Mirrors the USB setup guide: imperative step with the mode glossed by LED colour, the command on its own line, a recovery line next to the step, and a closing success line that is the only exclamation mark.

Brief: Release note bullet. Facts: in the fictional Device OS 7.0.0, the Wi-Fi subsystem now skips a full rescan when reconnecting to a saved network with a known channel. This reduces reconnect time. PR #3011. Audience: firmware engineers.

> [Wi-Fi] Reconnect to saved networks on the last known channel before falling back to a full scan #3011

Why it fits: Uses the changelog form from the Device OS releases page: bracketed subsystem, verb-led fragment, mechanism stated precisely, PR number last. The faster reconnect is left implied, as in the registration backoff bullet. No second person, no adjectives.

Brief: Support-ticket intro, rewriting the cellular guide's stiff "optimal efficiency"[^2] sentence. Facts: support needs the device ID, the ICCID, the LED pattern, and Cloud Debug logs if the reader has them. Register: plain and helpful. Inference: this register would also suit a console help panel, but there is no UI evidence for that.

> Submitting a ticket

Include the following so our support team can start on your issue right away:

Device ID
ICCID (the identifier for your SIM card)
The status LED pattern, for example blinking green
Cloud Debug logs, if you have them

Why it fits: Keeps the sample's "our support team"[^2], its parenthetical ICCID gloss and its LED-state naming, but replaces "In order to provide our support team the opportunity…"[^2] with a direct imperative. It shows the plain LED-page register winning over the guide's formal lapse.

## Sources

All quotations are from these pages, read on 20 December 2026.

[^1]: https://docs.particle.io/troubleshooting/led/
[^2]: https://docs.particle.io/troubleshooting/guides/connectivity-troubleshooting/cellular-connectivity-troubleshooting-guide/
[^3]: https://docs.particle.io/troubleshooting/guides/device-management/how-can-i-set-up-my-argon-or-boron-via-usb/
[^4]: https://github.com/particle-iot/device-os/releases
