# Church Birthday Reminder Bot

An automated WhatsApp reminder system that sends daily notifications for church members' birthdays.

## 📖 Background

For over 2 years, I manually checked a booklet daily to identify church members celebrating their birthdays. This often resulted in forgotten celebrations or delayed wishes. This project automates the entire process.

## ✨ Features

- 🎂 Automatically checks for birthdays matching today's date
- 📱 Sends WhatsApp reminders with member name and phone number
- 📊 Connects to Google Sheets to retrieve member data
- ✅ Sends daily confirmation messages (keeps system active)
- 👥 Supports multiple recipients
- ⏰ Runs automatically at scheduled time (8:00 AM)
- 🔒 Secure credential management using environment variables

## 🛠️ Tech Stack

- **Python 3** - Core programming language
- **Google Sheets API** - Member database storage
- **Twilio API** - WhatsApp messaging
- **gspread** - Google Sheets integration
- **oauth2client** - Google API authentication
- **schedule** - Task scheduling
- **python-dotenv** - Environment variable management

## 📋 Prerequisites

- Python 3.7 or higher
- A Google Cloud account
- A Twilio account (free tier works)
- A Google Sheet with member data

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/church-birthday-reminder.git
cd church-birthday-reminder
```

### 2. Install dependencies
```bash
pip3 install gspread oauth2client twilio schedule python-dotenv
```

### 3. Set up Google Sheets API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable Google Sheets API and Google Drive API
4. Create a Service Account
5. Download the JSON credentials file
6. Share your Google Sheet with the service account email

### 4. Set up Twilio WhatsApp

1. Sign up at [Twilio](https://www.twilio.com/try-twilio)
2. Get your WhatsApp sandbox number
3. Note your Account SID and Auth Token
4. Join the sandbox by sending the join code to the Twilio number

### 5. Configure environment variables

Copy the example environment file:
```bash
cp .env.example .env
```

Edit `.env` and add your credentials:
```
GOOGLE_CREDENTIALS_FILE=/path/to/your/google-credentials.json
SPREADSHEET_NAME=Your Spreadsheet Name
WORKSHEET_NAME=Your Worksheet Name
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
YOUR_WHATSAPP_NUMBER_1=whatsapp:+44XXXXXXXXXX
YOUR_WHATSAPP_NUMBER_2=whatsapp:+44XXXXXXXXXX
```

## 📊 Google Sheet Format

Your Google Sheet should have these columns:

| Firstname | Lastname | PhoneNumber | DOB |
|-----------|----------|-------------|-----|
| John | Doe | 07123456789 | 15-03 |
| Jane | Smith | 07987654321 | 22-07 |

**Note:** DOB format is DD-MM (day and month only, no year)

## ▶️ Usage

Run the bot:
```bash
python3 birthday_Reminder.py
```

The bot will:
1. Check for birthdays immediately on startup
2. Schedule daily checks at 8:00 AM
3. Send WhatsApp reminders for birthdays
4. Send daily confirmation when no birthdays
5. Keep running until you stop it (Ctrl+C)

## 🔐 Security Notes

- **Never commit** your `.env` file or `google-credentials.json` to GitHub
- The `.gitignore` file is configured to exclude sensitive files
- Always use environment variables for credentials

## 📝 Sample Output

**When birthday found:**
```
🎂 Found birthday match: John Doe
✅ WhatsApp reminder sent for John Doe
```

**When no birthdays:**
```
📅 No birthdays today.
✅ Daily confirmation sent
```

## 👤 Author

**Biodun Olaoye**

- LinkedIn: https://www.linkedin.com/in/biodun-adeniji-ab843a40/
- GitHub: https://github.com/abbeykk

## 🙏 Acknowledgments

Built as part of my transition into cybersecurity - solving real-world problems with automation.

---

⭐ If you found this project helpful, please give it a star!