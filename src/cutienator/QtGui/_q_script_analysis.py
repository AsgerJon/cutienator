"""
QScriptAnalysis binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QScriptAnalysis to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QChar


class QScriptAnalysis(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScriptAnalysis: a plain Python object standing in
  front of one C++ QScriptAnalysis.

  C++ hands a QScriptAnalysis around as a copy, so every C++ QScriptAnalysis
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QScriptAnalysis that has a ritual and that Python
  can call so far, 1 name in all: '__eq__'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QScriptAnalysis that Python
  can read are attributes, 5 in all: 'script', 'flags', 'bidiFlags',
  'bidiLevel', 'bidiDirection'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScriptAnalysis::~QScriptAnalysis()': the destructor: Python
    removes its C++ QScriptAnalysis by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScriptAnalysis is created at the first use, not by
    'QScriptAnalysis(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScriptAnalysis back gives a copy the ritual made for
    Python, in a new cute QScriptAnalysis.
  """

  #  The enums Qt writes inside QScriptAnalysis, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class BidiFlags(CuteNum):
    """
    The enum 'QScriptAnalysis::BidiFlags' of Qt, with the 4 names Qt gives in
    it.
    """

    BidiBN = Kee[int](1)
    BidiMaybeResetToParagraphLevel = Kee[int](2)
    BidiResetToParagraphLevel = Kee[int](4)
    BidiMirrored = Kee[int](8)

  class Flags(CuteNum):
    """
    The enum 'QScriptAnalysis::Flags' of Qt, with the 11 names Qt gives in
    it.
    """

    NULL = Kee[int](0)
    Lowercase = Kee[int](1)
    Uppercase = Kee[int](2)
    SmallCaps = Kee[int](3)
    LineOrParagraphSeparator = Kee[int](4)
    Space = Kee[int](5)
    SpaceTabOrObject = Kee[int](5)
    Nbsp = Kee[int](6)
    Tab = Kee[int](7)
    TabOrObject = Kee[int](7)
    Object = Kee[int](8)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScriptAnalysis'

  #  Qt's '~QScriptAnalysis()'. Naming it makes this a value class: Python
  #  owns every C++ QScriptAnalysis behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QScriptAnalysisD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScriptAnalysis, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  script = Field()
  flags = Field()
  bidiFlags = Field()
  bidiLevel = Field()
  bidiDirection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @script.GET
  def _getScript(self) -> int:
    """
    Reads Qt's data member 'unsigned short QScriptAnalysis::script'.
    """
    #  reads the data member unsigned short QScriptAnalysis::script
    return self.uglySide.call('ritual_get_15QScriptAnalysis6script')

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'unsigned short QScriptAnalysis::flags'.
    """
    #  reads the data member unsigned short QScriptAnalysis::flags
    return self.uglySide.call('ritual_get_15QScriptAnalysis5flags')

  @bidiFlags.GET
  def _getBidiFlags(self) -> int:
    """
    Reads Qt's data member 'unsigned short QScriptAnalysis::bidiFlags'.
    """
    #  reads the data member unsigned short QScriptAnalysis::bidiFlags
    return self.uglySide.call('ritual_get_15QScriptAnalysis9bidiFlags')

  @bidiLevel.GET
  def _getBidiLevel(self) -> int:
    """
    Reads Qt's data member 'unsigned short QScriptAnalysis::bidiLevel'.
    """
    #  reads the data member unsigned short QScriptAnalysis::bidiLevel
    return self.uglySide.call('ritual_get_15QScriptAnalysis9bidiLevel')

  @bidiDirection.GET
  def _getBidiDirection(self) -> QChar.Direction:
    """
    Reads Qt's data member 'QChar::Direction QScriptAnalysis::bidiDirection'.
    """
    #  reads the data member QChar::Direction QScriptAnalysis::bidiDirection
    return QChar.Direction(self.uglySide.call(
        'ritual_get_15QScriptAnalysis13bidiDirection',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @script.SET
  def _setScript(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned short QScriptAnalysis::script'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('script', value, int)
    #  writes the data member unsigned short QScriptAnalysis::script
    self.uglySide.call('ritual_set_15QScriptAnalysis6script', value)

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned short QScriptAnalysis::flags'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member unsigned short QScriptAnalysis::flags
    self.uglySide.call('ritual_set_15QScriptAnalysis5flags', value)

  @bidiFlags.SET
  def _setBidiFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned short QScriptAnalysis::bidiFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bidiFlags', value, int)
    #  writes the data member unsigned short QScriptAnalysis::bidiFlags
    self.uglySide.call('ritual_set_15QScriptAnalysis9bidiFlags', value)

  @bidiLevel.SET
  def _setBidiLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned short QScriptAnalysis::bidiLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bidiLevel', value, int)
    #  writes the data member unsigned short QScriptAnalysis::bidiLevel
    self.uglySide.call('ritual_set_15QScriptAnalysis9bidiLevel', value)

  @bidiDirection.SET
  def _setBidiDirection(self, value: QChar.Direction) -> None:
    """
    Writes Qt's data member 'QChar::Direction
    QScriptAnalysis::bidiDirection'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QChar.Direction):
      raise TypeException('bidiDirection', value, QChar.Direction)
    #  writes the data member QChar::Direction QScriptAnalysis::bidiDirection
    self.uglySide.call(
        'ritual_set_15QScriptAnalysis13bidiDirection', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScriptAnalysis:
    """
    Gives a new QScriptAnalysis made by Qt's copy constructor: a C++
    QScriptAnalysis of its own, which Python owns, holding what this one
    holds.
    """
    return QScriptAnalysis(self)

  def __deepcopy__(self, memo: dict) -> QScriptAnalysis:
    """As '__copy__': C++ copies a QScriptAnalysis whole."""
    return QScriptAnalysis(self)

  @overload(THIS)
  def __eq__(self, other: QScriptAnalysis) -> bool:
    """
    Calls Qt's 'bool QScriptAnalysis::operator==(const QScriptAnalysis
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qscriptanalysis.html#operator==

    Parameters
    ----------

    other : QScriptAnalysis
      Passed on as a value: Qt reads the C++ QScriptAnalysis, which stays
      Python's own.
    """
    #  bool QScriptAnalysis::operator==(const QScriptAnalysis &other) const
    return self.uglySide.call(
        'ritual_ZNK15QScriptAnalysiseqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QScriptAnalysis::QScriptAnalysis()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscriptanalysis.html#QScriptAnalysis
    """
    #  QScriptAnalysis::QScriptAnalysis()
    self._noteCreation(QScriptAnalysis, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QScriptAnalysisC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QScriptAnalysis) -> None:
    """
    Notes what was given, for Qt's 'QScriptAnalysis::QScriptAnalysis(const
    QScriptAnalysis &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscriptanalysis.html#QScriptAnalysis

    Parameters
    ----------

    other : QScriptAnalysis
      Passed on as a value: Qt reads the C++ QScriptAnalysis, which stays
      Python's own.
    """
    #  QScriptAnalysis::QScriptAnalysis(const QScriptAnalysis &other)
    self._noteCreation(QScriptAnalysis, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QScriptAnalysisC1ERKS_', self._valueOf(other),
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
