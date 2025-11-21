# Telegram Bot with AWS S3 Integration

A Telegram bot that integrates with AWS S3 for file storage and management.

## Prerequisites

- Python 3.x
- AWS Account with S3 access
- Telegram Bot Token from BotFather

## Installation

1. Clone the repository:
```bash
git clone https://github.com/AirDhruv/Telebot.git
cd Telebot
```

2. Create and activate a virtual environment:
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On Unix or MacOS
source venv/bin/activate
```

3. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

1. Create a `.env` file in the root directory of the project
2. Add the following environment variables:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
S3_BUCKET_NAME=your_s3_bucket_name
AWS_REGION=your_aws_region
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
```

Alternatively, you can set environment variables manually:

### Windows Command Prompt:
```cmd
set TELEGRAM_BOT_TOKEN=your_telegram_bot_token
set S3_BUCKET_NAME=your_s3_bucket_name
set AWS_REGION=your_aws_region
set AWS_ACCESS_KEY_ID=your_aws_access_key
set AWS_SECRET_ACCESS_KEY=your_aws_secret_key
```

### PowerShell:
```powershell
$env:TELEGRAM_BOT_TOKEN="your_telegram_bot_token"
$env:S3_BUCKET_NAME="your_s3_bucket_name"
$env:AWS_REGION="your_aws_region"
$env:AWS_ACCESS_KEY_ID="your_aws_access_key"
$env:AWS_SECRET_ACCESS_KEY="your_aws_secret_key"
```

## Running the Bot

```bash
python run.py
```

## Features

The Telegram bot comes with the following commands and features:

### Available Commands

1. `/start` - Initiates interaction with the bot and displays a welcome message
2. `/help` - Shows a list of all available commands and their usage
3. `/getmonthlyreport <startup>` - Retrieves and provides:
   - Monthly report summary for the specified startup
   - Download link for the detailed report from S3
4. `/checkcompliance <startup> <username>` - Checks and returns:
   - Compliance status for the specified startup and user
   - Download link for the compliance documentation
5. `/refreshdata` - Forces a refresh of the data from AWS S3 storage

### Key Features

- 🔄 Real-time S3 Integration for data storage and retrieval
- 📊 Monthly report generation and management
- ✅ Compliance status checking and verification
- 🔐 Secure document sharing via S3 links
- 📱 User-friendly command interface with clear instructions
- 🚀 Automatic data caching with manual refresh option

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
