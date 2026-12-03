# Localization
> Localization support is a work in progress.
**Right now, tokenized strings can be looked up in "English" only.**

Localization in Ubersystem is performed using `Project Fluent`.
Currently, certain strings in Jinja templates and field labels from WTForms-derived classes can be translated.

## Project Fluent vs. Other Localization Libraries
This section provides a rationale for why Project Fluent was selected for localization support.
This allows for developers to understand the needs that would need to be fulfilled in case another localization library is swapped in down the line.

By default, most Python tooling is built around the `gettext` family of the tools and exposes APIs for working with them.
However, `gettext` falls short on a few points:
1. Strings in the original language are treated as tokens, so any chances to those strings break localizations
2. Plural cases are hacked onto the original specification, and other matching cases (such as word splits) cannot be handled well
3. Plural lookups expect two plural forms to be provided in all cases through its API, which is irrelevant for languages without any plurals (such as the East Asian languages that TouhouFest targets)

Project Fluent addresses most of these shortcomings:
1. Tokens are distinct from strings to avoid breakage
2. Any parameters can be used for matching, to allow for word splits and other complex logic to move into the localization files
3. Plural lookups are provided via parameters

Thus, the localization API is built on top of Project Fluent, with wrappers to expose a `gettext`-friendly API to the tools that expect it.

## Making a Field Translatable
Field labels in a form can be made translatable by simply omitting the label.
This causes WTForms to call Python's `gettext` library to search for a translation for that field by taking the Python attribute name, replacing `_` with ` ` (space), and then uppercasing each word.
Ubersystem's localization code wraps this logic to be compatible with Project Fluent, lowercasing the token again and replacing ` ` with `-`.
For example, consider the following field definition:
```py
email_address = StringField()
```
Since no label is provided, WTForms will look for a translation with the `msgid` of "email-address".

## Writing Translations
Localizations are stored under the `l10n/` directory.
This directory consists of subdirectories matching the name of the locale (such as `en_US`) and a `main.ftl` file in each subdirectory.
These files can be edited according to the Project Fluent specification to map tokens to translations.
