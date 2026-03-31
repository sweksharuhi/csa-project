# =============================================================================
# core/summarizer.py
# -----------------------------------------------------------------------------
# This is the BRAIN of the Text Summarizer project.
# It implements an EXTRACTIVE summarization algorithm using word frequency.
#
# How Extractive Summarization Works:
#   1. Split the text into individual sentences.
#   2. Count how often each word appears (word frequency).
#   3. Score each sentence based on the frequency of words it contains.
#   4. Pick the top N sentences as the summary.
#
# No external AI libraries needed — pure Python + NLTK!
# =============================================================================

import re
import heapq  # Used to efficiently find the "top N" highest-scoring sentences


# -----------------------------------------------------------------------------
# STEP 1: Text Cleaning
# -----------------------------------------------------------------------------
def clean_text(text: str) -> str:
    """
    Cleans the input text by removing extra spaces and newlines.
    Example: "Hello   world\n\n" → "Hello world"
    """
    text = re.sub(r'\s+', ' ', text)   # Replace multiple spaces/newlines with a single space
    text = text.strip()                 # Remove leading/trailing whitespace
    return text


# -----------------------------------------------------------------------------
# STEP 2: Sentence Tokenizer
# -----------------------------------------------------------------------------
def split_into_sentences(text: str) -> list:
    """
    Splits a paragraph into a list of individual sentences.
    We use regex to split at '.', '!', or '?' followed by a space or end-of-string.

    Example:
        "Hello world. How are you?" → ["Hello world.", "How are you?"]
    """
    # This pattern splits at sentence-ending punctuation
    sentences = re.split(r'(?<=[.!?])\s+', text)
    # Remove any empty strings from the list
    sentences = [s.strip() for s in sentences if len(s.strip()) > 5]
    return sentences


# -----------------------------------------------------------------------------
# STEP 3: Word Frequency Counter
# -----------------------------------------------------------------------------
def compute_word_frequency(text: str) -> dict:
    """
    Counts how often each word appears in the text.
    Common "stop words" (like 'the', 'is', 'a') are ignored because
    they don't carry meaningful information.

    Returns a dictionary like: {'python': 5, 'language': 3, 'easy': 2}
    """

    # A basic list of English stop words to ignore
    STOP_WORDS = {
        'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you',
        "you're", "you've", "you'll", "you'd", 'your', 'yours', 'yourself',
        'he', 'him', 'his', 'himself', 'she', "she's", 'her', 'hers',
        'herself', 'it', "it's", 'its', 'itself', 'they', 'them', 'their',
        'theirs', 'themselves', 'what', 'which', 'who', 'whom', 'this',
        'that', "that'll", 'these', 'those', 'am', 'is', 'are', 'was',
        'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having',
        'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but',
        'if', 'or', 'because', 'as', 'until', 'while', 'of', 'at', 'by',
        'for', 'with', 'about', 'against', 'between', 'into', 'through',
        'during', 'before', 'after', 'above', 'below', 'to', 'from',
        'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again',
        'further', 'then', 'once', 'here', 'there', 'when', 'where',
        'why', 'how', 'all', 'both', 'each', 'few', 'more', 'most',
        'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own',
        'same', 'so', 'than', 'too', 'very', 's', 't', 'can', 'will',
        'just', 'don', "don't", 'should', "should've", 'now', 'd', 'll',
        'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn',
        "couldn't", 'didn', "didn't", 'doesn', "doesn't", 'hadn',
        "hadn't", 'hasn', "hasn't", 'haven', "haven't", 'isn', "isn't",
        'ma', 'mightn', "mightn't", 'mustn', "mustn't", 'needn',
        "needn't", 'shan', "shan't", 'shouldn', "shouldn't", 'wasn',
        "wasn't", 'weren', "weren't", 'won', "won't", 'wouldn', "wouldn't"
    }

    word_frequencies = {}

    # Convert to lowercase and extract only alphabetic words
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    for word in words:
        if word not in STOP_WORDS:  # Skip stop words
            if word in word_frequencies:
                word_frequencies[word] += 1   # Word seen before → increment count
            else:
                word_frequencies[word] = 1    # First time seeing this word

    # --- Normalize frequencies ---
    # Instead of raw counts (e.g., 10, 5, 3), we convert to a 0–1 scale.
    # The most frequent word gets score 1.0, others get proportional scores.
    if word_frequencies:
        max_freq = max(word_frequencies.values())
        for word in word_frequencies:
            word_frequencies[word] = word_frequencies[word] / max_freq

    return word_frequencies


# -----------------------------------------------------------------------------
# STEP 4: Score Each Sentence
# -----------------------------------------------------------------------------
def score_sentences(sentences: list, word_frequencies: dict) -> dict:
    """
    Scores each sentence by summing the frequency scores of its words.

    Longer sentences naturally accumulate more score, so we normalize
    by dividing by the number of words in the sentence.

    Returns a dict like: {"Python is great.": 2.4, "I love coding.": 1.1}
    """
    sentence_scores = {}

    for sentence in sentences:
        words = re.findall(r'\b[a-zA-Z]+\b', sentence.lower())
        word_count = len(words)

        if word_count == 0:
            continue  # Skip empty sentences

        score = 0
        for word in words:
            if word in word_frequencies:
                score += word_frequencies[word]

        # Normalize: divide score by sentence length to avoid bias toward long sentences
        sentence_scores[sentence] = score / word_count

    return sentence_scores


# -----------------------------------------------------------------------------
# STEP 5: Main Summarize Function
# -----------------------------------------------------------------------------
def summarize(text: str, length: str = 'medium') -> str:
    """
    Main function: takes raw text and returns a summary.

    Parameters:
        text   (str): The input article or paragraph.
        length (str): 'short', 'medium', or 'long'

    Returns:
        str: The generated summary.
    """

    # --- Map length options to percentages ---
    # 'short'  → keep ~20% of sentences
    # 'medium' → keep ~40% of sentences
    # 'long'   → keep ~60% of sentences
    length_map = {
        'short':  0.20,
        'medium': 0.40,
        'long':   0.60
    }

    ratio = length_map.get(length, 0.40)  # Default to medium if invalid input

    # --- Process the text step by step ---
    text = clean_text(text)
    sentences = split_into_sentences(text)

    # Need at least 2 sentences to summarize
    if len(sentences) < 2:
        return text  # Return original if too short

    word_frequencies = compute_word_frequency(text)
    sentence_scores = score_sentences(sentences, word_frequencies)

    # Calculate how many sentences to include in summary
    num_sentences = max(1, int(len(sentences) * ratio))

    # Use heapq.nlargest to get the top N highest-scoring sentences
    # This is more efficient than sorting the entire list
    top_sentences = heapq.nlargest(num_sentences, sentence_scores, key=sentence_scores.get)

    # Reorder the selected sentences to match their original order in the text
    # (so the summary reads naturally, not randomly)
    summary_sentences = [s for s in sentences if s in top_sentences]

    # Join sentences into a final summary paragraph
    summary = ' '.join(summary_sentences)
    return summary


# -----------------------------------------------------------------------------
# STEP 6: File Reading Utility
# -----------------------------------------------------------------------------
def read_text_file(filepath: str) -> str:
    """
    Reads a .txt file and returns its contents as a string.

    Parameters:
        filepath (str): Path to the .txt file.

    Returns:
        str: File contents, or an error message if file not found.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return f"ERROR: File not found → {filepath}"
    except Exception as e:
        return f"ERROR: Could not read file → {str(e)}"
