"""
QtFontFallbacksCacheKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QtFontFallbacksCacheKey to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QFont


class QtFontFallbacksCacheKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtFontFallbacksCacheKey: a plain Python object
  standing in front of one C++ QtFontFallbacksCacheKey.

  C++ hands a QtFontFallbacksCacheKey around as a copy, so every C++
  QtFontFallbacksCacheKey behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtFontFallbacksCacheKey yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QtFontFallbacksCacheKey that Python can read are attributes, 4 in all:
  'family', 'style', 'styleHint', 'script'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtFontFallbacksCacheKey::~QtFontFallbacksCacheKey()': the
    destructor: Python removes its C++ QtFontFallbacksCacheKey by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QtFontFallbacksCacheKey is created at the first use, not by
    'QtFontFallbacksCacheKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtFontFallbacksCacheKey back gives a copy the ritual
    made for Python, in a new cute QtFontFallbacksCacheKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtFontFallbacksCacheKey'

  #  Qt's '~QtFontFallbacksCacheKey()'. Naming it makes this a value class:
  #  Python owns every C++ QtFontFallbacksCacheKey behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QtFontFallbacksCacheKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtFontFallbacksCacheKey, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  family = Field()
  style = Field()
  styleHint = Field()
  script = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @family.GET
  def _getFamily(self) -> str:
    """
    Reads Qt's data member 'QString QtFontFallbacksCacheKey::family'.
    """
    #  reads the data member QString QtFontFallbacksCacheKey::family
    return self.uglySide.call('ritual_get_23QtFontFallbacksCacheKey6family')

  @style.GET
  def _getStyle(self) -> QFont.Style:
    """
    Reads Qt's data member 'QFont::Style QtFontFallbacksCacheKey::style'.
    """
    #  reads the data member QFont::Style QtFontFallbacksCacheKey::style
    return QFont.Style(self.uglySide.call(
        'ritual_get_23QtFontFallbacksCacheKey5style',
    ))

  @styleHint.GET
  def _getStyleHint(self) -> QFont.StyleHint:
    """
    Reads Qt's data member 'QFont::StyleHint
    QtFontFallbacksCacheKey::styleHint'.
    """
    #  reads the data member QFont::StyleHint
    #      QtFontFallbacksCacheKey::styleHint
    return QFont.StyleHint(self.uglySide.call(
        'ritual_get_23QtFontFallbacksCacheKey9styleHint',
    ))

  @script.GET
  def _getScript(self) -> int:
    """
    Reads Qt's data member 'int QtFontFallbacksCacheKey::script'.
    """
    #  reads the data member int QtFontFallbacksCacheKey::script
    return self.uglySide.call('ritual_get_23QtFontFallbacksCacheKey6script')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @family.SET
  def _setFamily(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QtFontFallbacksCacheKey::family'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('family', value, str)
    #  writes the data member QString QtFontFallbacksCacheKey::family
    self.uglySide.call('ritual_set_23QtFontFallbacksCacheKey6family', value)

  @style.SET
  def _setStyle(self, value: QFont.Style) -> None:
    """
    Writes Qt's data member 'QFont::Style QtFontFallbacksCacheKey::style'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QFont.Style):
      raise TypeException('style', value, QFont.Style)
    #  writes the data member QFont::Style QtFontFallbacksCacheKey::style
    self.uglySide.call(
        'ritual_set_23QtFontFallbacksCacheKey5style', value.value,
    )

  @styleHint.SET
  def _setStyleHint(self, value: QFont.StyleHint) -> None:
    """
    Writes Qt's data member 'QFont::StyleHint
    QtFontFallbacksCacheKey::styleHint'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QFont.StyleHint):
      raise TypeException('styleHint', value, QFont.StyleHint)
    #  writes the data member QFont::StyleHint
    #      QtFontFallbacksCacheKey::styleHint
    self.uglySide.call(
        'ritual_set_23QtFontFallbacksCacheKey9styleHint', value.value,
    )

  @script.SET
  def _setScript(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtFontFallbacksCacheKey::script'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('script', value, int)
    #  writes the data member int QtFontFallbacksCacheKey::script
    self.uglySide.call('ritual_set_23QtFontFallbacksCacheKey6script', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QtFontFallbacksCacheKey:
    """
    Gives a new QtFontFallbacksCacheKey made by Qt's copy constructor: a C++
    QtFontFallbacksCacheKey of its own, which Python owns, holding what this
    one holds.
    """
    return QtFontFallbacksCacheKey(self)

  def __deepcopy__(self, memo: dict) -> QtFontFallbacksCacheKey:
    """As '__copy__': C++ copies a QtFontFallbacksCacheKey whole."""
    return QtFontFallbacksCacheKey(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtFontFallbacksCacheKey::QtFontFallbacksCacheKey()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtfontfallbackscachekey.html
    """
    #  QtFontFallbacksCacheKey::QtFontFallbacksCacheKey()
    self._noteCreation(QtFontFallbacksCacheKey, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QtFontFallbacksCacheKeyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QtFontFallbacksCacheKey) -> None:
    """
    Notes what was given, for Qt's
    'QtFontFallbacksCacheKey::QtFontFallbacksCacheKey(const
    QtFontFallbacksCacheKey &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtfontfallbackscachekey.html

    Parameters
    ----------

    other : QtFontFallbacksCacheKey
      Passed on as a value: Qt reads the C++ QtFontFallbacksCacheKey, which
      stays Python's own.
    """
    #  QtFontFallbacksCacheKey::QtFontFallbacksCacheKey(const
    #      QtFontFallbacksCacheKey &other)
    self._noteCreation(QtFontFallbacksCacheKey, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QtFontFallbacksCacheKeyC1ERKS_',
        self._valueOf(other),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
