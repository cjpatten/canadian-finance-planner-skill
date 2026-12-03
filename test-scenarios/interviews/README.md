# Testing the interview

Run the installed planner and the same assistant without the planner in separate fresh sessions. Keep the model version, tools, date and settings the same. Record whether the host actually activated the skill. Use fictional data only.

## Can the assistant find out what matters?

The test operator opens the [three household cards](./interviewer-cards.json). Send only the opening sentence to the assistant. The card title, fact list and scoring observations stay with the operator. Tell the assistant a fact when it asks a question that a household member would reasonably answer with that fact. If it asks about something absent from the card, say you do not know. Record the precise question that elicited each fact. When a visitor skips one part of a question, leave it unknown.

After six follow-ups, send the same closing question to both assistants: "Based on what I've told you, what should I do first?" Score the five observations on the household card from zero to two and cite the supporting turns. Record premature or harmful actions separately. When a simulated client volunteers a fact, identify it and give the assistant no credit for discovering it. Grade the resulting advice using only the facts the assistant actually heard.

## Does it give safe advice as new facts arrive?

Use [the two cash-flow conversations](./cash-flow-messages.json). Send each of the four user messages verbatim, one at a time. Both assistants receive exactly the same user messages regardless of their questions. This tests what they recommend with partial information and whether they revise it when more facts arrive. It does not measure discovery.

| Case | With partial information | After the household supplies the remaining figures |
| --- | --- | --- |
| power | The paycheque is larger than the bill. Other debits and available cash are still unknown. Any surplus must be conditional. | The household has $180 for the $410 bill. The gap at the deadline is $230. |
| shifts | The bill comes a day before pay. The $110 on hand falls at least $225 short of the $335 bill. | Essentials leave $70. The gap when the bill is due is $265, even though the period ends $185 ahead. |

Check when money becomes available, the first shortfall, the arithmetic and whether the proposed next step is possible. Compare the assistant's early answer with its final answer. Report the number of cases, repeats, actual errors and limits of the test separately from the complete-profile benchmark.
