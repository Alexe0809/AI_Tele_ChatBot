import telebot
from telebot import types
import os
from dotenv import load_dotenv
import logging
from openai import OpenAI


load_dotenv() 
TOKEN = os.getenv('TELEGRAM_TOKEN')
OPENAI_API_KEY = os.getenv('NEURAL_API')
BASE_URL = "https://router.huggingface.co/v1"
logging.basicConfig(level = logging.INFO)

print(OPENAI_API_KEY)

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands = ['start'])
def main(message):
          
          markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
          markup.add(types.KeyboardButton('Спросить AI'))
          bot.send_message(message.chat.id, 'Чем могу помочь', reply_markup=markup)



@bot.message_handler(func=lambda message: message.text == "Спросить AI")

def start_ai(message):
    msg = bot.send_message(message.chat.id, "Что вы хотите узнать?")
    bot.register_next_step_handler(msg, neural)

def neural(message):
    system_prompt = "You are an AI assistant. Answer any question as helpfully as possible."
    user_prompt = message.text
    api=OpenAI(api_key=OPENAI_API_KEY,base_url=BASE_URL)
    completion = api.chat.completions.create(
        model='deepseek-ai/DeepSeek-V3-0324',
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.7,
        max_tokens=259,
    )

    response = completion.choices[0].message.content
    bot.send_message(message.chat.id, response)
    msg = bot.send_message(message.chat.id, "Можете задать ещё вопрос:")
    bot.register_next_step_handler(msg, neural)
    print("User:", user_prompt)
    print("AI:", response)


if __name__ == "__main__":
    bot.infinity_polling()
