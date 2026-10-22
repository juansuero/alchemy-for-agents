# Experiments: turn an interpretation into a test

## Basis and boundary
**Book basis:** §1.16–1.18 [B01], §7.6–7.9 [B07], Conclusion [BC]. Sutherland distinguishes discovery from justification, advocates counterintuitive tests and warns against retrospective certainty. He does not prescribe the operational template below. It is this toolkit's implementation guidance.

## Start with the decision
Write what would change if the hypothesis were supported, contradicted or unresolved. An experiment without a possible decision may be unnecessary. Fix established defects directly; do not wait for an A/B test to stop known harm.

## Distinguish the proposed mechanism from its alternatives
Example: 'Clients object because maintenance is opaque' competes with 'the package genuinely exceeds their needs'. State an observable prediction. Improved acceptance after a report does not automatically prove a particular unconscious mechanism.

## Match the method to the question and scale
- Comprehension: let representative users interpret a label or act on a realistic scenario. Observe mistakes, not only preference.
- Adoption/process: pilot with representative users, permission and a workable rollback. Record what differs before and after; avoid treating sequence effects as randomised evidence.
- Message/choice effects: compare truthful variants with comparable audiences and stable service, price and timing. Where feasible, allocate exposure randomly. State when it is a small exploratory comparison rather than a powered causal test.
- Operational changes: replay redacted examples, use shadow mode or a limited safe pilot; do not expose critical work to a knowingly weaker safeguard.

Do not invent a sample size or statistical significance. With little traffic, use observed usability and directional evidence; label uncertainty. More data is not useful if it measures the wrong outcome or lacks the context needed to interpret it.

## Separate causal isolation from offer selection
Changing price, scope, naming and support together can legitimately test which whole offer works better. It cannot identify the causal effect of price alone. Say which question the design answers. Do not demand an unrealistically pure experiment where a safe decision-focused pilot is more useful; disclose its limits.

## Minimal test card
Decision; observed facts; hypothesis; credible alternative; intervention/comparison; audience and allocation; primary observable; safety and experience guardrails; budget/time cap; stop condition; review date; what would support/contradict the hypothesis; next action for success/failure/inconclusive.

Define metrics so they cannot quietly change meaning: coverage versus accuracy; clicks versus correct completed tasks; confidence versus justified reliance; hours versus released cash. Include the cost of the intervention itself.

## Interpret conservatively
Compare observations with the pre-test prediction. Consider confounds, selection, novelty, changed client mix and unreliable measurement. Record null/negative outcomes, uncertainty and surprises. Do not claim 'no complaints' proves unchanged quality. Explain what the result does not establish.

A counterintuitive result is neither automatically more valuable nor automatically false. A low-cost, conventional or no-change decision is allowed when warranted.
