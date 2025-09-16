import json
import boto3

# SageMaker runtime client
sagemaker_client = boto3.client("sagemaker-runtime")
s3_client = boto3.client("s3")

# Config
SAGEMAKER_ENDPOINT = "jumpstart-dft-meta-textgeneration-l-20250916-085856"
S3_BUCKET = "securitychatbot"
S3_KEY = "totalSecurity.json"

def lambda_handler(event, context):
    user_input = event.get("user_input", "")

    try:
        # Fetch reference data from S3
        s3_response = s3_client.get_object(Bucket=S3_BUCKET, Key=S3_KEY)
        reference_data = json.loads(s3_response['Body'].read().decode('utf-8'))

        # Build prompt
        prompt = f"""
User: {user_input}

You are a knowledgeable and professional Cybersecurity Assistant AI. 
Provide accurate, actionable guidance referencing NIST CSF 2.0, NIS2, DORA, CMMC 2.0, 
and best practices. Use the reference data below where helpful.

Reference data:
{reference_data}
"""

        # Call SageMaker endpoint
        response = sagemaker_client.invoke_endpoint(
            EndpointName=SAGEMAKER_ENDPOINT,
            ContentType="application/json",
            Body=json.dumps({
                "inputs": prompt,
                "parameters": {
                    "temperature": 0.2,
                    "max_new_tokens": 300
                }
            })
        )

        # Parse response
        raw_response = response["Body"].read().decode("utf-8")
        print("Raw SageMaker response:", raw_response)  # Debug log

        response_data = json.loads(raw_response)

        # Handle both list and dict cases
        if isinstance(response_data, list) and len(response_data) > 0:
            generated_text = response_data[0].get("generated_text", "No response generated.")
        else:
            generated_text = response_data.get("generated_text", "No response generated.")

        return {
            "statusCode": 200,
            "body": json.dumps({"response": generated_text})
        }

    except Exception as e:
        print("Lambda error:", str(e))
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }

