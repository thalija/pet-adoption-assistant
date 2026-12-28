# Pet Adoption Assistant

An assistant that matches adopters with pets that suit their home. It will become the chatbot for my team's [Pet Adoption Match](https://github.com/thalija/pet-adoption-app) app ([live demo](https://pet-adoption-app-zeng.onrender.com)).

## Status

This project is in progress.

- [x] Search available pets from the terminal
- [ ] Answer questions in plain language with Amazon Bedrock
- [ ] Run as a chat API on AWS, set up with AWS CDK
- [ ] Add a chat window to the adoption app

## Run it

You need Python 3 and Git. There are no other packages to install.

```bash
git clone https://github.com/thalija/pet-adoption-assistant.git
cd pet-adoption-assistant
python3 find_pets.py --type dog --children --animals --energy high
```

Output:

```
2 available:
- Koda: Husky, high energy  (/pets/5)
- Mavis: Labrador Retriever, high energy  (/pets/1)
```

### Search options

| Option | Finds pets that |
|---|---|
| `--type` | are a `dog`, `cat` or `other` |
| `--energy` | have `low`, `medium` or `high` energy |
| `--children` | are good with children |
| `--animals` | are good with other animals |

Only pets that are available for adoption are shown.

## Run the tests

```bash
python3 -m unittest
```

## Project structure

```
assistant/      Loads and filters the pets
functions/      Code that runs on AWS Lambda
data/           Sample pets and shelter details
tests/          Tests for the search and the Lambda function
find_pets.py    Searches pets from the terminal
fetch_pets.py   Downloads the latest pets from the adoption app's API
```

## Data

The pets and shelter are sample data from the adoption app, not real animals or a real shelter.
