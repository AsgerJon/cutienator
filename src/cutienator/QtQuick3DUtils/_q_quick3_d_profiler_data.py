"""
QQuick3DProfilerData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qquick3dprofiler_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DProfilerData to be private: it declares the class in a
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
from ..QtCore import QList


class QQuick3DProfilerData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DProfilerData: a plain Python object standing
  in front of one C++ QQuick3DProfilerData.

  C++ hands a QQuick3DProfilerData around as a copy, so every C++
  QQuick3DProfilerData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuick3DProfilerData yet. It can be made from Python,
  in 4 ways; see '__init__'. The data members of Qt's QQuick3DProfilerData
  that Python can read are attributes, 5 in all: 'time', 'messageType',
  'detailType', 'subdata1', 'subdata2'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DProfilerData::~QQuick3DProfilerData()': the destructor:
    Python removes its C++ QQuick3DProfilerData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQuick3DProfilerData is created at the first use, not by
    'QQuick3DProfilerData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DProfilerData back gives a copy the ritual
    made for Python, in a new cute QQuick3DProfilerData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DProfilerData'

  #  Qt's '~QQuick3DProfilerData()'. Naming it makes this a value class:
  #  Python owns every C++ QQuick3DProfilerData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQuick3DProfilerDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DProfilerData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  time = Field()
  messageType = Field()
  detailType = Field()
  subdata1 = Field()
  subdata2 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @time.GET
  def _getTime(self) -> int:
    """
    Reads Qt's data member 'qint64 QQuick3DProfilerData::time'.
    """
    #  reads the data member qint64 QQuick3DProfilerData::time
    return self.uglySide.call('ritual_get_20QQuick3DProfilerData4time')

  @messageType.GET
  def _getMessageType(self) -> int:
    """
    Reads Qt's data member 'qint32 QQuick3DProfilerData::messageType'.
    """
    #  reads the data member qint32 QQuick3DProfilerData::messageType
    return self.uglySide.call(
        'ritual_get_20QQuick3DProfilerData11messageType',
    )

  @detailType.GET
  def _getDetailType(self) -> int:
    """
    Reads Qt's data member 'qint32 QQuick3DProfilerData::detailType'.
    """
    #  reads the data member qint32 QQuick3DProfilerData::detailType
    return self.uglySide.call(
        'ritual_get_20QQuick3DProfilerData10detailType',
    )

  @subdata1.GET
  def _getSubdata1(self) -> int:
    """
    Reads Qt's data member 'qint64 QQuick3DProfilerData::subdata1'.
    """
    #  reads the data member qint64 QQuick3DProfilerData::subdata1
    return self.uglySide.call('ritual_get_20QQuick3DProfilerData8subdata1')

  @subdata2.GET
  def _getSubdata2(self) -> int:
    """
    Reads Qt's data member 'qint64 QQuick3DProfilerData::subdata2'.
    """
    #  reads the data member qint64 QQuick3DProfilerData::subdata2
    return self.uglySide.call('ritual_get_20QQuick3DProfilerData8subdata2')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @time.SET
  def _setTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QQuick3DProfilerData::time'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('time', value, int)
    #  writes the data member qint64 QQuick3DProfilerData::time
    self.uglySide.call('ritual_set_20QQuick3DProfilerData4time', value)

  @messageType.SET
  def _setMessageType(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QQuick3DProfilerData::messageType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('messageType', value, int)
    #  writes the data member qint32 QQuick3DProfilerData::messageType
    self.uglySide.call(
        'ritual_set_20QQuick3DProfilerData11messageType', value,
    )

  @detailType.SET
  def _setDetailType(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QQuick3DProfilerData::detailType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('detailType', value, int)
    #  writes the data member qint32 QQuick3DProfilerData::detailType
    self.uglySide.call(
        'ritual_set_20QQuick3DProfilerData10detailType', value,
    )

  @subdata1.SET
  def _setSubdata1(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QQuick3DProfilerData::subdata1'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('subdata1', value, int)
    #  writes the data member qint64 QQuick3DProfilerData::subdata1
    self.uglySide.call('ritual_set_20QQuick3DProfilerData8subdata1', value)

  @subdata2.SET
  def _setSubdata2(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QQuick3DProfilerData::subdata2'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('subdata2', value, int)
    #  writes the data member qint64 QQuick3DProfilerData::subdata2
    self.uglySide.call('ritual_set_20QQuick3DProfilerData8subdata2', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DProfilerData:
    """
    Gives a new QQuick3DProfilerData made by Qt's copy constructor: a C++
    QQuick3DProfilerData of its own, which Python owns, holding what this one
    holds.
    """
    return QQuick3DProfilerData(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DProfilerData:
    """As '__copy__': C++ copies a QQuick3DProfilerData whole."""
    return QQuick3DProfilerData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DProfilerData::QQuick3DProfilerData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dprofilerdata.html#QQuick3DProfilerData
    """
    #  QQuick3DProfilerData::QQuick3DProfilerData()
    self._noteCreation(QQuick3DProfilerData, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN20QQuick3DProfilerDataC1Ev',
    ))

  @overload(int, int, int, int, int)
  def __init__(
      self,
      time: int,
      messageType: int,
      detailType: int,
      d1: int,
      d2: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DProfilerData::QQuick3DProfilerData(qint64 time, int messageType,
    int detailType, qint64 d1, qint64 d2)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dprofilerdata.html#QQuick3DProfilerData

    Parameters
    ----------

    time : int
      Passed on as it is.

    messageType : int
      Passed on as it is.

    detailType : int
      Passed on as it is.

    d1 : int
      Passed on as it is.

    d2 : int
      Passed on as it is.
    """
    #  QQuick3DProfilerData::QQuick3DProfilerData(qint64 time, int
    #      messageType, int detailType, qint64 d1, qint64 d2)
    self._noteCreation(QQuick3DProfilerData, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN20QQuick3DProfilerDataC1Exiixx',
        time, messageType, detailType, d1, d2,
    ))

  @overload(int, int, int, int, int, QList[int])
  def __init__(
      self,
      time: int,
      messageType: int,
      detailType: int,
      d1: int,
      d2: int,
      ids: QList[int],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DProfilerData::QQuick3DProfilerData(qint64 time, int messageType,
    int detailType, qint64 d1, qint64 d2, const QList<int> &ids)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dprofilerdata.html#QQuick3DProfilerData

    Parameters
    ----------

    time : int
      Passed on as it is.

    messageType : int
      Passed on as it is.

    detailType : int
      Passed on as it is.

    d1 : int
      Passed on as it is.

    d2 : int
      Passed on as it is.

    ids : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QQuick3DProfilerData::QQuick3DProfilerData(qint64 time, int
    #      messageType, int detailType, qint64 d1, qint64 d2, const
    #      QList<int> &ids)
    self._noteCreation(QQuick3DProfilerData, lambda: Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN20QQuick3DProfilerDataC1ExiixxRK5QListIiE',
        time, messageType, detailType, d1, d2, self._valueOf(ids),
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3DProfilerData) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DProfilerData::QQuick3DProfilerData(const QQuick3DProfilerData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dprofilerdata.html#QQuick3DProfilerData

    Parameters
    ----------

    other : QQuick3DProfilerData
      Passed on as a value: Qt reads the C++ QQuick3DProfilerData, which
      stays Python's own.
    """
    #  QQuick3DProfilerData::QQuick3DProfilerData(const QQuick3DProfilerData
    #      &other)
    self._noteCreation(QQuick3DProfilerData, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN20QQuick3DProfilerDataC1ERKS_',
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


#  Qt's 'QList<QQuick3DProfilerData>': the list of QQuick3DProfilerData,
#  which 'QList[QQuick3DProfilerData]' gives. It is made here, so that there
#  is one as soon as there can be a QQuick3DProfilerData.
QList.createSpecialization(
    QQuick3DProfilerData, 'value',
    make='ritual_list_make_QQuick3DProfilerData',
    add='ritual_list_add_QQuick3DProfilerData',
    size='ritual_list_size_QQuick3DProfilerData',
    at='ritual_list_at_QQuick3DProfilerData',
    drop='ritual_list_drop_QQuick3DProfilerData',
)
