import os
import json
import boto3
import sys
from botocore.exceptions import ClientError

# --- CONFIGURATION ---
# Reads environment variables. Boto3 will find AWS keys automatically.
S3_BUCKET_NAME = os.environ.get("S3_BUCKET_NAME")
AWS_REGION = os.environ.get("AWS_REGION") # NEW: Added AWS Region

# --- Add a check for all required environment variables ---
if not S3_BUCKET_NAME:
    print("🚨 CRITICAL ERROR: The S3_BUCKET_NAME environment variable is missing.")
    sys.exit(1)

if not AWS_REGION:
    print("🚨 CRITICAL ERROR: The AWS_REGION environment variable is missing.")
    print("   Please set this to your S3 bucket's region (e.g., 'us-east-1', 'ap-south-1').")
    sys.exit(1)

S3_DATA_KEY = "data/data.json" 

# --- S3 CLIENT & CACHE---
# This is the standard, secure way to initialize the client.
# We now explicitly pass the region, which can solve credential discovery issues.
try:
    print(f"Attempting to create AWS client in region: {AWS_REGION}")
    s3_client = boto3.client("s3", region_name=AWS_REGION)
    # Perform a test call to verify credentials
    s3_client.list_buckets() 
    print("✅ AWS client created and credentials verified successfully.")
except ClientError as e:
    if e.response['Error']['Code'] == 'InvalidClientTokenId':
        print("🚨 CRITICAL ERROR: AWS Security Token included in the request is invalid.")
        print("   This means your AWS keys are incorrect or malformed in the credentials file.")
    else:
        print(f"🚨 CRITICAL ERROR: Could not connect to AWS. Boto3 is still unable to find your credentials.")
        print(f"   Please double-check your ~/.aws/credentials file. AWS Error: {e}")
    sys.exit(1)
except Exception as e:
    print(f"🚨 An unexpected error occurred during AWS client initialization: {e}")
    sys.exit(1)


_s3_data_cache = None # In-memory cache for the data.json file

def get_s3_data(force_refresh: bool = False) -> dict | None:
    """
    Fetches, parses, and caches the main data JSON file from the S3 bucket.
    """
    global _s3_data_cache
    if _s3_data_cache and not force_refresh:
        return _s3_data_cache

    try:
        print(f"Fetching data from S3 path: {S3_BUCKET_NAME}/{S3_DATA_KEY}")
        response = s3_client.get_object(Bucket=S3_BUCKET_NAME, Key=S3_DATA_KEY)
        content = response['Body'].read().decode('utf-8')
        _s3_data_cache = json.loads(content)
        print("Data refreshed successfully.")
        return _s3_data_cache
    except ClientError as e:
        print(f"ERROR: S3 ClientError fetching data: {e}")
        return None
    except Exception as e:
        print(f"ERROR: An unexpected error occurred in get_s3_data: {e}")
        return None

def _generate_presigned_url(document_key: str) -> str | None:
    """Generates a time-limited download URL for a private S3 object."""
    try:
        return s3_client.generate_presigned_url(
            'get_object',
            Params={'Bucket': S3_BUCKET_NAME, 'Key': document_key},
            ExpiresIn=3600  # URL is valid for 1 hour
        )
    except ClientError as e:
        print(f"ERROR: Could not generate presigned URL for {document_key}. {e}")
        return None

def get_monthly_report_data(startup_name: str) -> tuple[str, str | None]:
    """Generates monthly report text and a presigned URL for the report document."""
    all_data = get_s3_data()
    if not all_data:
        return "⚠️ Could not retrieve data from storage. Please contact an admin.", None

    startup_data = all_data.get(startup_name.lower())
    if not startup_data or 'report' not in startup_data:
        return f"🚫 No report data found for *{startup_name}*.", None

    report_data = startup_data['report']
    summary_text = (
        f"📊 *Monthly Report for {startup_name.title()}*\n\n"
        f"🧾 Revenue: {report_data.get('revenue', 'N/A')}\n"
        f"📈 Growth: {report_data.get('growth', 'N/A')}\n"
        f"👥 New Customers: {report_data.get('new_customers', 'N/A')}"
    )
    
    document_key = report_data.get("document")
    if not document_key:
        return summary_text, None

    url = _generate_presigned_url(document_key)
    return summary_text, url

def check_compliance_logic(startup_name: str, username: str) -> tuple[str, str | None]:
    """Checks compliance and returns a status message and a presigned URL."""
    all_data = get_s3_data()
    if not all_data:
        return "⚠️ Could not retrieve data from storage. Please contact an admin.", None

    startup_data = all_data.get(startup_name.lower())
    if not startup_data or startup_data.get("username", "").lower() != username.lower():
        return f"🚫 No data found for *{startup_name}* under user *{username}*.", None

    compliance_data = startup_data.get('compliance')
    if not compliance_data:
        return f"🚫 No compliance information found for *{startup_name}*.", None

    if compliance_data.get("status"):
        month = compliance_data.get('month', 'the current period')
        status_message = (
            f"✅ *Compliance Submitted* for *{startup_name}* by *{username}* for {month}."
        )
        document_key = compliance_data.get("document")
        if not document_key:
            return status_message, None

        url = _generate_presigned_url(document_key)
        return status_message, url
    else:
        month = compliance_data.get('month', 'the current period')
        status_message = f"❌ *Compliance Not Submitted* for *{startup_name}* by *{username}* for {month}."
        return status_message, None
