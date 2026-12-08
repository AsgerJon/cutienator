"""
QQuickPointerHandlerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpointerhandler_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickPointerHandlerPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QEventPoint, QVector2D
  from . import QQuickItem, QQuickPointerHandler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventPoint = WAIT['QEventPoint']
  QQuickItem = WAIT['QQuickItem']
  QQuickPointerHandler = WAIT['QQuickPointerHandler']
  QVector2D = WAIT['QVector2D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPointerHandlerPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickPointerHandlerPrivate: a plain Python object
  standing in front of one C++ QQuickPointerHandlerPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QQuickPointerHandlerPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPointerHandlerPrivate that has a ritual and
  that Python can call so far, 5 names in all: 'q_func', 'get',
  'dragOverThreshold', 'onParentChanged', 'onEnabledChanged'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickPointerHandlerPrivate that Python can read are attributes, 14 in all:
  'currentEvent', 'target', 'm_margin', 'lastEventTime', 'dragThreshold',
  'grabPermissions', 'cursorShape', 'enabled', 'active',
  'targetExplicitlySet', 'hadKeepMouseGrab', 'hadKeepTouchGrab', 'cursorSet',
  'cursorDirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickPointerHandler *QQuickPointerHandlerPrivate::q_func()
    const': takes in Python what 'QQuickPointerHandler
    *QQuickPointerHandlerPrivate::q_func()' takes.
  - Qt's 'const QQuickPointerHandlerPrivate
    *QQuickPointerHandlerPrivate::get(const QQuickPointerHandler *q)': takes
    in Python what 'QQuickPointerHandlerPrivate
    *QQuickPointerHandlerPrivate::get(QQuickPointerHandler *q)' takes.
  - Qt's 'QList<QObject *>
    &QQuickPointerHandlerPrivate::deviceDeliveryTargets(const QInputDevice
    *device)': gives 'QList<QObject *>', which has no cute class yet.

  What has no ritual
  ------------------

  1 of the 11 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQuickPointerHandlerPrivate is created at the first use, not by
    'QQuickPointerHandlerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPointerHandlerPrivate.
  - Each name of Qt's QQuickPointerHandlerPrivate that has no cute function
    yet, 'deviceDeliveryTargets', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickPointerHandler)
  @overload(NoneType)
  def get(
      q: Optional[QQuickPointerHandler],
  ) -> Optional[QQuickPointerHandlerPrivate]:
    """
    Calls Qt's 'QQuickPointerHandlerPrivate
    *QQuickPointerHandlerPrivate::get(QQuickPointerHandler *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointerhandlerprivate.html#get

    Parameters
    ----------

    q : Optional[QQuickPointerHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickPointerHandlerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPointerHandlerPrivate
    #      *QQuickPointerHandlerPrivate::get(QQuickPointerHandler *q)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN27QQuickPointerHandlerPrivate3getEP20QQuickPointerHandler',
        CuteMixin._addressOf(q),
    )
    return QQuickPointerHandlerPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPointerHandlerPrivate'

  #  A C++ QQuickPointerHandlerPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPointerHandlerPrivate'

  #  The functions Qt calls itself that QQuickPointerHandlerPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'onParentChanged': (
          ('_ZN27QQuickPointerHandlerPrivate15onParentChangedEP10QQuickItem'
           'S1_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'onEnabledChanged': (
          ('_ZN27QQuickPointerHandlerPrivate16onEnabledChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPointerHandlerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  currentEvent = Field()
  target = Field()
  m_margin = Field()
  lastEventTime = Field()
  dragThreshold = Field()
  grabPermissions = Field()
  cursorShape = Field()
  enabled = Field()
  active = Field()
  targetExplicitlySet = Field()
  hadKeepMouseGrab = Field()
  hadKeepTouchGrab = Field()
  cursorSet = Field()
  cursorDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentEvent.GET
  def _getCurrentEvent(self) -> Optional[QPointerEvent]:
    """
    Reads Qt's data member 'QPointerEvent *
    QQuickPointerHandlerPrivate::currentEvent'.
    """
    #  reads the data member QPointerEvent *
    #      QQuickPointerHandlerPrivate::currentEvent
    address = self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate12currentEvent',
    )
    from ..QtGui import QPointerEvent
    return QPointerEvent._cuteAt(address)

  @target.GET
  def _getTarget(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickPointerHandlerPrivate::target'.
    """
    #  reads the data member QQuickItem * QQuickPointerHandlerPrivate::target
    address = self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate6target',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_margin.GET
  def _getM_margin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPointerHandlerPrivate::m_margin'.
    """
    #  reads the data member qreal QQuickPointerHandlerPrivate::m_margin
    return self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate8m_margin',
    )

  @lastEventTime.GET
  def _getLastEventTime(self) -> int:
    """
    Reads Qt's data member 'quint64
    QQuickPointerHandlerPrivate::lastEventTime'.
    """
    #  reads the data member quint64
    #      QQuickPointerHandlerPrivate::lastEventTime
    return self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate13lastEventTime',
    )

  @dragThreshold.GET
  def _getDragThreshold(self) -> int:
    """
    Reads Qt's data member 'qint16
    QQuickPointerHandlerPrivate::dragThreshold'.
    """
    #  reads the data member qint16
    #      QQuickPointerHandlerPrivate::dragThreshold
    return self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate13dragThreshold',
    )

  @grabPermissions.GET
  def _getGrabPermissions(self) -> int:
    """
    Reads Qt's data member 'uint8_t
    QQuickPointerHandlerPrivate::grabPermissions'.
    """
    #  reads the data member uint8_t
    #      QQuickPointerHandlerPrivate::grabPermissions
    return self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate15grabPermissions',
    )

  @cursorShape.GET
  def _getCursorShape(self) -> Qt.CursorShape:
    """
    Reads Qt's data member 'Qt::CursorShape
    QQuickPointerHandlerPrivate::cursorShape'.
    """
    #  reads the data member Qt::CursorShape
    #      QQuickPointerHandlerPrivate::cursorShape
    return Qt.CursorShape(self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate11cursorShape',
    ))

  @enabled.GET
  def _getEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPointerHandlerPrivate::enabled'.
    """
    #  reads the data member bool QQuickPointerHandlerPrivate::enabled
    return self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate7enabled',
    )

  @active.GET
  def _getActive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPointerHandlerPrivate::active'.
    """
    #  reads the data member bool QQuickPointerHandlerPrivate::active
    return self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate6active',
    )

  @targetExplicitlySet.GET
  def _getTargetExplicitlySet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickPointerHandlerPrivate::targetExplicitlySet'.
    """
    #  reads the data member bool
    #      QQuickPointerHandlerPrivate::targetExplicitlySet
    return self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate19targetExplicitlySet',
    )

  @hadKeepMouseGrab.GET
  def _getHadKeepMouseGrab(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickPointerHandlerPrivate::hadKeepMouseGrab'.
    """
    #  reads the data member bool
    #      QQuickPointerHandlerPrivate::hadKeepMouseGrab
    return self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate16hadKeepMouseGrab',
    )

  @hadKeepTouchGrab.GET
  def _getHadKeepTouchGrab(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickPointerHandlerPrivate::hadKeepTouchGrab'.
    """
    #  reads the data member bool
    #      QQuickPointerHandlerPrivate::hadKeepTouchGrab
    return self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate16hadKeepTouchGrab',
    )

  @cursorSet.GET
  def _getCursorSet(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPointerHandlerPrivate::cursorSet'.
    """
    #  reads the data member bool QQuickPointerHandlerPrivate::cursorSet
    return self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate9cursorSet',
    )

  @cursorDirty.GET
  def _getCursorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPointerHandlerPrivate::cursorDirty'.
    """
    #  reads the data member bool QQuickPointerHandlerPrivate::cursorDirty
    return self.uglySide.call(
        'ritual_get_27QQuickPointerHandlerPrivate11cursorDirty',
    )

  @overload(QVector2D)
  def dragOverThreshold(self, delta: QVector2D) -> bool:
    """
    Calls Qt's 'bool QQuickPointerHandlerPrivate::dragOverThreshold(QVector2D
    delta) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointerhandlerprivate.html#dragOverThreshold

    Parameters
    ----------

    delta : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.
    """
    #  bool QQuickPointerHandlerPrivate::dragOverThreshold(QVector2D delta)
    #      const
    return self.uglySide.call(
        'ritual_ZNK27QQuickPointerHandlerPrivate17dragOverThresholdE9QVecto'
        'r2D',
        self._valueOf(delta),
    )

  @overload(QEventPoint)
  def dragOverThreshold(self, point: QEventPoint) -> bool:
    """
    Calls Qt's 'bool QQuickPointerHandlerPrivate::dragOverThreshold(const
    QEventPoint &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointerhandlerprivate.html#dragOverThreshold

    Parameters
    ----------

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.
    """
    #  bool QQuickPointerHandlerPrivate::dragOverThreshold(const QEventPoint
    #      &point) const
    return self.uglySide.call(
        'ritual_ZNK27QQuickPointerHandlerPrivate17dragOverThresholdERK11QEv'
        'entPoint',
        self._valueOf(point),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentEvent.SET
  def _setCurrentEvent(self, value: QPointerEvent) -> None:
    """
    Writes Qt's data member 'QPointerEvent *
    QQuickPointerHandlerPrivate::currentEvent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QPointerEvent
    if not isinstance(value, (QPointerEvent, NoneType)):
      raise TypeException('currentEvent', value, QPointerEvent, NoneType)
    #  writes the data member QPointerEvent *
    #      QQuickPointerHandlerPrivate::currentEvent
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate12currentEvent',
        self._addressOf(value),
    )

  @target.SET
  def _setTarget(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickPointerHandlerPrivate::target'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('target', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickPointerHandlerPrivate::target
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate6target',
        self._addressOf(value),
    )

  @m_margin.SET
  def _setM_margin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPointerHandlerPrivate::m_margin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_margin', value, int, float)
    #  writes the data member qreal QQuickPointerHandlerPrivate::m_margin
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate8m_margin', value,
    )

  @lastEventTime.SET
  def _setLastEventTime(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64
    QQuickPointerHandlerPrivate::lastEventTime'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastEventTime', value, int)
    #  writes the data member quint64
    #      QQuickPointerHandlerPrivate::lastEventTime
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate13lastEventTime', value,
    )

  @dragThreshold.SET
  def _setDragThreshold(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16
    QQuickPointerHandlerPrivate::dragThreshold'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dragThreshold', value, int)
    #  writes the data member qint16
    #      QQuickPointerHandlerPrivate::dragThreshold
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate13dragThreshold', value,
    )

  @grabPermissions.SET
  def _setGrabPermissions(self, value: int) -> None:
    """
    Writes Qt's data member 'uint8_t
    QQuickPointerHandlerPrivate::grabPermissions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('grabPermissions', value, int)
    #  writes the data member uint8_t
    #      QQuickPointerHandlerPrivate::grabPermissions
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate15grabPermissions', value,
    )

  @cursorShape.SET
  def _setCursorShape(self, value: Qt.CursorShape) -> None:
    """
    Writes Qt's data member 'Qt::CursorShape
    QQuickPointerHandlerPrivate::cursorShape'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.CursorShape):
      raise TypeException('cursorShape', value, Qt.CursorShape)
    #  writes the data member Qt::CursorShape
    #      QQuickPointerHandlerPrivate::cursorShape
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate11cursorShape', value.value,
    )

  @enabled.SET
  def _setEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPointerHandlerPrivate::enabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enabled', value, bool)
    #  writes the data member bool QQuickPointerHandlerPrivate::enabled
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate7enabled', value,
    )

  @active.SET
  def _setActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPointerHandlerPrivate::active'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('active', value, bool)
    #  writes the data member bool QQuickPointerHandlerPrivate::active
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate6active', value,
    )

  @targetExplicitlySet.SET
  def _setTargetExplicitlySet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickPointerHandlerPrivate::targetExplicitlySet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('targetExplicitlySet', value, bool)
    #  writes the data member bool
    #      QQuickPointerHandlerPrivate::targetExplicitlySet
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate19targetExplicitlySet',
        value,
    )

  @hadKeepMouseGrab.SET
  def _setHadKeepMouseGrab(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickPointerHandlerPrivate::hadKeepMouseGrab'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hadKeepMouseGrab', value, bool)
    #  writes the data member bool
    #      QQuickPointerHandlerPrivate::hadKeepMouseGrab
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate16hadKeepMouseGrab', value,
    )

  @hadKeepTouchGrab.SET
  def _setHadKeepTouchGrab(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickPointerHandlerPrivate::hadKeepTouchGrab'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hadKeepTouchGrab', value, bool)
    #  writes the data member bool
    #      QQuickPointerHandlerPrivate::hadKeepTouchGrab
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate16hadKeepTouchGrab', value,
    )

  @cursorSet.SET
  def _setCursorSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPointerHandlerPrivate::cursorSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorSet', value, bool)
    #  writes the data member bool QQuickPointerHandlerPrivate::cursorSet
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate9cursorSet', value,
    )

  @cursorDirty.SET
  def _setCursorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPointerHandlerPrivate::cursorDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorDirty', value, bool)
    #  writes the data member bool QQuickPointerHandlerPrivate::cursorDirty
    self.uglySide.call(
        'ritual_set_27QQuickPointerHandlerPrivate11cursorDirty', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPointerHandlerPrivate::QQuickPointerHandlerPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointerhandlerprivate.html
    """
    #  QQuickPointerHandlerPrivate::QQuickPointerHandlerPrivate()
    self._noteCreation(QQuickPointerHandlerPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN27QQuickPointerHandlerPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickPointerHandler]:
    """
    Calls Qt's 'QQuickPointerHandler *QQuickPointerHandlerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointerhandlerprivate.html#q_func

    Returns
    -------

    Optional[QQuickPointerHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPointerHandler *QQuickPointerHandlerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QQuickPointerHandlerPrivate6q_funcEv',
    )
    from . import QQuickPointerHandler
    return QQuickPointerHandler._cuteAt(address)

  @overload(QQuickItem, QQuickItem)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  def onParentChanged(
      self,
      oldParent: Optional[QQuickItem],
      newParent: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickPointerHandlerPrivate::onParentChanged(QQuickItem
    *a0, QQuickItem *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointerhandlerprivate.html#onParentChanged

    Parameters
    ----------

    oldParent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newParent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPointerHandlerPrivate::onParentChanged(QQuickItem *a0,
    #      QQuickItem *a1)
    ritual = (
        'ritual_ZN27QQuickPointerHandlerPrivate15onParentChangedEP10QQuickI'
        'temS1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickPointerHandlerPrivate15onParentChangedEP10Q'
          'QuickItemS1_')
    self.uglySide.call(
        ritual, self._addressOf(oldParent), self._addressOf(newParent),
    )

  def onEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPointerHandlerPrivate::onEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointerhandlerprivate.html#onEnabledChanged
    """
    #  void QQuickPointerHandlerPrivate::onEnabledChanged()
    ritual = 'ritual_ZN27QQuickPointerHandlerPrivate16onEnabledChangedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickPointerHandlerPrivate16onEnabledChangedEv')
    self.uglySide.call(ritual)

  @staticmethod
  def deviceDeliveryTargets(*__, **_) -> Never:
    """
    Qt's 'QList<QObject *>
    &QQuickPointerHandlerPrivate::deviceDeliveryTargets(const QInputDevice
    *device)': gives 'QList<QObject *>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQuickPointerHandlerPrivate.deviceDeliveryTargets' has no cute "
        "function yet. Qt's 'QList<QObject *> "
        "&QQuickPointerHandlerPrivate::deviceDeliveryTargets(const "
        "QInputDevice *device)': gives 'QList<QObject *>', which has no "
        "cute class yet.")
