# Section 10: Behavioural / Amazon Leadership-Style Questions

Behavioural questions are not about finding a single "correct" answer. The interviewer wants evidence of how you think, work, and behave under real conditions. Your job is to tell a clear, specific story from your own experience that demonstrates the trait they are probing for. The prompts below help you structure your *own* stories — prepare a small bank of real examples in advance and learn to flex them across multiple questions.

## How to answer: the STAR method

Structure every answer using **STAR**:

- **Situation** — Set the scene briefly. What was the context, the project, the constraints? Keep this short (10-15 seconds); it is just enough background to make the rest make sense.
- **Task** — What was *your* specific responsibility or goal? What problem needed solving, and what were you on the hook for?
- **Action** — What did *you* actually do? This is the heart of the answer and should be the longest part. Walk through your concrete steps, decisions, and trade-offs.
- **Result** — What happened? What was the outcome, and what did you learn?

Two tips that separate strong answers from weak ones:

1. **Quantify the Result.** "Reduced page load time from 4.2s to 0.9s," "cut the nightly job from 3 hours to 20 minutes," "eliminated ~15 support tickets per week." Numbers make your impact concrete and memorable.
2. **Say "I", not "we".** Interviewers want to know what *you* did. It is fine to acknowledge a team, but in the Action section be explicit about your personal contribution: "I proposed...", "I built...", "I decided...".

## Mapping to Amazon Leadership Principles

Most of these questions map to one or more Leadership Principles (LPs). Knowing the target helps you pick a story that lands the right signal:

| Theme | Leadership Principle(s) |
|---|---|
| Solving hard problems, root-causing | **Dive Deep**, **Are Right A Lot** |
| Acting decisively, moving fast | **Bias for Action**, **Deliver Results** |
| Taking responsibility end-to-end | **Ownership** |
| Building trust, handling conflict and feedback | **Earn Trust** |
| Picking up new skills | **Learn and Be Curious** |
| Working back from the user / stakeholder | **Customer Obsession** |
| Improving efficiency, cost, reliability | **Deliver Results**, **Frugality**, **Insist on the Highest Standards** |

A single strong story can often demonstrate several of these at once — but in your answer, lean into the one the question is clearly asking about.

---

### 1. Tell me about a time you solved a difficult technical problem.

_What they're really assessing:_ Dive Deep and Are Right A Lot — can you break down a hard problem and reach the real root cause?

**Tips for your story:**
- Choose a problem that was genuinely hard (ambiguous, intermittent, or cross-system), not just time-consuming. Explain *why* it was difficult.
- Spend most of your time on the Action: the hypotheses you formed, how you narrowed them down, and the data that confirmed the root cause.
- Quantify the impact of the fix and call out what made *your* approach effective.

**Illustrative STAR skeleton (example only — use your own story):**
- **Situation:** Our checkout service was throwing intermittent 500 errors affecting roughly 2% of orders, but only during peak evening traffic.
- **Task:** I owned the checkout service that quarter and was responsible for getting the error rate back under 0.1%.
- **Action:** I correlated the errors with database connection-pool metrics and found the pool was exhausting under load. I reproduced it locally with a load test, traced it to a query that held connections open during a slow third-party call, and refactored the code to release the connection before the external call and add a timeout.
- **Result:** The error rate dropped from ~2% to under 0.05%, and peak-hour latency improved by 30%. I also added a connection-pool alarm so we would catch any regression early.

### 2. Tell me about a time you had to troubleshoot under pressure.

_What they're really assessing:_ Bias for Action and Ownership — staying calm and effective during an incident.

**Tips for your story:**
- Pick a real time-critical moment (an outage, a failing demo, a production incident) and convey the stakes and the clock.
- Show a methodical approach under pressure: how you triaged, mitigated first, then fixed the root cause.
- Mention how you communicated with stakeholders while working, and quantify the recovery (e.g. time to mitigate).

### 3. Tell me about a time you made a mistake and what you learned.

_What they're really assessing:_ Earn Trust and Ownership — accountability and growth, not defensiveness.

**Tips for your story:**
- Pick a real mistake you genuinely own; don't hide behind "we" or blame others or circumstances.
- Focus the Action on how you responded: owning it, communicating, and fixing the damage.
- Make the Result a concrete lesson and a change you made so it could not happen again.

### 4. Tell me about a time you had to learn a new technology quickly.

_What they're really assessing:_ Learn and Be Curious — how you ramp up on the unfamiliar under a deadline.

**Tips for your story:**
- Set up *why* the timeline was tight and the tech was unfamiliar.
- Describe your actual learning strategy (docs, a spike, a mentor, building a small prototype) rather than just "I read about it."
- End with the outcome you shipped and how the new skill paid off afterward.

### 5. Tell me about a time you disagreed with someone on a technical decision.

_What they're really assessing:_ Earn Trust and Have Backbone; Disagree and Commit — healthy conflict handled with data and respect.

**Tips for your story:**
- Show that you argued with data and the other person's goals in mind, not ego.
- Be honest about the outcome — whether you persuaded them, were persuaded, or committed to a decision you initially disagreed with.
- Emphasise that the relationship stayed intact and the team moved forward.

### 6. Tell me about a time you improved a process.

_What they're really assessing:_ Insist on the Highest Standards and Deliver Results — spotting inefficiency and fixing it for the team.

**Tips for your story:**
- Quantify the "before": how slow, painful, or error-prone the old process was.
- Explain how you got buy-in and rolled the change out, not just the idea itself.
- Quantify the "after" and note whether the improvement stuck and scaled to others.

### 7. Tell me about a time you automated something.

_What they're really assessing:_ Bias for Action and Frugality — eliminating toil and freeing up time.

**Tips for your story:**
- Describe the manual, repetitive task and how much time/effort it cost.
- Walk through what you built and any edge cases or safeguards you handled.
- Quantify the time saved per run and per week, and who else benefited.

### 8. Tell me about a time you took ownership of a problem.

_What they're really assessing:_ Ownership — stepping up beyond your formal remit.

**Tips for your story:**
- Choose a case where the problem wasn't strictly "yours" but you took it on anyway.
- Show that you thought long-term, not just a quick patch — owning the full outcome.
- Quantify the impact and call out that you saw it through to completion.

### 9. Tell me about a time you had to explain a technical concept to a non-technical person.

_What they're really assessing:_ Earn Trust and Customer Obsession — communicating clearly and meeting your audience where they are.

**Tips for your story:**
- Name the audience (a manager, customer, salesperson) and what they needed to understand and why.
- Describe the analogy, visual, or framing you used to translate the concept.
- End with the result: a better decision, alignment, or unblocked stakeholder.

### 10. Tell me about a time you had limited information but still had to make a decision.

_What they're really assessing:_ Bias for Action and Are Right A Lot — making sound calls under ambiguity.

**Tips for your story:**
- Establish what information was missing and why you couldn't wait for certainty.
- Show how you reduced risk: assumptions you made explicit, a reversible step, or a small experiment.
- State the outcome honestly and what you'd do the same or differently.

### 11. Tell me about a time you reduced cost, improved performance, or improved reliability.

_What they're really assessing:_ Deliver Results and Frugality — measurable engineering impact.

**Tips for your story:**
- Lead with a clear baseline metric (cost per month, p99 latency, uptime).
- Explain how you found the opportunity (profiling, monitoring, a cost review) and what you changed.
- Quantify the improvement and confirm it was sustained, not a one-off.

### 12. Tell me about a time you received difficult feedback.

_What they're really assessing:_ Earn Trust and Learn and Be Curious — receiving criticism with humility and acting on it.

**Tips for your story:**
- Be specific about the feedback; don't soften it into something trivial.
- Focus on your reaction: how you processed it without getting defensive.
- Show the concrete change you made and evidence that you improved.

### 13. Tell me about a time you had to balance speed and quality.

_What they're really assessing:_ Deliver Results and Insist on the Highest Standards — making a deliberate, defensible trade-off.

**Tips for your story:**
- Frame the real tension: the deadline pressure versus the quality bar.
- Show the trade-off was *intentional* — what you cut, what you protected, and why (e.g. test coverage on critical paths, a follow-up to pay down debt).
- End with the outcome and how you handled any shortcuts afterward.

### 14. Tell me about a time you had to dive deep into logs, metrics, or system behaviour.

_What they're really assessing:_ Dive Deep — comfort going down to the data layer to find the truth.

**Tips for your story:**
- Pick a case where the answer wasn't obvious from the surface and required digging into raw data.
- Show your investigative path: the specific logs/metrics/traces you looked at and what each told you.
- Connect the finding to a decision or fix, and quantify the result.

### 15. Tell me about a time you helped someone else improve technically.

_What they're really assessing:_ Earn Trust and Hire and Develop the Best — lifting others, mentorship.

**Tips for your story:**
- Describe the person's starting point and what they were struggling with.
- Focus on *your* approach (pairing, code review feedback, a structured plan) rather than just "I helped them."
- Show the outcome for them — and ideally the ripple effect on the team.
