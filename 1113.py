import asyncio
from telethon import TelegramClient, events

API_ID = 29385016# твой api_id
API_HASH = '3c57df8805ab5de5a23a032ed39b9af9 '  
BOT_TOKEN = '8324933170:AAFatQ1T42ZJ70oeWS2UJkcXFeiwUFCIXAk'

client = TelegramClient('username_bot', API_ID, API_HASH)
DELAY = 10

async def check_username(username):
    try:
        username = username.strip('@')
        await client.get_entity(username)
        return False
    except:
        return True

@client.on(events.NewMessage(pattern='/start'))
async def start(event):
    await event.reply("🤖 Отправь юзернеймы для проверки\nКаждый с новой строки или через пробел\n\nПример:\n@user1\nuser2\n@user3")

@client.on(events.NewMessage)
async def handler(event):
    if event.text.startswith('/'):
        return
        
    text = event.text.strip()
    if not text:
        return
        
    # Извлекаем юзернеймы
    usernames = []
    for line in text.split('\n'):
        for word in line.split():
            word = word.strip('@')
            if word and not word.startswith('/'):
                usernames.append(word)
    
    if not usernames:
        await event.reply("❌ Юзернеймы не найдены")
        return
        
    if len(usernames) > 20:
        await event.reply("❌ Максимум 20 юзернеймов за раз")
        return
        
    # Начинаем проверку
    msg = await event.reply(f"🔍 Проверяю {len(usernames)} юзернеймов...")
    
    free = []
    for i, username in enumerate(usernames):
        status = await check_username(username)
        
        if status:
            free.append(username)
            await event.reply(f"✅ @{username} - СВОБОДЕН")
        else:
            await event.reply(f"❌ @{username} - ЗАНЯТ")
            
        if i < len(usernames) - 1:
            await asyncio.sleep(DELAY)
    
    # Финальный результат
    result = f"📊 Проверено: {len(usernames)}\n✅ Свободных: {len(free)}"
    if free:
        result += f"\n\n🎯 Свободные:\n" + "\n".join([f"• @{u}" for u in free])
    
    await msg.edit(result)

async def main():
    await client.start(bot_token=BOT_TOKEN)
    print("Бот запущен!")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(main())