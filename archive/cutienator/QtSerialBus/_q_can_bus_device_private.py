"""
QCanBusDevicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qcanbusdevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QCanBusDevicePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from . import QCanBusDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QCanBusDevicePrivate(QObjectPrivate):
  """
  The cute side of Qt's QCanBusDevicePrivate: a plain Python object standing
  in front of one C++ QCanBusDevicePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QCanBusDevicePrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCanBusDevicePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QCanBusDevicePrivate that Python can read are attributes, 7 in all:
  'lastError', 'state', 'errorText', 'incomingFrames', 'outgoingFrames',
  'waitForReceivedEntered', 'waitForWrittenEntered'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCanBusDevice *QCanBusDevicePrivate::q_func() const': takes
    in Python what 'QCanBusDevice *QCanBusDevicePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QCanBusDevicePrivate is created at the first use, not by
    'QCanBusDevicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCanBusDevicePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanBusDevicePrivate'

  #  A C++ QCanBusDevicePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCanBusDevicePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanBusDevicePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  lastError = Field()
  state = Field()
  errorText = Field()
  incomingFrames = Field()
  outgoingFrames = Field()
  waitForReceivedEntered = Field()
  waitForWrittenEntered = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastError.GET
  def _getLastError(self) -> QCanBusDevice.CanBusError:
    """
    Reads Qt's data member 'QCanBusDevice::CanBusError
    QCanBusDevicePrivate::lastError'.
    """
    #  reads the data member QCanBusDevice::CanBusError
    #      QCanBusDevicePrivate::lastError
    return QCanBusDevice.CanBusError(self.uglySide.call(
        'ritual_get_20QCanBusDevicePrivate9lastError',
    ))

  @state.GET
  def _getState(self) -> QCanBusDevice.CanBusDeviceState:
    """
    Reads Qt's data member 'QCanBusDevice::CanBusDeviceState
    QCanBusDevicePrivate::state'.
    """
    #  reads the data member QCanBusDevice::CanBusDeviceState
    #      QCanBusDevicePrivate::state
    return QCanBusDevice.CanBusDeviceState(self.uglySide.call(
        'ritual_get_20QCanBusDevicePrivate5state',
    ))

  @errorText.GET
  def _getErrorText(self) -> str:
    """
    Reads Qt's data member 'QString QCanBusDevicePrivate::errorText'.
    """
    #  reads the data member QString QCanBusDevicePrivate::errorText
    return self.uglySide.call('ritual_get_20QCanBusDevicePrivate9errorText')

  @incomingFrames.GET
  def _getIncomingFrames(self) -> QList[QCanBusFrame]:
    """
    Reads Qt's data member 'QList<QCanBusFrame>
    QCanBusDevicePrivate::incomingFrames' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QCanBusDevicePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QCanBusFrame>
    #      QCanBusDevicePrivate::incomingFrames
    address = self.uglySide.call(
        'ritual_get_20QCanBusDevicePrivate14incomingFrames',
    )
    from . import QCanBusFrame
    return QList[QCanBusFrame]._cuteInside(address, self)

  @outgoingFrames.GET
  def _getOutgoingFrames(self) -> QList[QCanBusFrame]:
    """
    Reads Qt's data member 'QList<QCanBusFrame>
    QCanBusDevicePrivate::outgoingFrames' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QCanBusDevicePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QCanBusFrame>
    #      QCanBusDevicePrivate::outgoingFrames
    address = self.uglySide.call(
        'ritual_get_20QCanBusDevicePrivate14outgoingFrames',
    )
    from . import QCanBusFrame
    return QList[QCanBusFrame]._cuteInside(address, self)

  @waitForReceivedEntered.GET
  def _getWaitForReceivedEntered(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCanBusDevicePrivate::waitForReceivedEntered'.
    """
    #  reads the data member bool
    #      QCanBusDevicePrivate::waitForReceivedEntered
    return self.uglySide.call(
        'ritual_get_20QCanBusDevicePrivate22waitForReceivedEntered',
    )

  @waitForWrittenEntered.GET
  def _getWaitForWrittenEntered(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCanBusDevicePrivate::waitForWrittenEntered'.
    """
    #  reads the data member bool QCanBusDevicePrivate::waitForWrittenEntered
    return self.uglySide.call(
        'ritual_get_20QCanBusDevicePrivate21waitForWrittenEntered',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastError.SET
  def _setLastError(self, value: QCanBusDevice.CanBusError) -> None:
    """
    Writes Qt's data member 'QCanBusDevice::CanBusError
    QCanBusDevicePrivate::lastError'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QCanBusDevice.CanBusError):
      raise TypeException('lastError', value, QCanBusDevice.CanBusError)
    #  writes the data member QCanBusDevice::CanBusError
    #      QCanBusDevicePrivate::lastError
    self.uglySide.call(
        'ritual_set_20QCanBusDevicePrivate9lastError', value.value,
    )

  @state.SET
  def _setState(self, value: QCanBusDevice.CanBusDeviceState) -> None:
    """
    Writes Qt's data member 'QCanBusDevice::CanBusDeviceState
    QCanBusDevicePrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QCanBusDevice.CanBusDeviceState):
      raise TypeException('state', value, QCanBusDevice.CanBusDeviceState)
    #  writes the data member QCanBusDevice::CanBusDeviceState
    #      QCanBusDevicePrivate::state
    self.uglySide.call(
        'ritual_set_20QCanBusDevicePrivate5state', value.value,
    )

  @errorText.SET
  def _setErrorText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanBusDevicePrivate::errorText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorText', value, str)
    #  writes the data member QString QCanBusDevicePrivate::errorText
    self.uglySide.call('ritual_set_20QCanBusDevicePrivate9errorText', value)

  @incomingFrames.SET
  def _setIncomingFrames(self, value: QList[QCanBusFrame]) -> None:
    """
    Writes Qt's data member 'QList<QCanBusFrame>
    QCanBusDevicePrivate::incomingFrames'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QCanBusFrame
    if isinstance(value, (list, tuple)):
      value = QList[QCanBusFrame](value)
    if not isinstance(value, QList[QCanBusFrame]):
      raise TypeException('incomingFrames', value, QList[QCanBusFrame])
    #  writes the data member QList<QCanBusFrame>
    #      QCanBusDevicePrivate::incomingFrames
    self.uglySide.call(
        'ritual_set_20QCanBusDevicePrivate14incomingFrames',
        self._valueOf(value),
    )

  @outgoingFrames.SET
  def _setOutgoingFrames(self, value: QList[QCanBusFrame]) -> None:
    """
    Writes Qt's data member 'QList<QCanBusFrame>
    QCanBusDevicePrivate::outgoingFrames'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QCanBusFrame
    if isinstance(value, (list, tuple)):
      value = QList[QCanBusFrame](value)
    if not isinstance(value, QList[QCanBusFrame]):
      raise TypeException('outgoingFrames', value, QList[QCanBusFrame])
    #  writes the data member QList<QCanBusFrame>
    #      QCanBusDevicePrivate::outgoingFrames
    self.uglySide.call(
        'ritual_set_20QCanBusDevicePrivate14outgoingFrames',
        self._valueOf(value),
    )

  @waitForReceivedEntered.SET
  def _setWaitForReceivedEntered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCanBusDevicePrivate::waitForReceivedEntered'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('waitForReceivedEntered', value, bool)
    #  writes the data member bool
    #      QCanBusDevicePrivate::waitForReceivedEntered
    self.uglySide.call(
        'ritual_set_20QCanBusDevicePrivate22waitForReceivedEntered', value,
    )

  @waitForWrittenEntered.SET
  def _setWaitForWrittenEntered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCanBusDevicePrivate::waitForWrittenEntered'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('waitForWrittenEntered', value, bool)
    #  writes the data member bool
    #      QCanBusDevicePrivate::waitForWrittenEntered
    self.uglySide.call(
        'ritual_set_20QCanBusDevicePrivate21waitForWrittenEntered', value,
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
    'QCanBusDevicePrivate::QCanBusDevicePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanbusdeviceprivate.html#QCanBusDevicePrivate
    """
    #  QCanBusDevicePrivate::QCanBusDevicePrivate()
    self._noteCreation(QCanBusDevicePrivate, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN20QCanBusDevicePrivateC1Ev',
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

  def q_func(self) -> Optional[QCanBusDevice]:
    """
    Calls Qt's 'QCanBusDevice *QCanBusDevicePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusdeviceprivate.html#q_func

    Returns
    -------

    Optional[QCanBusDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanBusDevice *QCanBusDevicePrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QCanBusDevicePrivate6q_funcEv')
    return QCanBusDevice._cuteAt(address)
