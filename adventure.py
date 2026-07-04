import time

def slow_print(text):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.02)
    print()

slow_print("Welcome to the Dark Forest Adventure 🌲✨")
slow_print("You wake up in a forest with two paths ahead of you...")

name = input("\nWhat is your name, traveler? ")

slow_print(f"\nNice to meet you, {name}. Your journey begins now...\n")

choice1 = input("Do you go LEFT toward the mountains, or RIGHT toward the river? (left/right): ").lower()

if choice1 == "left":
    slow_print("\nYou walk toward the misty mountains...")
    choice2 = input("A wolf appears! Do you FIGHT or RUN? (fight/run): ").lower()

    if choice2 == "fight":
        slow_print("\nYou bravely face the wolf...")
        slow_print("But sadly… wolves are stronger than you 🐺💀")
        slow_print("GAME OVER")
    else:
        slow_print("\nYou run as fast as you can and find a hidden cave!")
        slow_print("Inside you discover a chest of gold ✨")
        slow_print("YOU WIN!")
        
elif choice1 == "right":
    slow_print("\nYou walk toward the sparkling river...")
    choice2 = input("You see a boat. Do you RIDE it or IGNORE it? (ride/ignore): ").lower()

    if choice2 == "ride":
        slow_print("\nYou sail peacefully downstream...")
        slow_print("Until a whirlpool pulls you under 🌊💀")
        slow_print("GAME OVER")
    else:
        slow_print("\nYou follow the riverbank and reach a peaceful village 😊")
        slow_print("They welcome you with food and warmth.")
        slow_print("YOU WIN!")
else:
    slow_print("\nYou stand still, confused…")
    slow_print("A tree branch falls on your head 💥")
    slow_print("GAME OVER")
