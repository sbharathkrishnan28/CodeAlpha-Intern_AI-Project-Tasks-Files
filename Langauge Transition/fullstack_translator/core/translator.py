from deep_translator import GoogleTranslator

def translate_text(text, source_lang, target_lang):
    """
    Translates text using deep-translator (Google Translate under the hood).
    """
    # deep-translator uses base primary codes (e.g. 'ta' instead of 'ta-IN')
    src_code = 'auto' if source_lang == 'auto' else source_lang.split('-')[0]
    tgt_code = target_lang.split('-')[0]
    
    try:
        translator = GoogleTranslator(source=src_code, target=tgt_code)
        result = translator.translate(text)
        return result
    except Exception as e:
        print(f"Translation Error: {e}")
        return "Error occurred during translation."
