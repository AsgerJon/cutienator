"""
Qt3DInput::Input::PhysicalDeviceProxy binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/physicaldeviceproxy_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::Input::PhysicalDeviceProxy to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PhysicalDeviceProxy(Qt3DInput.Input.BackendNode):
  """
  The cute side of Qt's Qt3DInput::Input::PhysicalDeviceProxy: a plain Python
  object standing in front of one C++ Qt3DInput::Input::PhysicalDeviceProxy.

  It is built on the cute 'Qt3DInput::Input::BackendNode', as Qt's
  Qt3DInput::Input::PhysicalDeviceProxy is built on Qt's
  Qt3DInput::Input::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::PhysicalDeviceProxy that has a
  ritual and that Python can call so far, 7 names in all: 'cleanup',
  'deviceName', 'setManager', 'manager', 'setDevice', 'physicalDeviceId',
  'syncFromFrontEnd'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's Qt3DInput::Input::PhysicalDeviceProxy that Python
  can read are attributes, 3 in all: 'm_deviceName', 'm_manager',
  'm_physicalDeviceId'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::PhysicalDeviceProxy is created at the first
    use, not by 'Qt3DInput::Input::PhysicalDeviceProxy(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::Input::PhysicalDeviceProxy.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::PhysicalDeviceProxy'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::PhysicalDeviceProxy, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_deviceName = Field()
  m_manager = Field()
  m_physicalDeviceId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_deviceName.GET
  def _getM_deviceName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DInput::Input::PhysicalDeviceProxy::m_deviceName'.
    """
    #  reads the data member QString
    #      Qt3DInput::Input::PhysicalDeviceProxy::m_deviceName
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input19PhysicalDeviceProxy12m_deviceName',
    )

  @m_manager.GET
  def _getM_manager(
      self,
  ) -> Optional[Qt3DInput.Input.PhysicalDeviceProxyManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::PhysicalDeviceProxyManager *
    Qt3DInput::Input::PhysicalDeviceProxy::m_manager'.
    """
    #  reads the data member PhysicalDeviceProxyManager *
    #      Qt3DInput::Input::PhysicalDeviceProxy::m_manager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input19PhysicalDeviceProxy9m_manager',
    )
    return Qt3DInput.Input.PhysicalDeviceProxyManager._cuteAt(address)

  @m_physicalDeviceId.GET
  def _getM_physicalDeviceId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::Input::PhysicalDeviceProxy::m_physicalDeviceId' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DInput::Input::PhysicalDeviceProxy. It keeps this object
    alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DInput::Input::PhysicalDeviceProxy::m_physicalDeviceId
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input19PhysicalDeviceProxy18m_physicalDevice'
        'Id',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  def deviceName(self) -> str:
    """
    Calls Qt's 'QString Qt3DInput::Input::PhysicalDeviceProxy::deviceName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxy.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DInput::Input::PhysicalDeviceProxy::deviceName() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input19PhysicalDeviceProxy10deviceNameEv',
    )

  def manager(self) -> Optional[Qt3DInput.Input.PhysicalDeviceProxyManager]:
    """
    Calls Qt's 'PhysicalDeviceProxyManager
    *Qt3DInput::Input::PhysicalDeviceProxy::manager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxy.html#manager

    Returns
    -------

    Optional[Qt3DInput.Input.PhysicalDeviceProxyManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  PhysicalDeviceProxyManager
    #      *Qt3DInput::Input::PhysicalDeviceProxy::manager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input19PhysicalDeviceProxy7managerEv',
    )
    return Qt3DInput.Input.PhysicalDeviceProxyManager._cuteAt(address)

  def physicalDeviceId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DInput::Input::PhysicalDeviceProxy::physicalDeviceId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxy.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId
    #      Qt3DInput::Input::PhysicalDeviceProxy::physicalDeviceId() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input19PhysicalDeviceProxy16physicalDeviceIdE'
        'v',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_deviceName.SET
  def _setM_deviceName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DInput::Input::PhysicalDeviceProxy::m_deviceName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_deviceName', value, str)
    #  writes the data member QString
    #      Qt3DInput::Input::PhysicalDeviceProxy::m_deviceName
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input19PhysicalDeviceProxy12m_deviceName',
        value,
    )

  @m_manager.SET
  def _setM_manager(
      self,
      value: Qt3DInput.Input.PhysicalDeviceProxyManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::PhysicalDeviceProxyManager *
    Qt3DInput::Input::PhysicalDeviceProxy::m_manager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.PhysicalDeviceProxyManager, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DInput.Input.PhysicalDeviceProxyManager, NoneType)
    #  writes the data member PhysicalDeviceProxyManager *
    #      Qt3DInput::Input::PhysicalDeviceProxy::m_manager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input19PhysicalDeviceProxy9m_manager',
        self._addressOf(value),
    )

  @m_physicalDeviceId.SET
  def _setM_physicalDeviceId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::Input::PhysicalDeviceProxy::m_physicalDeviceId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_physicalDeviceId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DInput::Input::PhysicalDeviceProxy::m_physicalDeviceId
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input19PhysicalDeviceProxy18m_physicalDevice'
        'Id',
        self._valueOf(value),
    )

  @overload(WAIT['Qt3DInput.Input.PhysicalDeviceProxyManager'])
  @overload(NoneType)
  def setManager(
      self,
      manager: Optional[Qt3DInput.Input.PhysicalDeviceProxyManager],
  ) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::PhysicalDeviceProxy::setManager(
    PhysicalDeviceProxyManager *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxy.html

    Parameters
    ----------

    manager : Optional[Qt3DInput.Input.PhysicalDeviceProxyManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::Input::PhysicalDeviceProxy::setManager(
    #      PhysicalDeviceProxyManager *manager)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input19PhysicalDeviceProxy10setManagerEPNS0_26'
        'PhysicalDeviceProxyManagerE',
        self._addressOf(manager),
    )

  @overload(WAIT['Qt3DInput.QAbstractPhysicalDevice'])
  @overload(NoneType)
  def setDevice(
      self,
      device: Optional[Qt3DInput.QAbstractPhysicalDevice],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::PhysicalDeviceProxy::setDevice(QAbstractPhysicalDevice
    *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxy.html#setDevice

    Parameters
    ----------

    device : Optional[Qt3DInput.QAbstractPhysicalDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::Input::PhysicalDeviceProxy::setDevice(
    #      QAbstractPhysicalDevice *device)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input19PhysicalDeviceProxy9setDeviceEPNS_23QAb'
        'stractPhysicalDeviceE',
        self._addressOf(device),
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
    'Qt3DInput::Input::PhysicalDeviceProxy::PhysicalDeviceProxy()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxy.html
    """
    #  Qt3DInput::Input::PhysicalDeviceProxy::PhysicalDeviceProxy()
    self._noteCreation(PhysicalDeviceProxy, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput5Input19PhysicalDeviceProxyC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::PhysicalDeviceProxy::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxy.html#cleanup
    """
    #  void Qt3DInput::Input::PhysicalDeviceProxy::cleanup()
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input19PhysicalDeviceProxy7cleanupEv',
    )

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::PhysicalDeviceProxy::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxy.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DInput::Input::PhysicalDeviceProxy::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN9Qt3DInput5Input19PhysicalDeviceProxy16syncFromFrontEndEP'
        'KN8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9Qt3DInput5Input19PhysicalDeviceProxy16syncFromFron'
          'tEndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
