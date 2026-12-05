"""
QMutableEventPoint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qeventpoint_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QMutableEventPoint to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QEventPoint

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject, QPointF, QSizeF
  from . import QPointingDevice, QPointingDeviceUniqueId, QVector2D, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QPointF = WAIT['QPointF']
  QPointingDevice = WAIT['QPointingDevice']
  QPointingDeviceUniqueId = WAIT['QPointingDeviceUniqueId']
  QSizeF = WAIT['QSizeF']
  QVector2D = WAIT['QVector2D']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMutableEventPoint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMutableEventPoint: a plain Python object standing in
  front of one C++ QMutableEventPoint.

  C++ hands a QMutableEventPoint around as a copy, so every C++
  QMutableEventPoint behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMutableEventPoint that has a ritual and that Python
  can call so far, 23 names in all: 'withTimeStamp', 'update', 'detach',
  'setId', 'setDevice', 'setTimestamp', 'setPressTimestamp', 'setState',
  'setUniqueId', 'setPosition', 'setScenePosition', 'setGlobalPosition',
  'setGlobalPressPosition', 'setGlobalGrabPosition', 'setGlobalLastPosition',
  'setEllipseDiameters', 'setPressure', 'setRotation', 'setVelocity',
  'window', 'setWindow', 'target', 'setTarget'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMutableEventPoint::~QMutableEventPoint()': the destructor: Python
    removes its C++ QMutableEventPoint by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMutableEventPoint is created at the first use, not by
    'QMutableEventPoint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMutableEventPoint back gives a copy the ritual made
    for Python, in a new cute QMutableEventPoint.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, int, QEventPoint.State, QPointF, QPointF, QPointF)
  def withTimeStamp(
      timestamp: int,
      pointId: int,
      state: QEventPoint.State,
      position: QPointF,
      scenePosition: QPointF,
      globalPosition: QPointF,
  ) -> QEventPoint:
    """
    Calls Qt's 'QEventPoint QMutableEventPoint::withTimeStamp(ulong
    timestamp, int pointId, QEventPoint::State state, QPointF position,
    QPointF scenePosition, QPointF globalPosition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#withTimeStamp

    Parameters
    ----------

    timestamp : int
      Passed on as it is.

    pointId : int
      Passed on as it is.

    state : QEventPoint.State
      Passed on as its number.

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    scenePosition : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPosition : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QEventPoint
      A new cute QEventPoint around the copy Qt gave back. Python owns it.
    """
    #  QEventPoint QMutableEventPoint::withTimeStamp(ulong timestamp, int
    #      pointId, QEventPoint::State state, QPointF position, QPointF
    #      scenePosition, QPointF globalPosition)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint13withTimeStampEmiN11QEventPoint5Stat'
        'eE7QPointFS2_S2_',
        timestamp, pointId, state.value, CuteMixin._valueOf(position,
        'QPointF'), CuteMixin._valueOf(scenePosition, 'QPointF'),
        CuteMixin._valueOf(globalPosition, 'QPointF'),
    )
    return QEventPoint._cuteOwning(address)

  @staticmethod
  @overload(QEventPoint, QEventPoint)
  def update(from_: QEventPoint, to: QEventPoint) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::update(const QEventPoint &from,
    QEventPoint &to)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutableeventpoint.html#update

    Parameters
    ----------

    from_ : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    to : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QMutableEventPoint::update(const QEventPoint &from, QEventPoint
    #      &to)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN18QMutableEventPoint6updateERK11QEventPointRS0_',
        CuteMixin._valueOf(from_), CuteMixin._addressOf(to),
    )

  @staticmethod
  @overload(QEventPoint)
  def detach(p: QEventPoint) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::detach(QEventPoint &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutableeventpoint.html#detach

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QMutableEventPoint::detach(QEventPoint &p)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN18QMutableEventPoint6detachER11QEventPoint',
        CuteMixin._addressOf(p),
    )

  @staticmethod
  @overload(QEventPoint, int)
  def setId(p: QEventPoint, arg: int) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setId(QEventPoint &p, int arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutableeventpoint.html#setId

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : int
      Passed on as it is.
    """
    #  void QMutableEventPoint::setId(QEventPoint &p, int arg)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN18QMutableEventPoint5setIdER11QEventPointi',
        CuteMixin._addressOf(p), arg,
    )

  @staticmethod
  @overload(QEventPoint, QPointingDevice)
  @overload(QEventPoint, NoneType)
  def setDevice(p: QEventPoint, arg: Optional[QPointingDevice]) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setDevice(QEventPoint &p, const
    QPointingDevice *arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutableeventpoint.html#setDevice

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMutableEventPoint::setDevice(QEventPoint &p, const
    #      QPointingDevice *arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint9setDeviceER11QEventPointPK15QPointin'
        'gDevice',
        CuteMixin._addressOf(p), CuteMixin._addressOf(arg),
    )

  @staticmethod
  @overload(QEventPoint, int)
  def setTimestamp(p: QEventPoint, t: int) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setTimestamp(QEventPoint &p, ulong
    t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setTimestamp

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    t : int
      Passed on as it is.
    """
    #  void QMutableEventPoint::setTimestamp(QEventPoint &p, ulong t)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint12setTimestampER11QEventPointm',
        CuteMixin._addressOf(p), t,
    )

  @staticmethod
  @overload(QEventPoint, int)
  def setPressTimestamp(p: QEventPoint, arg: int) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setPressTimestamp(QEventPoint &p,
    ulong arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setPressTimestamp

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : int
      Passed on as it is.
    """
    #  void QMutableEventPoint::setPressTimestamp(QEventPoint &p, ulong arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint17setPressTimestampER11QEventPointm',
        CuteMixin._addressOf(p), arg,
    )

  @staticmethod
  @overload(QEventPoint, QEventPoint.State)
  def setState(p: QEventPoint, arg: QEventPoint.State) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setState(QEventPoint &p,
    QEventPoint::State arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutableeventpoint.html#setState

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : QEventPoint.State
      Passed on as its number.
    """
    #  void QMutableEventPoint::setState(QEventPoint &p, QEventPoint::State
    #      arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint8setStateER11QEventPointNS0_5StateE',
        CuteMixin._addressOf(p), arg.value,
    )

  @staticmethod
  @overload(QEventPoint, QPointingDeviceUniqueId)
  def setUniqueId(p: QEventPoint, arg: QPointingDeviceUniqueId) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setUniqueId(QEventPoint &p,
    QPointingDeviceUniqueId arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setUniqueId

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : QPointingDeviceUniqueId
      Passed on as a value: Qt reads the C++ QPointingDeviceUniqueId, which
      stays Python's own.
    """
    #  void QMutableEventPoint::setUniqueId(QEventPoint &p,
    #      QPointingDeviceUniqueId arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint11setUniqueIdER11QEventPoint23QPointi'
        'ngDeviceUniqueId',
        CuteMixin._addressOf(p), CuteMixin._valueOf(arg),
    )

  @staticmethod
  @overload(QEventPoint, QPointF)
  def setPosition(p: QEventPoint, arg: QPointF) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setPosition(QEventPoint &p, QPointF
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setPosition

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QMutableEventPoint::setPosition(QEventPoint &p, QPointF arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint11setPositionER11QEventPoint7QPointF',
        CuteMixin._addressOf(p), CuteMixin._valueOf(arg, 'QPointF'),
    )

  @staticmethod
  @overload(QEventPoint, QPointF)
  def setScenePosition(p: QEventPoint, arg: QPointF) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setScenePosition(QEventPoint &p,
    QPointF arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setScenePosition

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QMutableEventPoint::setScenePosition(QEventPoint &p, QPointF arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint16setScenePositionER11QEventPoint7QPo'
        'intF',
        CuteMixin._addressOf(p), CuteMixin._valueOf(arg, 'QPointF'),
    )

  @staticmethod
  @overload(QEventPoint, QPointF)
  def setGlobalPosition(p: QEventPoint, arg: QPointF) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setGlobalPosition(QEventPoint &p,
    QPointF arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setGlobalPosition

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QMutableEventPoint::setGlobalPosition(QEventPoint &p, QPointF
    #      arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint17setGlobalPositionER11QEventPoint7QP'
        'ointF',
        CuteMixin._addressOf(p), CuteMixin._valueOf(arg, 'QPointF'),
    )

  @staticmethod
  @overload(QEventPoint, QPointF)
  def setGlobalPressPosition(p: QEventPoint, arg: QPointF) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setGlobalPressPosition(QEventPoint
    &p, QPointF arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setGlobalPressPosition

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QMutableEventPoint::setGlobalPressPosition(QEventPoint &p,
    #      QPointF arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint22setGlobalPressPositionER11QEventPoi'
        'nt7QPointF',
        CuteMixin._addressOf(p), CuteMixin._valueOf(arg, 'QPointF'),
    )

  @staticmethod
  @overload(QEventPoint, QPointF)
  def setGlobalGrabPosition(p: QEventPoint, arg: QPointF) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setGlobalGrabPosition(QEventPoint
    &p, QPointF arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setGlobalGrabPosition

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QMutableEventPoint::setGlobalGrabPosition(QEventPoint &p, QPointF
    #      arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint21setGlobalGrabPositionER11QEventPoin'
        't7QPointF',
        CuteMixin._addressOf(p), CuteMixin._valueOf(arg, 'QPointF'),
    )

  @staticmethod
  @overload(QEventPoint, QPointF)
  def setGlobalLastPosition(p: QEventPoint, arg: QPointF) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setGlobalLastPosition(QEventPoint
    &p, QPointF arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setGlobalLastPosition

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QMutableEventPoint::setGlobalLastPosition(QEventPoint &p, QPointF
    #      arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint21setGlobalLastPositionER11QEventPoin'
        't7QPointF',
        CuteMixin._addressOf(p), CuteMixin._valueOf(arg, 'QPointF'),
    )

  @staticmethod
  @overload(QEventPoint, QSizeF)
  def setEllipseDiameters(p: QEventPoint, arg: QSizeF) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setEllipseDiameters(QEventPoint &p,
    QSizeF arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setEllipseDiameters

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QMutableEventPoint::setEllipseDiameters(QEventPoint &p, QSizeF
    #      arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint19setEllipseDiametersER11QEventPoint6'
        'QSizeF',
        CuteMixin._addressOf(p), CuteMixin._valueOf(arg),
    )

  @staticmethod
  @overload(QEventPoint, float)
  def setPressure(p: QEventPoint, arg: float) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setPressure(QEventPoint &p, qreal
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setPressure

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : float
      Passed on as it is.
    """
    #  void QMutableEventPoint::setPressure(QEventPoint &p, qreal arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint11setPressureER11QEventPointd',
        CuteMixin._addressOf(p), arg,
    )

  @staticmethod
  @overload(QEventPoint, float)
  def setRotation(p: QEventPoint, arg: float) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setRotation(QEventPoint &p, qreal
    arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setRotation

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : float
      Passed on as it is.
    """
    #  void QMutableEventPoint::setRotation(QEventPoint &p, qreal arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint11setRotationER11QEventPointd',
        CuteMixin._addressOf(p), arg,
    )

  @staticmethod
  @overload(QEventPoint, QVector2D)
  def setVelocity(p: QEventPoint, arg: QVector2D) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setVelocity(QEventPoint &p,
    QVector2D arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#setVelocity

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.
    """
    #  void QMutableEventPoint::setVelocity(QEventPoint &p, QVector2D arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint11setVelocityER11QEventPoint9QVector2'
        'D',
        CuteMixin._addressOf(p), CuteMixin._valueOf(arg),
    )

  @staticmethod
  @overload(QEventPoint)
  def window(p: QEventPoint) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QMutableEventPoint::window(const QEventPoint &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutableeventpoint.html#window

    Parameters
    ----------

    p : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QMutableEventPoint::window(const QEventPoint &p)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN18QMutableEventPoint6windowERK11QEventPoint',
        CuteMixin._valueOf(p),
    )
    from . import QWindow
    return QWindow._cuteAt(address)

  @staticmethod
  @overload(QEventPoint, QWindow)
  @overload(QEventPoint, NoneType)
  def setWindow(p: QEventPoint, arg: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setWindow(QEventPoint &p, QWindow
    *arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutableeventpoint.html#setWindow

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMutableEventPoint::setWindow(QEventPoint &p, QWindow *arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint9setWindowER11QEventPointP7QWindow',
        CuteMixin._addressOf(p), CuteMixin._addressOf(arg),
    )

  @staticmethod
  @overload(QEventPoint)
  def target(p: QEventPoint) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QMutableEventPoint::target(const QEventPoint &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutableeventpoint.html#target

    Parameters
    ----------

    p : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QMutableEventPoint::target(const QEventPoint &p)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN18QMutableEventPoint6targetERK11QEventPoint',
        CuteMixin._valueOf(p),
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(QEventPoint, QObject)
  @overload(QEventPoint, NoneType)
  def setTarget(p: QEventPoint, arg: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QMutableEventPoint::setTarget(QEventPoint &p, QObject
    *arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutableeventpoint.html#setTarget

    Parameters
    ----------

    p : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    arg : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMutableEventPoint::setTarget(QEventPoint &p, QObject *arg)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QMutableEventPoint9setTargetER11QEventPointP7QObject',
        CuteMixin._addressOf(p), CuteMixin._addressOf(arg, 'QObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMutableEventPoint'

  #  Qt's '~QMutableEventPoint()'. Naming it makes this a value class: Python
  #  owns every C++ QMutableEventPoint behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QMutableEventPointD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMutableEventPoint:
    """
    Gives a new QMutableEventPoint made by Qt's copy constructor: a C++
    QMutableEventPoint of its own, which Python owns, holding what this one
    holds.
    """
    return QMutableEventPoint(self)

  def __deepcopy__(self, memo: dict) -> QMutableEventPoint:
    """As '__copy__': C++ copies a QMutableEventPoint whole."""
    return QMutableEventPoint(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMutableEventPoint::QMutableEventPoint()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#QMutableEventPoint
    """
    #  QMutableEventPoint::QMutableEventPoint()
    self._noteCreation(QMutableEventPoint, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QMutableEventPointC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMutableEventPoint) -> None:
    """
    Notes what was given, for Qt's
    'QMutableEventPoint::QMutableEventPoint(const QMutableEventPoint
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmutableeventpoint.html#QMutableEventPoint

    Parameters
    ----------

    other : QMutableEventPoint
      Passed on as a value: Qt reads the C++ QMutableEventPoint, which stays
      Python's own.
    """
    #  QMutableEventPoint::QMutableEventPoint(const QMutableEventPoint
    #      &other)
    self._noteCreation(QMutableEventPoint, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QMutableEventPointC1ERKS_',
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
