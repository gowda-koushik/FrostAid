

import spacy
from spacy.matcher import PhraseMatcher

# Load the pretrained English NLP model
nlp = spacy.load("en_core_web_sm")

# Define emergency-related phrases
EMERGENCY_PHRASES = {
    "shelter_damage": [
        "damaged roof",
        "broken roof",
        "roof is damaged",
        "damaged shelter",
        "broken windows"
    ],
    "lack_of_blankets": [
    "no blankets",
    "not enough blankets",
    "lack of blankets",
    "without blankets",
    "don't have enough blankets",
    "do not have enough blankets",
    "not having enough blankets"
],
    "lack_of_heating": [
        "no heating",
        "no heater",
        "heating system is broken",
        "without heating"
    ],
    "cold_exposure": [
        "exposed to cold",
        "cold air is entering",
        "extreme cold",
        "freezing conditions"
    ],
    "water_intrusion": [
        "water entering the house",
        "water leaking inside",
        "roof is leaking",
        "flooded shelter"
    ]
}

# Create a phrase matcher
matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

for category, phrases in EMERGENCY_PHRASES.items():
    patterns = [nlp.make_doc(phrase) for phrase in phrases]
    matcher.add(category, patterns)


def analyze_description(description: str):

    # Process the user's emergency description
    doc = nlp(description)

    # Find emergency-related phrases
    matches = matcher(doc)

    detected_signals = []

    for match_id, start, end in matches:

        category = nlp.vocab.strings[match_id]
        matched_text = doc[start:end].text

        detected_signals.append({
            "category": category,
            "evidence": matched_text
        })

    return {
        "original_description": description,
        "detected_signals": detected_signals,
        "signal_count": len(detected_signals)
    }
