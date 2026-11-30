<img width="64" height="64" alt="BleBotFrame1" src="https://github.com/user-attachments/assets/580fd18e-97c4-40e4-a6f7-0f42f1111a3b" />


# 🤖️ PyPet, a simple Desktop Pet built in Flet

A tamogatchi-like pet for your desktop, built with Python and Flet Library. Feed BleBot, pet him, put him to bed to sleep, and watch him evolve from a simple underling to an adult! Ignore him for too long and he won't make it.

**Features**

- five stats that you must keep track of, Hunger, Emotions, Energy, Experience, and Health

- Care for BleBot with Feed, Pet, and Sleep Buttons.

- Help BleBot grow up by leveling up via caring for him

- Mood changes to reflect the current stats of how he is doing

- A simple wave animation, to make him look alive

- Death and restart functionalities, if his health hits zero he will die. That is where you can restart the game back to default.

- Auto Saving, Progress is saved to a JSON file, so Blebot is always where you left him when you reopen the app or closed the app

<img width="295" height="678" alt="Screenshot_2026-11-28_18-29-22" src="https://github.com/user-attachments/assets/53d022da-572d-45c5-b9b6-87b02fd0e2f8" />


# How it works

Every 2 seconds, the game always checks BleBot's stats and changes them automatically

- Hunger & Emotions: slowly drain over time, thats where the Feed and Pet buttons come in to tend to them

- Energy: Drains while awake and refills when BleBot is sleeping. When it gets low the Hunger and Emotions Bar will drain 3x quicker

- Experience: Fills up while Hunger and Emotions are both High. When it's full, BleBot grows up to the next state (3 stages in total)

- Health: Drops if Hunger and Emotion levels are nearly empty, refills once he is well and healthy

When BleBot is sleeping, the Feed and Pet buttons are disabled and his Hunger & Emotions drain much slower. He wakes up Automatically once his energy is full or you can just wake him up yourself.

<img width="64" height="64" alt="BleBotAngry" src="https://github.com/user-attachments/assets/fd5cb82c-281d-478c-881c-b6f5f1c22a72" />

# Requirements

- Python 3.10+
- Flet

# Getting started

```bash
# 1. Clone the repo
git clone https://github.com/swee02856-prog/PyPet.git
cd PyPet

# 2. create a virtual environment (you need this or it wont run)
python3 -m venv venv
source venv/bin/activate

# 3. Install Flet
pip install flet

# 4. Run BleBot
python main.py
```

# Project structure

```text
PyPet/
├── main.py     # The whole game: UI, stats, game saving
└── imgs/       # BleBot's mood images
```

# How to Build it as an app

You can turn the game files into an executable for both Linux or Windows with **flet pack**.

```
pip install pyinstaller
flet pack main.py --name BleBot --add-data "imgs:imgs"
```

# How to install it (Linux only)

- head to releases
- Download the linux executable file
- open the executable file

# This Program was Built with

- Python
- Flet

**THIS PROGRAM WAS SUBMITTED TO THE HACKCLUB TERRA YSWS**
