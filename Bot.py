import requests
import time
import random
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = int(os.environ.get("CHAT_ID", 0))

def envoyer(texte):
    requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                  json={"chat_id": CHAT_ID, "text": texte, "parse_mode": "Markdown"})

def generer_mobile():
    p = random.choice(["460","461","462","463","464","465","466","467","468","469","470","471","472","473","474","475","476","477","478","479","480","481","482","483","484","485","486","487","488","489","490","491","492","493","494","495","496","497","498","499"])
    return f"+32{p}{random.randint(0,99):02d}{random.randint(0,99):02d}"

def main():
    envoyer("🟢 Bot Belgique démarré sur GitHub Codespaces")
    while True:
        try:
            time.sleep(15)
        except:
            pass

if __name__ == "__main__":
    main()
