# Pet Adoption Assistant

A chatbot that matches adopters with pets. It is a separate service that will
serve the Pet Adoption Match app (https://github.com/thalija/pet-adoption-app:
React frontend and Django API, hosted on Render). See @README.md for how to run it.

## Commands

- Run all tests: `python3 -m unittest`
- Search pets: `python3 find_pets.py --type dog --children`

## Workflow

- Never commit or push to `main`. Use a branch named `feature/`, `fix/` or `docs/`,
  open a pull request, review it, then squash and merge.
- Keep each pull request to one small change. Run the tests before every commit.
- Update the README when commands or folders change.

## Code

- Plain Python and `unittest`. Ask before adding a package.
- Tests must not need an AWS account. Use a fake `boto3`, as in `tests/test_pet_hello.py`.
- `functions/` holds AWS Lambda code. `functions/pet_hello.py` is a learning version
  that repeats the filter in `assistant/pets.py`. The real chat function should
  reuse `find_pets()` instead.

## Design decisions

- Python filters the pets. The AI model only explains the pets that Python returns,
  and must not invent pets, fees or policies.
- Only pets with availability `available` are recommended.
- The chatbot reads a copy of the pet list from S3, because the Render API can take
  about a minute to wake up. A scheduled Lambda will refresh the copy.
- Planned contract: `POST /chat` takes `{"message", "sessionId"}` and returns
  `{"reply", "petIds"}`.
- Before `/chat` is public it needs a daily limit on total chats, a limit per visitor,
  throttling, short messages and replies, and an off switch.
- AWS Region: `us-west-2`. Give each role only the permissions it needs.

## Security

This repository is public. Never commit AWS keys, passwords, `.env` files or AWS
account IDs. Do not create long-lived access keys.

## Roadmap

1. Terminal chatbot with Amazon Bedrock
2. CDK stack: S3, scheduled pet sync, `/chat` with API Gateway, Lambda and DynamoDB
3. Tests and deployment with GitHub Actions, then a chat widget in the adoption app
4. CloudWatch alarm, adoption guides with Knowledge Bases, a Strands agent
5. AgentCore, and an AWS Ops Agent investigation of a failed pet sync
