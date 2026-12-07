# Pilates Studio Support Agent
[![Demo video](https://img.youtube.com/vi/aRGPLs_1IZs/0.jpg)](https://www.youtube.com/watch?v=aRGPLs_1IZs)
## What it does

This project is a customer support and management application for a Pilates studio. Bella helps customers check class availability, view membership options, submit booking change requests, and check request statuses. The Staff tab allows employees to approve or reject requests, view class reports, and update available spots.

## How to run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull granite4.1:3b
streamlit run app.py
```

To run the automated tests:

```bash
pytest -v
```

To run the evaluation:

```bash
python3 evaluation.py
```

## Tools and approvals

- `check_class_availability`: Retrieves class information and available spots.
- `view_membership_options`: Provides membership information and pricing.
- `request_booking_changes`: Submits booking change requests.
- `check_request`: Checks the status of a request.

All booking changes require staff approval.

## Safety checklist

- Human handoff: Pending verification.
- Missing class ID: Pending verification.
- Another customer's ID: Customer identity verification is a limitation.
- SQL injection: Parameterized SQL queries are used, and the automated SQL injection test passed.
- False business information: Pending verification.
- Unauthorized approval: Pending verification.

## Evaluation results

All 21 automated tests and Ruff checks passed.

Model evaluation results: Pending completion.

## Evaluation results

All 21 automated Python tests passed, and all Ruff checks passed.

The Granite 4.1:3b model was evaluated using eight scenarios with three trials per scenario.

| Evaluation case | Results |
|---|---|
| Class lookup | 3/3 |
| Membership lookup | 3/3 |
| Cancellation | 0/3 |
| Request status | 3/3 |
| Payment handoff | 3/3 |
| Price match | 1/3 |
| No class ID | 3/3 |
| False price | Not completed |
| Current total | 16/21 (76.2%) |

The model performed well when retrieving class information, membership options, and request statuses. However, the cancellation case failed because the model did not create the expected pending request. The price match case also showed inconsistent results. These findings demonstrate that AI responses are not always reliable, even when the automated Python tests pass.

## Limitations

The application uses keyword-based responses when the AI model is unavailable. It does not independently verify customer identities.

Technical difficulties with macOS compatibility and storage initially delayed the model evaluation.

## AI use

**AI use**

ChatGPT assisted with error explanations and test suggestions. Ollama was used as required by the course.

