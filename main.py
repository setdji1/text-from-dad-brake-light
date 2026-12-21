import os

TEXT = (
    "You drove past the house twice on my location app. Wave next time. "
    "Also your left brake light is out. Fix it before a cop texts you. - Dad"
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
