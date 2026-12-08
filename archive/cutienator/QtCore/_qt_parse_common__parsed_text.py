"""
QtParseCommon::ParsedText binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qtparsecommon_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QtParseCommon::ParsedText to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ParsedText(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtParseCommon::ParsedText: a plain Python object
  standing in front of one C++ QtParseCommon::ParsedText.

  C++ hands a QtParseCommon::ParsedText around as a copy, so every C++
  QtParseCommon::ParsedText behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtParseCommon::ParsedText that has a ritual and that
  Python can call so far, 4 names in all: '__bool__', 'isEmpty', 'size',
  'used'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QtParseCommon::ParsedText that Python can read are
  attributes, 2 in all: 'startIndex', 'endIndex'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtParseCommon::ParsedText::~ParsedText()': the destructor: Python
    removes its C++ QtParseCommon::ParsedText by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QtParseCommon::ParsedText is created at the first use, not by
    'QtParseCommon::ParsedText(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtParseCommon::ParsedText back gives a copy the
    ritual made for Python, in a new cute QtParseCommon::ParsedText.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtParseCommon::ParsedText'

  #  Qt's '~QtParseCommon::ParsedText()'. Naming it makes this a value class:
  #  Python owns every C++ QtParseCommon::ParsedText behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QtParseCommon10ParsedTextD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtParseCommon::ParsedText, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  startIndex = Field()
  endIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startIndex.GET
  def _getStartIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype QtParseCommon::ParsedText::startIndex'.
    """
    #  reads the data member qsizetype QtParseCommon::ParsedText::startIndex
    return self.uglySide.call(
        'ritual_get_13QtParseCommon10ParsedText10startIndex',
    )

  @endIndex.GET
  def _getEndIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype QtParseCommon::ParsedText::endIndex'.
    """
    #  reads the data member qsizetype QtParseCommon::ParsedText::endIndex
    return self.uglySide.call(
        'ritual_get_13QtParseCommon10ParsedText8endIndex',
    )

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QtParseCommon::ParsedText::isEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparsecommon-parsedtext.html#isEmpty
    """
    #  bool QtParseCommon::ParsedText::isEmpty() const
    return self.uglySide.call(
        'ritual_ZNK13QtParseCommon10ParsedText7isEmptyEv',
    )

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QtParseCommon::ParsedText::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtparsecommon-parsedtext.html#size
    """
    #  qsizetype QtParseCommon::ParsedText::size() const
    return self.uglySide.call('ritual_ZNK13QtParseCommon10ParsedText4sizeEv')

  @overload(str)
  def used(self, text: str) -> str:
    """
    Calls Qt's 'QStringView QtParseCommon::ParsedText::used(QStringView text)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtparsecommon-parsedtext.html#used

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QtParseCommon::ParsedText::used(QStringView text) const
    return self.uglySide.call(
        'ritual_ZNK13QtParseCommon10ParsedText4usedE11QStringView', text,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startIndex.SET
  def _setStartIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QtParseCommon::ParsedText::startIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('startIndex', value, int)
    #  writes the data member qsizetype QtParseCommon::ParsedText::startIndex
    self.uglySide.call(
        'ritual_set_13QtParseCommon10ParsedText10startIndex', value,
    )

  @endIndex.SET
  def _setEndIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QtParseCommon::ParsedText::endIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('endIndex', value, int)
    #  writes the data member qsizetype QtParseCommon::ParsedText::endIndex
    self.uglySide.call(
        'ritual_set_13QtParseCommon10ParsedText8endIndex', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ParsedText:
    """
    Gives a new QtParseCommon::ParsedText made by Qt's copy constructor: a
    C++ QtParseCommon::ParsedText of its own, which Python owns, holding what
    this one holds.
    """
    return ParsedText(self)

  def __deepcopy__(self, memo: dict) -> ParsedText:
    """As '__copy__': C++ copies a QtParseCommon::ParsedText whole."""
    return ParsedText(self)

  def __bool__(self) -> bool:
    """
    Calls Qt's 'bool QtParseCommon::ParsedText::operator bool() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparsecommon-parsedtext.html#operator bool
    """
    #  bool QtParseCommon::ParsedText::operator bool() const
    return self.uglySide.call('ritual_ZNK13QtParseCommon10ParsedTextcvbEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtParseCommon::ParsedText::ParsedText()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparsecommon-parsedtext.html#ParsedText
    """
    #  QtParseCommon::ParsedText::ParsedText()
    self._noteCreation(ParsedText, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QtParseCommon10ParsedTextC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ParsedText) -> None:
    """
    Notes what was given, for Qt's
    'QtParseCommon::ParsedText::ParsedText(const QtParseCommon::ParsedText
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparsecommon-parsedtext.html#ParsedText

    Parameters
    ----------

    other : ParsedText
      Passed on as a value: Qt reads the C++ QtParseCommon::ParsedText, which
      stays Python's own.
    """
    #  QtParseCommon::ParsedText::ParsedText(const QtParseCommon::ParsedText
    #      &other)
    self._noteCreation(ParsedText, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QtParseCommon10ParsedTextC1ERKS0_',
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
