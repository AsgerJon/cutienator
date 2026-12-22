"""
QNativeGestureEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost, save 'clone', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QSinglePointEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint, QPointF
  from . import QPointingDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QPointingDevice = WAIT['QPointingDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNativeGestureEvent(QSinglePointEvent):
  """
  The cute side of Qt's QNativeGestureEvent: a plain Python object standing
  in front of one C++ QNativeGestureEvent.

  It is built on the cute 'QSinglePointEvent', as Qt's QNativeGestureEvent is
  built on Qt's QSinglePointEvent, and has everything that class has.

  C++ hands a QNativeGestureEvent around as a copy, so every C++
  QNativeGestureEvent behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QNativeGestureEvent that has a ritual and that
  Python can call so far, 10 names in all: 'clone', 'gestureType',
  'fingerCount', 'value', 'delta', 'pos', 'globalPos', 'localPos',
  'windowPos', 'screenPos'. It can be made from Python, in 3 ways; see
  '__init__'. The data members of Qt's QNativeGestureEvent that Python can
  read are attributes, 6 in all: 'm_sequenceId', 'm_delta', 'm_realValue',
  'm_gestureType', 'm_fingerCount', 'm_reserved'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeGestureEvent &QNativeGestureEvent::operator=(const
    QNativeGestureEvent &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QNativeGestureEvent::~QNativeGestureEvent()': the destructor:
    Python removes its C++ QNativeGestureEvent by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QNativeGestureEvent is created by 'QNativeGestureEvent(...)' at
    once, as C++ creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNativeGestureEvent back gives a copy the ritual made
    for Python, in a new cute QNativeGestureEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeGestureEvent'

  #  A C++ QNativeGestureEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNativeGestureEvent'

  #  Qt's '~QNativeGestureEvent()'. Naming it makes this a value class:
  #  Python owns every C++ QNativeGestureEvent behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QNativeGestureEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNativeGestureEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sequenceId = Field()
  m_delta = Field()
  m_realValue = Field()
  m_gestureType = Field()
  m_fingerCount = Field()
  m_reserved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sequenceId.GET
  def _getM_sequenceId(self) -> int:
    """
    Reads Qt's data member 'quint64 QNativeGestureEvent::m_sequenceId'.
    """
    #  reads the data member quint64 QNativeGestureEvent::m_sequenceId
    return self.uglySide.call(
        'ritual_get_19QNativeGestureEvent12m_sequenceId',
    )

  @m_delta.GET
  def _getM_delta(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QNativeGestureEvent::m_delta' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QNativeGestureEvent. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector2D QNativeGestureEvent::m_delta
    address = self.uglySide.call('ritual_get_19QNativeGestureEvent7m_delta')
    from . import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_realValue.GET
  def _getM_realValue(self) -> float:
    """
    Reads Qt's data member 'qreal QNativeGestureEvent::m_realValue'.
    """
    #  reads the data member qreal QNativeGestureEvent::m_realValue
    return self.uglySide.call(
        'ritual_get_19QNativeGestureEvent11m_realValue',
    )

  @m_gestureType.GET
  def _getM_gestureType(self) -> Qt.NativeGestureType:
    """
    Reads Qt's data member 'Qt::NativeGestureType
    QNativeGestureEvent::m_gestureType'.
    """
    #  reads the data member Qt::NativeGestureType
    #      QNativeGestureEvent::m_gestureType
    return Qt.NativeGestureType(self.uglySide.call(
        'ritual_get_19QNativeGestureEvent13m_gestureType',
    ))

  @m_fingerCount.GET
  def _getM_fingerCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QNativeGestureEvent::m_fingerCount'.
    """
    #  reads the data member quint32 QNativeGestureEvent::m_fingerCount
    return self.uglySide.call(
        'ritual_get_19QNativeGestureEvent13m_fingerCount',
    )

  @m_reserved.GET
  def _getM_reserved(self) -> int:
    """
    Reads Qt's data member 'quint32 QNativeGestureEvent::m_reserved'.
    """
    #  reads the data member quint32 QNativeGestureEvent::m_reserved
    return self.uglySide.call('ritual_get_19QNativeGestureEvent10m_reserved')

  def clone(self) -> Optional[QNativeGestureEvent]:
    """
    Calls Qt's 'QNativeGestureEvent *QNativeGestureEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativegestureevent.html#clone

    Returns
    -------

    Optional[QNativeGestureEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QNativeGestureEvent *QNativeGestureEvent::clone() const
    ritual = 'ritual_ZNK19QNativeGestureEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QNativeGestureEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QNativeGestureEvent._cuteOwning(address)

  def gestureType(self) -> Qt.NativeGestureType:
    """
    Calls Qt's 'Qt::NativeGestureType QNativeGestureEvent::gestureType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativegestureevent.html#gestureType

    Returns
    -------

    Qt.NativeGestureType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.NativeGestureType(number)' gives.
    """
    #  Qt::NativeGestureType QNativeGestureEvent::gestureType() const
    return Qt.NativeGestureType(self.uglySide.call(
        'ritual_ZNK19QNativeGestureEvent11gestureTypeEv',
    ))

  def fingerCount(self) -> int:
    """
    Calls Qt's 'int QNativeGestureEvent::fingerCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativegestureevent.html#fingerCount
    """
    #  int QNativeGestureEvent::fingerCount() const
    return self.uglySide.call(
        'ritual_ZNK19QNativeGestureEvent11fingerCountEv',
    )

  def value(self) -> float:
    """
    Calls Qt's 'qreal QNativeGestureEvent::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativegestureevent.html#value
    """
    #  qreal QNativeGestureEvent::value() const
    return self.uglySide.call('ritual_ZNK19QNativeGestureEvent5valueEv')

  def delta(self) -> QPointF:
    """
    Calls Qt's 'QPointF QNativeGestureEvent::delta() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativegestureevent.html#delta

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QNativeGestureEvent::delta() const
    address = self.uglySide.call('ritual_ZNK19QNativeGestureEvent5deltaEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def pos(self) -> QPoint:
    """
    Calls Qt's 'const QPoint QNativeGestureEvent::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativegestureevent.html#pos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  const QPoint QNativeGestureEvent::pos() const
    address = self.uglySide.call('ritual_ZNK19QNativeGestureEvent3posEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def globalPos(self) -> QPoint:
    """
    Calls Qt's 'const QPoint QNativeGestureEvent::globalPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativegestureevent.html#globalPos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  const QPoint QNativeGestureEvent::globalPos() const
    address = self.uglySide.call(
        'ritual_ZNK19QNativeGestureEvent9globalPosEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def localPos(self) -> QPointF:
    """
    Calls Qt's 'QPointF QNativeGestureEvent::localPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativegestureevent.html#localPos

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QNativeGestureEvent::localPos() const
    address = self.uglySide.call(
        'ritual_ZNK19QNativeGestureEvent8localPosEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def windowPos(self) -> QPointF:
    """
    Calls Qt's 'QPointF QNativeGestureEvent::windowPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativegestureevent.html#windowPos

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QNativeGestureEvent::windowPos() const
    address = self.uglySide.call(
        'ritual_ZNK19QNativeGestureEvent9windowPosEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def screenPos(self) -> QPointF:
    """
    Calls Qt's 'QPointF QNativeGestureEvent::screenPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativegestureevent.html#screenPos

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QNativeGestureEvent::screenPos() const
    address = self.uglySide.call(
        'ritual_ZNK19QNativeGestureEvent9screenPosEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sequenceId.SET
  def _setM_sequenceId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QNativeGestureEvent::m_sequenceId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sequenceId', value, int)
    #  writes the data member quint64 QNativeGestureEvent::m_sequenceId
    self.uglySide.call(
        'ritual_set_19QNativeGestureEvent12m_sequenceId', value,
    )

  @m_delta.SET
  def _setM_delta(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QNativeGestureEvent::m_delta'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_delta', value, QVector2D)
    #  writes the data member QVector2D QNativeGestureEvent::m_delta
    self.uglySide.call(
        'ritual_set_19QNativeGestureEvent7m_delta', self._valueOf(value),
    )

  @m_realValue.SET
  def _setM_realValue(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QNativeGestureEvent::m_realValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_realValue', value, int, float)
    #  writes the data member qreal QNativeGestureEvent::m_realValue
    self.uglySide.call(
        'ritual_set_19QNativeGestureEvent11m_realValue', value,
    )

  @m_gestureType.SET
  def _setM_gestureType(self, value: Qt.NativeGestureType) -> None:
    """
    Writes Qt's data member 'Qt::NativeGestureType
    QNativeGestureEvent::m_gestureType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.NativeGestureType):
      raise TypeException('m_gestureType', value, Qt.NativeGestureType)
    #  writes the data member Qt::NativeGestureType
    #      QNativeGestureEvent::m_gestureType
    self.uglySide.call(
        'ritual_set_19QNativeGestureEvent13m_gestureType', value.value,
    )

  @m_fingerCount.SET
  def _setM_fingerCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QNativeGestureEvent::m_fingerCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_fingerCount', value, int)
    #  writes the data member quint32 QNativeGestureEvent::m_fingerCount
    self.uglySide.call(
        'ritual_set_19QNativeGestureEvent13m_fingerCount', value,
    )

  @m_reserved.SET
  def _setM_reserved(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QNativeGestureEvent::m_reserved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_reserved', value, int)
    #  writes the data member quint32 QNativeGestureEvent::m_reserved
    self.uglySide.call('ritual_set_19QNativeGestureEvent10m_reserved', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNativeGestureEvent:
    """
    Gives a new QNativeGestureEvent made by Qt's copy constructor: a C++
    QNativeGestureEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QNativeGestureEvent(self)

  def __deepcopy__(self, memo: dict) -> QNativeGestureEvent:
    """As '__copy__': C++ copies a QNativeGestureEvent whole."""
    return QNativeGestureEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QNativeGestureEvent) -> None:
    """
    Calls Qt's 'QNativeGestureEvent::QNativeGestureEvent(const
    QNativeGestureEvent &a0)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativegestureevent.html#QNativeGestureEvent

    Parameters
    ----------

    a0 : QNativeGestureEvent
      Passed on as a value: Qt reads the C++ QNativeGestureEvent, which stays
      Python's own.
    """
    #  QNativeGestureEvent::QNativeGestureEvent(const QNativeGestureEvent
    #      &a0)
    self._noteCreation(QNativeGestureEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QNativeGestureEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(
      Qt.NativeGestureType, QPointingDevice, QPointF, QPointF, QPointF,
      float, int, int,
  )
  @overload(
      Qt.NativeGestureType, NoneType, QPointF, QPointF, QPointF, float, int,
      int,
  )
  def __init__(
      self,
      type: Qt.NativeGestureType,
      dev: Optional[QPointingDevice],
      localPos: QPointF,
      scenePos: QPointF,
      globalPos: QPointF,
      value: float,
      sequenceId: int,
      intArgument: int,
  ) -> None:
    """
    Calls Qt's
    'QNativeGestureEvent::QNativeGestureEvent(Qt::NativeGestureType type,
    const QPointingDevice *dev, const QPointF &localPos, const QPointF
    &scenePos, const QPointF &globalPos, qreal value, quint64 sequenceId,
    quint64 intArgument)' at once, as C++ does: Qt reads what it is handed as
    it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativegestureevent.html#QNativeGestureEvent

    Parameters
    ----------

    type : Qt.NativeGestureType
      Passed on as its number.

    dev : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    value : float
      Passed on as it is.

    sequenceId : int
      Passed on as it is.

    intArgument : int
      Passed on as it is.
    """
    #  QNativeGestureEvent::QNativeGestureEvent(Qt::NativeGestureType type,
    #      const QPointingDevice *dev, const QPointF &localPos, const QPointF
    #      &scenePos, const QPointF &globalPos, qreal value, quint64
    #      sequenceId, quint64 intArgument)
    self._noteCreation(QNativeGestureEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN19QNativeGestureEventC1EN2Qt17NativeGestureTypeEPK15QPoin'
        'tingDeviceRK7QPointFS7_S7_dyy',
        type.value, self._addressOf(dev), self._valueOf(localPos),
        self._valueOf(scenePos), self._valueOf(globalPos), value, sequenceId,
        intArgument,
    ))
    self._getUglySide()

  @overload(
      Qt.NativeGestureType, QPointingDevice, int, QPointF, QPointF, QPointF,
      float, QPointF,
  )
  @overload(
      Qt.NativeGestureType, NoneType, int, QPointF, QPointF, QPointF, float,
      QPointF,
  )
  @overload(
      Qt.NativeGestureType, QPointingDevice, int, QPointF, QPointF, QPointF,
      float, QPointF, int,
  )
  @overload(
      Qt.NativeGestureType, NoneType, int, QPointF, QPointF, QPointF, float,
      QPointF, int,
  )
  def __init__(
      self,
      type: Qt.NativeGestureType,
      dev: Optional[QPointingDevice],
      fingerCount: int,
      localPos: QPointF,
      scenePos: QPointF,
      globalPos: QPointF,
      value: float,
      delta: QPointF,
      sequenceId: int = 18446744073709551615,
  ) -> None:
    """
    Calls Qt's
    'QNativeGestureEvent::QNativeGestureEvent(Qt::NativeGestureType type,
    const QPointingDevice *dev, int fingerCount, const QPointF &localPos,
    const QPointF &scenePos, const QPointF &globalPos, qreal value, const
    QPointF &delta, quint64 sequenceId)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativegestureevent.html#QNativeGestureEvent

    Parameters
    ----------

    type : Qt.NativeGestureType
      Passed on as its number.

    dev : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fingerCount : int
      Passed on as it is.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    value : float
      Passed on as it is.

    delta : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    sequenceId : int
      Passed on as it is. May be left out, as in Qt: it is then
      18446744073709551615.
    """
    #  QNativeGestureEvent::QNativeGestureEvent(Qt::NativeGestureType type,
    #      const QPointingDevice *dev, int fingerCount, const QPointF
    #      &localPos, const QPointF &scenePos, const QPointF &globalPos,
    #      qreal value, const QPointF &delta, quint64 sequenceId)
    self._noteCreation(QNativeGestureEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN19QNativeGestureEventC1EN2Qt17NativeGestureTypeEPK15QPoin'
        'tingDeviceiRK7QPointFS7_S7_dS7_y',
        type.value, self._addressOf(dev), fingerCount,
        self._valueOf(localPos), self._valueOf(scenePos),
        self._valueOf(globalPos), value, self._valueOf(delta), sequenceId,
    ))
    self._getUglySide()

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
