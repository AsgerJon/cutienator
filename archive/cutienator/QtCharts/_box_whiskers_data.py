"""
BoxWhiskersData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/boxwhiskersdata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means BoxWhiskersData to be private: it declares the class in a header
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


class BoxWhiskersData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's BoxWhiskersData: a plain Python object standing in
  front of one C++ BoxWhiskersData.

  C++ hands a BoxWhiskersData around as a copy, so every C++ BoxWhiskersData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's BoxWhiskersData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's BoxWhiskersData that Python
  can read are attributes, 13 in all: 'm_lowerExtreme', 'm_lowerQuartile',
  'm_median', 'm_upperQuartile', 'm_upperExtreme', 'm_index', 'm_boxItems',
  'm_maxX', 'm_minX', 'm_maxY', 'm_minY', 'm_seriesIndex', 'm_seriesCount';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'BoxWhiskersData::~BoxWhiskersData()': the destructor: Python
    removes its C++ BoxWhiskersData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ BoxWhiskersData is created at the first use, not by
    'BoxWhiskersData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a BoxWhiskersData back gives a copy the ritual made for
    Python, in a new cute BoxWhiskersData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'BoxWhiskersData'

  #  Qt's '~BoxWhiskersData()'. Naming it makes this a value class: Python
  #  owns every C++ BoxWhiskersData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15BoxWhiskersDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's BoxWhiskersData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_lowerExtreme = Field()
  m_lowerQuartile = Field()
  m_median = Field()
  m_upperQuartile = Field()
  m_upperExtreme = Field()
  m_index = Field()
  m_boxItems = Field()
  m_maxX = Field()
  m_minX = Field()
  m_maxY = Field()
  m_minY = Field()
  m_seriesIndex = Field()
  m_seriesCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_lowerExtreme.GET
  def _getM_lowerExtreme(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskersData::m_lowerExtreme'.
    """
    #  reads the data member qreal BoxWhiskersData::m_lowerExtreme
    return self.uglySide.call('ritual_get_15BoxWhiskersData14m_lowerExtreme')

  @m_lowerQuartile.GET
  def _getM_lowerQuartile(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskersData::m_lowerQuartile'.
    """
    #  reads the data member qreal BoxWhiskersData::m_lowerQuartile
    return self.uglySide.call(
        'ritual_get_15BoxWhiskersData15m_lowerQuartile',
    )

  @m_median.GET
  def _getM_median(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskersData::m_median'.
    """
    #  reads the data member qreal BoxWhiskersData::m_median
    return self.uglySide.call('ritual_get_15BoxWhiskersData8m_median')

  @m_upperQuartile.GET
  def _getM_upperQuartile(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskersData::m_upperQuartile'.
    """
    #  reads the data member qreal BoxWhiskersData::m_upperQuartile
    return self.uglySide.call(
        'ritual_get_15BoxWhiskersData15m_upperQuartile',
    )

  @m_upperExtreme.GET
  def _getM_upperExtreme(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskersData::m_upperExtreme'.
    """
    #  reads the data member qreal BoxWhiskersData::m_upperExtreme
    return self.uglySide.call('ritual_get_15BoxWhiskersData14m_upperExtreme')

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int BoxWhiskersData::m_index'.
    """
    #  reads the data member int BoxWhiskersData::m_index
    return self.uglySide.call('ritual_get_15BoxWhiskersData7m_index')

  @m_boxItems.GET
  def _getM_boxItems(self) -> int:
    """
    Reads Qt's data member 'int BoxWhiskersData::m_boxItems'.
    """
    #  reads the data member int BoxWhiskersData::m_boxItems
    return self.uglySide.call('ritual_get_15BoxWhiskersData10m_boxItems')

  @m_maxX.GET
  def _getM_maxX(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskersData::m_maxX'.
    """
    #  reads the data member qreal BoxWhiskersData::m_maxX
    return self.uglySide.call('ritual_get_15BoxWhiskersData6m_maxX')

  @m_minX.GET
  def _getM_minX(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskersData::m_minX'.
    """
    #  reads the data member qreal BoxWhiskersData::m_minX
    return self.uglySide.call('ritual_get_15BoxWhiskersData6m_minX')

  @m_maxY.GET
  def _getM_maxY(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskersData::m_maxY'.
    """
    #  reads the data member qreal BoxWhiskersData::m_maxY
    return self.uglySide.call('ritual_get_15BoxWhiskersData6m_maxY')

  @m_minY.GET
  def _getM_minY(self) -> float:
    """
    Reads Qt's data member 'qreal BoxWhiskersData::m_minY'.
    """
    #  reads the data member qreal BoxWhiskersData::m_minY
    return self.uglySide.call('ritual_get_15BoxWhiskersData6m_minY')

  @m_seriesIndex.GET
  def _getM_seriesIndex(self) -> int:
    """
    Reads Qt's data member 'int BoxWhiskersData::m_seriesIndex'.
    """
    #  reads the data member int BoxWhiskersData::m_seriesIndex
    return self.uglySide.call('ritual_get_15BoxWhiskersData13m_seriesIndex')

  @m_seriesCount.GET
  def _getM_seriesCount(self) -> int:
    """
    Reads Qt's data member 'int BoxWhiskersData::m_seriesCount'.
    """
    #  reads the data member int BoxWhiskersData::m_seriesCount
    return self.uglySide.call('ritual_get_15BoxWhiskersData13m_seriesCount')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_lowerExtreme.SET
  def _setM_lowerExtreme(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskersData::m_lowerExtreme'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lowerExtreme', value, int, float)
    #  writes the data member qreal BoxWhiskersData::m_lowerExtreme
    self.uglySide.call('ritual_set_15BoxWhiskersData14m_lowerExtreme', value)

  @m_lowerQuartile.SET
  def _setM_lowerQuartile(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskersData::m_lowerQuartile'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lowerQuartile', value, int, float)
    #  writes the data member qreal BoxWhiskersData::m_lowerQuartile
    self.uglySide.call(
        'ritual_set_15BoxWhiskersData15m_lowerQuartile', value,
    )

  @m_median.SET
  def _setM_median(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskersData::m_median'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_median', value, int, float)
    #  writes the data member qreal BoxWhiskersData::m_median
    self.uglySide.call('ritual_set_15BoxWhiskersData8m_median', value)

  @m_upperQuartile.SET
  def _setM_upperQuartile(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskersData::m_upperQuartile'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_upperQuartile', value, int, float)
    #  writes the data member qreal BoxWhiskersData::m_upperQuartile
    self.uglySide.call(
        'ritual_set_15BoxWhiskersData15m_upperQuartile', value,
    )

  @m_upperExtreme.SET
  def _setM_upperExtreme(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskersData::m_upperExtreme'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_upperExtreme', value, int, float)
    #  writes the data member qreal BoxWhiskersData::m_upperExtreme
    self.uglySide.call('ritual_set_15BoxWhiskersData14m_upperExtreme', value)

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int BoxWhiskersData::m_index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int BoxWhiskersData::m_index
    self.uglySide.call('ritual_set_15BoxWhiskersData7m_index', value)

  @m_boxItems.SET
  def _setM_boxItems(self, value: int) -> None:
    """
    Writes Qt's data member 'int BoxWhiskersData::m_boxItems'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_boxItems', value, int)
    #  writes the data member int BoxWhiskersData::m_boxItems
    self.uglySide.call('ritual_set_15BoxWhiskersData10m_boxItems', value)

  @m_maxX.SET
  def _setM_maxX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskersData::m_maxX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxX', value, int, float)
    #  writes the data member qreal BoxWhiskersData::m_maxX
    self.uglySide.call('ritual_set_15BoxWhiskersData6m_maxX', value)

  @m_minX.SET
  def _setM_minX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskersData::m_minX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minX', value, int, float)
    #  writes the data member qreal BoxWhiskersData::m_minX
    self.uglySide.call('ritual_set_15BoxWhiskersData6m_minX', value)

  @m_maxY.SET
  def _setM_maxY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskersData::m_maxY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxY', value, int, float)
    #  writes the data member qreal BoxWhiskersData::m_maxY
    self.uglySide.call('ritual_set_15BoxWhiskersData6m_maxY', value)

  @m_minY.SET
  def _setM_minY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal BoxWhiskersData::m_minY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minY', value, int, float)
    #  writes the data member qreal BoxWhiskersData::m_minY
    self.uglySide.call('ritual_set_15BoxWhiskersData6m_minY', value)

  @m_seriesIndex.SET
  def _setM_seriesIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int BoxWhiskersData::m_seriesIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_seriesIndex', value, int)
    #  writes the data member int BoxWhiskersData::m_seriesIndex
    self.uglySide.call('ritual_set_15BoxWhiskersData13m_seriesIndex', value)

  @m_seriesCount.SET
  def _setM_seriesCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int BoxWhiskersData::m_seriesCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_seriesCount', value, int)
    #  writes the data member int BoxWhiskersData::m_seriesCount
    self.uglySide.call('ritual_set_15BoxWhiskersData13m_seriesCount', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BoxWhiskersData:
    """
    Gives a new BoxWhiskersData made by Qt's copy constructor: a C++
    BoxWhiskersData of its own, which Python owns, holding what this one
    holds.
    """
    return BoxWhiskersData(self)

  def __deepcopy__(self, memo: dict) -> BoxWhiskersData:
    """As '__copy__': C++ copies a BoxWhiskersData whole."""
    return BoxWhiskersData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'BoxWhiskersData::BoxWhiskersData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/boxwhiskersdata.html#BoxWhiskersData
    """
    #  BoxWhiskersData::BoxWhiskersData()
    self._noteCreation(BoxWhiskersData, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN15BoxWhiskersDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BoxWhiskersData) -> None:
    """
    Notes what was given, for Qt's 'BoxWhiskersData::BoxWhiskersData(const
    BoxWhiskersData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/boxwhiskersdata.html#BoxWhiskersData

    Parameters
    ----------

    other : BoxWhiskersData
      Passed on as a value: Qt reads the C++ BoxWhiskersData, which stays
      Python's own.
    """
    #  BoxWhiskersData::BoxWhiskersData(const BoxWhiskersData &other)
    self._noteCreation(BoxWhiskersData, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN15BoxWhiskersDataC1ERKS_',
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
