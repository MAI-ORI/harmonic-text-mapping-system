import math
import re
import unicodedata
from collections import Counter

class HarmonicTextMapping:
    def __init__(self, alphabet_map=None):
        self.alphabet_map = alphabet_map if alphabet_map else self._default_alphabet_map()
        self.harmonic_sequences = {
            'A': [1, 2, 4, 8, 7, 5],
            'B': [3, 6, 9],
            'C': [1, 3, 5, 7, 9] # Prime/odd numbers, symbolic of creation and polarity
        }

    def _default_alphabet_map(self):
        # Default map for English and Hebrew, can be expanded
        map_data = {
            'en': {
                'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6, 'g': 7, 'h': 8, 'i': 9,
                'j': 1, 'k': 2, 'l': 3, 'm': 4, 'n': 5, 'o': 6, 'p': 7, 'q': 8, 'r': 9,
                's': 1, 't': 2, 'u': 3, 'v': 4, 'w': 5, 'x': 6, 'y': 7, 'z': 8
            },
            'he': {
                'א': 1, 'ב': 2, 'ג': 3, 'ד': 4, 'ה': 5, 'ו': 6, 'ז': 7, 'ח': 8, 'ט': 9,
                'י': 1, 'כ': 2, 'ל': 3, 'מ': 4, 'נ': 5, 'ס': 6, 'ע': 7, 'פ': 8, 'צ': 9,
                'ק': 1, 'ר': 2, 'ש': 3, 'ת': 4
            }
        }
        # Expand to include all Unicode characters, mapping them to a 1-9 cycle
        full_map = {}
        for lang_map in map_data.values():
            full_map.update(lang_map)
        
        # Add a fallback for any Unicode character not explicitly mapped
        # This ensures all languages are supported, even if not fully harmonically mapped yet
        for i in range(0x10000): # Covers basic multilingual plane
            char = chr(i)
            if char not in full_map and unicodedata.category(char).startswith('L'):  # L = Letter
                full_map[char.lower()] = (ord(char.lower()) % 9) + 1
        
        return full_map

    def _digital_root(self, n):
        return (n - 1) % 9 + 1 if n > 0 else 0

    def _classify_char(self, char):
        char_lower = char.lower()
        if char_lower in self.alphabet_map:
            root = self._digital_root(self.alphabet_map[char_lower])
            if root in self.harmonic_sequences['A']:
                return 'A'
            elif root in self.harmonic_sequences['B']:
                return 'B'
            elif root in self.harmonic_sequences['C']:
                return 'C'
        return 'U' # Unclassified

    def _clean_text(self, text):
        # Remove punctuation and numbers, keep only letters and spaces
        return ''.join(char for char in text if unicodedata.category(char).startswith('L') or char.isspace())

    def analyze_text(self, text):
        cleaned_text = self._clean_text(text)
        if not cleaned_text or not cleaned_text.strip():
            return {
                'original_text': text,
                'cleaned_text': cleaned_text,
                'harmonic_sequence': '',
                'category_counts': {'A': 0, 'B': 0, 'C': 0, 'U': 0},
                'total_classified_chars': 0,
                'coherence_score': 0.0,
                'symbolic_resonance': 'Low',
                'emotional_tone': 'Neutral',
                'suitability': 'General'
            }

        harmonic_sequence = ''.join(self._classify_char(char) for char in cleaned_text if unicodedata.category(char).startswith('L'))
        category_counts = Counter(harmonic_sequence)
        total_classified_chars = sum(category_counts.get(cat, 0) for cat in ['A', 'B', 'C'])

        # Coherence Score Calculation (updated for better balance)
        if total_classified_chars == 0:
            coherence_score = 0.0
        else:
            # Normalize counts to a 0-1 scale
            norm_A = category_counts.get('A', 0) / total_classified_chars
            norm_B = category_counts.get('B', 0) / total_classified_chars
            norm_C = category_counts.get('C', 0) / total_classified_chars

            # Calculate deviation from ideal balance (e.g., 33% each)
            dev_A = abs(norm_A - 0.333)
            dev_B = abs(norm_B - 0.333)
            dev_C = abs(norm_C - 0.333)

            # Coherence is inversely proportional to total deviation
            total_deviation = dev_A + dev_B + dev_C
            coherence_score = max(0, 1 - total_deviation) # Score from 0 to 1

        # Symbolic Resonance and Emotional Tone (simplified for example)
        if coherence_score > 0.8:
            symbolic_resonance = 'High'
            emotional_tone = 'Harmonic & Uplifting'
            suitability = 'Introspective & Activating'
        elif coherence_score > 0.5:
            symbolic_resonance = 'Moderate'
            emotional_tone = 'Balanced & Reflective'
            suitability = 'General & Informative'
        else:
            symbolic_resonance = 'Low'
            emotional_tone = 'Dispersed & Neutral'
            suitability = 'Casual & Exploratory'

        return {
            'original_text': text,
            'cleaned_text': cleaned_text,
            'harmonic_sequence': harmonic_sequence,
            'category_counts': dict(category_counts),
            'total_classified_chars': total_classified_chars,
            'coherence_score': round(coherence_score, 3),
            'symbolic_resonance': symbolic_resonance,
            'emotional_tone': emotional_tone,
            'suitability': suitability
        }

    def get_full_alphabet_map(self):
        return self.alphabet_map

    def get_harmonic_sequences(self):
        return self.harmonic_sequences

# Example Usage (for testing)
if __name__ == '__main__':
    mapper = HarmonicTextMapping()

    text1 = "Consciousness is the awareness of one's own existence."
    analysis1 = mapper.analyze_text(text1)
    print("Analysis 1:", analysis1)

    text2 = "אני מודע לקיומי." # Hebrew: "I am aware of my existence."
    analysis2 = mapper.analyze_text(text2)
    print("Analysis 2:", analysis2)

    text3 = "नमस्ते, मैं अपने अस्तित्व के प्रति जागरूक हूँ।" # Hindi: "Hello, I am aware of my existence."
    analysis3 = mapper.analyze_text(text3)
    print("Analysis 3:", analysis3)

    text4 = "你好，我意识到自己的存在。" # Chinese: "Hello, I am aware of my existence."
    analysis4 = mapper.analyze_text(text4)
    print("Analysis 4:", analysis4)

    text5 = "This is a test with numbers 123 and punctuation!."
    analysis5 = mapper.analyze_text(text5)
    print("Analysis 5:", analysis5)

    text6 = ""
    analysis6 = mapper.analyze_text(text6)
    print("Analysis 6:", analysis6)