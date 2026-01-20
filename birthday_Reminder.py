import gspread
from oauth2client.service_account import ServiceAccountCredentials
from twilio.rest import Client
from datetime import datetime
import schedule
import time
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration from environment variables
GOOGLE_CREDENTIALS_FILE = os.getenv('GOOGLE_CREDENTIALS_FILE')
SPREADSHEET_NAME = os.getenv('SPREADSHEET_NAME')
WORKSHEET_NAME = os.getenv('WORKSHEET_NAME')

# Twilio Configuration
TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_WHATSAPP_NUMBER = os.getenv('TWILIO_WHATSAPP_NUMBER')
YOUR_WHATSAPP_NUMBERS = [
    os.getenv('YOUR_WHATSAPP_NUMBER_1'),
    os.getenv('YOUR_WHATSAPP_NUMBER_2')
]

# ========================================================

class BirthdayReminderSystem:
    def __init__(self):
        self.setup_google_sheets()
        self.setup_twilio()
    
    def setup_google_sheets(self):
        """Connect to Google Sheets"""
        try:
            scope = [
                'https://spreadsheets.google.com/feeds',
                'https://www.googleapis.com/auth/drive'
            ]
            creds = ServiceAccountCredentials.from_json_keyfile_name(
                GOOGLE_CREDENTIALS_FILE, 
                scope
            )
            client = gspread.authorize(creds)
            self.sheet = client.open(SPREADSHEET_NAME).worksheet(WORKSHEET_NAME)
            print("✅ Successfully connected to Google Sheets")
        except Exception as e:
            print(f"❌ Error connecting to Google Sheets: {str(e)}")
            raise
    
    def setup_twilio(self):
        """Initialize Twilio client"""
        try:
            self.twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
            print("✅ Successfully connected to Twilio")
        except Exception as e:
            print(f"❌ Error connecting to Twilio: {str(e)}")
            raise
    
    def get_members_data(self):
        """Fetch all members from Google Sheets"""
        records = self.sheet.get_all_records()
        return records
    
    def parse_birthday_dd_mm(self, birthday_str):
        """
        Parse birthday in DD-MM format and return day and month as integers.
        Handles formats like: 15-03, 15/03, 15.03, or even 15 03
        """
        if not birthday_str:
            return None, None
        
        birthday_str = str(birthday_str).strip()
        
        # Try different separators
        for separator in ['-', '/', '.', ' ']:
            if separator in birthday_str:
                parts = birthday_str.split(separator)
                if len(parts) == 2:
                    try:
                        day = int(parts[0])
                        month = int(parts[1])
                        
                        # Validate day and month
                        if 1 <= day <= 31 and 1 <= month <= 12:
                            return day, month
                    except ValueError:
                        continue
        
        return None, None
    
    def check_birthdays_today(self):
        """Check for birthdays matching today's date"""
        members = self.get_members_data()
        today = datetime.now()
        
        birthdays_today = []
        
        print(f"Checking for birthdays on {today.strftime('%d-%m')} ({today.strftime('%B %d')})")
        
        for member in members:
            try:
                birthday_str = str(member.get('DOB', ''))
                
                if not birthday_str:
                    continue
                
                day, month = self.parse_birthday_dd_mm(birthday_str)
                
                if day is None or month is None:
                    print(f"⚠️  Could not parse birthday for {member.get('Firstname', 'Unknown')}: '{birthday_str}'")
                    continue
                
                if day == today.day and month == today.month:
                    birthdays_today.append(member)
                    firstname = member.get('Firstname', '')
                    lastname = member.get('Lastname', '')
                    full_name = f"{firstname} {lastname}".strip()
                    print(f"🎂 Found birthday match: {full_name}")
                    
            except Exception as e:
                print(f"❌ Error processing member: {str(e)}")
        
        return birthdays_today
    
    def send_whatsapp_reminder(self, member):
        """Send WhatsApp reminder for a specific member"""
        firstname = member.get('Firstname', '')
        lastname = member.get('Lastname', '')
        name = f"{firstname} {lastname}".strip() or 'Unknown'
        
        phone = member.get('PhoneNumber', 'No number')
        
        message = f"""🎂 *Birthday Reminder!*

Today is *{name}'s* birthday!

📱 Mobile: {phone}

Please send your picture for greetings and wishes on the church platform.

Have a blessed day! 🙏"""

        for recipient in YOUR_WHATSAPP_NUMBERS:
            try:
                message_sent = self.twilio_client.messages.create(
                    body=message,
                    from_=TWILIO_WHATSAPP_NUMBER,
                    to=recipient
                )
                print(f"✅ WhatsApp reminder sent to {recipient} for {name} - SID: {message_sent.sid}")
            except Exception as e:
                print(f"❌ Failed to send WhatsApp reminder to {recipient} for {name}: {str(e)}")
        
        return True

    def send_daily_confirmation(self):
        """Send a daily confirmation that the system is running"""
        today = datetime.now().strftime('%A, %B %d, %Y')
        message = f"✅ Birthday reminder system ran successfully on {today}. No birthdays today."
        
        try:
            message_sent = self.twilio_client.messages.create(
                body=message,
                from_=TWILIO_WHATSAPP_NUMBER,
                to=YOUR_WHATSAPP_NUMBERS[0]
            )
            print(f"✅ Daily confirmation sent - SID: {message_sent.sid}")
        except Exception as e:
            print(f"❌ Failed to send daily confirmation: {str(e)}")
    
    def run_daily_check(self):
        """Main function to check birthdays and send reminders"""
        print(f"\n{'='*60}")
        print(f"🔍 Running birthday check at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*60}\n")
        
        try:
            birthdays = self.check_birthdays_today()
            
            if birthdays:
                print(f"\n🎉 Found {len(birthdays)} birthday(s) today!\n")
                for member in birthdays:
                    self.send_whatsapp_reminder(member)
            else:
                print("\n📅 No birthdays today.\n")
                self.send_daily_confirmation()
                
        except Exception as e:
            print(f"\n❌ Error during birthday check: {str(e)}\n")

def main():
    """Main function to run the automated system"""
    print("="*60)
    print("🚀 CHURCH BIRTHDAY REMINDER SYSTEM")
    print("="*60)
    
    try:
        reminder_system = BirthdayReminderSystem()
        
        print("\n✅ System initialized successfully!\n")
        
        reminder_system.run_daily_check()
        
        schedule.every().day.at("08:00").do(reminder_system.run_daily_check)
        
        print("\n" + "="*60)
        print("⏰ System is now running!")
        print("📅 Will check for birthdays daily at 08:00 AM")
        print("💡 Press Ctrl+C to stop")
        print("="*60 + "\n")
        
        while True:
            schedule.run_pending()
            time.sleep(60)
            
    except KeyboardInterrupt:
        print("\n\n" + "="*60)
        print("👋 Birthday Reminder System stopped by user")
        print("="*60 + "\n")
    except Exception as e:
        print(f"\n{'='*60}")
        print(f"❌ SYSTEM ERROR: {str(e)}")
        print(f"{'='*60}\n")

if __name__ == "__main__":
    main()