
""" Internationalization and localization support for the game. """

import os
import gettext

# Global variable to store the current translation function
_ = None

# List of supported languages
LANGUAGES = ['en', 'fr', 'es']


def change_language(language: str = 'en'):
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
    FILE_DIR = os.path.dirname(os.path.abspath(__file__))
    LOCALES_DIR = os.path.join(os.path.dirname(FILE_DIR), 'locales')
    gettext.bindtextdomain('scrabble', LOCALES_DIR)
    _ = gettext.gettext


# Default setup for English
if _ is None:
    change_language()
