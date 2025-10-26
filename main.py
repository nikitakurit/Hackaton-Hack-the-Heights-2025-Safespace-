from transcribe import continuous_transcription

def safe_space_intro():
    print("Safe Space")
    print("Safe Space is an app incorporated with AI to safely educate citizens "
          "about their rights throughout a routine traffic stop.\n"
          "If a law has been violated, Laney the chatbot will warn you on your following steps.\n")

def main():
    safe_space_intro()
    transcript = continuous_transcription()
    print("\nFinal transcript:\n", transcript)

if __name__ == "__main__":
    main()
