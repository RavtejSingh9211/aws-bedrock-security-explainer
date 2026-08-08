import os
import json
import boto3

bedrock = boto3.client("bedrock-runtime")

model_id = os.environ["BEDROCK_MODEL_ID"]


def lambda_handler(event, context):

    title = event.get("title", "Unknown finding")
    severity = event.get("severity", "Unknown")
    description = event.get("description", "No description provided")

    prompt = f"""
You are a beginner-friendly AWS security analyst.

Explain this AWS security finding.

Title:
{title}

Severity:
{severity}

Description:
{description}

Respond using these sections:

1. What happened
2. Why it matters
3. What should be checked
4. Recommended action

Keep the explanation short and easy to understand.
"""

    response = bedrock.converse(
        modelId=model_id,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "text": prompt
                    }
                ]
            }
        ],
        inferenceConfig={
            "maxTokens": 500,
            "temperature": 0.2
        }
    )

    answer = response["output"]["message"]["content"][0]["text"]

    print(answer)

    return {
        "statusCode": 200,
        "body": answer
    }
    
    
    bedrock.converse()
    
