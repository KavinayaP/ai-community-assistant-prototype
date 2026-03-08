import boto3
import json

MODEL_ID = "amazon.titan-text-express-v1"
REGION = "us-east-1"

def bedrock_answer(question):

    try:
        client = boto3.client(
            service_name="bedrock-runtime",
            region_name=REGION
        )

        prompt = f"""
You are an AI assistant that helps Indian citizens understand government schemes.

User Question:
{question}

Give a clear explanation including:
- eligibility
- benefits
- how to apply
"""

        body = json.dumps({
            "inputText": prompt,
            "textGenerationConfig": {
                "maxTokenCount": 512,
                "temperature": 0.3,
                "topP": 0.9
            }
        })

        response = client.invoke_model(
            modelId=MODEL_ID,
            body=body,
            contentType="application/json",
            accept="application/json"
        )

        result = json.loads(response["body"].read())

        return result["results"][0]["outputText"]

    except Exception as e:
        return None
