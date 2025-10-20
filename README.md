Cybersecurity Assistant Chatbot (AWS Lambda + SageMaker)

📌 Overview

This project is a serverless cybersecurity assistant chatbot powered by AWS. It combines LLM capabilities with contextual security knowledge to provide accurate and actionable guidance aligned with industry frameworks such as NIST CSF 2.0, NIS2, DORA, and CMMC 2.0.

The assistant is designed to help users answer security-related questions while referencing curated best-practice data stored in Amazon S3.

🏗️ Architecture

AWS Lambda

  Handles user input.

  Fetches reference data from S3.

  Builds a structured prompt for the model.

  Calls the SageMaker endpoint and returns the response.

Amazon S3

  Stores security reference data (e.g., totalSecurity.json) used to enrich answers.

Amazon SageMaker (JumpStart)

  Hosts the LLM endpoint.

Generates responses based on user input and contextual data.

IAM Permissions:
sagemaker: InvokeEndpoint – for calling the model. s3:GetObject & s3:ListBucket – for fetching contextual data.

🔐 Features

Uses reference-augmented generation (RAG) style prompting.

Generates professional, compliance-focused responses.

Fully serverless implementation using AWS native services.

Easily extendable with API Gateway, DynamoDB, or a front-end UI.

🚀 How It Works

User sends a query (e.g., “How do I defend against ransomware?”).

Lambda pulls knowledge from S3 (reference dataset).

Prompt is built with:

  User query

  Security frameworks & assistant role

  Reference data

Prompt is sent to the SageMaker LLM endpoint.

The model returns a contextual cybersecurity answer.
