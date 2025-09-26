
# Language Translator & Detector App

import pycountry
from deep_translator import GoogleTranslator
import langid

def detect_language(text):
	"""Detect the language code of the input text using langid."""
	try:
		lang, _ = langid.classify(text)
		return lang
	except Exception as e:
		print(f"Error detecting language: {e}")
		return None

def translate_text(text, dest_langs, source_lang=None):
	"""Translate text to each language in dest_langs, skipping the source language."""
	translations = {}
	for lang in dest_langs:
		if lang == source_lang:
			translations[lang] = text  # No need to translate
			continue
		try:
			translated = GoogleTranslator(source=source_lang, target=lang).translate(text)
			translations[lang] = translated
		except Exception as e:
			translations[lang] = f"Error: {e}"
	return translations


def get_language_name(code):
	"""Get the full language name for a given language code using pycountry."""
	try:
		lang = pycountry.languages.get(alpha_2=code.lower())
		if lang:
			return lang.name
	except Exception:
		pass
	return 'Unknown'

def main():
	input_text = input("Enter text to translate: ").strip()
	if not input_text:
		print("No input provided.")
		return
	detected_lang = detect_language(input_text)
	if not detected_lang:
		print("Could not detect language.")
		return
	detected_lang_name = get_language_name(detected_lang)
	print(f"Detected language: {detected_lang} {detected_lang_name}")
	# List of language codes to translate to (e.g., Spanish, French, German, Chinese, Portuguese)
	target_languages = ['es', 'fr', 'de', 'zh-TW', 'pt', 'en']
	results = translate_text(input_text, target_languages, source_lang=detected_lang)
	for lang, translation in results.items():
		lang_name = get_language_name(lang)
		print(f"Translation: {lang} {lang_name} - {translation}")

if __name__ == "__main__":
	main()
