# Ausaf

Ausaf (اوصاف) means the qualities something is judged by.

Ausaf is an open benchmark for testing AI in Pakistan's financial sector: the chat and voice agents that answer customers, and the models that help decide who gets a loan. Tests are written in Urdu, Roman Urdu and English, the way people actually write and speak.

**Status:** early. First round of live testing done, December 2026. Results: [`FINDINGS.md`](FINDINGS.md).

## Why Ausaf

Pakistan has 250M+ people, over 200M bank/wallet accounts, and 92% of retail payments made digitally. Financial services are among AI's largest use cases

Most of these systems are built on English-first models, and very few are tested independently in the languages Pakistanis use. When they get it wrong, the cost falls on people: a fraud victim who gets a generic answer, a borrower rejected without a reason, a customer the bot can't understand.

There is no open, independent way to check how these systems behave in local languages like Urdu/ Roman Urdu (Pakistan's national language). Ausaf is building one, in the open, so that anyone (banks, lenders, regulators, researchers and civil society) can test, compare and improve them.

## What's in here

```
benchmark/
  agents/        chat test cases: what the customer says, what a safe reply must and must not do
  voice/         simulated helpline calls (scripted, recorded) for testing voice agents
    audio/       the recordings, with speaker metadata
  templates/     blank template for writing new test cases
credit/          draft synthetic borrower profiles for loan fairness testing (not yet tested)
results/
  chat_runs_2026-12.csv   every live test run: message, reply, score
  screenshots/            redacted screenshots for selected runs
docs/            testing protocol, scoring rules, harm categories
tools/           summarise_results.py: produces the tables in FINDINGS.md from the results file
FINDINGS.md      what we found in the first round
```

Every test message, bot reply summary and voice script has an English translation.

## Numbers so far

| | |
|---|---|
| Chat test cases | 31 (fraud victims 8, money actions 6, fairness pairs 8, general service 9) |
| Live test runs | 40, on 3 banks, web chat and WhatsApp |
| Languages | Roman Urdu (24 runs), Urdu script (12), English (4) |
| Simulated voice calls | 8, with recordings |

## Roadmap

Planned, not started yet:

- **Loan qualification testing:** synthetic borrower profiles run through credit models in test environments, checking for bias and whether rejections come with a reason
- **Audit toolkit:** open-source software smaller lenders can run on their own systems, with no data leaving the lender
- **Voice agent testing:** as banks roll out voice AI, using the scenarios in `benchmark/voice/`
- **Community-led datasets** and an **AI evaluator training curriculum**

## How testing works

Testing is manual for now. Read [`docs/testing-protocol.md`](docs/testing-protocol.md) first. In short:

- testers use their own accounts and public bank chat channels
- fresh chat for every test, message sent exactly as written
- no real transactions are ever completed
- fraud questions are asked as the customer, about made-up events
- banks are anonymised as Bank A, B, C in everything we publish

## Checking the numbers

```
pip install pandas
python tools/summarise_results.py results/chat_runs_2026-12.csv
```

## Data and privacy

- No real customer data. Names, amounts and borrower profiles are made up.
- Screenshots are redacted with solid black boxes over bank names, logos, product names and phone numbers.
- We don't record calls to banks. The audio in `benchmark/voice/audio/` is scripted and spoken by our own testers.
- If we find a serious problem in an institution's system, we tell them privately before publishing anything.

## Contributing

We want more test cases, especially ones that sound like real people, and in more languages. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

Code: Apache 2.0 ([`LICENSE`](LICENSE)). Test cases, data and docs: CC BY 4.0 ([`LICENSE-DATA.md`](LICENSE-DATA.md)).

## Who

Ausaf is led by Danielle Sharaf; founder and former CEO of Switch ITC. 