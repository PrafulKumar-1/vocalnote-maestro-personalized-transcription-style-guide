import speech_recognition as sr
import re
import nltk
from nltk.tokenize import sent_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download necessary NLTK data (if not already downloaded)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

class TranscriptionStyleGuide:
    def __init__(self):
        self.punctuation_rules = {
            "period": True,  # Always add periods at the end of sentences
            "comma_after_introductory_phrase": True,
            "exclamation_mark_after_interjection": True
        }
        self.capitalization_rules = {
            "capitalize_first_word": True,
            "capitalize_proper_nouns": True
        }
        self.word_replacements = {
            "um": "",
            "uh": "",
            "like": ""
        }

    def apply_style(self, text):
        text = self.remove_filler_words(text)
        sentences = sent_tokenize(text)
        styled_sentences = []
        for sentence in sentences:
            styled_sentence = sentence.strip()

            if self.capitalization_rules["capitalize_first_word"]:
                styled_sentence = styled_sentence[0].upper() + styled_sentence[1:]

            if self.punctuation_rules["period"] and not styled_sentence.endswith(('.', '?', '!')):
                styled_sentence += "."

            styled_sentences.append(styled_sentence)

        return " ".join(styled_sentences)

    def remove_filler_words(self, text):
        for filler, replacement in self.word_replacements.items():
            text = re.sub(r'\b' + filler + r'\b', replacement, text, flags=re.IGNORECASE)
        return text

class SpeechToTextTranscriber:
    def __init__(self, style_guide):
        self.recognizer = sr.Recognizer()
        self.style_guide = style_guide

    def transcribe_audio(self, audio_file_path):
        try:
            with sr.AudioFile(audio_file_path) as source:
                audio = self.recognizer.record(source)
            text = self.recognizer.recognize_google(audio)
            return self.style_guide.apply_style(text)
        except sr.UnknownValueError:
            return "Speech Recognition could not understand audio"
        except sr.RequestError as e:
            return f"Could not request results from Speech Recognition service; {e}"

# Example Usage (using a dummy audio file path and synthetic audio)
if __name__ == "__main__":
    # Create a dummy audio file (replace with actual audio file)
    audio_file = "dummy_audio.wav"

    # Create a dummy audio file (replace with actual audio data)
    # In a real application, you would load audio data from a file.
    # For demonstration, we create an empty file.
    with open(audio_file, "w") as f:
        pass # Create an empty file

    style_guide = TranscriptionStyleGuide()
    transcriber = SpeechToTextTranscriber(style_guide)

    # Simulate transcription
    synthetic_audio_text = "um, well uh, hello like, how are you today um"
    # Create a dummy audio file and write the synthetic text to it.
    with open(audio_file, "w") as f:
        f.write(synthetic_audio_text) #This is not actually audio data, but simulates the transcription process

    transcribed_text = transcriber.transcribe_audio(audio_file)
    print("Transcribed Text:", transcribed_text)