"""
QMouseEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent, QList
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


class QMouseEvent(QSinglePointEvent):
  """
  The cute side of Qt's QMouseEvent: a plain Python object standing in front
  of one C++ QMouseEvent.

  It is built on the cute 'QSinglePointEvent', as Qt's QMouseEvent is built
  on Qt's QSinglePointEvent, and has everything that class has.

  C++ hands a QMouseEvent around as a copy, so every C++ QMouseEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMouseEvent that has a ritual and that Python can
  call so far, 12 names in all: 'clone', 'pos', 'globalPos', 'x', 'y',
  'globalX', 'globalY', 'localPos', 'windowPos', 'screenPos', 'source',
  'flags'. It can be made from Python, in 5 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMouseEvent &QMouseEvent::operator=(const QMouseEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QMouseEvent::~QMouseEvent()': the destructor: Python removes its
    C++ QMouseEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 21 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QMouseEvent is created at the first use, not by
    'QMouseEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMouseEvent back gives a copy the ritual made for
    Python, in a new cute QMouseEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMouseEvent'

  #  A C++ QMouseEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMouseEvent'

  #  Qt's '~QMouseEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QMouseEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QMouseEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def clone(self) -> Optional[QMouseEvent]:
    """
    Calls Qt's 'QMouseEvent *QMouseEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#clone

    Returns
    -------

    Optional[QMouseEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMouseEvent *QMouseEvent::clone() const
    ritual = 'ritual_ZNK11QMouseEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QMouseEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QMouseEvent._cuteAt(address)

  def pos(self) -> QPoint:
    """
    Calls Qt's 'QPoint QMouseEvent::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#pos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QMouseEvent::pos() const
    address = self.uglySide.call('ritual_ZNK11QMouseEvent3posEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def globalPos(self) -> QPoint:
    """
    Calls Qt's 'QPoint QMouseEvent::globalPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#globalPos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QMouseEvent::globalPos() const
    address = self.uglySide.call('ritual_ZNK11QMouseEvent9globalPosEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def x(self) -> int:
    """
    Calls Qt's 'int QMouseEvent::x() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#x
    """
    #  int QMouseEvent::x() const
    return self.uglySide.call('ritual_ZNK11QMouseEvent1xEv')

  def y(self) -> int:
    """
    Calls Qt's 'int QMouseEvent::y() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#y
    """
    #  int QMouseEvent::y() const
    return self.uglySide.call('ritual_ZNK11QMouseEvent1yEv')

  def globalX(self) -> int:
    """
    Calls Qt's 'int QMouseEvent::globalX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#globalX
    """
    #  int QMouseEvent::globalX() const
    return self.uglySide.call('ritual_ZNK11QMouseEvent7globalXEv')

  def globalY(self) -> int:
    """
    Calls Qt's 'int QMouseEvent::globalY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#globalY
    """
    #  int QMouseEvent::globalY() const
    return self.uglySide.call('ritual_ZNK11QMouseEvent7globalYEv')

  def localPos(self) -> QPointF:
    """
    Calls Qt's 'QPointF QMouseEvent::localPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#localPos

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QMouseEvent::localPos() const
    address = self.uglySide.call('ritual_ZNK11QMouseEvent8localPosEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def windowPos(self) -> QPointF:
    """
    Calls Qt's 'QPointF QMouseEvent::windowPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#windowPos

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QMouseEvent::windowPos() const
    address = self.uglySide.call('ritual_ZNK11QMouseEvent9windowPosEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def screenPos(self) -> QPointF:
    """
    Calls Qt's 'QPointF QMouseEvent::screenPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#screenPos

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QMouseEvent::screenPos() const
    address = self.uglySide.call('ritual_ZNK11QMouseEvent9screenPosEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def source(self) -> Qt.MouseEventSource:
    """
    Calls Qt's 'Qt::MouseEventSource QMouseEvent::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#source

    Returns
    -------

    Qt.MouseEventSource
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.MouseEventSource(number)' gives.
    """
    #  Qt::MouseEventSource QMouseEvent::source() const
    return Qt.MouseEventSource(self.uglySide.call(
        'ritual_ZNK11QMouseEvent6sourceEv',
    ))

  def flags(self) -> Qt.MouseEventFlags:
    """
    Calls Qt's 'Qt::MouseEventFlags QMouseEvent::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#flags

    Returns
    -------

    Qt.MouseEventFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::MouseEventFlags QMouseEvent::flags() const
    return Qt.MouseEventFlags(self.uglySide.call(
        'ritual_ZNK11QMouseEvent5flagsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMouseEvent:
    """
    Gives a new QMouseEvent made by Qt's copy constructor: a C++ QMouseEvent
    of its own, which Python owns, holding what this one holds.
    """
    return QMouseEvent(self)

  def __deepcopy__(self, memo: dict) -> QMouseEvent:
    """As '__copy__': C++ copies a QMouseEvent whole."""
    return QMouseEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QMouseEvent) -> None:
    """
    Notes what was given, for Qt's 'QMouseEvent::QMouseEvent(const
    QMouseEvent &a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#QMouseEvent

    Parameters
    ----------

    a0 : QMouseEvent
      Passed on as a value: Qt reads the C++ QMouseEvent, which stays
      Python's own.
    """
    #  QMouseEvent::QMouseEvent(const QMouseEvent &a0)
    self._noteCreation(QMouseEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QMouseEventC1ERKS_', self._valueOf(a0),
    ))

  @overload(
      QEvent.Type, QPointF, Qt.MouseButton, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  @overload(
      QEvent.Type, QPointF, Qt.MouseButton, Qt.MouseButtons,
      Qt.KeyboardModifiers, QPointingDevice,
  )
  @overload(
      QEvent.Type, QPointF, Qt.MouseButton, Qt.MouseButtons,
      Qt.KeyboardModifiers, NoneType,
  )
  def __init__(
      self,
      type: QEvent.Type,
      localPos: QPointF,
      button: Qt.MouseButton,
      buttons: Qt.MouseButtons,
      modifiers: Qt.KeyboardModifiers,
      device: Optional[QPointingDevice] = ...,
  ) -> None:
    """
    Notes what was given, for Qt's 'QMouseEvent::QMouseEvent(Type type, const
    QPointF &localPos, Qt::MouseButton button, Qt::MouseButtons buttons,
    Qt::KeyboardModifiers modifiers, const QPointingDevice *device)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#QMouseEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    button : Qt.MouseButton
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: what
      'QPointingDevice.primaryPointingDevice()' gives is then passed on.
    """
    #  QMouseEvent::QMouseEvent(Type type, const QPointF &localPos,
    #      Qt::MouseButton button, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers, const QPointingDevice *device)
    if device is ...:
      from . import QPointingDevice
      device = QPointingDevice.primaryPointingDevice()
    self._noteCreation(QMouseEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QMouseEventC1EN6QEvent4TypeERK7QPointFN2Qt11MouseButton'
        'E6QFlagsIS6_ES7_INS5_16KeyboardModifierEEPK15QPointingDevice',
        type.value, self._valueOf(localPos, 'QPointF'), button.value,
        buttons.value, modifiers.value, self._addressOf(device),
    ))

  @overload(
      QEvent.Type, QPointF, QPointF, Qt.MouseButton, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  @overload(
      QEvent.Type, QPointF, QPointF, Qt.MouseButton, Qt.MouseButtons,
      Qt.KeyboardModifiers, QPointingDevice,
  )
  @overload(
      QEvent.Type, QPointF, QPointF, Qt.MouseButton, Qt.MouseButtons,
      Qt.KeyboardModifiers, NoneType,
  )
  def __init__(
      self,
      type: QEvent.Type,
      localPos: QPointF,
      globalPos: QPointF,
      button: Qt.MouseButton,
      buttons: Qt.MouseButtons,
      modifiers: Qt.KeyboardModifiers,
      device: Optional[QPointingDevice] = ...,
  ) -> None:
    """
    Notes what was given, for Qt's 'QMouseEvent::QMouseEvent(Type type, const
    QPointF &localPos, const QPointF &globalPos, Qt::MouseButton button,
    Qt::MouseButtons buttons, Qt::KeyboardModifiers modifiers, const
    QPointingDevice *device)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#QMouseEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    button : Qt.MouseButton
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: what
      'QPointingDevice.primaryPointingDevice()' gives is then passed on.
    """
    #  QMouseEvent::QMouseEvent(Type type, const QPointF &localPos, const
    #      QPointF &globalPos, Qt::MouseButton button, Qt::MouseButtons
    #      buttons, Qt::KeyboardModifiers modifiers, const QPointingDevice
    #      *device)
    if device is ...:
      from . import QPointingDevice
      device = QPointingDevice.primaryPointingDevice()
    self._noteCreation(QMouseEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QMouseEventC1EN6QEvent4TypeERK7QPointFS4_N2Qt11MouseBut'
        'tonE6QFlagsIS6_ES7_INS5_16KeyboardModifierEEPK15QPointingDevice',
        type.value, self._valueOf(localPos, 'QPointF'),
        self._valueOf(globalPos, 'QPointF'), button.value, buttons.value,
        modifiers.value, self._addressOf(device),
    ))

  @overload(
      QEvent.Type, QPointF, QPointF, QPointF, Qt.MouseButton,
      Qt.MouseButtons, Qt.KeyboardModifiers,
  )
  @overload(
      QEvent.Type, QPointF, QPointF, QPointF, Qt.MouseButton,
      Qt.MouseButtons, Qt.KeyboardModifiers, QPointingDevice,
  )
  @overload(
      QEvent.Type, QPointF, QPointF, QPointF, Qt.MouseButton,
      Qt.MouseButtons, Qt.KeyboardModifiers, NoneType,
  )
  def __init__(
      self,
      type: QEvent.Type,
      localPos: QPointF,
      scenePos: QPointF,
      globalPos: QPointF,
      button: Qt.MouseButton,
      buttons: Qt.MouseButtons,
      modifiers: Qt.KeyboardModifiers,
      device: Optional[QPointingDevice] = ...,
  ) -> None:
    """
    Notes what was given, for Qt's 'QMouseEvent::QMouseEvent(Type type, const
    QPointF &localPos, const QPointF &scenePos, const QPointF &globalPos,
    Qt::MouseButton button, Qt::MouseButtons buttons, Qt::KeyboardModifiers
    modifiers, const QPointingDevice *device)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#QMouseEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    button : Qt.MouseButton
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: what
      'QPointingDevice.primaryPointingDevice()' gives is then passed on.
    """
    #  QMouseEvent::QMouseEvent(Type type, const QPointF &localPos, const
    #      QPointF &scenePos, const QPointF &globalPos, Qt::MouseButton
    #      button, Qt::MouseButtons buttons, Qt::KeyboardModifiers modifiers,
    #      const QPointingDevice *device)
    if device is ...:
      from . import QPointingDevice
      device = QPointingDevice.primaryPointingDevice()
    self._noteCreation(QMouseEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QMouseEventC1EN6QEvent4TypeERK7QPointFS4_S4_N2Qt11Mouse'
        'ButtonE6QFlagsIS6_ES7_INS5_16KeyboardModifierEEPK15QPointingDevice',
        type.value, self._valueOf(localPos, 'QPointF'),
        self._valueOf(scenePos, 'QPointF'), self._valueOf(globalPos,
        'QPointF'), button.value, buttons.value, modifiers.value,
        self._addressOf(device),
    ))

  @overload(
      QEvent.Type, QPointF, QPointF, QPointF, Qt.MouseButton,
      Qt.MouseButtons, Qt.KeyboardModifiers, Qt.MouseEventSource,
  )
  @overload(
      QEvent.Type, QPointF, QPointF, QPointF, Qt.MouseButton,
      Qt.MouseButtons, Qt.KeyboardModifiers, Qt.MouseEventSource,
      QPointingDevice,
  )
  @overload(
      QEvent.Type, QPointF, QPointF, QPointF, Qt.MouseButton,
      Qt.MouseButtons, Qt.KeyboardModifiers, Qt.MouseEventSource, NoneType,
  )
  def __init__(
      self,
      type: QEvent.Type,
      localPos: QPointF,
      scenePos: QPointF,
      globalPos: QPointF,
      button: Qt.MouseButton,
      buttons: Qt.MouseButtons,
      modifiers: Qt.KeyboardModifiers,
      source: Qt.MouseEventSource,
      device: Optional[QPointingDevice] = ...,
  ) -> None:
    """
    Notes what was given, for Qt's 'QMouseEvent::QMouseEvent(Type type, const
    QPointF &localPos, const QPointF &scenePos, const QPointF &globalPos,
    Qt::MouseButton button, Qt::MouseButtons buttons, Qt::KeyboardModifiers
    modifiers, Qt::MouseEventSource source, const QPointingDevice *device)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmouseevent.html#QMouseEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    button : Qt.MouseButton
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    source : Qt.MouseEventSource
      Passed on as its number.

    device : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: what
      'QPointingDevice.primaryPointingDevice()' gives is then passed on.
    """
    #  QMouseEvent::QMouseEvent(Type type, const QPointF &localPos, const
    #      QPointF &scenePos, const QPointF &globalPos, Qt::MouseButton
    #      button, Qt::MouseButtons buttons, Qt::KeyboardModifiers modifiers,
    #      Qt::MouseEventSource source, const QPointingDevice *device)
    if device is ...:
      from . import QPointingDevice
      device = QPointingDevice.primaryPointingDevice()
    self._noteCreation(QMouseEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QMouseEventC1EN6QEvent4TypeERK7QPointFS4_S4_N2Qt11Mouse'
        'ButtonE6QFlagsIS6_ES7_INS5_16KeyboardModifierEENS5_16MouseEventSou'
        'rceEPK15QPointingDevice',
        type.value, self._valueOf(localPos, 'QPointF'),
        self._valueOf(scenePos, 'QPointF'), self._valueOf(globalPos,
        'QPointF'), button.value, buttons.value, modifiers.value,
        source.value, self._addressOf(device),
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


#  Qt's 'QList<QMouseEvent *>': the list of QMouseEvent, which
#  'QList[QMouseEvent]' gives. It is made here, so that there is one as soon
#  as there can be a QMouseEvent.
QList.createSpecialization(
    QMouseEvent, 'address',
    make='ritual_list_make_QMouseEvent_ptr',
    add='ritual_list_add_QMouseEvent_ptr',
    size='ritual_list_size_QMouseEvent_ptr',
    at='ritual_list_at_QMouseEvent_ptr',
    drop='ritual_list_drop_QMouseEvent_ptr',
)
