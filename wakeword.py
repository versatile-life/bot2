import time

def start_wake_word():
    while True:
        word = input("Say wake word: ")
        if "techno" in word.lower():
            yield True
        time.sleep(1)
