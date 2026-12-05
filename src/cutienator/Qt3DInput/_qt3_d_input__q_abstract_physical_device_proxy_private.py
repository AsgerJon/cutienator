"""
Qt3DInput::QAbstractPhysicalDeviceProxyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qabstractphysicaldeviceproxy_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DInput::QAbstractPhysicalDeviceProxyPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractPhysicalDeviceProxyPrivate(Qt3DInput.QAbstractPhysicalDevicePrivate):
  """
  The cute side of Qt's Qt3DInput::QAbstractPhysicalDeviceProxyPrivate: a
  plain Python object standing in front of one C++
  Qt3DInput::QAbstractPhysicalDeviceProxyPrivate.

  It is built on the cute 'Qt3DInput::QAbstractPhysicalDevicePrivate', as
  Qt's Qt3DInput::QAbstractPhysicalDeviceProxyPrivate is built on Qt's
  Qt3DInput::QAbstractPhysicalDevicePrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::QAbstractPhysicalDeviceProxyPrivate that
  has a ritual and that Python can call so far, 4 names in all: 'q_func',
  'setDevice', 'resetDevice', 'setStatus'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  Qt3DInput::QAbstractPhysicalDeviceProxyPrivate that Python can read are
  attributes, 3 in all: 'm_deviceName', 'm_status', 'm_device'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::
    ~QAbstractPhysicalDeviceProxyPrivate()': the destructor: Python never
    removes a C++ Qt3DInput::QAbstractPhysicalDeviceProxyPrivate.
  - Qt's 'const QAbstractPhysicalDeviceProxy
    *Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::q_func() const': takes
    in Python what 'QAbstractPhysicalDeviceProxy
    *Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DInput::QAbstractPhysicalDeviceProxyPrivate is created at the
    first use, not by 'Qt3DInput::QAbstractPhysicalDeviceProxyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QAbstractPhysicalDeviceProxyPrivate'

  #  A C++ Qt3DInput::QAbstractPhysicalDeviceProxyPrivate Python makes is of
  #  a Cute++ class, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QAbstractPhysicalDeviceProxyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QAbstractPhysicalDeviceProxyPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_deviceName = Field()
  m_status = Field()
  m_device = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_deviceName.GET
  def _getM_deviceName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_deviceName'.
    """
    #  reads the data member QString
    #      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_deviceName
    return self.uglySide.call(
        'ritual_get_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate12m_devi'
        'ceName',
    )

  @m_status.GET
  def _getM_status(
      self,
  ) -> Qt3DInput.QAbstractPhysicalDeviceProxy.DeviceStatus:
    """
    Reads Qt's data member
    'Qt3DInput::QAbstractPhysicalDeviceProxy::DeviceStatus
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_status'.
    """
    #  reads the data member QAbstractPhysicalDeviceProxy::DeviceStatus
    #      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_status
    return Qt3DInput.QAbstractPhysicalDeviceProxy.DeviceStatus(
        self.uglySide.call(
            'ritual_get_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate8m_s'
            'tatus',
        ))

  @m_device.GET
  def _getM_device(self) -> Optional[Qt3DInput.QAbstractPhysicalDevice]:
    """
    Reads Qt's data member 'Qt3DInput::QAbstractPhysicalDevice *
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_device'.
    """
    #  reads the data member QAbstractPhysicalDevice *
    #      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_device
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate8m_devic'
        'e',
    )
    return Qt3DInput.QAbstractPhysicalDevice._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_deviceName.SET
  def _setM_deviceName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_deviceName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_deviceName', value, str)
    #  writes the data member QString
    #      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_deviceName
    self.uglySide.call(
        'ritual_set_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate12m_devi'
        'ceName',
        value,
    )

  @m_status.SET
  def _setM_status(
      self,
      value: Qt3DInput.QAbstractPhysicalDeviceProxy.DeviceStatus,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DInput::QAbstractPhysicalDeviceProxy::DeviceStatus
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_status'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DInput.QAbstractPhysicalDeviceProxy.DeviceStatus):
      raise TypeException(
          'm_status', value, Qt3DInput.QAbstractPhysicalDeviceProxy.DeviceStatus)
    #  writes the data member QAbstractPhysicalDeviceProxy::DeviceStatus
    #      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_status
    self.uglySide.call(
        'ritual_set_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate8m_statu'
        's',
        value.value,
    )

  @m_device.SET
  def _setM_device(self, value: Qt3DInput.QAbstractPhysicalDevice) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAbstractPhysicalDevice *
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_device'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAbstractPhysicalDevice, NoneType)):
      raise TypeException(
          'm_device', value, Qt3DInput.QAbstractPhysicalDevice, NoneType)
    #  writes the data member QAbstractPhysicalDevice *
    #      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_device
    self.uglySide.call(
        'ritual_set_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate8m_devic'
        'e',
        self._addressOf(value),
    )

  @overload(WAIT['Qt3DInput.QAbstractPhysicalDevice'])
  @overload(NoneType)
  def setDevice(
      self,
      device: Optional[Qt3DInput.QAbstractPhysicalDevice],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::setDevice(
    QAbstractPhysicalDevice *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldeviceproxyprivate.html

    Parameters
    ----------

    device : Optional[Qt3DInput.QAbstractPhysicalDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::setDevice(
    #      QAbstractPhysicalDevice *device)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate9setDevice'
        'EPNS_23QAbstractPhysicalDeviceE',
        self._addressOf(device),
    )

  @overload(Qt3DInput.QAbstractPhysicalDeviceProxy.DeviceStatus)
  def setStatus(
      self,
      status: Qt3DInput.QAbstractPhysicalDeviceProxy.DeviceStatus,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::setStatus(
    QAbstractPhysicalDeviceProxy::DeviceStatus status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldeviceproxyprivate.html

    Parameters
    ----------

    status : Qt3DInput.QAbstractPhysicalDeviceProxy.DeviceStatus
      Passed on as its number.
    """
    #  void Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::setStatus(
    #      QAbstractPhysicalDeviceProxy::DeviceStatus status)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate9setStatus'
        'ENS_28QAbstractPhysicalDeviceProxy12DeviceStatusE',
        status.value,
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

  @overload(str)
  def __init__(self, deviceName: str) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::
    QAbstractPhysicalDeviceProxyPrivate(const QString &deviceName)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldeviceproxyprivate.html

    Parameters
    ----------

    deviceName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::
    #      QAbstractPhysicalDeviceProxyPrivate(const QString &deviceName)
    self._noteCreation(
        QAbstractPhysicalDeviceProxyPrivate, lambda: Rituals.callFrom(
            'Qt3DInput',
            'ritual_ZN9Qt3DInput35QAbstractPhysicalDeviceProxyPrivateC1ERK7'
            'QString',
            deviceName,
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

  def q_func(self) -> Optional[Qt3DInput.QAbstractPhysicalDeviceProxy]:
    """
    Calls Qt's 'QAbstractPhysicalDeviceProxy
    *Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldeviceproxyprivate.html

    Returns
    -------

    Optional[Qt3DInput.QAbstractPhysicalDeviceProxy]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractPhysicalDeviceProxy
    #      *Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate6q_funcEv',
    )
    return Qt3DInput.QAbstractPhysicalDeviceProxy._cuteAt(address)

  @overload(WAIT['Qt3DInput.QAbstractPhysicalDevice'])
  @overload(NoneType)
  def resetDevice(
      self,
      device: Optional[Qt3DInput.QAbstractPhysicalDevice],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::resetDevice(
    QAbstractPhysicalDevice *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldeviceproxyprivate.html

    Parameters
    ----------

    device : Optional[Qt3DInput.QAbstractPhysicalDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::resetDevice(
    #      QAbstractPhysicalDevice *device)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate11resetDev'
        'iceEPNS_23QAbstractPhysicalDeviceE',
        self._addressOf(device),
    )
