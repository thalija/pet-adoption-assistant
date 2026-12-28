"""Lambda function: returns the names of available pets of one type.

Reads pets.json from the S3 bucket named in the BUCKET environment variable.
Example event: {"type": "dog"}
"""

import json
import os
import boto3


s3 = boto3.client("s3")


def lambda_handler(event, context):
    file = s3.get_object(Bucket=os.environ["BUCKET"], Key="pets.json")
    pets = json.loads(file["Body"].read())

    wanted = event.get("type")
    matches = [
        pet["name"]
        for pet in pets
        if pet["animalType"] == wanted and pet["availability"] == "available"
    ]
    print(f"Asked for {wanted}, found {len(matches)}")
    return {"count": len(matches), "pets": matches}