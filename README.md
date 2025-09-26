# Translator App


This is a simple command-line application that detects the language of a given text and translates it into multiple target languages: Spanish, French, German, Chinese, and Portuguese.

## Features
- Detects the language of any input string using robust language detection (`langid`)
- Translates the input text into Spanish, French, German, Chinese, and Portuguese using `deep-translator`
- Displays both the language code and the full language name for detected and translated languages

## Requirements
- Python 3.7+
- See `requirements.txt` for dependencies and versions

## Installation
1. Clone this repository or download the source code.
2. (Recommended) Create and activate a virtual environment:
	```sh
	python3 -m venv venv
	source venv/bin/activate
	```
3. Install dependencies:
	```sh
	pip install -r requirements.txt
	```

## Usage

Run the application from the command line:
```sh
python string_translator.py
```
- Enter any text when prompted.
- The app will detect the language and print translations to Spanish, French, German, Chinese, and Portuguese.

## Example

```
Enter text to translate: Hello, how are you?
Detected language: en English
Translation: es Spanish - Hola, ¿cómo estás?
Translation: fr French - Bonjour, comment ça va ?
Translation: de German - Hallo, wie geht es dir?
Translation: zh-cn Chinese - 你好吗？
Translation: pt Portuguese - Olá, como você está?
```

## How it works
- The app uses `langid` to detect the language code of the input text.
- It uses `pycountry` to convert language codes to full language names.
- It uses `deep-translator` to translate the text into the target languages.

## Customization
- To translate to other languages, modify the `target_languages` list in `string_translator.py`.
	The default list is: `['es', 'fr', 'de', 'zh-cn', 'pt']`

## License
MIT
# translator-app