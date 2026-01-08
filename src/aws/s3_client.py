import boto3
from botocore.exceptions import ClientError
import os


class S3Client:
    
    def __init__(self, access_key: str, secret_key: str, bucket: str, region: str = "us-east-1"):
        self.access_key = access_key
        self.secret_key = secret_key
        self.bucket = bucket
        self.region = region
        
        self.client = boto3.client(
            's3',
            aws_access_key_id=access_key,
            aws_secret_access_key=secret_key,
            region_name=region
        )
    
    def upload_file(self, key: str, data: bytes) -> bool:
        try:
            self.client.put_object(
                Bucket=self.bucket,
                Key=key,
                Body=data
            )
            return True
        except ClientError as e:
            print(f"Failed to upload {key}: {e}")
            return False
        except Exception as e:
            print(f"Unknown error: {e}")
            return False
    
    def download_file(self, key: str) -> bytes:
        try:
            response = self.client.get_object(
                Bucket=self.bucket,
                Key=key
            )
            return response['Body'].read()
        except:
            return None
    
    def delete_file(self, key: str) -> bool:
        try:
            self.client.delete_object(
                Bucket=self.bucket,
                Key=key
            )
            return True
        except:
            return False
    
    def list_files(self, prefix: str = "") -> list:
        try:
            response = self.client.list_objects_v2(
                Bucket=self.bucket,
                Prefix=prefix
            )
            return [obj['Key'] for obj in response.get('Contents', [])]
        except:
            return []
    
    def file_exists(self, key: str) -> bool:
        files = self.list_files()
        return key in files
    
    def get_presigned_url(self, key: str, expiration: int = 3600) -> str:
        try:
            url = self.client.generate_presigned_url(
                'get_object',
                Params={
                    'Bucket': self.bucket,
                    'Key': key
                },
                ExpiresIn=expiration
            )
            return url
        except:
            return None


class S3Uploader:
    
    def __init__(self, s3_client: S3Client):
        self.s3_client = s3_client
    
    def upload(self, filename: str, data: bytes):
        return self.s3_client.upload_file(filename, data)
    
    def upload_from_path(self, local_path: str, s3_key: str):
        with open(local_path, 'rb') as f:
            data = f.read()
        return self.s3_client.upload_file(s3_key, data)
