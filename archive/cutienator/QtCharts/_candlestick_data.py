"""
CandlestickData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/candlestickdata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means CandlestickData to be private: it declares the class in a header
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CandlestickData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CandlestickData: a plain Python object standing in
  front of one C++ CandlestickData.

  C++ hands a CandlestickData around as a copy, so every C++ CandlestickData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's CandlestickData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's CandlestickData that Python
  can read are attributes, 13 in all: 'm_timestamp', 'm_open', 'm_high',
  'm_low', 'm_close', 'm_index', 'm_maxX', 'm_minX', 'm_maxY', 'm_minY',
  'm_series', 'm_seriesIndex', 'm_seriesCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'CandlestickData::~CandlestickData()': the destructor: Python
    removes its C++ CandlestickData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ CandlestickData is created at the first use, not by
    'CandlestickData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a CandlestickData back gives a copy the ritual made for
    Python, in a new cute CandlestickData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CandlestickData'

  #  Qt's '~CandlestickData()'. Naming it makes this a value class: Python
  #  owns every C++ CandlestickData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15CandlestickDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CandlestickData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_timestamp = Field()
  m_open = Field()
  m_high = Field()
  m_low = Field()
  m_close = Field()
  m_index = Field()
  m_maxX = Field()
  m_minX = Field()
  m_maxY = Field()
  m_minY = Field()
  m_series = Field()
  m_seriesIndex = Field()
  m_seriesCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_timestamp.GET
  def _getM_timestamp(self) -> float:
    """
    Reads Qt's data member 'qreal CandlestickData::m_timestamp'.
    """
    #  reads the data member qreal CandlestickData::m_timestamp
    return self.uglySide.call('ritual_get_15CandlestickData11m_timestamp')

  @m_open.GET
  def _getM_open(self) -> float:
    """
    Reads Qt's data member 'qreal CandlestickData::m_open'.
    """
    #  reads the data member qreal CandlestickData::m_open
    return self.uglySide.call('ritual_get_15CandlestickData6m_open')

  @m_high.GET
  def _getM_high(self) -> float:
    """
    Reads Qt's data member 'qreal CandlestickData::m_high'.
    """
    #  reads the data member qreal CandlestickData::m_high
    return self.uglySide.call('ritual_get_15CandlestickData6m_high')

  @m_low.GET
  def _getM_low(self) -> float:
    """
    Reads Qt's data member 'qreal CandlestickData::m_low'.
    """
    #  reads the data member qreal CandlestickData::m_low
    return self.uglySide.call('ritual_get_15CandlestickData5m_low')

  @m_close.GET
  def _getM_close(self) -> float:
    """
    Reads Qt's data member 'qreal CandlestickData::m_close'.
    """
    #  reads the data member qreal CandlestickData::m_close
    return self.uglySide.call('ritual_get_15CandlestickData7m_close')

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int CandlestickData::m_index'.
    """
    #  reads the data member int CandlestickData::m_index
    return self.uglySide.call('ritual_get_15CandlestickData7m_index')

  @m_maxX.GET
  def _getM_maxX(self) -> float:
    """
    Reads Qt's data member 'qreal CandlestickData::m_maxX'.
    """
    #  reads the data member qreal CandlestickData::m_maxX
    return self.uglySide.call('ritual_get_15CandlestickData6m_maxX')

  @m_minX.GET
  def _getM_minX(self) -> float:
    """
    Reads Qt's data member 'qreal CandlestickData::m_minX'.
    """
    #  reads the data member qreal CandlestickData::m_minX
    return self.uglySide.call('ritual_get_15CandlestickData6m_minX')

  @m_maxY.GET
  def _getM_maxY(self) -> float:
    """
    Reads Qt's data member 'qreal CandlestickData::m_maxY'.
    """
    #  reads the data member qreal CandlestickData::m_maxY
    return self.uglySide.call('ritual_get_15CandlestickData6m_maxY')

  @m_minY.GET
  def _getM_minY(self) -> float:
    """
    Reads Qt's data member 'qreal CandlestickData::m_minY'.
    """
    #  reads the data member qreal CandlestickData::m_minY
    return self.uglySide.call('ritual_get_15CandlestickData6m_minY')

  @m_series.GET
  def _getM_series(self) -> Optional[QCandlestickSeries]:
    """
    Reads Qt's data member 'QCandlestickSeries * CandlestickData::m_series'.
    """
    #  reads the data member QCandlestickSeries * CandlestickData::m_series
    address = self.uglySide.call('ritual_get_15CandlestickData8m_series')
    from . import QCandlestickSeries
    return QCandlestickSeries._cuteAt(address)

  @m_seriesIndex.GET
  def _getM_seriesIndex(self) -> int:
    """
    Reads Qt's data member 'int CandlestickData::m_seriesIndex'.
    """
    #  reads the data member int CandlestickData::m_seriesIndex
    return self.uglySide.call('ritual_get_15CandlestickData13m_seriesIndex')

  @m_seriesCount.GET
  def _getM_seriesCount(self) -> int:
    """
    Reads Qt's data member 'int CandlestickData::m_seriesCount'.
    """
    #  reads the data member int CandlestickData::m_seriesCount
    return self.uglySide.call('ritual_get_15CandlestickData13m_seriesCount')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_timestamp.SET
  def _setM_timestamp(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal CandlestickData::m_timestamp'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_timestamp', value, int, float)
    #  writes the data member qreal CandlestickData::m_timestamp
    self.uglySide.call('ritual_set_15CandlestickData11m_timestamp', value)

  @m_open.SET
  def _setM_open(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal CandlestickData::m_open'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_open', value, int, float)
    #  writes the data member qreal CandlestickData::m_open
    self.uglySide.call('ritual_set_15CandlestickData6m_open', value)

  @m_high.SET
  def _setM_high(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal CandlestickData::m_high'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_high', value, int, float)
    #  writes the data member qreal CandlestickData::m_high
    self.uglySide.call('ritual_set_15CandlestickData6m_high', value)

  @m_low.SET
  def _setM_low(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal CandlestickData::m_low'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_low', value, int, float)
    #  writes the data member qreal CandlestickData::m_low
    self.uglySide.call('ritual_set_15CandlestickData5m_low', value)

  @m_close.SET
  def _setM_close(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal CandlestickData::m_close'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_close', value, int, float)
    #  writes the data member qreal CandlestickData::m_close
    self.uglySide.call('ritual_set_15CandlestickData7m_close', value)

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int CandlestickData::m_index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int CandlestickData::m_index
    self.uglySide.call('ritual_set_15CandlestickData7m_index', value)

  @m_maxX.SET
  def _setM_maxX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal CandlestickData::m_maxX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxX', value, int, float)
    #  writes the data member qreal CandlestickData::m_maxX
    self.uglySide.call('ritual_set_15CandlestickData6m_maxX', value)

  @m_minX.SET
  def _setM_minX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal CandlestickData::m_minX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minX', value, int, float)
    #  writes the data member qreal CandlestickData::m_minX
    self.uglySide.call('ritual_set_15CandlestickData6m_minX', value)

  @m_maxY.SET
  def _setM_maxY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal CandlestickData::m_maxY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxY', value, int, float)
    #  writes the data member qreal CandlestickData::m_maxY
    self.uglySide.call('ritual_set_15CandlestickData6m_maxY', value)

  @m_minY.SET
  def _setM_minY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal CandlestickData::m_minY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minY', value, int, float)
    #  writes the data member qreal CandlestickData::m_minY
    self.uglySide.call('ritual_set_15CandlestickData6m_minY', value)

  @m_series.SET
  def _setM_series(self, value: QCandlestickSeries) -> None:
    """
    Writes Qt's data member 'QCandlestickSeries * CandlestickData::m_series'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCandlestickSeries
    if not isinstance(value, (QCandlestickSeries, NoneType)):
      raise TypeException('m_series', value, QCandlestickSeries, NoneType)
    #  writes the data member QCandlestickSeries * CandlestickData::m_series
    self.uglySide.call(
        'ritual_set_15CandlestickData8m_series', self._addressOf(value),
    )

  @m_seriesIndex.SET
  def _setM_seriesIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int CandlestickData::m_seriesIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_seriesIndex', value, int)
    #  writes the data member int CandlestickData::m_seriesIndex
    self.uglySide.call('ritual_set_15CandlestickData13m_seriesIndex', value)

  @m_seriesCount.SET
  def _setM_seriesCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int CandlestickData::m_seriesCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_seriesCount', value, int)
    #  writes the data member int CandlestickData::m_seriesCount
    self.uglySide.call('ritual_set_15CandlestickData13m_seriesCount', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CandlestickData:
    """
    Gives a new CandlestickData made by Qt's copy constructor: a C++
    CandlestickData of its own, which Python owns, holding what this one
    holds.
    """
    return CandlestickData(self)

  def __deepcopy__(self, memo: dict) -> CandlestickData:
    """As '__copy__': C++ copies a CandlestickData whole."""
    return CandlestickData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'CandlestickData::CandlestickData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickdata.html#CandlestickData
    """
    #  CandlestickData::CandlestickData()
    self._noteCreation(CandlestickData, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN15CandlestickDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CandlestickData) -> None:
    """
    Notes what was given, for Qt's 'CandlestickData::CandlestickData(const
    CandlestickData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/candlestickdata.html#CandlestickData

    Parameters
    ----------

    other : CandlestickData
      Passed on as a value: Qt reads the C++ CandlestickData, which stays
      Python's own.
    """
    #  CandlestickData::CandlestickData(const CandlestickData &other)
    self._noteCreation(CandlestickData, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN15CandlestickDataC1ERKS_',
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
