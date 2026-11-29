"""
QInputEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import Qt, QEvent
from . import QInputDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QInputEvent(QEvent):
  """
  The cute side of Qt's QInputEvent: a plain Python object standing in front
  of one C++ QInputEvent.

  It is built on the cute 'QEvent', as Qt's QInputEvent is built on Qt's
  QEvent, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QInputEvent that has a ritual and that Python can
  call so far, 7 names in all: 'clone', 'device', 'deviceType', 'modifiers',
  'setModifiers', 'timestamp', 'setTimestamp'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QInputEvent that Python
  can read are attributes, 4 in all: 'm_dev', 'm_timeStamp', 'm_modState',
  'm_reserved'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QInputEvent &QInputEvent::operator=(const QInputEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QInputEvent::~QInputEvent()': the destructor: Python never removes
    a C++ QInputEvent.
  - Qt's 'QInputEvent::QInputEvent(Type type, PointerEventTag a1, const
    QInputDevice *dev, Qt::KeyboardModifiers modifiers)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QInputEvent::QInputEvent(Type type, SinglePointEventTag a1, const
    QInputDevice *dev, Qt::KeyboardModifiers modifiers)': takes a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QInputEvent is created at the first use, not by
    'QInputEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QInputEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QInputEvent'

  #  A C++ QInputEvent Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QInputEvent'

  #  The functions Qt calls itself that QInputEvent is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'setTimestamp': (
          ('_ZN11QInputEvent12setTimestampEy',
           ('nothing', 'nothing', ''),
           (
               ('unsigned long long', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QInputEvent, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_dev = Field()
  m_timeStamp = Field()
  m_modState = Field()
  m_reserved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dev.GET
  def _getM_dev(self) -> Optional[QInputDevice]:
    """
    Reads Qt's data member 'const QInputDevice * QInputEvent::m_dev'.
    """
    #  reads the data member const QInputDevice * QInputEvent::m_dev
    address = self.uglySide.call('ritual_get_11QInputEvent5m_dev')
    return QInputDevice._cuteAt(address)

  @m_timeStamp.GET
  def _getM_timeStamp(self) -> int:
    """
    Reads Qt's data member 'quint64 QInputEvent::m_timeStamp'.
    """
    #  reads the data member quint64 QInputEvent::m_timeStamp
    return self.uglySide.call('ritual_get_11QInputEvent11m_timeStamp')

  @m_modState.GET
  def _getM_modState(self) -> Qt.KeyboardModifiers:
    """
    Reads Qt's data member 'Qt::KeyboardModifiers QInputEvent::m_modState'.
    """
    #  reads the data member Qt::KeyboardModifiers QInputEvent::m_modState
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_get_11QInputEvent10m_modState',
    ))

  @m_reserved.GET
  def _getM_reserved(self) -> int:
    """
    Reads Qt's data member 'quint32 QInputEvent::m_reserved'.
    """
    #  reads the data member quint32 QInputEvent::m_reserved
    return self.uglySide.call('ritual_get_11QInputEvent10m_reserved')

  def clone(self) -> Optional[QInputEvent]:
    """
    Calls Qt's 'QInputEvent *QInputEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputevent.html#clone

    Returns
    -------

    Optional[QInputEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QInputEvent *QInputEvent::clone() const
    ritual = 'ritual_ZNK11QInputEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QInputEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QInputEvent._cuteAt(address)

  def device(self) -> Optional[QInputDevice]:
    """
    Calls Qt's 'const QInputDevice *QInputEvent::device() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputevent.html#device

    Returns
    -------

    Optional[QInputDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QInputDevice *QInputEvent::device() const
    address = self.uglySide.call('ritual_ZNK11QInputEvent6deviceEv')
    return QInputDevice._cuteAt(address)

  def deviceType(self) -> QInputDevice.DeviceType:
    """
    Calls Qt's 'QInputDevice::DeviceType QInputEvent::deviceType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputevent.html#deviceType

    Returns
    -------

    QInputDevice.DeviceType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QInputDevice.DeviceType(number)' gives.
    """
    #  QInputDevice::DeviceType QInputEvent::deviceType() const
    return QInputDevice.DeviceType(self.uglySide.call(
        'ritual_ZNK11QInputEvent10deviceTypeEv',
    ))

  def modifiers(self) -> Qt.KeyboardModifiers:
    """
    Calls Qt's 'Qt::KeyboardModifiers QInputEvent::modifiers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputevent.html#modifiers

    Returns
    -------

    Qt.KeyboardModifiers
      The value standing for the combination Qt gave back.
    """
    #  Qt::KeyboardModifiers QInputEvent::modifiers() const
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_ZNK11QInputEvent9modifiersEv',
    ))

  def timestamp(self) -> int:
    """
    Calls Qt's 'quint64 QInputEvent::timestamp() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinputevent.html#timestamp
    """
    #  quint64 QInputEvent::timestamp() const
    return self.uglySide.call('ritual_ZNK11QInputEvent9timestampEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dev.SET
  def _setM_dev(self, value: QInputDevice) -> None:
    """
    Writes Qt's data member 'const QInputDevice * QInputEvent::m_dev'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QInputDevice, NoneType)):
      raise TypeException('m_dev', value, QInputDevice, NoneType)
    #  writes the data member const QInputDevice * QInputEvent::m_dev
    self.uglySide.call(
        'ritual_set_11QInputEvent5m_dev', self._addressOf(value),
    )

  @m_timeStamp.SET
  def _setM_timeStamp(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QInputEvent::m_timeStamp'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_timeStamp', value, int)
    #  writes the data member quint64 QInputEvent::m_timeStamp
    self.uglySide.call('ritual_set_11QInputEvent11m_timeStamp', value)

  @m_modState.SET
  def _setM_modState(self, value: Qt.KeyboardModifiers) -> None:
    """
    Writes Qt's data member 'Qt::KeyboardModifiers QInputEvent::m_modState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.KeyboardModifiers):
      raise TypeException('m_modState', value, Qt.KeyboardModifiers)
    #  writes the data member Qt::KeyboardModifiers QInputEvent::m_modState
    self.uglySide.call('ritual_set_11QInputEvent10m_modState', value.value)

  @m_reserved.SET
  def _setM_reserved(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QInputEvent::m_reserved'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_reserved', value, int)
    #  writes the data member quint32 QInputEvent::m_reserved
    self.uglySide.call('ritual_set_11QInputEvent10m_reserved', value)

  @overload(Qt.KeyboardModifiers)
  def setModifiers(self, modifiers: Qt.KeyboardModifiers) -> None:
    """
    Calls Qt's 'void QInputEvent::setModifiers(Qt::KeyboardModifiers
    modifiers)'.

    Qt's own words: https://doc.qt.io/qt-6/qinputevent.html#setModifiers

    Parameters
    ----------

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.
    """
    #  void QInputEvent::setModifiers(Qt::KeyboardModifiers modifiers)
    self.uglySide.call(
        'ritual_ZN11QInputEvent12setModifiersE6QFlagsIN2Qt16KeyboardModifie'
        'rEE',
        modifiers.value,
    )

  @overload(int)
  def setTimestamp(self, timestamp: int) -> None:
    """
    Calls Qt's 'void QInputEvent::setTimestamp(quint64 timestamp)'.

    Qt's own words: https://doc.qt.io/qt-6/qinputevent.html#setTimestamp

    Parameters
    ----------

    timestamp : int
      Passed on as it is.
    """
    #  void QInputEvent::setTimestamp(quint64 timestamp)
    ritual = 'ritual_ZN11QInputEvent12setTimestampEy'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QInputEvent12setTimestampEy'
    self.uglySide.call(ritual, timestamp)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QInputEvent) -> None:
    """
    Notes what was given, for Qt's 'QInputEvent::QInputEvent(const
    QInputEvent &a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qinputevent.html#QInputEvent

    Parameters
    ----------

    a0 : QInputEvent
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QInputEvent::QInputEvent(const QInputEvent &a0)
    self._noteCreation(QInputEvent, lambda: Rituals.call(
        'ritual_ZN11QInputEventC1ERKS_', self._addressOf(a0),
    ))

  @overload(QEvent.Type, QInputDevice)
  @overload(QEvent.Type, NoneType)
  @overload(QEvent.Type, QInputDevice, Qt.KeyboardModifiers)
  @overload(QEvent.Type, NoneType, Qt.KeyboardModifiers)
  def __init__(
      self,
      type: QEvent.Type,
      m_dev: Optional[QInputDevice],
      modifiers: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> None:
    """
    Notes what was given, for Qt's 'QInputEvent::QInputEvent(Type type, const
    QInputDevice *m_dev, Qt::KeyboardModifiers modifiers)', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qinputevent.html#QInputEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    m_dev : Optional[QInputDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  QInputEvent::QInputEvent(Type type, const QInputDevice *m_dev,
    #      Qt::KeyboardModifiers modifiers)
    self._noteCreation(QInputEvent, lambda: Rituals.call(
        'ritual_ZN11QInputEventC1EN6QEvent4TypeEPK12QInputDevice6QFlagsIN2Q'
        't16KeyboardModifierEE',
        type.value, self._addressOf(m_dev), modifiers.value,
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
