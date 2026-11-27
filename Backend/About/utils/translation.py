from deep_translator import GoogleTranslator


def translate_en_to_ne(text):
    try:
        if not text:
            return ""
        
        return GoogleTranslator(
            source='en',
            target='ne'
        ).translate(text)

    except Exception as e:
        print("Translation Error:", e)
        return text