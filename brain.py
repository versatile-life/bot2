from translator import translate_to_en, translate_from_en

knowledge = {
    "conveyor belt stopped": "Check motor, power supply, and alignment.",
    "wire burning": "Turn off power immediately. Possible short circuit."
}

def hybrid_response(text):
    for key in knowledge:
        if key in text:
            return knowledge[key]
    return "Issue not recognized. Call technician."

def multilingual_response(text, lang):
    text_en = translate_to_en(text, lang)
    response_en = hybrid_response(text_en)
    return translate_from_en(response_en, lang)