from voice_input import listen
from voice_output import speak
from brain import ask_ai
from news import get_news
from weather import get_weather
from pcstats import get_pc_stats

def process_command(command):
    command = command.lower()

    if "news" in command:
        reply = get_news()
    elif "weather" in command:
        reply = get_weather()
    elif "system status" in command or "pc stats" in command:
        reply = get_pc_stats()
    else:
        reply = ask_ai(command)

    speak(reply)
    return reply

def listen_and_respond():
    command = listen()
    reply = process_command(command)
    return command, reply
