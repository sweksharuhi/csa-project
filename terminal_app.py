# =============================================================================
# cli/terminal_app.py
# -----------------------------------------------------------------------------
# TERMINAL VERSION of the Text Summarizer
#
# How to run:
#   python cli/terminal_app.py
#
# Features:
#   1. Type or paste text directly in the terminal
#   2. Load text from a .txt file
#   3. Choose summary length: short / medium / long
#   4. View your summary in a nicely formatted output
#   5. Exit the program
# =============================================================================

import sys
import os

# --- Make sure Python can find our 'core' module ---
# This adds the project root folder to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from summarizer import summarize, read_text_file


# =============================================================================
# HELPER: Print a styled header/divider
# =============================================================================
def print_divider(char='─', length=60):
    """Prints a horizontal divider line for visual separation."""
    print(char * length)


def print_header():
    """Prints the app title banner."""
    print_divider('═')
    print("   📝  TEXT SUMMARIZER AI  —  Terminal Edition")
    print_divider('═')
    print()


def print_menu():
    """Displays the main menu options."""
    print("\n📋  MAIN MENU")
    print_divider()
    print("  [1]  Enter text manually")
    print("  [2]  Load text from a .txt file")
    print("  [3]  Exit")
    print_divider()


def get_summary_length() -> str:
    """
    Asks the user to choose a summary length.
    Returns: 'short', 'medium', or 'long'
    """
    print("\n📏  Choose Summary Length:")
    print("  [1]  Short  (~20% of original)")
    print("  [2]  Medium (~40% of original)  ← recommended")
    print("  [3]  Long   (~60% of original)")

    while True:
        choice = input("\n  Enter choice (1/2/3) [default: 2]: ").strip()

        if choice == '' or choice == '2':
            return 'medium'
        elif choice == '1':
            return 'short'
        elif choice == '3':
            return 'long'
        else:
            print("  ⚠️  Invalid choice. Please enter 1, 2, or 3.")


def get_multiline_input() -> str:
    """
    Allows the user to type or paste multi-line text.
    The user types 'DONE' on a new line to finish.

    Returns:
        str: The full input text
    """
    print("\n📥  Paste or type your text below.")
    print("    When finished, type  DONE  on a new line and press Enter.")
    print_divider('-')

    lines = []
    while True:
        line = input()
        if line.strip().upper() == 'DONE':
            break
        lines.append(line)

    return '\n'.join(lines)


def display_summary(original: str, summary: str, length: str):
    """
    Displays the generated summary in a clean, readable format.

    Parameters:
        original (str): The original input text
        summary  (str): The generated summary
        length   (str): The chosen summary length
    """
    original_words = len(original.split())
    summary_words  = len(summary.split())
    reduction_pct  = round((1 - summary_words / max(original_words, 1)) * 100, 1)

    print()
    print_divider('═')
    print("   ✅  SUMMARY GENERATED")
    print_divider('═')
    print(f"   Length setting : {length.upper()}")
    print(f"   Original words : {original_words}")
    print(f"   Summary words  : {summary_words}")
    print(f"   Reduction      : {reduction_pct}% shorter")
    print_divider('─')
    print()
    # Print the summary, word-wrapped at ~70 characters per line
    words = summary.split()
    line = ""
    for word in words:
        if len(line) + len(word) + 1 > 70:
            print("  " + line)
            line = word
        else:
            line = (line + " " + word).strip()
    if line:
        print("  " + line)

    print()
    print_divider('═')


# =============================================================================
# MAIN PROGRAM LOOP
# =============================================================================
def main():
    """Entry point for the terminal application."""
    print_header()
    print("  Welcome! This tool uses frequency-based extractive summarization.")
    print("  No internet or AI APIs required — runs completely offline!\n")

    while True:
        print_menu()
        choice = input("  Enter your choice: ").strip()

        # -------------------------------------------------------
        # OPTION 1: Enter text manually
        # -------------------------------------------------------
        if choice == '1':
            text = get_multiline_input()

            if not text.strip():
                print("\n  ⚠️  No text entered. Please try again.")
                continue

            if len(text.split()) < 10:
                print("\n  ⚠️  Text is too short to summarize (need at least 10 words).")
                continue

            length = get_summary_length()

            print("\n  ⏳ Generating summary...")
            summary = summarize(text, length)
            display_summary(text, summary, length)

        # -------------------------------------------------------
        # OPTION 2: Load from file
        # -------------------------------------------------------
        elif choice == '2':
            filepath = input("\n  📂  Enter path to your .txt file: ").strip()

            # Remove surrounding quotes if user copy-pasted the path
            filepath = filepath.strip('"').strip("'")

            text = read_text_file(filepath)

            if text.startswith("ERROR"):
                print(f"\n  ❌  {text}")
                continue

            print(f"\n  ✅  File loaded! ({len(text.split())} words)")
            print(f"  Preview: {text[:150]}...")

            length = get_summary_length()

            print("\n  ⏳ Generating summary...")
            summary = summarize(text, length)
            display_summary(text, summary, length)

        # -------------------------------------------------------
        # OPTION 3: Exit
        # -------------------------------------------------------
        elif choice == '3':
            print()
            print_divider('═')
            print("   👋  Thanks for using Text Summarizer AI. Goodbye!")
            print_divider('═')
            print()
            sys.exit(0)

        else:
            print("\n  ⚠️  Invalid option. Please choose 1, 2, or 3.")


# =============================================================================
# Run when executed directly: python cli/terminal_app.py
# =============================================================================
if __name__ == '__main__':
    main()
