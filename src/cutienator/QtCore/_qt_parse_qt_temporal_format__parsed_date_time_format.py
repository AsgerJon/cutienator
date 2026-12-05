"""
QtParseQtTemporalFormat::ParsedDateTimeFormat binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qtparseqttemporalformat_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QtParseQtTemporalFormat::ParsedDateTimeFormat to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QList, QtParseCommon


class ParsedDateTimeFormat(QtParseCommon.ParsedText):
  """
  The cute side of Qt's QtParseQtTemporalFormat::ParsedDateTimeFormat: a
  plain Python object standing in front of one C++
  QtParseQtTemporalFormat::ParsedDateTimeFormat.

  It is built on the cute 'QtParseCommon::ParsedText', as Qt's
  QtParseQtTemporalFormat::ParsedDateTimeFormat is built on Qt's
  QtParseCommon::ParsedText, and has everything that class has.

  C++ hands a QtParseQtTemporalFormat::ParsedDateTimeFormat around as a copy,
  so every C++ QtParseQtTemporalFormat::ParsedDateTimeFormat behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtParseQtTemporalFormat::ParsedDateTimeFormat yet. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QtParseQtTemporalFormat::ParsedDateTimeFormat that Python can read are
  attributes, 1 in all: 'fields'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QtParseQtTemporalFormat::ParsedDateTimeFormat::~ParsedDateTimeFormat()':
    the destructor: Python removes its C++
    QtParseQtTemporalFormat::ParsedDateTimeFormat by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QtParseQtTemporalFormat::ParsedDateTimeFormat is created at the
    first use, not by 'QtParseQtTemporalFormat::ParsedDateTimeFormat(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtParseQtTemporalFormat::ParsedDateTimeFormat back
    gives a copy the ritual made for Python, in a new cute
    QtParseQtTemporalFormat::ParsedDateTimeFormat.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtParseQtTemporalFormat::ParsedDateTimeFormat'

  #  Qt's '~QtParseQtTemporalFormat::ParsedDateTimeFormat()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtParseQtTemporalFormat::ParsedDateTimeFormat behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN23QtParseQtTemporalFormat20ParsedDateTimeFormatD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtParseQtTemporalFormat::ParsedDateTimeFormat,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  fields = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fields.GET
  def _getFields(self) -> QList[QtTemporalPattern.TemporalField]:
    """
    Reads Qt's data member 'QList<QtTemporalPattern::TemporalField>
    QtParseQtTemporalFormat::ParsedDateTimeFormat::fields' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QtParseQtTemporalFormat::ParsedDateTimeFormat. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QtTemporalPattern::TemporalField>
    #      QtParseQtTemporalFormat::ParsedDateTimeFormat::fields
    address = self.uglySide.call(
        'ritual_get_23QtParseQtTemporalFormat20ParsedDateTimeFormat6fields',
    )
    return QList[QtTemporalPattern.TemporalField]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fields.SET
  def _setFields(
      self,
      value: QList[QtTemporalPattern.TemporalField],
  ) -> None:
    """
    Writes Qt's data member 'QList<QtTemporalPattern::TemporalField>
    QtParseQtTemporalFormat::ParsedDateTimeFormat::fields'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QtTemporalPattern.TemporalField](value)
    if not isinstance(value, QList[QtTemporalPattern.TemporalField]):
      raise TypeException(
          'fields', value, QList[QtTemporalPattern.TemporalField])
    #  writes the data member QList<QtTemporalPattern::TemporalField>
    #      QtParseQtTemporalFormat::ParsedDateTimeFormat::fields
    self.uglySide.call(
        'ritual_set_23QtParseQtTemporalFormat20ParsedDateTimeFormat6fields',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ParsedDateTimeFormat:
    """
    Gives a new QtParseQtTemporalFormat::ParsedDateTimeFormat made by Qt's
    copy constructor: a C++ QtParseQtTemporalFormat::ParsedDateTimeFormat of
    its own, which Python owns, holding what this one holds.
    """
    return ParsedDateTimeFormat(self)

  def __deepcopy__(self, memo: dict) -> ParsedDateTimeFormat:
    """As '__copy__': C++ copies a QtParseQtTemporalFormat::ParsedDateTimeFormat whole."""
    return ParsedDateTimeFormat(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtParseQtTemporalFormat::ParsedDateTimeFormat::ParsedDateTimeFormat()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparseqttemporalformat-parseddatetimeformat.html
    """
    #  QtParseQtTemporalFormat::ParsedDateTimeFormat::ParsedDateTimeFormat()
    self._noteCreation(ParsedDateTimeFormat, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN23QtParseQtTemporalFormat20ParsedDateTimeFormatC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ParsedDateTimeFormat) -> None:
    """
    Notes what was given, for Qt's
    'QtParseQtTemporalFormat::ParsedDateTimeFormat::ParsedDateTimeFormat(
    const QtParseQtTemporalFormat::ParsedDateTimeFormat &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparseqttemporalformat-parseddatetimeformat.html

    Parameters
    ----------

    other : ParsedDateTimeFormat
      Passed on as a value: Qt reads the C++
      QtParseQtTemporalFormat::ParsedDateTimeFormat, which stays Python's
      own.
    """
    #  QtParseQtTemporalFormat::ParsedDateTimeFormat::
    #      ParsedDateTimeFormat(const
    #      QtParseQtTemporalFormat::ParsedDateTimeFormat &other)
    self._noteCreation(ParsedDateTimeFormat, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN23QtParseQtTemporalFormat20ParsedDateTimeFormatC1ERKS0_',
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
