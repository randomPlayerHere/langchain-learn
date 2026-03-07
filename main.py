from dotenv import load_dotenv
import os
load_dotenv()

def main():
    print("Hello from own-repo!")
    print("Your Google API Key is:", os.getenv("GOOGLE_API_KEY"))


if __name__ == "__main__":
    main()
