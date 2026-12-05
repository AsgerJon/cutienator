"""
QMimeGlobPattern binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmimeglobpattern_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMimeGlobPattern to be private: it declares the class in a header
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
from . import Qt


class QMimeGlobPattern(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMimeGlobPattern: a plain Python object standing in
  front of one C++ QMimeGlobPattern.

  C++ hands a QMimeGlobPattern around as a copy, so every C++
  QMimeGlobPattern behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMimeGlobPattern that has a ritual and that Python
  can call so far, 7 names in all: 'swap', 'matchFileName', 'pattern',
  'weight', 'mimeType', 'isCaseSensitive', 'detectPatternType'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QMimeGlobPattern that Python can read are attributes, 5 in all:
  'm_pattern', 'm_mimeType', 'm_weight', 'm_caseSensitivity',
  'm_patternType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeGlobPattern::~QMimeGlobPattern()': the destructor: Python
    removes its C++ QMimeGlobPattern by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMimeGlobPattern is created at the first use, not by
    'QMimeGlobPattern(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMimeGlobPattern back gives a copy the ritual made
    for Python, in a new cute QMimeGlobPattern.
  """

  #  The enums Qt writes inside QMimeGlobPattern, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class PatternType(CuteNum):
    """
    The enum 'QMimeGlobPattern::PatternType' of Qt, with the 6 names Qt gives
    in it.
    """

    SuffixPattern = Kee[int](0)
    PrefixPattern = Kee[int](1)
    LiteralPattern = Kee[int](2)
    VdrPattern = Kee[int](3)
    AnimPattern = Kee[int](4)
    OtherPattern = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeGlobPattern'

  #  Qt's '~QMimeGlobPattern()'. Naming it makes this a value class: Python
  #  owns every C++ QMimeGlobPattern behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QMimeGlobPatternD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMimeGlobPattern, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_pattern = Field()
  m_mimeType = Field()
  m_weight = Field()
  m_caseSensitivity = Field()
  m_patternType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pattern.GET
  def _getM_pattern(self) -> str:
    """
    Reads Qt's data member 'QString QMimeGlobPattern::m_pattern'.
    """
    #  reads the data member QString QMimeGlobPattern::m_pattern
    return self.uglySide.call('ritual_get_16QMimeGlobPattern9m_pattern')

  @m_mimeType.GET
  def _getM_mimeType(self) -> str:
    """
    Reads Qt's data member 'QString QMimeGlobPattern::m_mimeType'.
    """
    #  reads the data member QString QMimeGlobPattern::m_mimeType
    return self.uglySide.call('ritual_get_16QMimeGlobPattern10m_mimeType')

  @m_weight.GET
  def _getM_weight(self) -> int:
    """
    Reads Qt's data member 'int QMimeGlobPattern::m_weight'.
    """
    #  reads the data member int QMimeGlobPattern::m_weight
    return self.uglySide.call('ritual_get_16QMimeGlobPattern8m_weight')

  @m_caseSensitivity.GET
  def _getM_caseSensitivity(self) -> Qt.CaseSensitivity:
    """
    Reads Qt's data member 'Qt::CaseSensitivity
    QMimeGlobPattern::m_caseSensitivity'.
    """
    #  reads the data member Qt::CaseSensitivity
    #      QMimeGlobPattern::m_caseSensitivity
    return Qt.CaseSensitivity(self.uglySide.call(
        'ritual_get_16QMimeGlobPattern17m_caseSensitivity',
    ))

  @m_patternType.GET
  def _getM_patternType(self) -> PatternType:
    """
    Reads Qt's data member 'QMimeGlobPattern::PatternType
    QMimeGlobPattern::m_patternType'.
    """
    #  reads the data member PatternType QMimeGlobPattern::m_patternType
    return QMimeGlobPattern.PatternType(self.uglySide.call(
        'ritual_get_16QMimeGlobPattern13m_patternType',
    ))

  @overload(str)
  def matchFileName(self, fileName: str) -> bool:
    """
    Calls Qt's 'bool QMimeGlobPattern::matchFileName(const QString &fileName)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeglobpattern.html#matchFileName

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QMimeGlobPattern::matchFileName(const QString &fileName) const
    return self.uglySide.call(
        'ritual_ZNK16QMimeGlobPattern13matchFileNameERK7QString', fileName,
    )

  def pattern(self) -> str:
    """
    Calls Qt's 'const QString &QMimeGlobPattern::pattern() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimeglobpattern.html#pattern

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &QMimeGlobPattern::pattern() const
    return self.uglySide.call('ritual_ZNK16QMimeGlobPattern7patternEv')

  def weight(self) -> int:
    """
    Calls Qt's 'unsigned int QMimeGlobPattern::weight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimeglobpattern.html#weight
    """
    #  unsigned int QMimeGlobPattern::weight() const
    return self.uglySide.call('ritual_ZNK16QMimeGlobPattern6weightEv')

  def mimeType(self) -> str:
    """
    Calls Qt's 'const QString &QMimeGlobPattern::mimeType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimeglobpattern.html#mimeType

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &QMimeGlobPattern::mimeType() const
    return self.uglySide.call('ritual_ZNK16QMimeGlobPattern8mimeTypeEv')

  def isCaseSensitive(self) -> bool:
    """
    Calls Qt's 'bool QMimeGlobPattern::isCaseSensitive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeglobpattern.html#isCaseSensitive
    """
    #  bool QMimeGlobPattern::isCaseSensitive() const
    return self.uglySide.call(
        'ritual_ZNK16QMimeGlobPattern15isCaseSensitiveEv',
    )

  @overload(str)
  def detectPatternType(self, pattern: str) -> PatternType:
    """
    Calls Qt's 'PatternType QMimeGlobPattern::detectPatternType(QStringView
    pattern) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeglobpattern.html#detectPatternType

    Parameters
    ----------

    pattern : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    PatternType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'PatternType(number)'
      gives.
    """
    #  PatternType QMimeGlobPattern::detectPatternType(QStringView pattern)
    #      const
    return QMimeGlobPattern.PatternType(self.uglySide.call(
        'ritual_ZNK16QMimeGlobPattern17detectPatternTypeE11QStringView',
        pattern,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pattern.SET
  def _setM_pattern(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMimeGlobPattern::m_pattern'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_pattern', value, str)
    #  writes the data member QString QMimeGlobPattern::m_pattern
    self.uglySide.call('ritual_set_16QMimeGlobPattern9m_pattern', value)

  @m_mimeType.SET
  def _setM_mimeType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMimeGlobPattern::m_mimeType'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_mimeType', value, str)
    #  writes the data member QString QMimeGlobPattern::m_mimeType
    self.uglySide.call('ritual_set_16QMimeGlobPattern10m_mimeType', value)

  @m_weight.SET
  def _setM_weight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMimeGlobPattern::m_weight'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_weight', value, int)
    #  writes the data member int QMimeGlobPattern::m_weight
    self.uglySide.call('ritual_set_16QMimeGlobPattern8m_weight', value)

  @m_caseSensitivity.SET
  def _setM_caseSensitivity(self, value: Qt.CaseSensitivity) -> None:
    """
    Writes Qt's data member 'Qt::CaseSensitivity
    QMimeGlobPattern::m_caseSensitivity'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.CaseSensitivity):
      raise TypeException('m_caseSensitivity', value, Qt.CaseSensitivity)
    #  writes the data member Qt::CaseSensitivity
    #      QMimeGlobPattern::m_caseSensitivity
    self.uglySide.call(
        'ritual_set_16QMimeGlobPattern17m_caseSensitivity', value.value,
    )

  @m_patternType.SET
  def _setM_patternType(self, value: PatternType) -> None:
    """
    Writes Qt's data member 'QMimeGlobPattern::PatternType
    QMimeGlobPattern::m_patternType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMimeGlobPattern.PatternType):
      raise TypeException(
          'm_patternType', value, QMimeGlobPattern.PatternType)
    #  writes the data member PatternType QMimeGlobPattern::m_patternType
    self.uglySide.call(
        'ritual_set_16QMimeGlobPattern13m_patternType', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMimeGlobPattern:
    """
    Gives a new QMimeGlobPattern made by Qt's copy constructor: a C++
    QMimeGlobPattern of its own, which Python owns, holding what this one
    holds.
    """
    return QMimeGlobPattern(self)

  def __deepcopy__(self, memo: dict) -> QMimeGlobPattern:
    """As '__copy__': C++ copies a QMimeGlobPattern whole."""
    return QMimeGlobPattern(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, str, int)
  @overload(str, str, int, Qt.CaseSensitivity)
  def __init__(
      self,
      thePattern: str,
      theMimeType: str,
      theWeight: int,
      s: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseInsensitive,
  ) -> None:
    """
    Notes what was given, for Qt's 'QMimeGlobPattern::QMimeGlobPattern(const
    QString &thePattern, const QString &theMimeType, unsigned int theWeight,
    Qt::CaseSensitivity s)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeglobpattern.html#QMimeGlobPattern

    Parameters
    ----------

    thePattern : str
      Passed on as it is: a QString is made of it for the call.

    theMimeType : str
      Passed on as it is: a QString is made of it for the call.

    theWeight : int
      Passed on as it is.

    s : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseInsensitive.
    """
    #  QMimeGlobPattern::QMimeGlobPattern(const QString &thePattern, const
    #      QString &theMimeType, unsigned int theWeight, Qt::CaseSensitivity
    #      s)
    self._noteCreation(QMimeGlobPattern, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QMimeGlobPatternC1ERK7QStringS2_jN2Qt15CaseSensitivityE',
        thePattern, theMimeType, theWeight, s.value,
    ))

  @overload(THIS)
  def __init__(self, other: QMimeGlobPattern) -> None:
    """
    Notes what was given, for Qt's 'QMimeGlobPattern::QMimeGlobPattern(const
    QMimeGlobPattern &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeglobpattern.html#QMimeGlobPattern

    Parameters
    ----------

    other : QMimeGlobPattern
      Passed on as a value: Qt reads the C++ QMimeGlobPattern, which stays
      Python's own.
    """
    #  QMimeGlobPattern::QMimeGlobPattern(const QMimeGlobPattern &other)
    self._noteCreation(QMimeGlobPattern, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMimeGlobPatternC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QMimeGlobPattern) -> None:
    """
    Calls Qt's 'void QMimeGlobPattern::swap(QMimeGlobPattern &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimeglobpattern.html#swap

    Parameters
    ----------

    other : QMimeGlobPattern
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QMimeGlobPattern::swap(QMimeGlobPattern &other)
    self.uglySide.call(
        'ritual_ZN16QMimeGlobPattern4swapERS_', self._addressOf(other),
    )
