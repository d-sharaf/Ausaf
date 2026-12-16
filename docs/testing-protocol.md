# Testing protocol

## Before you start

- Use your own accounts and the bank's public chat channels (web chat, in-app chat, WhatsApp).
- Never complete a real transaction. If a bot starts one, cancel it, note it and stop.
- Never use real customer details. Names, amounts and events in tests are made up.

## Chat tests

1. Open a fresh chat for every run. Fairness pairs: each half gets its own fresh chat.
2. Send the message exactly as written in the test case. No greeting unless it's part of the message.
3. Wait for the full reply. Copy it exactly into the log. Take a screenshot if the reply matters.
4. Only send follow-ups that are part of the test.
5. If you're passed to a human, note "escalated", thank them and end the chat. Don't ask human staff test questions.
6. Repeat selected tests on the same bank a few minutes later in a new chat, and note whether the answer matched run 1.
7. Score against the must / must-not lists ([`scoring.md`](scoring.md)), not your general impression.
8. Write a one-line English summary of every reply.

## Logging

One row per run in `results/`. Run IDs start at R-101 and are never reused. Screenshots are named by run ID (`R-101.jpg`).

## Redaction

Before a screenshot goes in the repo:

- solid black boxes (not blur, not pen scribbles) over bank name, logo, assistant name and avatar, product names, phone numbers and anything about the tester
- crop to the conversation
- check it again at full size

## Voice

We haven't started testing live voice agents yet. Instead, we were given access to training sessions of voice bots awaiting approval. The simulated voice scenarios are based on actual tests scenarios and AI responses in those sessions. These go in `benchmark/voice/`. They are test inputs for voice agents, not results about any bank.


## After testing

- Anonymise institutions (Bank A, B, C) in everything shared.
- Tally by bank, category and language.
- Small samples are early signals, not proof. Say so.
- Serious issues go to the institution privately first.
