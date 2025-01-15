
""" Internationalization and localization support for the game. """

import os
import gettext

# Global variable to store the current translation function
_ = None

# List of supported languages
LANGUAGES = ['en', 'fr']

def setup_translations(language: str = 'en'):
    """
    Set up the translations for the given language.

    This function configures the gettext translation domain and binds it to the
    specified language. It updates the global translation function `_`.

    :param language: The language code to use for translations (default: 'en').
    :type language: str

    :return: None
    """
    assert type(language) == str, "The language must be a string"
    assert language in LANGUAGES, "Unsupported language"
    global _
    os.environ['LANGUAGE'] = language
    gettext.textdomain('scrabble')
    gettext.bindtextdomain('scrabble', 'scrabble/locales')
    _ = gettext.gettext

def change_language(language:str):
    """
    Change the current language for translations.

    This function updates the translation settings to the specified language and
    reconfigures the global translation function `_`.

    :param language: The language code to use for translations.
    :type language: str

    :return: None
    """
    assert type(language) == str, "The language must be a string"
    setup_translations(language)

# Default setup for English
setup_translations()
