import boto3
from config import Config
from botocore.exceptions import ClientError
import mimetypes

s3 = boto3.client(
    "s3",
    aws_access_key_id=Config.AWS_ACCESS_KEY,
    aws_secret_access_key=Config.AWS_SECRET_KEY,
    region_name=Config.AWS_REGION
)


def upload_file(file, s3_key):

    try:

        content_type = file.content_type

        if not content_type:
            content_type = mimetypes.guess_type(file.filename)[0]

        if not content_type:
            content_type = "application/octet-stream"

        s3.upload_fileobj(
            file,
            Config.AWS_BUCKET_NAME,
            s3_key,
            ExtraArgs={
                "ContentType": content_type
            }
        )

        return True

    except Exception as e:

        print(e)

        return False

def generate_view_url(s3_key):

    try:

        url = s3.generate_presigned_url(
            "get_object",
            Params={
                "Bucket": Config.AWS_BUCKET_NAME,
                "Key": s3_key
            },
            ExpiresIn=300
        )

        return url

    except ClientError as e:
        print(e)
        return None

def generate_download_url(s3_key, filename):

    try:

        url = s3.generate_presigned_url(
            "get_object",
            Params={
                "Bucket": Config.AWS_BUCKET_NAME,
                "Key": s3_key,
                "ResponseContentDisposition": f'attachment; filename="{filename}"'
            },
            ExpiresIn=300
        )

        return url

    except ClientError as e:

        print(e)
        return None

def delete_file(s3_key):

    try:

        s3.delete_object(
            Bucket=Config.AWS_BUCKET_NAME,
            Key=s3_key
        )

        return True

    except ClientError as e:

        print(e)

        return False