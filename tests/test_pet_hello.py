import importlib
import io
import json
import os
import sys
import unittest
from unittest.mock import MagicMock, patch

PETS = [
    {"name": "Koda", "animalType": "dog", "availability": "available"},
    {"name": "Bella", "animalType": "dog", "availability": "pending"},
    {"name": "Luna", "animalType": "cat", "availability": "available"},
]


def run_function(event):
    """Run the Lambda function with a fake S3, so no AWS account is needed."""
    fake_boto3 = MagicMock()
    fake_s3 = fake_boto3.client.return_value
    fake_s3.get_object.return_value = {"Body": io.BytesIO(json.dumps(PETS).encode())}

    with patch.dict(sys.modules, {"boto3": fake_boto3}), patch.dict(
        os.environ, {"BUCKET": "test-bucket"}
    ):
        function = importlib.import_module("functions.pet_hello")
        return function.lambda_handler(event, None), fake_s3


class PetHelloTests(unittest.TestCase):
    def test_returns_only_available_pets_of_the_type(self):
        result, _ = run_function({"type": "dog"})
        self.assertEqual(result, {"count": 1, "pets": ["Koda"]})

    def test_reads_pets_json_from_the_configured_bucket(self):
        _, fake_s3 = run_function({"type": "dog"})
        fake_s3.get_object.assert_called_once_with(Bucket="test-bucket", Key="pets.json")


if __name__ == "__main__":
    unittest.main()