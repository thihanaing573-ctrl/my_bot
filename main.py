from telegram import Bot
from datetime import datetime
import asyncio
import pytz

async def main():
    TOKEN = "8940580343:AAEdfjoHb9Sy7TQgigdo2CXJ0Jfct3IGnfM"
    CHANNEL_ID = "@thihanaing573"
    
    tz = pytz.timezone('Asia/Yangon')
    now = datetime.now(tz)
    current_time = now.strftime("%H:%M")
    
    if current_time == "09:30":
        text = "Tik tok Boosting service..."
    elif current_time == "12:30":
        text = "Telegram channel sub offer..."
    elif current_time == "15:30":
        text = "Instagram Like & Follow service..."
    else:
        return 

    bot = Bot(token=TOKEN)
    await bot.send_message(chat_id=CHANNEL_ID, text=text)

if __name__ == '__main__':
    asyncio.run(main())
