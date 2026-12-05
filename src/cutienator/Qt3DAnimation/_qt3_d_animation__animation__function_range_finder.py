"""
Qt3DAnimation::Animation::FunctionRangeFinder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/functionrangefinder_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::FunctionRangeFinder to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FunctionRangeFinder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::FunctionRangeFinder: a
  plain Python object standing in front of one C++
  Qt3DAnimation::Animation::FunctionRangeFinder.

  C++ hands a Qt3DAnimation::Animation::FunctionRangeFinder around as a copy,
  so every C++ Qt3DAnimation::Animation::FunctionRangeFinder behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::FunctionRangeFinder that
  has a ritual and that Python can call so far, 9 names in all:
  'findLowerBound', 'rangeSize', 'setRangeSize', 'isAscending',
  'setAscending', 'correlationThreshold',
  'updateAutomaticCorrelationThreshold', 'locate', 'hunt'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::FunctionRangeFinder that Python can read are
  attributes, 6 in all: 'm_x', 'm_previousLowerBound', 'm_correlated',
  'm_rangeSize', 'm_correlationThreshold', 'm_ascending'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DAnimation::Animation::FunctionRangeFinder::~FunctionRangeFinder()':
    the destructor: Python removes its C++
    Qt3DAnimation::Animation::FunctionRangeFinder by it, and has no other use
    for it.
  - Qt's 'writes the data member QList<float> *
    Qt3DAnimation::Animation::FunctionRangeFinder::m_x': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::FunctionRangeFinder is created at the
    first use, not by 'Qt3DAnimation::Animation::FunctionRangeFinder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::FunctionRangeFinder back
    gives a copy the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::FunctionRangeFinder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::FunctionRangeFinder'

  #  Qt's '~Qt3DAnimation::Animation::FunctionRangeFinder()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DAnimation::Animation::FunctionRangeFinder behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation9Animation19FunctionRangeFinderD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::FunctionRangeFinder,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_x = Field()
  m_previousLowerBound = Field()
  m_correlated = Field()
  m_rangeSize = Field()
  m_correlationThreshold = Field()
  m_ascending = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_x.GET
  def _getM_x(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<float> *
    Qt3DAnimation::Animation::FunctionRangeFinder::m_x'.
    """
    #  reads the data member QList<float> *
    #      Qt3DAnimation::Animation::FunctionRangeFinder::m_x
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19FunctionRangeFinder3m_x',
    )

  @m_previousLowerBound.GET
  def _getM_previousLowerBound(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    Qt3DAnimation::Animation::FunctionRangeFinder::m_previousLowerBound'.
    """
    #  reads the data member qsizetype
    #      Qt3DAnimation::Animation::FunctionRangeFinder::
    #      m_previousLowerBound
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19FunctionRangeFinder20m_previ'
        'ousLowerBound',
    )

  @m_correlated.GET
  def _getM_correlated(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DAnimation::Animation::FunctionRangeFinder::m_correlated'.
    """
    #  reads the data member bool
    #      Qt3DAnimation::Animation::FunctionRangeFinder::m_correlated
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19FunctionRangeFinder12m_corre'
        'lated',
    )

  @m_rangeSize.GET
  def _getM_rangeSize(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::Animation::FunctionRangeFinder::m_rangeSize'.
    """
    #  reads the data member int
    #      Qt3DAnimation::Animation::FunctionRangeFinder::m_rangeSize
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19FunctionRangeFinder11m_range'
        'Size',
    )

  @m_correlationThreshold.GET
  def _getM_correlationThreshold(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::Animation::FunctionRangeFinder::m_correlationThreshold'.
    """
    #  reads the data member int
    #      Qt3DAnimation::Animation::FunctionRangeFinder::
    #      m_correlationThreshold
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19FunctionRangeFinder22m_corre'
        'lationThreshold',
    )

  @m_ascending.GET
  def _getM_ascending(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DAnimation::Animation::FunctionRangeFinder::m_ascending'.
    """
    #  reads the data member bool
    #      Qt3DAnimation::Animation::FunctionRangeFinder::m_ascending
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation19FunctionRangeFinder11m_ascen'
        'ding',
    )

  @overload(float)
  def findLowerBound(self, x: float) -> int:
    """
    Calls Qt's 'int
    Qt3DAnimation::Animation::FunctionRangeFinder::findLowerBound(float x)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-functionrangefinder.html

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  int Qt3DAnimation::Animation::FunctionRangeFinder::findLowerBound(
    #      float x) const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19FunctionRangeFinder14findLowe'
        'rBoundEf',
        x,
    )

  def rangeSize(self) -> int:
    """
    Calls Qt's 'int
    Qt3DAnimation::Animation::FunctionRangeFinder::rangeSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-functionrangefinder.html
    """
    #  int Qt3DAnimation::Animation::FunctionRangeFinder::rangeSize() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19FunctionRangeFinder9rangeSize'
        'Ev',
    )

  def isAscending(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DAnimation::Animation::FunctionRangeFinder::isAscending() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-functionrangefinder.html
    """
    #  bool Qt3DAnimation::Animation::FunctionRangeFinder::isAscending()
    #      const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19FunctionRangeFinder11isAscend'
        'ingEv',
    )

  def correlationThreshold(self) -> int:
    """
    Calls Qt's 'int
    Qt3DAnimation::Animation::FunctionRangeFinder::correlationThreshold()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-functionrangefinder.html
    """
    #  int Qt3DAnimation::Animation::FunctionRangeFinder::
    #      correlationThreshold() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19FunctionRangeFinder20correlat'
        'ionThresholdEv',
    )

  @overload(float)
  def locate(self, x: float) -> int:
    """
    Calls Qt's 'int
    Qt3DAnimation::Animation::FunctionRangeFinder::locate(float x) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-functionrangefinder.html

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  int Qt3DAnimation::Animation::FunctionRangeFinder::locate(float x)
    #      const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19FunctionRangeFinder6locateEf',
        x,
    )

  @overload(float)
  def hunt(self, x: float) -> int:
    """
    Calls Qt's 'int Qt3DAnimation::Animation::FunctionRangeFinder::hunt(float
    x) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-functionrangefinder.html

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  int Qt3DAnimation::Animation::FunctionRangeFinder::hunt(float x) const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation19FunctionRangeFinder4huntEf', x,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_previousLowerBound.SET
  def _setM_previousLowerBound(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    Qt3DAnimation::Animation::FunctionRangeFinder::m_previousLowerBound'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_previousLowerBound', value, int)
    #  writes the data member qsizetype
    #      Qt3DAnimation::Animation::FunctionRangeFinder::
    #      m_previousLowerBound
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19FunctionRangeFinder20m_previ'
        'ousLowerBound',
        value,
    )

  @m_correlated.SET
  def _setM_correlated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DAnimation::Animation::FunctionRangeFinder::m_correlated'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_correlated', value, bool)
    #  writes the data member bool
    #      Qt3DAnimation::Animation::FunctionRangeFinder::m_correlated
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19FunctionRangeFinder12m_corre'
        'lated',
        value,
    )

  @m_rangeSize.SET
  def _setM_rangeSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::FunctionRangeFinder::m_rangeSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rangeSize', value, int)
    #  writes the data member int
    #      Qt3DAnimation::Animation::FunctionRangeFinder::m_rangeSize
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19FunctionRangeFinder11m_range'
        'Size',
        value,
    )

  @m_correlationThreshold.SET
  def _setM_correlationThreshold(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::Animation::FunctionRangeFinder::m_correlationThreshold'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_correlationThreshold', value, int)
    #  writes the data member int
    #      Qt3DAnimation::Animation::FunctionRangeFinder::
    #      m_correlationThreshold
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19FunctionRangeFinder22m_corre'
        'lationThreshold',
        value,
    )

  @m_ascending.SET
  def _setM_ascending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DAnimation::Animation::FunctionRangeFinder::m_ascending'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_ascending', value, bool)
    #  writes the data member bool
    #      Qt3DAnimation::Animation::FunctionRangeFinder::m_ascending
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation19FunctionRangeFinder11m_ascen'
        'ding',
        value,
    )

  @overload(int)
  def setRangeSize(self, rangeSize: int) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::FunctionRangeFinder::setRangeSize(int
    rangeSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-functionrangefinder.html

    Parameters
    ----------

    rangeSize : int
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::FunctionRangeFinder::setRangeSize(int
    #      rangeSize)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19FunctionRangeFinder12setRangeS'
        'izeEi',
        rangeSize,
    )

  @overload(bool)
  def setAscending(self, ascending: bool) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::FunctionRangeFinder::setAscending(bool
    ascending)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-functionrangefinder.html

    Parameters
    ----------

    ascending : bool
      Passed on as it is.
    """
    #  void Qt3DAnimation::Animation::FunctionRangeFinder::setAscending(bool
    #      ascending)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19FunctionRangeFinder12setAscend'
        'ingEb',
        ascending,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FunctionRangeFinder:
    """
    Gives a new Qt3DAnimation::Animation::FunctionRangeFinder made by Qt's
    copy constructor: a C++ Qt3DAnimation::Animation::FunctionRangeFinder of
    its own, which Python owns, holding what this one holds.
    """
    return FunctionRangeFinder(self)

  def __deepcopy__(self, memo: dict) -> FunctionRangeFinder:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::FunctionRangeFinder whole."""
    return FunctionRangeFinder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: FunctionRangeFinder) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::FunctionRangeFinder::FunctionRangeFinder(const
    Qt3DAnimation::Animation::FunctionRangeFinder &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-functionrangefinder.html

    Parameters
    ----------

    other : FunctionRangeFinder
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::FunctionRangeFinder, which stays Python's
      own.
    """
    #  Qt3DAnimation::Animation::FunctionRangeFinder::
    #      FunctionRangeFinder(const
    #      Qt3DAnimation::Animation::FunctionRangeFinder &other)
    self._noteCreation(FunctionRangeFinder, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation19FunctionRangeFinderC1ERKS1_',
        self._valueOf(other),
    ))

  @overload(int)
  @overload(NoneType)
  def __init__(self, x: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::FunctionRangeFinder::FunctionRangeFinder(
    QList<float> *x)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-functionrangefinder.html

    Parameters
    ----------

    x : Optional[int]
      The address of a 'QList<float>', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  Qt3DAnimation::Animation::FunctionRangeFinder::
    #      FunctionRangeFinder(QList<float> *x)
    self._noteCreation(FunctionRangeFinder, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation19FunctionRangeFinderC1EP5QListI'
        'fE',
        x,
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

  def updateAutomaticCorrelationThreshold(self) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::FunctionRangeFinder::
    updateAutomaticCorrelationThreshold()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-functionrangefinder.html
    """
    #  void Qt3DAnimation::Animation::FunctionRangeFinder::
    #      updateAutomaticCorrelationThreshold()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation19FunctionRangeFinder35updateAut'
        'omaticCorrelationThresholdEv',
    )
