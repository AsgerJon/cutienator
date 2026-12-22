"""
QWheelEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost, save 'DeltaStep', written by hand
#  on 2026-12-13, and 'clone', written by hand on 2026-12-22, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException
from worktoy.keenum import Kee

from ..cute import CuteNum, WAIT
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
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QPointingDevice = WAIT['QPointingDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWheelEvent(QSinglePointEvent):
  """
  The cute side of Qt's QWheelEvent: a plain Python object standing in front
  of one C++ QWheelEvent.

  It is built on the cute 'QSinglePointEvent', as Qt's QWheelEvent is built
  on Qt's QSinglePointEvent, and has everything that class has.

  C++ hands a QWheelEvent around as a copy, so every C++ QWheelEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QWheelEvent that has a ritual and that Python can
  call so far, 11 names in all: 'clone', 'pixelDelta', 'angleDelta', 'phase',
  'inverted', 'isInverted', 'hasPixelDelta', 'isBeginEvent', 'isUpdateEvent',
  'isEndEvent', 'source'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QWheelEvent that Python can read are
  attributes, 2 in all: 'm_pixelDelta', 'm_angleDelta'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWheelEvent &QWheelEvent::operator=(const QWheelEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QWheelEvent::~QWheelEvent()': the destructor: Python removes its
    C++ QWheelEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  5 of the 20 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QWheelEvent is created at the first use, not by
    'QWheelEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWheelEvent back gives a copy the ritual made for
    Python, in a new cute QWheelEvent.
  """

  #  The enum Qt writes inside QWheelEvent without a name of its own, with
  #  'DefaultDeltasPerStep = 120'. The name 'DeltaStep' is cutienator's, not
  #  Qt's. C++ has no name for this enum: its name is a name of QWheelEvent
  #  alone, 'QWheelEvent::DefaultDeltasPerStep'. PySide6 has no class for it
  #  either: where it has such a name at all, as 'QGraphicsItem.UserType', it
  #  is a plain number. Here a name of an enum is never a plain number, so
  #  the enum has a class as every other, and a class needs a name (decided
  #  2026-12-13). 'DeltaStep' says what the number is: the eighths of a
  #  degree one step of most mouse wheels gives. As for every enum,
  #  'QWheelEvent.DefaultDeltasPerStep' is
  #  'QWheelEvent.DeltaStep.DefaultDeltasPerStep', the very same member; Qt's
  #  documentation and C++ write only the first. The class statement says
  #  'invented=True', and 'QWheelEvent.DeltaStep.isInvented()' gives True;
  #  see ShortNameMeta. Written by hand on 2026-12-13; see
  #  bin/dev_tooling/by_hand.txt.
  class DeltaStep(CuteNum, invented=True):
    """
    The enum Qt writes in QWheelEvent without a name, with the one name Qt
    gives in it. The name 'DeltaStep' is cutienator's own, not Qt's, and no
    documentation of Qt has it; the comment over this class says why. As for
    every enum, 'QWheelEvent.DefaultDeltasPerStep' is
    'QWheelEvent.DeltaStep.DefaultDeltasPerStep', the very same member.
    """

    DefaultDeltasPerStep = Kee[int](120)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWheelEvent'

  #  A C++ QWheelEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWheelEvent'

  #  Qt's '~QWheelEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QWheelEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QWheelEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWheelEvent, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_pixelDelta = Field()
  m_angleDelta = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pixelDelta.GET
  def _getM_pixelDelta(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QWheelEvent::m_pixelDelta' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QWheelEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QWheelEvent::m_pixelDelta
    address = self.uglySide.call('ritual_get_11QWheelEvent12m_pixelDelta')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_angleDelta.GET
  def _getM_angleDelta(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QWheelEvent::m_angleDelta' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QWheelEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QWheelEvent::m_angleDelta
    address = self.uglySide.call('ritual_get_11QWheelEvent12m_angleDelta')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  def clone(self) -> Optional[QWheelEvent]:
    """
    Calls Qt's 'QWheelEvent *QWheelEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#clone

    Returns
    -------

    Optional[QWheelEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QWheelEvent *QWheelEvent::clone() const
    ritual = 'ritual_ZNK11QWheelEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QWheelEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QWheelEvent._cuteOwning(address)

  def pixelDelta(self) -> QPoint:
    """
    Calls Qt's 'QPoint QWheelEvent::pixelDelta() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#pixelDelta

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QWheelEvent::pixelDelta() const
    address = self.uglySide.call('ritual_ZNK11QWheelEvent10pixelDeltaEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def angleDelta(self) -> QPoint:
    """
    Calls Qt's 'QPoint QWheelEvent::angleDelta() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#angleDelta

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QWheelEvent::angleDelta() const
    address = self.uglySide.call('ritual_ZNK11QWheelEvent10angleDeltaEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def phase(self) -> Qt.ScrollPhase:
    """
    Calls Qt's 'Qt::ScrollPhase QWheelEvent::phase() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#phase

    Returns
    -------

    Qt.ScrollPhase
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.ScrollPhase(number)'
      gives.
    """
    #  Qt::ScrollPhase QWheelEvent::phase() const
    return Qt.ScrollPhase(self.uglySide.call(
        'ritual_ZNK11QWheelEvent5phaseEv',
    ))

  def inverted(self) -> bool:
    """
    Calls Qt's 'bool QWheelEvent::inverted() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#inverted
    """
    #  bool QWheelEvent::inverted() const
    return self.uglySide.call('ritual_ZNK11QWheelEvent8invertedEv')

  def isInverted(self) -> bool:
    """
    Calls Qt's 'bool QWheelEvent::isInverted() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#isInverted
    """
    #  bool QWheelEvent::isInverted() const
    return self.uglySide.call('ritual_ZNK11QWheelEvent10isInvertedEv')

  def hasPixelDelta(self) -> bool:
    """
    Calls Qt's 'bool QWheelEvent::hasPixelDelta() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#hasPixelDelta
    """
    #  bool QWheelEvent::hasPixelDelta() const
    return self.uglySide.call('ritual_ZNK11QWheelEvent13hasPixelDeltaEv')

  def isBeginEvent(self) -> bool:
    """
    Calls Qt's 'bool QWheelEvent::isBeginEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#isBeginEvent
    """
    #  bool QWheelEvent::isBeginEvent() const
    ritual = 'ritual_ZNK11QWheelEvent12isBeginEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QWheelEvent12isBeginEventEv'
    return self.uglySide.call(ritual)

  def isUpdateEvent(self) -> bool:
    """
    Calls Qt's 'bool QWheelEvent::isUpdateEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#isUpdateEvent
    """
    #  bool QWheelEvent::isUpdateEvent() const
    ritual = 'ritual_ZNK11QWheelEvent13isUpdateEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QWheelEvent13isUpdateEventEv'
    return self.uglySide.call(ritual)

  def isEndEvent(self) -> bool:
    """
    Calls Qt's 'bool QWheelEvent::isEndEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#isEndEvent
    """
    #  bool QWheelEvent::isEndEvent() const
    ritual = 'ritual_ZNK11QWheelEvent10isEndEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QWheelEvent10isEndEventEv'
    return self.uglySide.call(ritual)

  def source(self) -> Qt.MouseEventSource:
    """
    Calls Qt's 'Qt::MouseEventSource QWheelEvent::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#source

    Returns
    -------

    Qt.MouseEventSource
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.MouseEventSource(number)' gives.
    """
    #  Qt::MouseEventSource QWheelEvent::source() const
    return Qt.MouseEventSource(self.uglySide.call(
        'ritual_ZNK11QWheelEvent6sourceEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pixelDelta.SET
  def _setM_pixelDelta(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QWheelEvent::m_pixelDelta'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_pixelDelta', value, QPoint)
    #  writes the data member QPoint QWheelEvent::m_pixelDelta
    self.uglySide.call(
        'ritual_set_11QWheelEvent12m_pixelDelta', self._valueOf(value),
    )

  @m_angleDelta.SET
  def _setM_angleDelta(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QWheelEvent::m_angleDelta'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_angleDelta', value, QPoint)
    #  writes the data member QPoint QWheelEvent::m_angleDelta
    self.uglySide.call(
        'ritual_set_11QWheelEvent12m_angleDelta', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWheelEvent:
    """
    Gives a new QWheelEvent made by Qt's copy constructor: a C++ QWheelEvent
    of its own, which Python owns, holding what this one holds.
    """
    return QWheelEvent(self)

  def __deepcopy__(self, memo: dict) -> QWheelEvent:
    """As '__copy__': C++ copies a QWheelEvent whole."""
    return QWheelEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QWheelEvent) -> None:
    """
    Calls Qt's 'QWheelEvent::QWheelEvent(const QWheelEvent &a0)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#QWheelEvent

    Parameters
    ----------

    a0 : QWheelEvent
      Passed on as a value: Qt reads the C++ QWheelEvent, which stays
      Python's own.
    """
    #  QWheelEvent::QWheelEvent(const QWheelEvent &a0)
    self._noteCreation(QWheelEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QWheelEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(
      QPointF, QPointF, QPoint, QPoint, Qt.MouseButtons,
      Qt.KeyboardModifiers, Qt.ScrollPhase, bool,
  )
  @overload(
      QPointF, QPointF, QPoint, QPoint, Qt.MouseButtons,
      Qt.KeyboardModifiers, Qt.ScrollPhase, bool, Qt.MouseEventSource,
  )
  @overload(
      QPointF, QPointF, QPoint, QPoint, Qt.MouseButtons,
      Qt.KeyboardModifiers, Qt.ScrollPhase, bool, Qt.MouseEventSource,
      QPointingDevice,
  )
  @overload(
      QPointF, QPointF, QPoint, QPoint, Qt.MouseButtons,
      Qt.KeyboardModifiers, Qt.ScrollPhase, bool, Qt.MouseEventSource,
      NoneType,
  )
  def __init__(
      self,
      pos: QPointF,
      globalPos: QPointF,
      pixelDelta: QPoint,
      angleDelta: QPoint,
      buttons: Qt.MouseButtons,
      modifiers: Qt.KeyboardModifiers,
      phase: Qt.ScrollPhase,
      inverted: bool,
      source: Qt.MouseEventSource = (
          Qt.MouseEventSource.MouseEventNotSynthesized),
      device: Optional[QPointingDevice] = ...,
  ) -> None:
    """
    Calls Qt's 'QWheelEvent::QWheelEvent(const QPointF &pos, const QPointF
    &globalPos, QPoint pixelDelta, QPoint angleDelta, Qt::MouseButtons
    buttons, Qt::KeyboardModifiers modifiers, Qt::ScrollPhase phase, bool
    inverted, Qt::MouseEventSource source, const QPointingDevice *device)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qwheelevent.html#QWheelEvent

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    pixelDelta : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    angleDelta : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    buttons : Qt.MouseButtons
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    phase : Qt.ScrollPhase
      Passed on as its number.

    inverted : bool
      Passed on as it is.

    source : Qt.MouseEventSource
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseEventSource.MouseEventNotSynthesized.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: what
      'QPointingDevice.primaryPointingDevice()' gives is then passed on.
    """
    #  QWheelEvent::QWheelEvent(const QPointF &pos, const QPointF &globalPos,
    #      QPoint pixelDelta, QPoint angleDelta, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers, Qt::ScrollPhase phase, bool
    #      inverted, Qt::MouseEventSource source, const QPointingDevice
    #      *device)
    if device is ...:
      from . import QPointingDevice
      device = QPointingDevice.primaryPointingDevice()
    self._noteCreation(QWheelEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QWheelEventC1ERK7QPointFS2_6QPointS3_6QFlagsIN2Qt11Mous'
        'eButtonEES4_INS5_16KeyboardModifierEENS5_11ScrollPhaseEbNS5_16Mous'
        'eEventSourceEPK15QPointingDevice',
        self._valueOf(pos), self._valueOf(globalPos),
        self._valueOf(pixelDelta), self._valueOf(angleDelta), buttons.value,
        modifiers.value, phase.value, inverted, source.value,
        self._addressOf(device),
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
