from telethon import TelegramClient, events

# သင့်အချက်အလက်များ
api_id = 30155243
api_hash = '9c8c6ca943d632d8c4566131e071d681'
bot_token = '8862027316:AAFBPTrHzG4SPFO3Jpq0wpd0IFEZmGp5NE0'

client = TelegramClient('video_bot', api_id, api_hash).start(bot_token=bot_token)

# ဗီဒီယိုတွေယူမယ့် Channel နှစ်ခု
source_channels = ['ninkopint', 'abodlppdi']

# ဗီဒီယိုတွေ ပြန်တင်ပေးမယ့် သင့် Channel
target_channel = '@your_channel_username' # သင့် Channel ရဲ့ username ကို ဒီနေရာမှာ ထည့်ပါ

@client.on(events.NewMessage(chats=source_channels))
async def handler(event):
    # message ထဲမှာ video သို့မဟုတ် document ပါလာရင်
    if event.message.video or event.message.document:
        try:
            # ဗီဒီယိုကို Caption နဲ့တကွ ပြန်ပို့မယ်
            await client.send_file(target_channel, event.message.media, caption=event.message.text)
            print("ဗီဒီယိုတစ်ခုကို Channel ဆီ အောင်မြင်စွာ ပို့လိုက်ပါပြီ။")
        except Exception as e:
            print(f"Error ဖြစ်နေသည်: {e}")

print("Bot စတင်အလုပ်လုပ်နေပါပြီ။ Channel နှစ်ခုလုံးကို စောင့်ကြည့်နေသည်...")
client.run_until_disconnected()

