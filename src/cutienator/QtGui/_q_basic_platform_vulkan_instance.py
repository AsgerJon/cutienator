"""
QBasicPlatformVulkanInstance binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qbasicvulkanplatforminstance_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QBasicPlatformVulkanInstance to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QPlatformVulkanInstance

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QLibrary, QVersionNumber
  from . import QVulkanInstance, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QLibrary = WAIT['QLibrary']
  QVulkanInstance = WAIT['QVulkanInstance']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBasicPlatformVulkanInstance(QPlatformVulkanInstance):
  """
  The cute side of Qt's QBasicPlatformVulkanInstance: a plain Python object
  standing in front of one C++ QBasicPlatformVulkanInstance.

  It is built on the cute 'QPlatformVulkanInstance', as Qt's
  QBasicPlatformVulkanInstance is built on Qt's QPlatformVulkanInstance, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QBasicPlatformVulkanInstance that has a ritual and
  that Python can call so far, 10 names in all: 'supportedApiVersion',
  'isValid', 'enabledLayers', 'enabledExtensions', 'supportsPresent',
  'destroySurface', 'loadVulkanLibrary', 'init', 'initInstance',
  'setupDebugOutput'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QBasicPlatformVulkanInstance that Python can read
  are attributes, 14 in all: 'm_vkInst', 'm_vkGetInstanceProcAddr',
  'm_getPhysDevSurfaceSupport', 'm_destroySurface', 'm_ownsVkInst',
  'm_supportedApiVersion', 'm_enabledLayers', 'm_enabledExtensions',
  'm_vkCreateInstance', 'm_vkEnumerateInstanceLayerProperties',
  'm_vkEnumerateInstanceExtensionProperties', 'm_vkDestroyInstance',
  'm_debugMessenger', 'm_vkDestroyDebugUtilsMessengerEXT'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBasicPlatformVulkanInstance::~QBasicPlatformVulkanInstance()': the
    destructor: Python never removes a C++ QBasicPlatformVulkanInstance.
  - Qt's 'QVulkanInfoVector<QVulkanLayer>
    QBasicPlatformVulkanInstance::supportedLayers() const': gives a type
    Python has no way to take yet.
  - Qt's 'QVulkanInfoVector<QVulkanExtension>
    QBasicPlatformVulkanInstance::supportedExtensions() const': gives a type
    Python has no way to take yet.
  - Qt's 'VkResult QBasicPlatformVulkanInstance::errorCode() const': gives a
    type Python has no way to take yet.
  - Qt's 'VkInstance QBasicPlatformVulkanInstance::vkInstance() const': gives
    a type Python has no way to take yet.
  - Qt's 'PFN_vkVoidFunction
    QBasicPlatformVulkanInstance::getInstanceProcAddr(const char *name)':
    gives a type Python has no way to take yet.
  - Qt's 'void QBasicPlatformVulkanInstance::setDebugFilters(const
    QList<QVulkanInstance::DebugFilter> &filters)': names
    'QList<QVulkanInstance::DebugFilter>', which has no cute class yet.
  - Qt's 'void QBasicPlatformVulkanInstance::setDebugUtilsFilters(const
    QList<QVulkanInstance::DebugUtilsFilter> &filters)': names
    'QList<QVulkanInstance::DebugUtilsFilter>', which has no cute class yet.
  - Qt's 'QList<QVulkanInstance::DebugFilter>
    QBasicPlatformVulkanInstance::debugFilters() const': gives a type Python
    has no way to take yet.
  - Qt's 'QList<QVulkanInstance::DebugUtilsFilter>
    QBasicPlatformVulkanInstance::debugUtilsFilters() const': gives a type
    Python has no way to take yet.
  - Qt's 'writes the data member VkInstance
    QBasicPlatformVulkanInstance::m_vkInst': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkGetInstanceProcAddr
    QBasicPlatformVulkanInstance::m_vkGetInstanceProcAddr': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkGetPhysicalDeviceSurfaceSupportKHR
    QBasicPlatformVulkanInstance::m_getPhysDevSurfaceSupport': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkDestroySurfaceKHR
    QBasicPlatformVulkanInstance::m_destroySurface': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkCreateInstance
    QBasicPlatformVulkanInstance::m_vkCreateInstance': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkEnumerateInstanceLayerProperties
    QBasicPlatformVulkanInstance::m_vkEnumerateInstanceLayerProperties': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkEnumerateInstanceExtensionProperties
    QBasicPlatformVulkanInstance::m_vkEnumerateInstanceExtensionProperties':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkDestroyInstance
    QBasicPlatformVulkanInstance::m_vkDestroyInstance': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member VkDebugUtilsMessengerEXT
    QBasicPlatformVulkanInstance::m_debugMessenger': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkDestroyDebugUtilsMessengerEXT
    QBasicPlatformVulkanInstance::m_vkDestroyDebugUtilsMessengerEXT': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QBasicPlatformVulkanInstance is created at the first use, not by
    'QBasicPlatformVulkanInstance(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBasicPlatformVulkanInstance.
  - Each name of Qt's QBasicPlatformVulkanInstance that has no cute function
    yet, 'debugFilters', 'debugUtilsFilters', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBasicPlatformVulkanInstance'

  #  A C++ QBasicPlatformVulkanInstance Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBasicPlatformVulkanInstance'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBasicPlatformVulkanInstance, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_vkInst = Field()
  m_vkGetInstanceProcAddr = Field()
  m_getPhysDevSurfaceSupport = Field()
  m_destroySurface = Field()
  m_ownsVkInst = Field()
  m_supportedApiVersion = Field()
  m_enabledLayers = Field()
  m_enabledExtensions = Field()
  m_vkCreateInstance = Field()
  m_vkEnumerateInstanceLayerProperties = Field()
  m_vkEnumerateInstanceExtensionProperties = Field()
  m_vkDestroyInstance = Field()
  m_debugMessenger = Field()
  m_vkDestroyDebugUtilsMessengerEXT = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vkInst.GET
  def _getM_vkInst(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkInstance
    QBasicPlatformVulkanInstance::m_vkInst'.
    """
    #  reads the data member VkInstance
    #      QBasicPlatformVulkanInstance::m_vkInst
    return self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance8m_vkInst',
    )

  @m_vkGetInstanceProcAddr.GET
  def _getM_vkGetInstanceProcAddr(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkGetInstanceProcAddr
    QBasicPlatformVulkanInstance::m_vkGetInstanceProcAddr'.
    """
    #  reads the data member PFN_vkGetInstanceProcAddr
    #      QBasicPlatformVulkanInstance::m_vkGetInstanceProcAddr
    return self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance23m_vkGetInstanceProcAddr',
    )

  @m_getPhysDevSurfaceSupport.GET
  def _getM_getPhysDevSurfaceSupport(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkGetPhysicalDeviceSurfaceSupportKHR
    QBasicPlatformVulkanInstance::m_getPhysDevSurfaceSupport'.
    """
    #  reads the data member PFN_vkGetPhysicalDeviceSurfaceSupportKHR
    #      QBasicPlatformVulkanInstance::m_getPhysDevSurfaceSupport
    return self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance26m_getPhysDevSurfaceSupp'
        'ort',
    )

  @m_destroySurface.GET
  def _getM_destroySurface(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkDestroySurfaceKHR
    QBasicPlatformVulkanInstance::m_destroySurface'.
    """
    #  reads the data member PFN_vkDestroySurfaceKHR
    #      QBasicPlatformVulkanInstance::m_destroySurface
    return self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance16m_destroySurface',
    )

  @m_ownsVkInst.GET
  def _getM_ownsVkInst(self) -> bool:
    """
    Reads Qt's data member 'bool QBasicPlatformVulkanInstance::m_ownsVkInst'.
    """
    #  reads the data member bool QBasicPlatformVulkanInstance::m_ownsVkInst
    return self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance12m_ownsVkInst',
    )

  @m_supportedApiVersion.GET
  def _getM_supportedApiVersion(self) -> QVersionNumber:
    """
    Reads Qt's data member 'QVersionNumber
    QBasicPlatformVulkanInstance::m_supportedApiVersion' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBasicPlatformVulkanInstance. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVersionNumber
    #      QBasicPlatformVulkanInstance::m_supportedApiVersion
    address = self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance21m_supportedApiVersion',
    )
    from ..QtCore import QVersionNumber
    return QVersionNumber._cuteInside(address, self)

  @m_enabledLayers.GET
  def _getM_enabledLayers(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QByteArrayList
    QBasicPlatformVulkanInstance::m_enabledLayers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QBasicPlatformVulkanInstance. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArrayList
    #      QBasicPlatformVulkanInstance::m_enabledLayers
    address = self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance15m_enabledLayers',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  @m_enabledExtensions.GET
  def _getM_enabledExtensions(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QByteArrayList
    QBasicPlatformVulkanInstance::m_enabledExtensions' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBasicPlatformVulkanInstance. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArrayList
    #      QBasicPlatformVulkanInstance::m_enabledExtensions
    address = self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance19m_enabledExtensions',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  @m_vkCreateInstance.GET
  def _getM_vkCreateInstance(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkCreateInstance
    QBasicPlatformVulkanInstance::m_vkCreateInstance'.
    """
    #  reads the data member PFN_vkCreateInstance
    #      QBasicPlatformVulkanInstance::m_vkCreateInstance
    return self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance18m_vkCreateInstance',
    )

  @m_vkEnumerateInstanceLayerProperties.GET
  def _getM_vkEnumerateInstanceLayerProperties(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkEnumerateInstanceLayerProperties
    QBasicPlatformVulkanInstance::m_vkEnumerateInstanceLayerProperties'.
    """
    #  reads the data member PFN_vkEnumerateInstanceLayerProperties
    #      QBasicPlatformVulkanInstance::m_vkEnumerateInstanceLayerProperties
    return self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance36m_vkEnumerateInstanceLa'
        'yerProperties',
    )

  @m_vkEnumerateInstanceExtensionProperties.GET
  def _getM_vkEnumerateInstanceExtensionProperties(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkEnumerateInstanceExtensionProperties
    QBasicPlatformVulkanInstance::m_vkEnumerateInstanceExtensionProperties'.
    """
    #  reads the data member PFN_vkEnumerateInstanceExtensionProperties
    #      QBasicPlatformVulkanInstance::
    #      m_vkEnumerateInstanceExtensionProperties
    return self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance40m_vkEnumerateInstanceEx'
        'tensionProperties',
    )

  @m_vkDestroyInstance.GET
  def _getM_vkDestroyInstance(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkDestroyInstance
    QBasicPlatformVulkanInstance::m_vkDestroyInstance'.
    """
    #  reads the data member PFN_vkDestroyInstance
    #      QBasicPlatformVulkanInstance::m_vkDestroyInstance
    return self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance19m_vkDestroyInstance',
    )

  @m_debugMessenger.GET
  def _getM_debugMessenger(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkDebugUtilsMessengerEXT
    QBasicPlatformVulkanInstance::m_debugMessenger'.
    """
    #  reads the data member VkDebugUtilsMessengerEXT
    #      QBasicPlatformVulkanInstance::m_debugMessenger
    return self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance16m_debugMessenger',
    )

  @m_vkDestroyDebugUtilsMessengerEXT.GET
  def _getM_vkDestroyDebugUtilsMessengerEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkDestroyDebugUtilsMessengerEXT
    QBasicPlatformVulkanInstance::m_vkDestroyDebugUtilsMessengerEXT'.
    """
    #  reads the data member PFN_vkDestroyDebugUtilsMessengerEXT
    #      QBasicPlatformVulkanInstance::m_vkDestroyDebugUtilsMessengerEXT
    return self.uglySide.call(
        'ritual_get_28QBasicPlatformVulkanInstance33m_vkDestroyDebugUtilsMe'
        'ssengerEXT',
    )

  def supportedApiVersion(self) -> QVersionNumber:
    """
    Calls Qt's 'QVersionNumber
    QBasicPlatformVulkanInstance::supportedApiVersion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicplatformvulkaninstance.html

    Returns
    -------

    QVersionNumber
      A new cute QVersionNumber around the copy Qt gave back. Python owns it.
    """
    #  QVersionNumber QBasicPlatformVulkanInstance::supportedApiVersion()
    #      const
    ritual = (
        'ritual_ZNK28QBasicPlatformVulkanInstance19supportedApiVersionEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK28QBasicPlatformVulkanInstance19supportedApiVersio'
          'nEv')
    address = self.uglySide.call(ritual)
    from ..QtCore import QVersionNumber
    return QVersionNumber._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QBasicPlatformVulkanInstance::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicplatformvulkaninstance.html#isValid
    """
    #  bool QBasicPlatformVulkanInstance::isValid() const
    ritual = 'ritual_ZNK28QBasicPlatformVulkanInstance7isValidEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK28QBasicPlatformVulkanInstance7isValidEv'
    return self.uglySide.call(ritual)

  def enabledLayers(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QByteArrayList QBasicPlatformVulkanInstance::enabledLayers()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicplatformvulkaninstance.html#enabledLayers

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayList QBasicPlatformVulkanInstance::enabledLayers() const
    ritual = 'ritual_ZNK28QBasicPlatformVulkanInstance13enabledLayersEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK28QBasicPlatformVulkanInstance13enabledLayersEv')
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def enabledExtensions(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QByteArrayList
    QBasicPlatformVulkanInstance::enabledExtensions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicplatformvulkaninstance.html

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayList QBasicPlatformVulkanInstance::enabledExtensions() const
    ritual = 'ritual_ZNK28QBasicPlatformVulkanInstance17enabledExtensionsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK28QBasicPlatformVulkanInstance17enabledExtensionsE'
          'v')
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_ownsVkInst.SET
  def _setM_ownsVkInst(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QBasicPlatformVulkanInstance::m_ownsVkInst'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_ownsVkInst', value, bool)
    #  writes the data member bool QBasicPlatformVulkanInstance::m_ownsVkInst
    self.uglySide.call(
        'ritual_set_28QBasicPlatformVulkanInstance12m_ownsVkInst', value,
    )

  @m_supportedApiVersion.SET
  def _setM_supportedApiVersion(self, value: QVersionNumber) -> None:
    """
    Writes Qt's data member 'QVersionNumber
    QBasicPlatformVulkanInstance::m_supportedApiVersion'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVersionNumber
    if not isinstance(value, QVersionNumber):
      raise TypeException('m_supportedApiVersion', value, QVersionNumber)
    #  writes the data member QVersionNumber
    #      QBasicPlatformVulkanInstance::m_supportedApiVersion
    self.uglySide.call(
        'ritual_set_28QBasicPlatformVulkanInstance21m_supportedApiVersion',
        self._valueOf(value),
    )

  @m_enabledLayers.SET
  def _setM_enabledLayers(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QByteArrayList
    QBasicPlatformVulkanInstance::m_enabledLayers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('m_enabledLayers', value, QList[QByteArray])
    #  writes the data member QByteArrayList
    #      QBasicPlatformVulkanInstance::m_enabledLayers
    self.uglySide.call(
        'ritual_set_28QBasicPlatformVulkanInstance15m_enabledLayers',
        self._valueOf(value),
    )

  @m_enabledExtensions.SET
  def _setM_enabledExtensions(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QByteArrayList
    QBasicPlatformVulkanInstance::m_enabledExtensions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('m_enabledExtensions', value, QList[QByteArray])
    #  writes the data member QByteArrayList
    #      QBasicPlatformVulkanInstance::m_enabledExtensions
    self.uglySide.call(
        'ritual_set_28QBasicPlatformVulkanInstance19m_enabledExtensions',
        self._valueOf(value),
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
    'QBasicPlatformVulkanInstance::QBasicPlatformVulkanInstance()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicplatformvulkaninstance.html
    """
    #  QBasicPlatformVulkanInstance::QBasicPlatformVulkanInstance()
    self._noteCreation(
        QBasicPlatformVulkanInstance, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN28QBasicPlatformVulkanInstanceC1Ev',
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

  @overload(int, int, QWindow)
  @overload(int, int, NoneType)
  @overload(NoneType, int, QWindow)
  @overload(NoneType, int, NoneType)
  def supportsPresent(
      self,
      physicalDevice: Optional[int],
      queueFamilyIndex: int,
      window: Optional[QWindow],
  ) -> bool:
    """
    Calls Qt's 'bool
    QBasicPlatformVulkanInstance::supportsPresent(VkPhysicalDevice
    physicalDevice, uint32_t queueFamilyIndex, QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicplatformvulkaninstance.html#supportsPresent

    Parameters
    ----------

    physicalDevice : Optional[int]
      The address of a 'struct VkPhysicalDevice_T', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    queueFamilyIndex : int
      Passed on as it is.

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QBasicPlatformVulkanInstance::supportsPresent(VkPhysicalDevice
    #      physicalDevice, uint32_t queueFamilyIndex, QWindow *window)
    ritual = (
        'ritual_ZN28QBasicPlatformVulkanInstance15supportsPresentEP18VkPhys'
        'icalDevice_TjP7QWindow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QBasicPlatformVulkanInstance15supportsPresentEP18'
          'VkPhysicalDevice_TjP7QWindow')
    return self.uglySide.call(
        ritual, physicalDevice, queueFamilyIndex, self._addressOf(window),
    )

  @overload(int)
  @overload(NoneType)
  def destroySurface(self, surface: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QBasicPlatformVulkanInstance::destroySurface(VkSurfaceKHR surface)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicplatformvulkaninstance.html#destroySurface

    Parameters
    ----------

    surface : Optional[int]
      The address of a 'struct VkSurfaceKHR_T', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  void QBasicPlatformVulkanInstance::destroySurface(VkSurfaceKHR
    #      surface) const
    self.uglySide.call(
        'ritual_ZNK28QBasicPlatformVulkanInstance14destroySurfaceEP14VkSurf'
        'aceKHR_T',
        surface,
    )

  @overload(str)
  @overload(str, int)
  def loadVulkanLibrary(
      self,
      defaultLibraryName: str,
      defaultLibraryVersion: int = -1,
  ) -> None:
    """
    Calls Qt's 'void QBasicPlatformVulkanInstance::loadVulkanLibrary(const
    QString &defaultLibraryName, int defaultLibraryVersion)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicplatformvulkaninstance.html

    Parameters
    ----------

    defaultLibraryName : str
      Passed on as it is: a QString is made of it for the call.

    defaultLibraryVersion : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void QBasicPlatformVulkanInstance::loadVulkanLibrary(const QString
    #      &defaultLibraryName, int defaultLibraryVersion)
    self.uglySide.call(
        'ritual_ZN28QBasicPlatformVulkanInstance17loadVulkanLibraryERK7QStr'
        'ingi',
        defaultLibraryName, defaultLibraryVersion,
    )

  @overload(QLibrary)
  @overload(NoneType)
  def init(self, lib: Optional[QLibrary]) -> None:
    """
    Calls Qt's 'void QBasicPlatformVulkanInstance::init(QLibrary *lib)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicplatformvulkaninstance.html#init

    Parameters
    ----------

    lib : Optional[QLibrary]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QBasicPlatformVulkanInstance::init(QLibrary *lib)
    self.uglySide.call(
        'ritual_ZN28QBasicPlatformVulkanInstance4initEP8QLibrary',
        self._addressOf(lib),
    )

  @overload(QVulkanInstance, QList[QByteArray])
  @overload(NoneType, QList[QByteArray])
  def initInstance(
      self,
      instance: Optional[QVulkanInstance],
      extraExts: QList[QByteArray],
  ) -> None:
    """
    Calls Qt's 'void
    QBasicPlatformVulkanInstance::initInstance(QVulkanInstance *instance,
    const QByteArrayList &extraExts)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicplatformvulkaninstance.html#initInstance

    Parameters
    ----------

    instance : Optional[QVulkanInstance]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    extraExts : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QBasicPlatformVulkanInstance::initInstance(QVulkanInstance
    #      *instance, const QByteArrayList &extraExts)
    self.uglySide.call(
        'ritual_ZN28QBasicPlatformVulkanInstance12initInstanceEP15QVulkanIn'
        'stanceRK5QListI10QByteArrayE',
        self._addressOf(instance), self._valueOf(extraExts),
    )

  def setupDebugOutput(self) -> None:
    """
    Calls Qt's 'void QBasicPlatformVulkanInstance::setupDebugOutput()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbasicplatformvulkaninstance.html#setupDebugOutput
    """
    #  void QBasicPlatformVulkanInstance::setupDebugOutput()
    self.uglySide.call(
        'ritual_ZN28QBasicPlatformVulkanInstance16setupDebugOutputEv',
    )

  @staticmethod
  def debugFilters(*__, **_) -> Never:
    """
    Qt's 'QList<QVulkanInstance::DebugFilter>
    QBasicPlatformVulkanInstance::debugFilters() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QBasicPlatformVulkanInstance.debugFilters' has no cute function "
        "yet. Qt's 'QList<QVulkanInstance::DebugFilter> "
        "QBasicPlatformVulkanInstance::debugFilters() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def debugUtilsFilters(*__, **_) -> Never:
    """
    Qt's 'QList<QVulkanInstance::DebugUtilsFilter>
    QBasicPlatformVulkanInstance::debugUtilsFilters() const': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QBasicPlatformVulkanInstance.debugUtilsFilters' has no cute "
        "function yet. Qt's 'QList<QVulkanInstance::DebugUtilsFilter> "
        "QBasicPlatformVulkanInstance::debugUtilsFilters() const': gives a "
        "type Python has no way to take yet.")
