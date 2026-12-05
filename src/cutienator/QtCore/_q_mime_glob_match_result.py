"""
QMimeGlobMatchResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmimeglobpattern_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMimeGlobMatchResult to be private: it declares the class in a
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
from . import QStringList


class QMimeGlobMatchResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMimeGlobMatchResult: a plain Python object standing
  in front of one C++ QMimeGlobMatchResult.

  C++ hands a QMimeGlobMatchResult around as a copy, so every C++
  QMimeGlobMatchResult behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMimeGlobMatchResult that has a ritual and that
  Python can call so far, 1 name in all: 'addMatch'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QMimeGlobMatchResult that Python can read are attributes, 5 in all:
  'm_matchingMimeTypes', 'm_allMatchingMimeTypes', 'm_weight',
  'm_matchingPatternLength', 'm_knownSuffixLength'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeGlobMatchResult::~QMimeGlobMatchResult()': the destructor:
    Python removes its C++ QMimeGlobMatchResult by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QMimeGlobMatchResult is created at the first use, not by
    'QMimeGlobMatchResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMimeGlobMatchResult back gives a copy the ritual
    made for Python, in a new cute QMimeGlobMatchResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeGlobMatchResult'

  #  Qt's '~QMimeGlobMatchResult()'. Naming it makes this a value class:
  #  Python owns every C++ QMimeGlobMatchResult behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QMimeGlobMatchResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMimeGlobMatchResult, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_matchingMimeTypes = Field()
  m_allMatchingMimeTypes = Field()
  m_weight = Field()
  m_matchingPatternLength = Field()
  m_knownSuffixLength = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_matchingMimeTypes.GET
  def _getM_matchingMimeTypes(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QMimeGlobMatchResult::m_matchingMimeTypes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMimeGlobMatchResult. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QMimeGlobMatchResult::m_matchingMimeTypes
    address = self.uglySide.call(
        'ritual_get_20QMimeGlobMatchResult19m_matchingMimeTypes',
    )
    return QStringList._cuteInside(address, self)

  @m_allMatchingMimeTypes.GET
  def _getM_allMatchingMimeTypes(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QMimeGlobMatchResult::m_allMatchingMimeTypes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMimeGlobMatchResult. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QMimeGlobMatchResult::m_allMatchingMimeTypes
    address = self.uglySide.call(
        'ritual_get_20QMimeGlobMatchResult22m_allMatchingMimeTypes',
    )
    return QStringList._cuteInside(address, self)

  @m_weight.GET
  def _getM_weight(self) -> int:
    """
    Reads Qt's data member 'int QMimeGlobMatchResult::m_weight'.
    """
    #  reads the data member int QMimeGlobMatchResult::m_weight
    return self.uglySide.call('ritual_get_20QMimeGlobMatchResult8m_weight')

  @m_matchingPatternLength.GET
  def _getM_matchingPatternLength(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QMimeGlobMatchResult::m_matchingPatternLength'.
    """
    #  reads the data member qsizetype
    #      QMimeGlobMatchResult::m_matchingPatternLength
    return self.uglySide.call(
        'ritual_get_20QMimeGlobMatchResult23m_matchingPatternLength',
    )

  @m_knownSuffixLength.GET
  def _getM_knownSuffixLength(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QMimeGlobMatchResult::m_knownSuffixLength'.
    """
    #  reads the data member qsizetype
    #      QMimeGlobMatchResult::m_knownSuffixLength
    return self.uglySide.call(
        'ritual_get_20QMimeGlobMatchResult19m_knownSuffixLength',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_matchingMimeTypes.SET
  def _setM_matchingMimeTypes(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QMimeGlobMatchResult::m_matchingMimeTypes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_matchingMimeTypes', value, QStringList)
    #  writes the data member QStringList
    #      QMimeGlobMatchResult::m_matchingMimeTypes
    self.uglySide.call(
        'ritual_set_20QMimeGlobMatchResult19m_matchingMimeTypes',
        self._valueOf(value),
    )

  @m_allMatchingMimeTypes.SET
  def _setM_allMatchingMimeTypes(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QMimeGlobMatchResult::m_allMatchingMimeTypes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_allMatchingMimeTypes', value, QStringList)
    #  writes the data member QStringList
    #      QMimeGlobMatchResult::m_allMatchingMimeTypes
    self.uglySide.call(
        'ritual_set_20QMimeGlobMatchResult22m_allMatchingMimeTypes',
        self._valueOf(value),
    )

  @m_weight.SET
  def _setM_weight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMimeGlobMatchResult::m_weight'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_weight', value, int)
    #  writes the data member int QMimeGlobMatchResult::m_weight
    self.uglySide.call('ritual_set_20QMimeGlobMatchResult8m_weight', value)

  @m_matchingPatternLength.SET
  def _setM_matchingPatternLength(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QMimeGlobMatchResult::m_matchingPatternLength'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_matchingPatternLength', value, int)
    #  writes the data member qsizetype
    #      QMimeGlobMatchResult::m_matchingPatternLength
    self.uglySide.call(
        'ritual_set_20QMimeGlobMatchResult23m_matchingPatternLength', value,
    )

  @m_knownSuffixLength.SET
  def _setM_knownSuffixLength(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QMimeGlobMatchResult::m_knownSuffixLength'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_knownSuffixLength', value, int)
    #  writes the data member qsizetype
    #      QMimeGlobMatchResult::m_knownSuffixLength
    self.uglySide.call(
        'ritual_set_20QMimeGlobMatchResult19m_knownSuffixLength', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMimeGlobMatchResult:
    """
    Gives a new QMimeGlobMatchResult made by Qt's copy constructor: a C++
    QMimeGlobMatchResult of its own, which Python owns, holding what this one
    holds.
    """
    return QMimeGlobMatchResult(self)

  def __deepcopy__(self, memo: dict) -> QMimeGlobMatchResult:
    """As '__copy__': C++ copies a QMimeGlobMatchResult whole."""
    return QMimeGlobMatchResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMimeGlobMatchResult::QMimeGlobMatchResult()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeglobmatchresult.html#QMimeGlobMatchResult
    """
    #  QMimeGlobMatchResult::QMimeGlobMatchResult()
    self._noteCreation(QMimeGlobMatchResult, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QMimeGlobMatchResultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMimeGlobMatchResult) -> None:
    """
    Notes what was given, for Qt's
    'QMimeGlobMatchResult::QMimeGlobMatchResult(const QMimeGlobMatchResult
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeglobmatchresult.html#QMimeGlobMatchResult

    Parameters
    ----------

    other : QMimeGlobMatchResult
      Passed on as a value: Qt reads the C++ QMimeGlobMatchResult, which
      stays Python's own.
    """
    #  QMimeGlobMatchResult::QMimeGlobMatchResult(const QMimeGlobMatchResult
    #      &other)
    self._noteCreation(QMimeGlobMatchResult, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QMimeGlobMatchResultC1ERKS_',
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

  @overload(str, int, str)
  @overload(str, int, str, int)
  def addMatch(
      self,
      mimeType: str,
      weight: int,
      pattern: str,
      knownSuffixLength: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QMimeGlobMatchResult::addMatch(const QString &mimeType,
    int weight, const QString &pattern, qsizetype knownSuffixLength)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimeglobmatchresult.html#addMatch

    Parameters
    ----------

    mimeType : str
      Passed on as it is: a QString is made of it for the call.

    weight : int
      Passed on as it is.

    pattern : str
      Passed on as it is: a QString is made of it for the call.

    knownSuffixLength : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QMimeGlobMatchResult::addMatch(const QString &mimeType, int
    #      weight, const QString &pattern, qsizetype knownSuffixLength)
    self.uglySide.call(
        'ritual_ZN20QMimeGlobMatchResult8addMatchERK7QStringiS2_x',
        mimeType, weight, pattern, knownSuffixLength,
    )
