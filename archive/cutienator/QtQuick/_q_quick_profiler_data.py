"""
QQuickProfilerData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickprofiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickProfilerData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']


class QQuickProfilerData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickProfilerData: a plain Python object standing in
  front of one C++ QQuickProfilerData.

  C++ hands a QQuickProfilerData around as a copy, so every C++
  QQuickProfilerData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickProfilerData yet. It can be made from Python, in
  5 ways; see '__init__'. The data members of Qt's QQuickProfilerData that
  Python can read are attributes, 4 in all: 'time', 'messageType',
  'detailType', 'detailUrl'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickProfilerData::~QQuickProfilerData()': the destructor: Python
    removes its C++ QQuickProfilerData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickProfilerData is created at the first use, not by
    'QQuickProfilerData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickProfilerData back gives a copy the ritual made
    for Python, in a new cute QQuickProfilerData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickProfilerData'

  #  Qt's '~QQuickProfilerData()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickProfilerData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuickProfilerDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickProfilerData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  time = Field()
  messageType = Field()
  detailType = Field()
  detailUrl = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @time.GET
  def _getTime(self) -> int:
    """
    Reads Qt's data member 'qint64 QQuickProfilerData::time'.
    """
    #  reads the data member qint64 QQuickProfilerData::time
    return self.uglySide.call('ritual_get_18QQuickProfilerData4time')

  @messageType.GET
  def _getMessageType(self) -> int:
    """
    Reads Qt's data member 'int QQuickProfilerData::messageType'.
    """
    #  reads the data member int QQuickProfilerData::messageType
    return self.uglySide.call('ritual_get_18QQuickProfilerData11messageType')

  @detailType.GET
  def _getDetailType(self) -> int:
    """
    Reads Qt's data member 'int QQuickProfilerData::detailType'.
    """
    #  reads the data member int QQuickProfilerData::detailType
    return self.uglySide.call('ritual_get_18QQuickProfilerData10detailType')

  @detailUrl.GET
  def _getDetailUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickProfilerData::detailUrl' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickProfilerData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QQuickProfilerData::detailUrl
    address = self.uglySide.call('ritual_get_18QQuickProfilerData9detailUrl')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @time.SET
  def _setTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QQuickProfilerData::time'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('time', value, int)
    #  writes the data member qint64 QQuickProfilerData::time
    self.uglySide.call('ritual_set_18QQuickProfilerData4time', value)

  @messageType.SET
  def _setMessageType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickProfilerData::messageType'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('messageType', value, int)
    #  writes the data member int QQuickProfilerData::messageType
    self.uglySide.call('ritual_set_18QQuickProfilerData11messageType', value)

  @detailType.SET
  def _setDetailType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickProfilerData::detailType'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('detailType', value, int)
    #  writes the data member int QQuickProfilerData::detailType
    self.uglySide.call('ritual_set_18QQuickProfilerData10detailType', value)

  @detailUrl.SET
  def _setDetailUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickProfilerData::detailUrl'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('detailUrl', value, QUrl)
    #  writes the data member QUrl QQuickProfilerData::detailUrl
    self.uglySide.call(
        'ritual_set_18QQuickProfilerData9detailUrl', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickProfilerData:
    """
    Gives a new QQuickProfilerData made by Qt's copy constructor: a C++
    QQuickProfilerData of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickProfilerData(self)

  def __deepcopy__(self, memo: dict) -> QQuickProfilerData:
    """As '__copy__': C++ copies a QQuickProfilerData whole."""
    return QQuickProfilerData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickProfilerData::QQuickProfilerData()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickprofilerdata.html#QQuickProfilerData
    """
    #  QQuickProfilerData::QQuickProfilerData()
    self._noteCreation(QQuickProfilerData, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickProfilerDataC1Ev',
    ))

  @overload(int, int, int, QUrl)
  @overload(int, int, int, QUrl, int)
  @overload(int, int, int, QUrl, int, int)
  @overload(int, int, int, QUrl, int, int, int)
  @overload(int, int, int, QUrl, int, int, int, int)
  def __init__(
      self,
      time: int,
      messageType: int,
      detailType: int,
      url: QUrl,
      x: int = 0,
      y: int = 0,
      framerate: int = 0,
      count: int = 0,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickProfilerData::QQuickProfilerData(qint64 time, int messageType, int
    detailType, const QUrl &url, int x, int y, int framerate, int count)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickprofilerdata.html#QQuickProfilerData

    Parameters
    ----------

    time : int
      Passed on as it is.

    messageType : int
      Passed on as it is.

    detailType : int
      Passed on as it is.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    x : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    y : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    framerate : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    count : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QQuickProfilerData::QQuickProfilerData(qint64 time, int messageType,
    #      int detailType, const QUrl &url, int x, int y, int framerate, int
    #      count)
    self._noteCreation(QQuickProfilerData, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickProfilerDataC1ExiiRK4QUrliiii',
        time, messageType, detailType, self._valueOf(url), x, y, framerate,
        count,
    ))

  @overload(int, int, int)
  @overload(int, int, int, int)
  @overload(int, int, int, int, int)
  @overload(int, int, int, int, int, int)
  def __init__(
      self,
      time: int,
      messageType: int,
      detailType: int,
      framerateOrInputType: int = 0,
      countOrInputA: int = 0,
      threadIdOrInputB: int = 0,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickProfilerData::QQuickProfilerData(qint64 time, int messageType, int
    detailType, int framerateOrInputType, int countOrInputA, int
    threadIdOrInputB)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickprofilerdata.html#QQuickProfilerData

    Parameters
    ----------

    time : int
      Passed on as it is.

    messageType : int
      Passed on as it is.

    detailType : int
      Passed on as it is.

    framerateOrInputType : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    countOrInputA : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    threadIdOrInputB : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QQuickProfilerData::QQuickProfilerData(qint64 time, int messageType,
    #      int detailType, int framerateOrInputType, int countOrInputA, int
    #      threadIdOrInputB)
    self._noteCreation(QQuickProfilerData, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickProfilerDataC1Exiiiii',
        time, messageType, detailType, framerateOrInputType, countOrInputA,
        threadIdOrInputB,
    ))

  @overload(int, int, int, int, int, int, int, int)
  def __init__(
      self,
      time: int,
      messageType: int,
      detailType: int,
      d1: int,
      d2: int,
      d3: int,
      d4: int,
      d5: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickProfilerData::QQuickProfilerData(qint64 time, int messageType, int
    detailType, qint64 d1, qint64 d2, qint64 d3, qint64 d4, qint64 d5)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickprofilerdata.html#QQuickProfilerData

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

    d3 : int
      Passed on as it is.

    d4 : int
      Passed on as it is.

    d5 : int
      Passed on as it is.
    """
    #  QQuickProfilerData::QQuickProfilerData(qint64 time, int messageType,
    #      int detailType, qint64 d1, qint64 d2, qint64 d3, qint64 d4, qint64
    #      d5)
    self._noteCreation(QQuickProfilerData, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickProfilerDataC1Exiixxxxx',
        time, messageType, detailType, d1, d2, d3, d4, d5,
    ))

  @overload(THIS)
  def __init__(self, other: QQuickProfilerData) -> None:
    """
    Notes what was given, for Qt's
    'QQuickProfilerData::QQuickProfilerData(const QQuickProfilerData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickprofilerdata.html#QQuickProfilerData

    Parameters
    ----------

    other : QQuickProfilerData
      Passed on as a value: Qt reads the C++ QQuickProfilerData, which stays
      Python's own.
    """
    #  QQuickProfilerData::QQuickProfilerData(const QQuickProfilerData
    #      &other)
    self._noteCreation(QQuickProfilerData, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickProfilerDataC1ERKS_',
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


#  Qt's 'QList<QQuickProfilerData>': the list of QQuickProfilerData, which
#  'QList[QQuickProfilerData]' gives. It is made here, so that there is one
#  as soon as there can be a QQuickProfilerData.
QList.createSpecialization(
    QQuickProfilerData, 'value',
    make='ritual_list_make_QQuickProfilerData',
    add='ritual_list_add_QQuickProfilerData',
    size='ritual_list_size_QQuickProfilerData',
    at='ritual_list_at_QQuickProfilerData',
    drop='ritual_list_drop_QQuickProfilerData',
)
