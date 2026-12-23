---
brand: "Cloudflare"
generated_at: "2026-12-22T23:45:52.865409+00:00"
summary: "Cloudflare writes like a confident infrastructure engineer with a marketing deadline: short claims, large numbers, and a quick turn to what the reader no longer has to do. The homepage is clipped, technical and occasionally wry. Company pages are more earnest, and the report page leans on business language. The sample is four marketing pages, so guidance for documentation, support or product UI is inference."
industry: "Software"
type: "Marketing"
traits: ["Confident", "Technical", "Punchy"]
levels: {"playful": 2, "warm": 2, "technical": 4, "promotional": 4}
---

# Cloudflare

Cloudflare writes like a confident infrastructure engineer with a marketing deadline: short claims, large numbers, and a quick turn to what the reader no longer has to do. The homepage is clipped, technical and occasionally wry. Company pages are more earnest, and the report page leans on business language. The sample is four marketing pages, so guidance for documentation, support or product UI is inference.

## Audience and relationship to the reader

The main implied reader is a developer or technical lead who already ships software and is tired of running servers. The homepage expects them to recognize Workers, KV, R2, WAF and WebSockets without a gloss, and to see why "compute, not wall time"[^1] matters on a bill. A second reader buys security for a company: this person knows Zero Trust and SASE, counts employees, and wants predictable pricing. A third, on the report page, is an executive comparing their organization with its peers.

The company pages also speak to job candidates and to people checking the company's credentials. They assume less product knowledge but still leave SASE and SSE unexpanded.

The relationship is peer to peer on the homepage: the brand has solved a hard problem at scale and hands over the result. On company pages it becomes an invitation to join a mission. Hobbyists and large enterprises are addressed on the same page, usually separated by plan and not by a change of voice.

## Where this voice appears

Four surfaces appear. The homepage is a long sales page made of a hero, proof figures, pricing, reasons to choose the platform and a closing call to action. It is the most compressed and most playful page.

The two company pages overlap heavily but differ in finish. The page at /about/ uses short labels such as "Push to deploy"[^3] and "Global reach"[^3] above one-sentence proofs. The page at /about-overview/ uses a plain "What we do"[^2] list, then longer passages on history, the stock market listing and hiring, followed by a bare directory of phones and addresses. The listing passage is close to press-release prose, and the directory has no voice at all.

The report page is a brief landing page: a finding, a contrast, then a download request. It swaps engineering nouns for revenue, operations and user experience.

The same closing block, headed "Build without boundaries"[^1], appears on the homepage, /about/ and the report page. Treat it as shared campaign furniture, not as three independent proofs of a habit. No documentation, error messages, emails or support articles are in the sample.

## Recurring copy patterns and when to use them

Headline plus deck is the core unit. A short heading makes the claim, and one or two sentences supply the mechanism or the number. On the homepage, "Secure by default"[^1] is followed by the named controls and when they apply. On /about/, "Massive scale"[^1] is followed by traffic figures.

The homepage moves from scale, to proof, to price, to fit, to action. Its opening headline turns the company's experience into the reader's property with "yours by default"[^1]. The deck then names what can be run and what can be left alone. The last block asks the reader to start and removes a payment worry in the same breath.

Parallel sets carry related ideas. "Run everywhere"[^1], "Run anywhere"[^1] and "Run at massive scale"[^1] change only the ending. Plan names follow a similar frame: "Free for hobby projects"[^1] and "Contract for mission-critical"[^1] state the offer, then the fit.

Company pages open with a mission, ask "Just how big?"[^2], and answer with evidence. The question works because figures follow at once.

The report page uses finding, contrast, download. It puts leaders beside laggards so the reader wonders which group they belong to.

Silence matters too. Prices and quotas sit alone, with little selling around them. A heading may stand without a full stop, while a complete claim used as a heading may take one for finality.

## Sentence rhythm and length

By eye, not by measurement: homepage headings usually run two to six words, and supporting sentences often fall between about ten and twenty-five. Company-page sentences are more often in the high teens or twenties, and the stock market passage stretches past thirty.

The homepage gets its pace from contrast. A long explanatory sentence is followed or preceded by a fragment. "No more capacity planning. Ever."[^1] is the sharpest case, with one word given its own full stop. The pricing heading gets a similar beat from a parenthetical aside beneath it.

Lists of three are common in body copy, though security and product lists run longer. Keep to one hard stop or aside per section. If every line lands like a punchline, the technical explanation loses its place.

## Person and pronouns

Use *you* and *your* for the reader's code, team, data and bill. Product copy often drops the subject and starts with an imperative such as build, connect, deploy or skip.

Use *we* for the company when it states a mission, reports a finding or describes its own operations. "We serve data from"[^2] and "we found that"[^4] are typical. The homepage uses *we* sparingly and lets the network or the product act as the subject.

The company name appears where attribution matters, such as billing policy or customer proof. The older stock market passage talks about the company in the third person throughout, which suits a corporate record and should not leak into product copy.

Customer testimony is a separate voice. The Shopify statement on the homepage is longer and more reflective than the brand's own lines, so do not use it as a style model.

## Vocabulary, signature words and words to avoid

Observed verbs are practical: build, deploy, secure, connect, scale, run, ship, skip, pay. Observed nouns come from networking and development: latency, compute, storage, traffic, backend, inference, workloads. Acronyms such as DDoS, WAF, CDN, SASE and SSE usually appear unexpanded.

Familiar shorthand is allowed where developers are the audience. The homepage uses "infra"[^1], and the report page has "lagging orgs"[^4] one sentence after spelling out the full word. /about/ prefers "ship faster"[^3] where /about-overview/ has "improve productivity"[^2], so the more colloquial developer verb is available for the same idea.

Capitalize Internet; every page that uses the word does so. Keep product names exact.

Promotional words do occur, including "top-notch"[^2], "Easily"[^2] and "powerful"[^4]. They are present but weak, because the surrounding facts do the persuading. My recommendation, not an observed ban: avoid *seamless*, *cutting-edge*, *revolutionary*, *unlock*, *supercharge* and *next-generation*. Also avoid *solution* when you can name the service.

## Tone and emotional temperature

Confident first, technical second, dry humor a distant third. Confidence comes from scale and from flat statements with few hedges. The humor is for people who know the field: "Region: Earth"[^1] borrows the format of a cloud region setting, and "(Not to keep servers warm.)"[^1] jokes about paying for idle machines. Both appear only on the homepage.

Warmth is limited. It shows in generosity, as in "on us"[^1] for the first employees on a security plan, and in the shared mission on company pages. Hiring copy is the most openly encouraging, with "passionate people"[^2] and talk of making a difference.

The report page creates mild competitive pressure. The sample is strongly promotional overall, about four out of five. Even the company pages sell, although their history and contact sections calm down considerably.

## Benefits and features

Trace each benefit in three steps: what the system does, what changes technically, and what the reader gains or stops doing.

Placement: a Worker moves nearer to the data it calls, so round trips shorten, so the application responds sooner. The homepage names the feature, "Smart Placement"[^1], then the latency result, and backs it with a percentage.

Billing: charges follow processor work and not elapsed time, so a process waiting on a slow model or a person adds no compute cost. The reader's gain is a bill that tracks useful work. The copy makes this tangible by naming "slow APIs, LLMs, or humans"[^1].

Security: protections sit inside the network and apply to each request, so the reader does not have to add them later. The phrase "from day one"[^1] turns architecture into timing.

Workflow: support for common tools means a team can keep its habits. The homepage names Git and VS Code before promising freedom from "vendor lock-in"[^1].

Threat intelligence: on the company pages, seeing a large share of web traffic informs the protection, which lowers risk. This chain is stated briefly and the mechanism is left mostly to the reader.

Relief is the most frequent outcome: less infrastructure, less planning, fewer wasted steps. Speed and cost follow. Emotional benefits are rare.

## Fragments, imperatives, questions and restraint

Prefer active, present-tense statements. Imperatives open many product sentences, and fragments are acceptable in headings, plan lines and proof labels.

The dash is the signature mark. It usually has a space on each side and introduces a consequence or a payoff, as in "Start building for free — no credit card required"[^1]. The homepage headline and the stock market passage close up the dash instead, so the sample is inconsistent. Choose the spaced form for new copy, and use no more than one in a sentence.

Headings are mostly in sentence case; the report title uses title case because it is a name. The serial comma is usual, but /about-overview/ drops it in its opening paragraph. Use it.

Contractions appear in body copy and keep it conversational. Numerals are standard, with units tight to the figure in "50ms"[^1] and prices compressed in "$5/month"[^1]. A plus sign or tilde marks approximation. /about/ spells out "Sixty-plus"[^3] at the start of a sentence.

Negation is a useful tool: say what is included, then what is excluded. "compute, not wall time"[^1] does this in four words.

## Concrete and abstract language

Numbers are the main form of proof. The homepage gives a city count, a latency threshold and population coverage. The company pages add requests per second and country counts. Prices, free allowances and team-size limits are stated plainly.

Good figures come with a boundary: an average, a time, a population or a unit. "within 50ms"[^1] means something because the copy also says how much of the connected population it covers. Named tools and named controls do similar work where no number is available.

The sample also shows a hazard. /about-overview/ says "115 million HTTP requests per second"[^2] while /about/ says "102 million HTTP requests per second"[^3]. City and country counts differ between those pages as well. The capture does not explain which is current. Never lift a figure from this guide into new copy; get a dated, approved number.

Some claims stay loose, including "top-notch security"[^2] and "Easy to use"[^1]. Where a draft leans on such a phrase, replace it with a control, a limit or a result from the brief. The report page gives percentages but, in this extract, no sample size or method, so supply those when you have them.

## Positive rules

1. Open with a claim the reader can own or act on, then explain it within two sentences.
2. Pair each heading with a mechanism, a number or a named tool. If the deck only restates the heading, rewrite it.
3. Say what work disappears. Name the task, such as capacity planning, instead of promising general ease.
4. Start product sentences with a plain verb when the reader is the actor.
5. Give every figure a unit and a scope. State whether it is an average, a limit or an approximation.
6. Put the price, the billing unit and the exclusion close together.
7. Use technical terms freely for developers. For a mixed audience, add the practical result in the same sentence.
8. Build related headings on one repeated frame, but only when the items really are parallel.
9. Allow one dry aside on a developer-facing marketing page, and make sure the literal meaning survives if the joke is missed.
10. For company copy, move from purpose to evidence quickly. For reports, lead with the finding and its comparison, then say what the reader will learn.
11. End with one clear action, and remove a real obstacle beside it if the facts allow.

## Negative constraints

Do not stack adjectives where a figure or feature is available. Do not write a bold absolute such as *never* or *zero* unless the brief supports it without exceptions.

Do not use more than one joke in a section, and use none in pricing terms, security incidents, legal copy or corporate history. Do not explain a joke.

Do not ask a rhetorical question unless the next line answers it. Do not use a one-word sentence more than once on a page.

Do not mix the three registers: keep mission language out of feature copy, executive phrases such as *double down* out of developer copy, and developer slang out of formal company statements.

Do not reuse the campaign headline, the shared closing block or the planet-as-region joke as templates. Do not imitate the customer testimonial as if it were brand voice.

Do not leave an acronym unexplained when the reader may be outside networking or security, even though the source often does. Do not repeat a statistic without checking its date. Do not turn a waiting period, quota or contract condition into vague reassurance; state it.

## Notes and promotional bias

This guide rests on four pages from one site, and two of them are versions of the same company story. Repetition across those two, or in the shared closing block, is weak evidence of a broader habit. The report page offers only a few original sentences.

The scraped text has lost layout, animation and some figures. Several homepage quota lines have labels without amounts, and some headings appear without the content that belonged to them. Apparent fragments may be design elements, not deliberate prose.

The voice will travel poorly to outage notices, security advisories, billing disputes, accessibility text and step-by-step documentation. Those need sequence, conditions and calm, none of which this sample demonstrates. For UI, carrying over direct verbs, exact limits and visible consequences is a reasonable inference. Carrying over swagger or wit is not.

It may also fail with nontechnical readers, who will meet unexplained acronyms, and in translation, where the cloud jokes depend on English and on industry knowledge. Smaller brands should not borrow the tone of scale without comparable proof.

## Illustrative excerpts

> No more capacity planning. Ever.

Source: https://www.cloudflare.com/

What to notice: The line names a specific chore instead of promising simplicity. Isolating the final adverb as its own sentence makes the claim sound settled, and it also raises the burden of proof.

> (Not to keep servers warm.)

Source: https://www.cloudflare.com/

What to notice: The parentheses lower the voice to an aside between engineers. The word warm is trade shorthand for idle capacity, so the joke also clarifies what the customer is not paying for.

> The first 50 employees are on us

Source: https://www.cloudflare.com/

What to notice: The idiom on us makes a pricing tier sound like a host picking up the bill. The exact headcount keeps the generosity concrete.

> putting our network within milliseconds of nearly everyone on Earth

Source: https://www.cloudflare.com/about/

What to notice: Distance is expressed as time, which is how a user experiences a network. The qualifier nearly keeps a planetary claim from becoming absolute.

> Just how big?

Source: https://www.cloudflare.com/about-overview/

What to notice: The conversational just undercuts the grand mission before it and voices the reader's likely doubt. It earns its place because a list of operating figures follows.

> ending the AI sandbox

Source: https://www.cloudflare.com/resource/app-innovation-report/

What to notice: Sandbox compresses a long period of experimentation into one familiar technical image. The verb ending frames production use as a decision leaders have already taken.

## Worked examples · original illustrations

Brief: Homepage section for Job Scheduler, a fictional service for developers. Facts: runs recurring tasks from a Git repository; bills only for execution time; time between runs is not billed; the hobby plan costs $0 and includes 1,000 runs a month; sign-up does not ask for a card.

> ## Schedule the job. Skip the server.

Point Job Scheduler at your Git repo and set a time. Billing starts when a task executes and stops when it finishes. The hours in between cost nothing.

### Hobby: $0

1,000 runs a month. No card at sign-up.

[Schedule a job]

Why it fits: The heading pairs an action with a chore removed, a pattern seen in the homepage's infrastructure and capacity claims. The deck explains the billing boundary before showing the price, much as the source contrasts "compute, not wall time"[^1]. The two short heading sentences supply the punch, so the body stays literal.

Brief: Proof card for the company page of a fictional hosting business. Facts: support engineers work from six offices; together they cover all 24 hours; the median first reply in November 2026 was 11 minutes. The audience includes customers and job candidates.

> ### Help at any hour

Our support engineers cover the full day from six offices. In November 2026, half of all first replies arrived within 11 minutes — day or night, there was an engineer on shift.

Why it fits: A brief label followed by a factual sentence follows the /about/ structure of "Global reach"[^3] and its evidence. The company speaks as *we* would, through the possessive, and the median is put in plain terms. The date gives the figure a scope, avoiding the unexplained differences between the two company pages.

Brief: Landing page for a fictional 2026 Access Review Survey aimed at IT leaders. Facts: 1,200 IT leads took part; 61% of teams with quarterly access reviews remove unused accounts within a week; 29% of teams with no set schedule do so; the survey covers review steps, approval roles and automation.

> ## 2026 Access Review Survey

We asked 1,200 IT leads how quickly their teams remove unused accounts. Of those that review access every quarter, 61% finish within a week. Of those with no set schedule, 29% do.

Read the survey to compare review steps, approval roles, and the tasks teams automate.

[Get the survey]

Why it fits: The sequence of finding, contrast and request comes from the report page, where "leading organizations"[^4] are set against a slower group. This version keeps the comparison but adds the number of participants, which the source extract lacks. It also drops the leader and laggard labels, since the behavior explains the gap.

Brief: In-product notice for a fictional API service, applying the voice by inference. Facts: the free plan allows 10,000 requests a day; the user has reached that limit; further requests return an error until the count resets at 00:00 UTC; the paid plan costs $8 a month and has no daily limit.

> **Daily limit reached**

You have used today's 10,000 free requests. Further requests will return an error until 00:00 UTC, when the count resets.

Need to continue now? The paid plan is $8 a month and has no daily limit.

[View paid plan]  [Dismiss]

Why it fits: The sample contains no UI, so this is inference. It keeps the homepage's exact quantities and plain pricing, as in "Starts at $5/month"[^1], and answers its one question immediately. Humor and scale claims are removed because the reader has a problem to solve.

## Sources

All quotations are from these pages, read on 22 December 2026.

[^1]: https://www.cloudflare.com/
[^2]: https://www.cloudflare.com/about-overview/
[^3]: https://www.cloudflare.com/about/
[^4]: https://www.cloudflare.com/resource/app-innovation-report/
