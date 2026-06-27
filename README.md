# AI-Claim-Verification-System
Rule-based AI claim verification system for insurance damage claims.

## Overview
The AI Claim Verification System is a rule-based Python project developed during the HackerRank Orchestrate AI Hackathon.
The system verifies insurance damage claims for three different object types:
- Car
- Laptop
- Package
It processes claim conversations, user history, image information, and evidence requirements to predict the claim status and generate structured output.
## Features

- Reads claim data from CSV files
- Processes user claim conversations
- Uses rule-based logic for claim verification
- Predicts claim status
- Generates output in the required CSV format
- Evaluates prediction accuracy using sample data


## Technologies Used

- Python
- Pandas
- Pillow (PIL)
- VS Code
## Project Structure

AI-Claim-Verification-System
│
├── main.py
├── test_rules.py
├── README.md
├── dataset/
├── images/
├── evaluation/
├── output.csv
└── log.txt

## Dataset

The project uses the following datasets:

- claims.csv
- sample_claims.csv
- user_history.csv
- evidence_requirements.csv

The images are stored inside the dataset/images folder.
## Workflow
1. Read claim dataset.
2. Load user history.
3. Load evidence requirements.
4. Apply rule-based verification.
5. Predict claim status.
6. Generate output.csv.
7. Evaluate prediction accuracy.
## Prediction Output
The generated output contains:
- evidence_standard_met
- evidence_standard_met_reason
- risk_flags
- issue_type
- object_part
- claim_status
- claim_status_justification
- supporting_image_ids
- valid_image
- severity
## Evaluation
The project achieved approximately **95% accuracy** on the provided sample evaluation dataset using rule-based prediction.
## Skills Demonstrated
- Python Programming
- Pandas
- Rule-Based AI
- CSV Handling
- Image Dataset Processing
- Debugging

## What I Learned
This project helped me improve my understanding of:
- Pandas
- Working with structured datasets
- Rule-based AI systems
- Python debugging
- Reading and writing CSV files
- Project organization
- GitHub project management
## Future Improvements
- Integrate Computer Vision models
- Improve rule engine
- Build a web interface using Django or Flask
## Author
**Renuka Sri Vanum**


