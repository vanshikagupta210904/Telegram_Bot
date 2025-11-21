# Create a Virtual ENV using:

    python -m venv venv

# Activate the env using:

    venv/Scripts/Activate

# Install the dependencies:
    
    pip install -r requirements.txt

# Set all the environment variable:
    # For Terminal:
        set TELEGRAM_BOT_TOKEN="YOUR_TOKEN_FROM_BOTFATHER"
        set S3_BUCKET_NAME="YOUR_BUCKET_NAME"
        set AWS_REGION="YOUR_BUCKET_REGION_HERE"
        set AWS_ACCESS_KEY_ID="YOUR_AWS_ACCESS_KEY_ID"
        set AWS_SECRET_ACCESS_KEY="YOUR_AWS_SECRET_KEY"

        
        python run.py

    # For Powershell:
        $env:TELEGRAM_BOT_TOKEN="YOUR_TOKEN_FROM_BOTFATHER"
        $env:S3_BUCKET_NAME="YOUR_BUCKET_NAME"
        $env:AWS_REGION="YOUR_BUCKET_REGION_HERE"
        $env:AWS_ACCESS_KEY_ID="YOUR_AWS_ACCESS_KEY_ID"
        $env:AWS_SECRET_ACCESS_KEY="YOUR_AWS_SECRET_KEY"

        python run.py