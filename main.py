import flet as ft
import math
import time
import asyncio
import json
from pathlib import Path

async def main(page: ft.Page):
    save_path = Path(__file__).parent / "blebot_save.json"
    ages = ("BleBot-Baby", "BleBot-Teen", "BleBot-Adult")
    current_age = ages[0]
    sleeping = False
    dead = False

    def restartprogram(event):
        default()
        save_game()
        page.update()

    def default():
        nonlocal dead, current_age, hunger_multiplier, emotions_multiplier, sleeping
        current_age = ages[0]
        dead = False
        health.bar.value = 1
        enable_hunger()
        enable_pet()
        enable_sleep()
        hunger.bar.value = 0.8
        emotions.bar.value = 0.8
        energy.bar.value = 1
        restartbutton.disabled = True
        hunger_multiplier = 1
        emotions_multiplier = 1
        sleeping = False
        sleepbutton.content = "Sleep"
        currentageText.value = current_age
        age_baby()
        current_blebot()
        highlight()
        
    def sleep(event):
        print("sleeping")
        nonlocal sleeping
        if sleeping == False:
            sleepbutton.content = "Stop Sleeping"
            hunger_button.disabled = True
            pet_button.disabled = True
            sleeping = True
        elif sleeping == True:
            sleepbutton.content = "Sleep"
            hunger_button.disabled = False
            pet_button.disabled = False
            sleeping = False

    def wake_up():
        nonlocal sleeping
        if sleeping == True:
            if energy.bar.value >= 0.97:
                sleeping = False
                hunger_button.disabled = False
                pet_button.disabled = False
                sleepbutton.content = "Sleep"

        current_blebot()
        page.update()
    def current_blebot():
        if dead == False:
            if sleeping:
                blebot.src = "BleBotSleeping.png"
            elif energy.bar.value <= 0.3:
                blebot.src = "BleBotCrying.png"
            elif hunger.bar.value <= 0.5 or emotions.bar.value <= 0.5:
                blebot.src = "BleBotAngry.png"
            else:
                blebot.src = "BleBotFrame1.png"
        elif dead:
            blebot.src = "BleBotDeath.png"
    currentageText = ft.Text(current_age)
    sleepbutton = ft.Button("Sleep", on_click=sleep)
    restartbutton = ft.Button("Restart", on_click=restartprogram)
    restartbutton.disabled = True
    page.title = "BleBot"
    bob_height = 0.05
    bob_speed = 3
    hunger_multiplier = 1
    emotions_multiplier = 1
    page.window.min_width = 300
    page.window.max_width = 300
    page.window.min_height = 700
    page.window.max_height = 700
    page.window.maximized = False
    page.window.always_on_top = True
    page.window.bgcolor = ft.Colors.BLACK_54
    page.bgcolor = ft.Colors.BLACK_54
    page.theme_mode = ft.ThemeMode.DARK
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    class bar:
        def __init__(self, name, value):
            self.label = name
            self.bar = ft.ProgressBar(value=value, width=200, bar_height = 3, border_radius=6)

    hunger = bar("Hunger", 0.8)
    emotions = bar("Emotions", 0.8)
    energy = bar("Energy", 1)
    experience = bar("Experience", 0)
    health = bar("BleBot Health", 1)

    async def bob():
        while True:
            offset_y = math.sin(time.time() * bob_speed) * bob_height
            blebot.offset = ft.Offset(0, offset_y)
            page.update()
            await asyncio.sleep(0.03)

    def feed(event):
        print(event)
        hunger.bar.value = min(hunger.bar.value + 0.1, 1)
        print(f"Hunger: {hunger.bar.value}")
        highlight()
        page.update()

    def pet(event):
        print(event)
        emotions.bar.value = min(emotions.bar.value + 0.1, 1)
        print(f"Emotions: {emotions.bar.value}")
        highlight()
        page.update()

    hunger_button = ft.Button("Feed", on_click=feed)
    pet_button = ft.Button("Pet", on_click=pet)

    def highlight():
        if hunger.bar.value < 0.5 and hunger.bar.value > 0.3:
            hunger.bar.color = ft.Colors.ORANGE
        elif hunger.bar.value <= 0.3:
            hunger.bar.color = ft.Colors.RED
        else:
            hunger.bar.color = ft.Colors.GREEN

        if emotions.bar.value < 0.5 and emotions.bar.value > 0.3:
            emotions.bar.color = ft.Colors.ORANGE
        elif emotions.bar.value <= 0.3:
            emotions.bar.color = ft.Colors.RED
        else:
            emotions.bar.color = ft.Colors.GREEN

        if health.bar.value < 0.7 and health.bar.value > 0.3:
            health.bar.color = ft.Colors.ORANGE
        elif health.bar.value <= 0.3:
            health.bar.color = ft.Colors.RED
        else:
            health.bar.color = ft.Colors.GREEN

        if energy.bar.value < 0.4 and energy.bar.value > 0.2:
            energy.bar.color = ft.Colors.ORANGE
        elif energy.bar.value <= 0.2:
            energy.bar.color = ft.Colors.RED
        else:
            energy.bar.color = ft.Colors.GREEN
        page.update()

    def healthbar():
        if hunger.bar.value > 0.8 and emotions.bar.value > 0.8:
            print("Gaining health")
            health.bar.value = min(health.bar.value + 0.01, 1)
        elif hunger.bar.value < 0.1 and emotions.bar.value < 0.1:
            health.bar.value = max(health.bar.value - 0.01, 0)

    def disable_hunger():
        hunger_button.disabled = True
    def disable_pet():
        pet_button.disabled = True
    def disable_sleep():
        sleepbutton.disabled = True
    def enable_hunger():
        hunger_button.disabled = False
    def enable_pet():
        pet_button.disabled = False
    def enable_sleep():
        sleepbutton.disabled = False
        
    def die():
        nonlocal dead
        if health.bar.value <= 0:
            dead = True
    def if_dead():
        if dead:
            hunger.bar.value = 0
            emotions.bar.value = 0
            experience.bar.value = 0
            energy.bar.value = 0
            disable_hunger()
            disable_pet()
            disable_sleep()
            current_blebot()

    def save_game():
        data = {
            "hunger": hunger.bar.value,
            "emotions": emotions.bar.value,
            "energy": energy.bar.value,
            "experience": experience.bar.value,
            "health": health.bar.value,
            "age": ages.index(current_age),
            "dead": dead,
            "sleeping": sleeping,
        }
        with open(save_path, "w") as f:
            json.dump(data, f)
    def load_game():
        nonlocal current_age, dead, sleeping
        try:
            with open(save_path) as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return
        hunger.bar.value = data.get("hunger", hunger.bar.value)
        emotions.bar.value = data.get("emotions", emotions.bar.value)
        energy.bar.value = data.get("energy", energy.bar.value)
        experience.bar.value = data.get("experience", experience.bar.value)
        health.bar.value = data.get("health", health.bar.value)
        current_age = ages[data.get("age", 0)]
        currentageText.value = current_age
        dead = data.get("dead", False)
        sleeping = data.get("sleeping", False)
        if sleeping:
            sleepbutton.content = "Stop Sleeping"
            hunger_button.disabled = True
            pet_button.disabled = True
        if dead:
            restartbutton.disabled = False
            if_dead()
        current_blebot()
        highlight()
    def gain_exp():
        print("Gaining exp")
        if current_age != ages[2]:
            if current_age == ages[0] and hunger.bar.value > 0.8 and emotions.bar.value > 0.8:
                experience.bar.value = min(experience.bar.value + 0.05, 1)
                print(f"Experience: {experience.bar.value}")
                page.update()
            elif current_age == ages[1] and hunger.bar.value > 0.8 and emotions.bar.value > 0.8:
                experience.bar.value = min(experience.bar.value + 0.025, 1)
                print(f"Experience: {experience.bar.value}")
                page.update()

    def level_up():
        nonlocal current_age
        if experience.bar.value >= 0.95:
            print("Blebot leveled up")
            if current_age == ages[0]:
                current_age = ages[1]
                age_teen()
            elif current_age == ages[1]:
                age_adult()
                current_age = ages[2]
            experience.bar.value = 0
            currentageText.value = (current_age)

    def tiredness():
        nonlocal hunger_multiplier, emotions_multiplier
        if sleeping:
            hunger_multiplier = 0.75
            emotions_multiplier = 0.75
        elif energy.bar.value <= 0.4:
            hunger_multiplier = 3
            emotions_multiplier = 3
        else:
            hunger_multiplier = 1
            emotions_multiplier = 1

    def age_baby():
        blebot.width = 100
        blebot.height = 100
    def age_teen():
        blebot.width = 180
        blebot.height = 180
    def age_adult():
        blebot.width = 250
        blebot.height = 250
    blebot = ft.Image(
            src="BleBotFrame1.png",
            width=250, 
            height=250,
            fit=ft.BoxFit.CONTAIN,
            filter_quality=ft.FilterQuality.NONE
        )
    load_game()
    page.add(
        currentageText,
        blebot,
        ft.Text(hunger.label),
        hunger.bar,
        hunger_button,
        ft.Text(emotions.label),
        emotions.bar,
        pet_button,
        ft.Text(energy.label),
        energy.bar,
        sleepbutton,
        experience.bar,
        ft.Text(experience.label),
        health.bar,
        ft.Text(health.label),
        restartbutton
        )
    if current_age == ages[0]:
        age_baby()
    if current_age == ages[1]:
        age_teen()
    if current_age == ages[2]:
        age_adult()
    page.run_task(bob)
    while True:
        await asyncio.sleep(2)
        if dead:
            continue
        hunger.bar.value = max(hunger.bar.value - (0.02 * hunger_multiplier), 0)
        emotions.bar.value = max(emotions.bar.value - (0.01 * emotions_multiplier), 0)
        gain_exp()
        level_up()
        page.update()
        tiredness()
        wake_up()
        healthbar()
        current_blebot()
        highlight()
        die()
        if_dead()
        if sleeping:
            energy.bar.value = min(energy.bar.value + 0.02, 1)
        else:
            energy.bar.value = max(energy.bar.value - 0.005, 0)
        if dead == True:
            restartbutton.disabled = False
        save_game()
ft.run(main, assets_dir="imgs")