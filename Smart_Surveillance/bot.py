import requests

TOKEN = "8682793196:AAGPQPp8UW9AP-VKfMke4I1EwYy8RTqmv5Y"
CHAT_ID = "8682793196"

def send_message(msg):
    url = f"https://api.telegram.org/bot{8682793196:AAGPQPp8UW9AP-VKfMke4I1EwYy8RTqmv5Y}/sendMessage"
    requests.get(url, params={"chat_id": 8682793196, "text": msg})

def send_photo(photo_path):
    url = f"https://api.telegram.org/bot{8682793196:AAGPQPp8UW9AP-VKfMke4I1EwYy8RTqmv5Y}/sendPhoto"
    files = {"photo": open(photo_path, "rb")}
    requests.post(url, data={"chat_id": 8682793196}, files=files)


    from twilio.rest import Client

account_sid = 'AC5130955610009d637c82e843c5cded18'
auth_token = 'e5c4a85891bccab02691b985a7debf3f'
client = Client(account_sid, auth_token)

message = client.messages.create(
  from_='whatsapp:+14155238886',
  body='just a test -___-',
  to='whatsapp:+918349954660'
)

print(message.sid)