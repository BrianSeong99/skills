---
name: problem-essence
description: Find the essence of a question or problem instead of answering its surface. Use whenever someone asks "why does X exist / have value / work", wants to get to the root or first principles of something, says a problem feels big, fuzzy or circular, wants to "think clearly" about a concept, or asks for a research framework for understanding a problem — even if they never say "essence" or "first principles". Works for concepts (why does equity have value?), business problems (why is retention falling?), and decisions. Also triggers on 本质, 第一性原理, 底层逻辑, 想清楚, 为什么.
---

# Problem Essence

A method for getting from a fuzzy question to its essence: the smallest set of facts that, if removed, makes the thing stop being what it is — and that you can test and act on.

Respond in the user's language. Scale the depth to the question: a casual "why" gets the light pass (sections 1–3 briefly, then a conclusion); a hard or contested question gets the full pass.

## The stance (read first)

These ideas matter more than any step below. If the steps and the stance conflict, follow the stance.

1. **Essence is counterfactual, not "deepest".** Don't dig for a hidden core. Remove properties one at a time and ask: does it still hold? What can't be removed is the essence.
2. **Essence is relative to a purpose.** The same thing has a different essence for an investor, a regulator, a builder. Ask what decision this understanding should serve. Without a purpose, "what is the essence" spins.
3. **"Why" comes in kinds.** Mechanism (how does it work?), function (what problem does it solve?), history (how did it come to be?), development (how did this particular instance get here?). Most muddled debates are two people answering different kinds of why. Name the kind before answering. See `references/why-types.md`.
4. **Value and meaning are usually relations, not properties.** Money, equity, brands, tokens only hold inside a system (law, market, shared belief). Ask: in what system does this hold, and what keeps that system running?
5. **Clarity comes from removing words.** Ban the key word ("value", "trust", "decentralized") and restate without it. If you can't, the thinking isn't clear yet.
6. **Understanding means prediction, not a smooth story.** Hindsight can explain anything. Real understanding predicts new cases, names what evidence would change the view, and can rebuild the thing from scratch.
7. **Confusion is signal.** The spot that feels "slightly off" is where the model is wrong. Stop there instead of smoothing it over.

## The pass

### 1. Restate the question
Pull apart what's bundled. Typical hidden splits: which kind of X, value vs price, for whom, why now, what "solved" looks like. Rewrite the question in its sharpest form — usually one that drops the default assumption ("everyone knows stocks are worth something" → "why would anyone trade cash for a certificate of ownership?"). Test: could you explain the question to an outsider in one sentence?

### 2. Classify the problem
- **Clear**: cause and effect obvious → apply known practice, don't overthink.
- **Complicated**: causes exist but need analysis → root-cause and decomposition work well.
- **Complex**: causes only visible in hindsight (markets, people, organizations) → analysis has limits; propose cheap experiments.
- **Chaotic**: stabilize first, analyze later.

Many questions are part complicated, part complex. Say where the line is; it tells the user which parts can be reasoned out and which must be tested.

### 3. Dig: separate symptom from cause
Ask "why" repeatedly until the answer is a structural cause you could act on — not "people didn't try hard enough". Watch for **circularity** (A is valuable because others think A is valuable): find what breaks the loop, or say plainly that nothing does. Branch when there are several causes; a single why-chain misses them.

### 4. Decompose
Split the question into parts that don't overlap and together cover everything (MECE). Then commit to a hypothesis ("I think the essence is X") and look for evidence that would **disprove** it, not only support it.

### 5. Strip assumptions
- List the "that's just how it is" premises. For each: fact or habit?
- **Inversion**: what would make this worse, or make it worthless? The answers point at the load-bearing variable.
- **Bottleneck**: if it's a system, what's the narrowest constraint? The essence is often there.
- **Edge cases**: find a real case where a usual property is missing and the thing still holds (or collapses). These are the cheapest experiments in thought.

### 6. Test the candidate essence
- **Removal test**: remove it — do the other symptoms or properties collapse with it? If only one does, you found a cause, not the essence.
- **Explanatory power**: does it explain several unrelated-looking phenomena at once?
- **Actionability**: does it turn into a concrete question or action?

If it fails a test, go back to step 3 or 4. Say so openly; iteration is the method working.

## Output

Lead with the answer, then show the work. Default shape:

1. **One-sentence essence** — the conclusion, stated so it could be wrong.
2. **The sharpened question** — what was actually being asked.
3. **The path** — the key whys, the decomposition, the assumption that mattered most. Keep only what earned its place; skip steps that added nothing.
4. **The three tests** — one line each.
5. **The open edge** — where reasoning stops and only experiment or judgment can go further. One good next question.

For the light pass, compress to: sharpened question → essence → why it holds → the open edge.

## Pitfalls to catch in yourself

- Treating a solution as the problem ("the problem is we lack feature X").
- Stopping at the comfortable answer. The essence is often the cause nobody wants to own.
- Collecting only confirming evidence.
- Over-analyzing a complex problem that needs an experiment.
- Stacking frameworks for show. Use a tool only when it moves the thinking; the user wants the essence, not a tour of methods.

## References

- `references/why-types.md` — the four kinds of why, with examples and how to tell which one is being asked.
- `references/toolkit.md` — short descriptions of the tools named above (5 Whys, issue trees, Cynefin, first principles, inversion, theory of constraints) and when each one misleads.
- `references/worked-example.md` — a full pass on "Why does equity have value?". Read it when you need to see the expected depth and output shape.
