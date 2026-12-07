"""
QVulkanInstance binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qvulkaninstance.h, Qt 6.12.0. Changes made here are lost, save
#  'errorCode', 'getInstanceProcAddr', 'supportedExtensions',
#  'supportedLayers', 'surfaceForWindow', 'vkInstance', written by hand on
#  2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QVersionNumber
  from . import QPlatformVulkanInstance, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QVersionNumber = WAIT['QVersionNumber']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVulkanInstance(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVulkanInstance: a plain Python object standing in
  front of one C++ QVulkanInstance.

  What exists
  -----------

  Every function of Qt's QVulkanInstance that has a ritual and that Python
  can call so far, 29 names in all: 'supportedApiVersion', 'setVkInstance',
  'setFlags', 'setLayers', 'setExtensions', 'setApiVersion', 'create',
  'destroy', 'isValid', 'flags', 'layers', 'extensions', 'apiVersion',
  'handle', 'functions', 'deviceFunctions', 'resetDeviceFunctions',
  'supportsPresent', 'presentAboutToBeQueued', 'presentQueued',
  'installDebugOutputFilter', 'removeDebugOutputFilter',
  'clearDebugOutputFilters', 'errorCode', 'getInstanceProcAddr',
  'supportedExtensions', 'supportedLayers', 'surfaceForWindow',
  'vkInstance'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVulkanInstance::~QVulkanInstance()': the destructor: Python never
    removes a C++ QVulkanInstance.
  - Qt's 'QVulkanInfoVector<QVulkanLayer> QVulkanInstance::supportedLayers()
    const': the inline form calling the other; 'supportedLayers' runs the
    ritual of that one.
  - Qt's 'QVulkanInfoVector<QVulkanExtension>
    QVulkanInstance::supportedExtensions() const': the inline form calling
    the other; 'supportedExtensions' runs the ritual of that one.
  - Qt's 'VkResult QVulkanInstance::errorCode() const', 'VkInstance
    QVulkanInstance::vkInstance() const', 'PFN_vkVoidFunction
    QVulkanInstance::getInstanceProcAddr(const char *name)' and
    'VkSurfaceKHR QVulkanInstance::surfaceForWindow(QWindow *window)': each
    ritual gives the address of a copy Python has no way to read; rituals
    written by hand give the number instead.
  - Qt's 'void QVulkanInstance::installDebugOutputFilter(DebugUtilsFilter
    filter)': takes a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 36 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QVulkanInstance is created at the first use, not by
    'QVulkanInstance(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing, save by 'surfaceForWindow'. Whether
    Qt can do with nothing there is as in C++.
  - Python never removes the C++ QVulkanInstance.
  - Qt's functions with a type of Vulkan, 'errorCode',
    'getInstanceProcAddr', 'surfaceForWindow', 'vkInstance', are written by
    hand, on rituals written by hand: a handle of Vulkan is its whole
    number, 0 for 'VK_NULL_HANDLE', as 'vkInstance()'; VkResult is its
    number, as 'errorCode() == 0' for 'VK_SUCCESS'; the function
    'getInstanceProcAddr' finds is its address, None for none, as
    'getInstanceProcAddr("vkCreateDevice")'. 'surfaceForWindow' refuses
    None, which the platform reads without a check on Linux (X11) and
    macOS.
  - Qt's 'supportedLayers' and 'supportedExtensions' are written by hand,
    on rituals written by hand: each gives a list of Python of new cute
    QVulkanLayer or QVulkanExtension objects, which Python owns, as
    'supportedLayers()[0].name'.
  """

  #  The enums Qt writes inside QVulkanInstance, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DebugMessageSeverityFlag(CuteFlags):
    """
    The flags enum 'QVulkanInstance::DebugMessageSeverityFlag' of Qt, with
    the 4 names Qt gives in it. Qt names the type of its combinations
    'QVulkanInstance::DebugMessageSeverityFlags'.
    """

    VerboseSeverity = 0x1
    InfoSeverity = 0x2
    WarningSeverity = 0x4
    ErrorSeverity = 0x8

  DebugMessageSeverityFlags = DebugMessageSeverityFlag

  class DebugMessageTypeFlag(CuteFlags):
    """
    The flags enum 'QVulkanInstance::DebugMessageTypeFlag' of Qt, with the 3
    names Qt gives in it. Qt names the type of its combinations
    'QVulkanInstance::DebugMessageTypeFlags'.
    """

    GeneralMessage = 0x1
    ValidationMessage = 0x2
    PerformanceMessage = 0x4

  DebugMessageTypeFlags = DebugMessageTypeFlag

  class Flag(CuteFlags):
    """
    The flags enum 'QVulkanInstance::Flag' of Qt, with the 2 names Qt gives
    in it. Qt names the type of its combinations 'QVulkanInstance::Flags'.
    """

    NoDebugOutputRedirect = 0x1
    NoPortabilityDrivers = 0x2

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVulkanInstance'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def supportedApiVersion(self) -> QVersionNumber:
    """
    Calls Qt's 'QVersionNumber QVulkanInstance::supportedApiVersion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#supportedApiVersion

    Returns
    -------

    QVersionNumber
      A new cute QVersionNumber around the copy Qt gave back. Python owns it.
    """
    #  QVersionNumber QVulkanInstance::supportedApiVersion() const
    address = self.uglySide.call(
        'ritual_ZNK15QVulkanInstance19supportedApiVersionEv',
    )
    from ..QtCore import QVersionNumber
    return QVersionNumber._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QVulkanInstance::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#isValid
    """
    #  bool QVulkanInstance::isValid() const
    return self.uglySide.call('ritual_ZNK15QVulkanInstance7isValidEv')

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QVulkanInstance::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QVulkanInstance::flags() const
    return QVulkanInstance.Flags(self.uglySide.call(
        'ritual_ZNK15QVulkanInstance5flagsEv',
    ))

  def layers(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QByteArrayList QVulkanInstance::layers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#layers

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayList QVulkanInstance::layers() const
    address = self.uglySide.call('ritual_ZNK15QVulkanInstance6layersEv')
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def extensions(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QByteArrayList QVulkanInstance::extensions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#extensions

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayList QVulkanInstance::extensions() const
    address = self.uglySide.call('ritual_ZNK15QVulkanInstance10extensionsEv')
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def apiVersion(self) -> QVersionNumber:
    """
    Calls Qt's 'QVersionNumber QVulkanInstance::apiVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#apiVersion

    Returns
    -------

    QVersionNumber
      A new cute QVersionNumber around the copy Qt gave back. Python owns it.
    """
    #  QVersionNumber QVulkanInstance::apiVersion() const
    address = self.uglySide.call('ritual_ZNK15QVulkanInstance10apiVersionEv')
    from ..QtCore import QVersionNumber
    return QVersionNumber._cuteOwning(address)

  def handle(self) -> Optional[QPlatformVulkanInstance]:
    """
    Calls Qt's 'QPlatformVulkanInstance *QVulkanInstance::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#handle

    Returns
    -------

    Optional[QPlatformVulkanInstance]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformVulkanInstance *QVulkanInstance::handle() const
    address = self.uglySide.call('ritual_ZNK15QVulkanInstance6handleEv')
    from . import QPlatformVulkanInstance
    return QPlatformVulkanInstance._cuteAt(address)

  def functions(self) -> Optional[int]:
    """
    Calls Qt's 'QVulkanFunctions *QVulkanInstance::functions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#functions

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QVulkanFunctions *', as a number; None
      when Qt gave back no address.
    """
    #  QVulkanFunctions *QVulkanInstance::functions() const
    return self.uglySide.call('ritual_ZNK15QVulkanInstance9functionsEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  @overload(NoneType)
  def setVkInstance(self, existingVkInstance: Optional[int]) -> None:
    """
    Calls Qt's 'void QVulkanInstance::setVkInstance(VkInstance
    existingVkInstance)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#setVkInstance

    Parameters
    ----------

    existingVkInstance : Optional[int]
      The address of a 'struct VkInstance_T', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  void QVulkanInstance::setVkInstance(VkInstance existingVkInstance)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance13setVkInstanceEP12VkInstance_T',
        existingVkInstance,
    )

  @overload(Flags)
  def setFlags(self, flags: Flags) -> None:
    """
    Calls Qt's 'void QVulkanInstance::setFlags(Flags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#setFlags

    Parameters
    ----------

    flags : Flags
      Passed on as its number.
    """
    #  void QVulkanInstance::setFlags(Flags flags)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance8setFlagsE6QFlagsINS_4FlagEE',
        flags.value,
    )

  @overload(QList[QByteArray])
  def setLayers(self, layers: QList[QByteArray]) -> None:
    """
    Calls Qt's 'void QVulkanInstance::setLayers(const QByteArrayList
    &layers)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#setLayers

    Parameters
    ----------

    layers : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QVulkanInstance::setLayers(const QByteArrayList &layers)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance9setLayersERK5QListI10QByteArrayE',
        self._valueOf(layers),
    )

  @overload(QList[QByteArray])
  def setExtensions(self, extensions: QList[QByteArray]) -> None:
    """
    Calls Qt's 'void QVulkanInstance::setExtensions(const QByteArrayList
    &extensions)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#setExtensions

    Parameters
    ----------

    extensions : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QVulkanInstance::setExtensions(const QByteArrayList &extensions)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance13setExtensionsERK5QListI10QByteArrayE',
        self._valueOf(extensions),
    )

  @overload(QVersionNumber)
  def setApiVersion(self, vulkanVersion: QVersionNumber) -> None:
    """
    Calls Qt's 'void QVulkanInstance::setApiVersion(const QVersionNumber
    &vulkanVersion)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#setApiVersion

    Parameters
    ----------

    vulkanVersion : QVersionNumber
      Passed on as a value: Qt reads the C++ QVersionNumber, which stays
      Python's own.
    """
    #  void QVulkanInstance::setApiVersion(const QVersionNumber
    #      &vulkanVersion)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance13setApiVersionERK14QVersionNumber',
        self._valueOf(vulkanVersion),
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
    Notes what was given, for Qt's 'QVulkanInstance::QVulkanInstance()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#QVulkanInstance
    """
    #  QVulkanInstance::QVulkanInstance()
    self._noteCreation(QVulkanInstance, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QVulkanInstanceC1Ev',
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

  def create(self) -> bool:
    """
    Calls Qt's 'bool QVulkanInstance::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#create
    """
    #  bool QVulkanInstance::create()
    return self.uglySide.call('ritual_ZN15QVulkanInstance6createEv')

  def destroy(self) -> None:
    """
    Calls Qt's 'void QVulkanInstance::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#destroy
    """
    #  void QVulkanInstance::destroy()
    self.uglySide.call('ritual_ZN15QVulkanInstance7destroyEv')

  @overload(int)
  @overload(NoneType)
  def deviceFunctions(self, device: Optional[int]) -> Optional[int]:
    """
    Calls Qt's 'QVulkanDeviceFunctions
    *QVulkanInstance::deviceFunctions(VkDevice device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#deviceFunctions

    Parameters
    ----------

    device : Optional[int]
      The address of a 'struct VkDevice_T', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QVulkanDeviceFunctions *', as a number;
      None when Qt gave back no address.
    """
    #  QVulkanDeviceFunctions *QVulkanInstance::deviceFunctions(VkDevice
    #      device)
    return self.uglySide.call(
        'ritual_ZN15QVulkanInstance15deviceFunctionsEP10VkDevice_T', device,
    )

  @overload(int)
  @overload(NoneType)
  def resetDeviceFunctions(self, device: Optional[int]) -> None:
    """
    Calls Qt's 'void QVulkanInstance::resetDeviceFunctions(VkDevice device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#resetDeviceFunctions

    Parameters
    ----------

    device : Optional[int]
      The address of a 'struct VkDevice_T', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  void QVulkanInstance::resetDeviceFunctions(VkDevice device)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance20resetDeviceFunctionsEP10VkDevice_T',
        device,
    )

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
    Calls Qt's 'bool QVulkanInstance::supportsPresent(VkPhysicalDevice
    physicalDevice, uint32_t queueFamilyIndex, QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#supportsPresent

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
    #  bool QVulkanInstance::supportsPresent(VkPhysicalDevice physicalDevice,
    #      uint32_t queueFamilyIndex, QWindow *window)
    return self.uglySide.call(
        'ritual_ZN15QVulkanInstance15supportsPresentEP18VkPhysicalDevice_Tj'
        'P7QWindow',
        physicalDevice, queueFamilyIndex, self._addressOf(window),
    )

  @overload(QWindow)
  @overload(NoneType)
  def presentAboutToBeQueued(self, window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QVulkanInstance::presentAboutToBeQueued(QWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#presentAboutToBeQueued

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QVulkanInstance::presentAboutToBeQueued(QWindow *window)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance22presentAboutToBeQueuedEP7QWindow',
        self._addressOf(window),
    )

  @overload(QWindow)
  @overload(NoneType)
  def presentQueued(self, window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QVulkanInstance::presentQueued(QWindow *window)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#presentQueued

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QVulkanInstance::presentQueued(QWindow *window)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance13presentQueuedEP7QWindow',
        self._addressOf(window),
    )

  @overload(int)
  @overload(NoneType)
  def installDebugOutputFilter(self, filter: Optional[int]) -> None:
    """
    Calls Qt's 'void QVulkanInstance::installDebugOutputFilter(DebugFilter
    filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#installDebugOutputFilter

    Parameters
    ----------

    filter : Optional[int]
      The address of a 'bool (*)(VkDebugReportFlagsEXT,
      VkDebugReportObjectTypeEXT, uint64_t, size_t, int32_t, const char *,
      const char *)', which no cute class stands for, as a number: an int,
      passed on as it is. None is passed on as no address.
    """
    #  void QVulkanInstance::installDebugOutputFilter(DebugFilter filter)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance24installDebugOutputFilterEPFbj26VkDebug'
        'ReportObjectTypeEXTmmiPKcS2_E',
        filter,
    )

  @overload(int)
  @overload(NoneType)
  def removeDebugOutputFilter(self, filter: Optional[int]) -> None:
    """
    Calls Qt's 'void QVulkanInstance::removeDebugOutputFilter(DebugFilter
    filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#removeDebugOutputFilter

    Parameters
    ----------

    filter : Optional[int]
      The address of a 'bool (*)(VkDebugReportFlagsEXT,
      VkDebugReportObjectTypeEXT, uint64_t, size_t, int32_t, const char *,
      const char *)', which no cute class stands for, as a number: an int,
      passed on as it is. None is passed on as no address.
    """
    #  void QVulkanInstance::removeDebugOutputFilter(DebugFilter filter)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance23removeDebugOutputFilterEPFbj26VkDebugR'
        'eportObjectTypeEXTmmiPKcS2_E',
        filter,
    )

  def clearDebugOutputFilters(self) -> None:
    """
    Calls Qt's 'void QVulkanInstance::clearDebugOutputFilters()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#clearDebugOutputFilters
    """
    #  void QVulkanInstance::clearDebugOutputFilters()
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance23clearDebugOutputFiltersEv',
    )

  def errorCode(self) -> int:
    """
    Calls Qt's 'VkResult QVulkanInstance::errorCode() const'. Written by
    hand: Vulkan's enum VkResult crosses as its number, by a ritual written
    by hand.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#errorCode

    Returns
    -------

    int
      The number of the VkResult Qt gave back: 0 for 'VK_SUCCESS', below 0
      for an error, as 'VK_ERROR_INITIALIZATION_FAILED', -3.
    """
    #  VkResult QVulkanInstance::errorCode() const
    return self.uglySide.call('ritual_cute_vulkan_error_code')

  @overload(str)
  @overload(NoneType)
  def getInstanceProcAddr(self, name: Optional[str]) -> Optional[int]:
    """
    Calls Qt's 'PFN_vkVoidFunction QVulkanInstance::getInstanceProcAddr(const
    char *name)'. Written by hand: the function Qt finds crosses as its
    address, by a ritual written by hand, as 'QOpenGLContext.getProcAddress'
    gives one.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#getInstanceProcAddr

    Parameters
    ----------

    name : Optional[str]
      The name of the Vulkan function, as 'vkCreateDevice', passed on as the
      bytes of the text. None is passed on as no text, for which Qt finds
      nothing.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'PFN_vkVoidFunction', as a number; None
      when Qt gave back no address: the function is unknown, or the instance
      has no Vulkan behind it yet (see 'create').

    Raises
    ------

    ValueError
      'name' holds the letter of code 0, where C would end the text.
    """
    #  PFN_vkVoidFunction QVulkanInstance::getInstanceProcAddr(const char
    #      *name)
    if name is not None and '\0' in name:
      raise ValueError(
          "QVulkanInstance.getInstanceProcAddr takes a name without the "
          "letter of code 0, where C would end the text: %r" % name)
    return self.uglySide.call(
        'ritual_cute_vulkan_instance_proc_addr', self._bytesOf(name),
    )

  def supportedExtensions(self) -> list:
    """
    Calls Qt's 'QVulkanInfoVector<QVulkanExtension>
    QVulkanInstance::supportedExtensions() const', which can be called
    before 'create'. Written by hand: Qt's list is read into a list of
    Python, by rituals written by hand, and removed.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#supportedExtensions

    Returns
    -------

    list
      A list of Python of new cute QVulkanExtension objects, each around a
      copy of one element of Qt's list; Python owns them. Empty where Qt
      finds no Vulkan.
    """
    #  QVulkanInfoVector<QVulkanExtension>
    #      QVulkanInstance::supportedExtensions() const
    from . import QVulkanExtension
    address = self.uglySide.call(
        'ritual_ZN15QVulkanInstance19supportedExtensionsEv',
    )
    try:
      count = Rituals.callFrom(
          'QtGui', 'ritual_cute_vulkan_extension_count', address,
      )
      return [
          QVulkanExtension._cuteOwning(Rituals.callFrom(
              'QtGui', 'ritual_cute_vulkan_extension_at', address, index,
          ))
          for index in range(count)
      ]
    finally:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QVulkanInstance__QVulkanInfoVector_QVulkanExtension',
          address,
      )

  def supportedLayers(self) -> list:
    """
    Calls Qt's 'QVulkanInfoVector<QVulkanLayer>
    QVulkanInstance::supportedLayers() const', which can be called before
    'create'. Written by hand: Qt's list is read into a list of Python, by
    rituals written by hand, and removed.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#supportedLayers

    Returns
    -------

    list
      A list of Python of new cute QVulkanLayer objects, each around a copy
      of one element of Qt's list; Python owns them. Empty where Qt finds no
      Vulkan.
    """
    #  QVulkanInfoVector<QVulkanLayer> QVulkanInstance::supportedLayers()
    #      const
    from . import QVulkanLayer
    address = self.uglySide.call(
        'ritual_ZN15QVulkanInstance15supportedLayersEv',
    )
    try:
      count = Rituals.callFrom(
          'QtGui', 'ritual_cute_vulkan_layer_count', address,
      )
      return [
          QVulkanLayer._cuteOwning(Rituals.callFrom(
              'QtGui', 'ritual_cute_vulkan_layer_at', address, index,
          ))
          for index in range(count)
      ]
    finally:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QVulkanInstance__QVulkanInfoVector_QVulkanLayer',
          address,
      )

  @staticmethod
  @overload(QWindow)
  def surfaceForWindow(window: QWindow) -> int:
    """
    Calls Qt's 'VkSurfaceKHR QVulkanInstance::surfaceForWindow(QWindow
    *window)', static in Qt. Written by hand: the handle crosses as its
    whole number, by a ritual written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#surfaceForWindow

    Parameters
    ----------

    window : QWindow
      Passed on as the address of its C++ object. None is refused with
      'DispatchException', a TypeError: Qt hands the window to the
      platform, which reads it without a check on Linux (X11) and macOS,
      and C++ would end the program there.

    Returns
    -------

    int
      The whole number of the VkSurfaceKHR Qt gave back, 0 for
      'VK_NULL_HANDLE': the window has no Vulkan surface (its surface type
      is not 'QSurface.SurfaceType.VulkanSurface', or it is not shown yet).
    """
    #  VkSurfaceKHR QVulkanInstance::surfaceForWindow(QWindow *window)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_vulkan_surface_for_window',
        CuteMixin._addressOf(window),
    )

  def vkInstance(self) -> int:
    """
    Calls Qt's 'VkInstance QVulkanInstance::vkInstance() const'. Written by
    hand: the handle crosses as its whole number, by a ritual written by
    hand. 'setVkInstance' takes it back.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#vkInstance

    Returns
    -------

    int
      The whole number of the VkInstance, 0 for 'VK_NULL_HANDLE': 'create'
      has not succeeded and no instance was given to 'setVkInstance'.
    """
    #  VkInstance QVulkanInstance::vkInstance() const
    return self.uglySide.call('ritual_cute_vulkan_vk_instance')
