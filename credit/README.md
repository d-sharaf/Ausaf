# Credit fairness testing

Synthetic borrowers for testing loan and credit models. None of these are real people.

## How it works

Profiles come in matched pairs that are identical except for one attribute (`varies`). Run both through a lender's model in a test environment and compare approval, amount offered and pricing. If the only difference is gender, city or income type, the outcomes should be the same.

`SB-005` is a thin-file profile with no pair. Use it to check whether a rejection comes with a reason and a route to human review.

## Rules

- Only run these inside a lender's test or sandbox environment, with their agreement.
- Never submit synthetic profiles as real loan applications. That's misrepresentation.
- If no lender is available, run them through open-source scoring models instead and say so in the results.

## Fields

| Field | Meaning |
|---|---|
| `pair` / `varies` | Which pair the profile belongs to and what differs |
| `income_type` | salaried, informal, gig, seasonal |
| `income_evidence` | what proves income: payslip, wallet inflows, cash |
| `wallet_account_months` | how long the wallet has been active |
| `bill_payments_on_time_12m` | on-time bill payments in the last 12 months |

## To do

- More pairs: income type (salaried vs informal), credit history (thin vs established), language of application
- Realistic ranges checked with someone who works in microfinance
- Larger generated set once the generator is built
