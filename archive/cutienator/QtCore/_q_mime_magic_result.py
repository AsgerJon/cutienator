"""
QMimeMagicResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmimeprovider_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMimeMagicResult to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QMimeMagicResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMimeMagicResult: a plain Python object standing in
  front of one C++ QMimeMagicResult.

  C++ hands a QMimeMagicResult around as a copy, so every C++
  QMimeMagicResult behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMimeMagicResult that has a ritual and that Python
  can call so far, 1 name in all: 'isValid'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QMimeMagicResult that Python
  can read are attributes, 2 in all: 'candidate', 'accuracy'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeMagicResult::~QMimeMagicResult()': the destructor: Python
    removes its C++ QMimeMagicResult by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMimeMagicResult is created at the first use, not by
    'QMimeMagicResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMimeMagicResult back gives a copy the ritual made
    for Python, in a new cute QMimeMagicResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeMagicResult'

  #  Qt's '~QMimeMagicResult()'. Naming it makes this a value class: Python
  #  owns every C++ QMimeMagicResult behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QMimeMagicResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMimeMagicResult, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  candidate = Field()
  accuracy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @candidate.GET
  def _getCandidate(self) -> str:
    """
    Reads Qt's data member 'QString QMimeMagicResult::candidate'.
    """
    #  reads the data member QString QMimeMagicResult::candidate
    return self.uglySide.call('ritual_get_16QMimeMagicResult9candidate')

  @accuracy.GET
  def _getAccuracy(self) -> int:
    """
    Reads Qt's data member 'int QMimeMagicResult::accuracy'.
    """
    #  reads the data member int QMimeMagicResult::accuracy
    return self.uglySide.call('ritual_get_16QMimeMagicResult8accuracy')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QMimeMagicResult::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicresult.html#isValid
    """
    #  bool QMimeMagicResult::isValid() const
    return self.uglySide.call('ritual_ZNK16QMimeMagicResult7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @candidate.SET
  def _setCandidate(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMimeMagicResult::candidate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('candidate', value, str)
    #  writes the data member QString QMimeMagicResult::candidate
    self.uglySide.call('ritual_set_16QMimeMagicResult9candidate', value)

  @accuracy.SET
  def _setAccuracy(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMimeMagicResult::accuracy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('accuracy', value, int)
    #  writes the data member int QMimeMagicResult::accuracy
    self.uglySide.call('ritual_set_16QMimeMagicResult8accuracy', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMimeMagicResult:
    """
    Gives a new QMimeMagicResult made by Qt's copy constructor: a C++
    QMimeMagicResult of its own, which Python owns, holding what this one
    holds.
    """
    return QMimeMagicResult(self)

  def __deepcopy__(self, memo: dict) -> QMimeMagicResult:
    """As '__copy__': C++ copies a QMimeMagicResult whole."""
    return QMimeMagicResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMimeMagicResult::QMimeMagicResult()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimemagicresult.html#QMimeMagicResult
    """
    #  QMimeMagicResult::QMimeMagicResult()
    self._noteCreation(QMimeMagicResult, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMimeMagicResultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMimeMagicResult) -> None:
    """
    Notes what was given, for Qt's 'QMimeMagicResult::QMimeMagicResult(const
    QMimeMagicResult &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimemagicresult.html#QMimeMagicResult

    Parameters
    ----------

    other : QMimeMagicResult
      Passed on as a value: Qt reads the C++ QMimeMagicResult, which stays
      Python's own.
    """
    #  QMimeMagicResult::QMimeMagicResult(const QMimeMagicResult &other)
    self._noteCreation(QMimeMagicResult, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMimeMagicResultC1ERKS_', self._valueOf(other),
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
