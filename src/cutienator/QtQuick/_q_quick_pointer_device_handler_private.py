"""
QQuickPointerDeviceHandlerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpointerdevicehandler_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickPointerDeviceHandlerPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from ..QtGui import QInputDevice, QPointingDevice
from . import QQuickPointerHandlerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickPointerDeviceHandler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickPointerDeviceHandler = WAIT['QQuickPointerDeviceHandler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPointerDeviceHandlerPrivate(QQuickPointerHandlerPrivate):
  """
  The cute side of Qt's QQuickPointerDeviceHandlerPrivate: a plain Python
  object standing in front of one C++ QQuickPointerDeviceHandlerPrivate.

  It is built on the cute 'QQuickPointerHandlerPrivate', as Qt's
  QQuickPointerDeviceHandlerPrivate is built on Qt's
  QQuickPointerHandlerPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPointerDeviceHandlerPrivate that has a ritual
  and that Python can call so far, 2 names in all: 'q_func', 'get'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickPointerDeviceHandlerPrivate that Python can read are attributes, 4 in
  all: 'acceptedDevices', 'acceptedPointerTypes', 'acceptedButtons',
  'acceptedModifiers'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickPointerDeviceHandler
    *QQuickPointerDeviceHandlerPrivate::q_func() const': takes in Python what
    'QQuickPointerDeviceHandler *QQuickPointerDeviceHandlerPrivate::q_func()'
    takes.
  - Qt's 'const QQuickPointerDeviceHandlerPrivate
    *QQuickPointerDeviceHandlerPrivate::get(const QQuickPointerDeviceHandler
    *q)': takes in Python what 'QQuickPointerDeviceHandlerPrivate
    *QQuickPointerDeviceHandlerPrivate::get(QQuickPointerDeviceHandler *q)'
    takes.

  What to expect
  --------------

  - The C++ QQuickPointerDeviceHandlerPrivate is created at the first use,
    not by 'QQuickPointerDeviceHandlerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPointerDeviceHandlerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickPointerDeviceHandler)
  @overload(NoneType)
  def get(
      q: Optional[QQuickPointerDeviceHandler],
  ) -> Optional[QQuickPointerDeviceHandlerPrivate]:
    """
    Calls Qt's 'QQuickPointerDeviceHandlerPrivate
    *QQuickPointerDeviceHandlerPrivate::get(QQuickPointerDeviceHandler *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointerdevicehandlerprivate.html#get

    Parameters
    ----------

    q : Optional[QQuickPointerDeviceHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickPointerDeviceHandlerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPointerDeviceHandlerPrivate
    #      *QQuickPointerDeviceHandlerPrivate::get(QQuickPointerDeviceHandler
    #      *q)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN33QQuickPointerDeviceHandlerPrivate3getEP26QQuickPointerD'
        'eviceHandler',
        CuteMixin._addressOf(q),
    )
    return QQuickPointerDeviceHandlerPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPointerDeviceHandlerPrivate'

  #  A C++ QQuickPointerDeviceHandlerPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPointerDeviceHandlerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPointerDeviceHandlerPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  acceptedDevices = Field()
  acceptedPointerTypes = Field()
  acceptedButtons = Field()
  acceptedModifiers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @acceptedDevices.GET
  def _getAcceptedDevices(self) -> QInputDevice.DeviceTypes:
    """
    Reads Qt's data member 'QPointingDevice::DeviceTypes
    QQuickPointerDeviceHandlerPrivate::acceptedDevices'.
    """
    #  reads the data member QPointingDevice::DeviceTypes
    #      QQuickPointerDeviceHandlerPrivate::acceptedDevices
    return QInputDevice.DeviceTypes(self.uglySide.call(
        'ritual_get_33QQuickPointerDeviceHandlerPrivate15acceptedDevices',
    ))

  @acceptedPointerTypes.GET
  def _getAcceptedPointerTypes(self) -> QPointingDevice.PointerTypes:
    """
    Reads Qt's data member 'QPointingDevice::PointerTypes
    QQuickPointerDeviceHandlerPrivate::acceptedPointerTypes'.
    """
    #  reads the data member QPointingDevice::PointerTypes
    #      QQuickPointerDeviceHandlerPrivate::acceptedPointerTypes
    return QPointingDevice.PointerTypes(self.uglySide.call(
        'ritual_get_33QQuickPointerDeviceHandlerPrivate20acceptedPointerTyp'
        'es',
    ))

  @acceptedButtons.GET
  def _getAcceptedButtons(self) -> Qt.MouseButtons:
    """
    Reads Qt's data member 'Qt::MouseButtons
    QQuickPointerDeviceHandlerPrivate::acceptedButtons'.
    """
    #  reads the data member Qt::MouseButtons
    #      QQuickPointerDeviceHandlerPrivate::acceptedButtons
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_get_33QQuickPointerDeviceHandlerPrivate15acceptedButtons',
    ))

  @acceptedModifiers.GET
  def _getAcceptedModifiers(self) -> Qt.KeyboardModifiers:
    """
    Reads Qt's data member 'Qt::KeyboardModifiers
    QQuickPointerDeviceHandlerPrivate::acceptedModifiers'.
    """
    #  reads the data member Qt::KeyboardModifiers
    #      QQuickPointerDeviceHandlerPrivate::acceptedModifiers
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_get_33QQuickPointerDeviceHandlerPrivate17acceptedModifiers',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @acceptedDevices.SET
  def _setAcceptedDevices(self, value: QInputDevice.DeviceTypes) -> None:
    """
    Writes Qt's data member 'QPointingDevice::DeviceTypes
    QQuickPointerDeviceHandlerPrivate::acceptedDevices'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QInputDevice.DeviceTypes):
      raise TypeException('acceptedDevices', value, QInputDevice.DeviceTypes)
    #  writes the data member QPointingDevice::DeviceTypes
    #      QQuickPointerDeviceHandlerPrivate::acceptedDevices
    self.uglySide.call(
        'ritual_set_33QQuickPointerDeviceHandlerPrivate15acceptedDevices',
        value.value,
    )

  @acceptedPointerTypes.SET
  def _setAcceptedPointerTypes(
      self,
      value: QPointingDevice.PointerTypes,
  ) -> None:
    """
    Writes Qt's data member 'QPointingDevice::PointerTypes
    QQuickPointerDeviceHandlerPrivate::acceptedPointerTypes'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPointingDevice.PointerTypes):
      raise TypeException(
          'acceptedPointerTypes', value, QPointingDevice.PointerTypes)
    #  writes the data member QPointingDevice::PointerTypes
    #      QQuickPointerDeviceHandlerPrivate::acceptedPointerTypes
    self.uglySide.call(
        'ritual_set_33QQuickPointerDeviceHandlerPrivate20acceptedPointerTyp'
        'es',
        value.value,
    )

  @acceptedButtons.SET
  def _setAcceptedButtons(self, value: Qt.MouseButtons) -> None:
    """
    Writes Qt's data member 'Qt::MouseButtons
    QQuickPointerDeviceHandlerPrivate::acceptedButtons'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButtons):
      raise TypeException('acceptedButtons', value, Qt.MouseButtons)
    #  writes the data member Qt::MouseButtons
    #      QQuickPointerDeviceHandlerPrivate::acceptedButtons
    self.uglySide.call(
        'ritual_set_33QQuickPointerDeviceHandlerPrivate15acceptedButtons',
        value.value,
    )

  @acceptedModifiers.SET
  def _setAcceptedModifiers(self, value: Qt.KeyboardModifiers) -> None:
    """
    Writes Qt's data member 'Qt::KeyboardModifiers
    QQuickPointerDeviceHandlerPrivate::acceptedModifiers'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.KeyboardModifiers):
      raise TypeException('acceptedModifiers', value, Qt.KeyboardModifiers)
    #  writes the data member Qt::KeyboardModifiers
    #      QQuickPointerDeviceHandlerPrivate::acceptedModifiers
    self.uglySide.call(
        'ritual_set_33QQuickPointerDeviceHandlerPrivate17acceptedModifiers',
        value.value,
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
    'QQuickPointerDeviceHandlerPrivate::QQuickPointerDeviceHandlerPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointerdevicehandlerprivate.html
    """
    #  QQuickPointerDeviceHandlerPrivate::QQuickPointerDeviceHandlerPrivate()
    self._noteCreation(
        QQuickPointerDeviceHandlerPrivate, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN33QQuickPointerDeviceHandlerPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickPointerDeviceHandler]:
    """
    Calls Qt's 'QQuickPointerDeviceHandler
    *QQuickPointerDeviceHandlerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointerdevicehandlerprivate.html#q_func

    Returns
    -------

    Optional[QQuickPointerDeviceHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPointerDeviceHandler
    #      *QQuickPointerDeviceHandlerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN33QQuickPointerDeviceHandlerPrivate6q_funcEv',
    )
    from . import QQuickPointerDeviceHandler
    return QQuickPointerDeviceHandler._cuteAt(address)
