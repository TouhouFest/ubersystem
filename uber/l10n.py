from fluent.runtime import FluentLocalization, FluentResourceLoader
from itertools import chain
from markupsafe import Markup
from os import listdir
from typing import Any, ClassVar

from uber.config import c

__all__ = ['FluentGettext', 'FluentLazy', 'FormatLazy', 'L10n', 'MarkupLazy']


class FluentGettext:
    '''
    Wrapper that exposes a `gettext`-compatible API for Project Fluent.
    '''
    def __init__(self, fluent: FluentLocalization) -> None:
        self.__fluent = fluent

    def gettext(self, msg: str) -> str:
        return self.__fluent.format_value(msg.lower().replace(' ', '-'))


class L10n:
    __loader = FluentResourceLoader('uber/l10n/{locale}')
    __gettext: ClassVar[dict[str, FluentGettext]] = {}
    __plugin_dirs: ClassVar[list[str]] = []
    __translations: ClassVar[dict[str, FluentLocalization]] = {}

    @classmethod
    def load_l10ns(cls, plugin_dir: str) -> None:
        cls.__plugin_dirs.insert(0, f'{plugin_dir}/l10n')
        cls.__loader = FluentResourceLoader([
            f'{dir}/{{locale}}' for dir in cls.__plugin_dirs
        ])
        cls.__translations = {
            locale: FluentLocalization(
                [locale] +
                ([c.DEFAULT_LOCALE] if locale != c.DEFAULT_LOCALE else []),
                ['main.ftl'], cls.__loader
            )
            for locale in set(chain(*map(listdir, cls.__plugin_dirs)))
        }
        cls.__gettext = {
            key: FluentGettext(value)
            for key, value in cls.__translations.items()
        }

    @classmethod
    def gettext(cls, locale: str) -> FluentGettext:
        return cls.__gettext[locale]

    @classmethod
    def translation(cls, locale: str) -> FluentLocalization:
        return cls.__translations[locale]


class Lazy:
    '''
    Parent class of all lazy proxies.
    '''


class StrLazy(Lazy):
    '''
    Parent class of string-coercing lazy proxies.
    '''


class FluentLazy(StrLazy):
    '''
    Wrapper providing lazy lookups for Project Fluent translations.
    '''
    def __init__(self, key: str, args: dict | None = None) -> None:
        self.__key = key
        self.__args = args

    def __str__(self) -> str:
        return L10n.translation(c.DEFAULT_LOCALE).format_value(self.__key, {
            key: str(value) if isinstance(value, StrLazy) else value
            for key, value in self.__args.items()
        } if self.__args else self.__args)


class FormatLazy(StrLazy):
    '''
    Format a string lazily.
    '''
    def __init__(self, template: str, *args: Any):
        self.__template = template
        self.__args = args

    def __str__(self) -> str:
        return self.__template.format(*self.__args)


class MarkupLazy(Lazy):
    '''
    Expose raw text as Markup lazily.
    '''
    def __init__(self, msg: Any) -> None:
        self.__msg = msg

    def __html__(self) -> Markup:
        return Markup(self.__msg)
