"""
QVulkanInstance binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qvulkaninstance.h, Qt 6.12.0. Changes made here are lost, save
#  'errorCode', 'getInstanceProcAddr', 'supportedExtensions',
#  'supportedLayers', 'surfaceForWindow', 'vkInstance', written by hand on
#  2026-12-06, and 'handle', '__platform_side__', 'deviceFunctions',
#  'supportsPresent', 'presentAboutToBeQueued', 'presentQueued',
#  'installDebugOutputFilter', 'removeDebugOutputFilter', '_checkPresent',
#  '_countOf', '_cuteFilters', '_sevenOf' and '__doc__', written by hand on
#  2026-12-15, and '__doc__', 'functions', 'create', 'destroy',
#  'resetDeviceFunctions', '__function_sides__', '_cuteFunctions',
#  '_endFunctions', written by hand on 2026-12-17, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional

  from ..QtCore import QByteArray, QVersionNumber
  from . import QPlatformVulkanInstance, QVulkanDeviceFunctions
  from . import QVulkanFunctions, QWindow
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
  'functions', 'deviceFunctions', 'resetDeviceFunctions', 'supportsPresent',
  'presentAboutToBeQueued', 'presentQueued', 'installDebugOutputFilter',
  'removeDebugOutputFilter', 'clearDebugOutputFilters', 'errorCode',
  'getInstanceProcAddr', 'supportedExtensions', 'supportedLayers',
  'surfaceForWindow', 'vkInstance', 'handle'. It can be made from Python, in
  1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVulkanInstance::~QVulkanInstance()': the destructor: Python
    removes its C++ QVulkanInstance by it, and has no other use for it.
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
    filter)': the ritual takes a functor of C++; one written by hand makes it
    of a function of Python.

  What has no ritual
  ------------------

  1 of the 36 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QVulkanInstance is created at the first use, not by
    'QVulkanInstance(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken for a handle of Vulkan in 'setVkInstance' and
    'resetDeviceFunctions' and for the name in 'getInstanceProcAddr', and is
    passed on as nothing. None is refused for a window, which Qt reads
    without a check on some systems, and for the device in 'deviceFunctions':
    nearly all of the functions Qt gives then are missing.
  - Before 'create', 'functions' gives None, 'supportsPresent' False, and
    'deviceFunctions' raises RuntimeError.
  - 'functions' and 'deviceFunctions' give the functions of Vulkan itself, as
    'instance.deviceFunctions(device).vkDeviceWaitIdle(device)'. Each object
    holds this one, and raises RuntimeError once 'destroy', 'create' or
    'resetDeviceFunctions' had Qt remove what it stood for.
  - 'installDebugOutputFilter' takes a function of Python, which is asked
    about each warning and error of Vulkan, and keeps it from being written
    by giving True:

      def heard(flags, objectType, object, location, code, prefix, message):
        print(code, message)
        return True
      instance.installDebugOutputFilter(heard)
  - Python removes the C++ QVulkanInstance a program made when its cute
    object goes. What 'handle' gave holds that cute object.
  - Qt's functions with a type of Vulkan, 'errorCode',
    'getInstanceProcAddr', 'surfaceForWindow', 'vkInstance', are written by
    hand, on rituals written by hand: a handle of Vulkan is its whole
    number, 0 for 'VK_NULL_HANDLE', as 'vkInstance()'; VkResult is its
    number, as 'errorCode() == 0' for 'VK_SUCCESS'; the function
    'getInstanceProcAddr' finds is its address, None for none, as
    'getInstanceProcAddr("vkCreateDevice")'.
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

  #  Qt's '~QVulkanInstance()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QVulkanInstance behind a cute one
  #  a program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN15QVulkanInstanceD1Ev'

  #  Fallback Variables

  #  Private Variables
  #  The cute object 'handle' gave last, held weakly; see
  #  'QPlatformVulkanInstance._cuteOf'.
  __platform_side__ = None  # type: Optional[object]
  #  The cute objects standing for the functions Qt has for this instance, by
  #  the number of the device, 0 for those of the instance, each held weakly;
  #  see '_cuteFunctions'.
  __function_sides__ = None  # type: Optional[dict]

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
    Calls Qt's 'QPlatformVulkanInstance *QVulkanInstance::handle() const',
    which Qt marks internal: what the platform of Qt has behind this
    instance. Written by hand, with its ritual.

    Returns
    -------

    Optional[QPlatformVulkanInstance]
      The cute object standing for what Qt gave back. None where there is
      nothing yet: Qt has it from 'create', or from the first question what
      is supported, until 'destroy'.
    """
    #  QPlatformVulkanInstance *QVulkanInstance::handle() const
    address = self.uglySide.call('ritual_cute_vulkan_handle')
    from . import QPlatformVulkanInstance
    return QPlatformVulkanInstance._cuteOf(address, self)

  def functions(self) -> Optional[QVulkanFunctions]:
    """
    Calls Qt's 'QVulkanFunctions *QVulkanInstance::functions() const': the
    functions of Vulkan that ask this instance and its graphics cards.
    Written by hand on 2026-12-17.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#functions

    Returns
    -------

    Optional[QVulkanFunctions]
      The cute object standing for what Qt has, which holds this
      QVulkanInstance. None before 'create' has succeeded, and after
      'destroy'.
    """
    #  QVulkanFunctions *QVulkanInstance::functions() const
    address = self.uglySide.call('ritual_ZNK15QVulkanInstance9functionsEv')
    from . import QVulkanFunctions
    return self._cuteFunctions(QVulkanFunctions, address, 0)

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
        self._anAddress(existingVkInstance),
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

  @staticmethod
  def _checkPresent(physicalDevice: int, window: QWindow) -> None:
    """
    Refuses what Vulkan reads without looking, for 'supportsPresent' here and
    of QPlatformVulkanInstance, once there is a VkInstance.

    Raises
    ------

    ValueError
      'physicalDevice' is 0, 'VK_NULL_HANDLE'; or the window has no surface
      of Vulkan.
    """
    if not physicalDevice:
      raise ValueError(
          "'supportsPresent' takes the number of a VkPhysicalDevice, and "
          "was handed 0, 'VK_NULL_HANDLE'.")
    if not QVulkanInstance.surfaceForWindow(window):
      infoSpec = """The window has no surface of Vulkan, which a graphics
      card is asked about. It has one once its surface type is
      'QSurface.SurfaceType.VulkanSurface', 'setVulkanInstance' named its
      QVulkanInstance and it was created or shown."""
      raise ValueError(' '.join(infoSpec.split()))

  @staticmethod
  def _countOf(filter: object, *counts: int) -> int:
    """
    Gives how many arguments a filter is handed: the first of 'counts' that
    it takes.

    Raises
    ------

    TypeException
      'filter' cannot be called.

    TypeError
      It takes none of 'counts', or does not say what it takes; or it is a
      function of C made by 'ctypes'.
    """
    if not callable(filter):
      from types import FunctionType
      from worktoy.waitaminute import TypeException
      raise TypeException('filter', filter, FunctionType)
    import ctypes
    if isinstance(filter, ctypes._CFuncPtr):
      infoSpec = """A filter is a function of Python or the address of one of
      C, and was handed %r, which 'ctypes' made. Hand over the function of
      Python in it, or 'ctypes.cast(filter, ctypes.c_void_p).value'."""
      raise TypeError(' '.join((infoSpec % filter).split()))
    from inspect import signature
    try:
      takes = signature(filter)
    except (TypeError, ValueError):
      takes = None
    for count in counts:
      if takes is None:
        break
      try:
        takes.bind(*range(count))
      except TypeError:
        continue
      return count
    infoSpec = """A filter of the messages of Vulkan is handed %s arguments,
    which %r does not take, or does not say it takes."""
    info = infoSpec % (' or '.join(str(count) for count in counts), filter)
    raise TypeError(' '.join(info.split()))

  def _cuteFunctions(
      self,
      cls: Any,
      address: Optional[int],
      device: int,
  ) -> Any:
    """
    Gives the cute object standing for the functions Qt has for this instance
    or for one device. It is found by the device, and never by its address
    alone: Qt says nothing when it removes one, as with the device of a
    QRhi, and may have another at the same address soon after. Written by
    hand on 2026-12-17.

    Parameters
    ----------

    cls : Any
      QVulkanFunctions or QVulkanDeviceFunctions.

    address : Optional[int]
      What Qt gave back: an address, or None.

    device : int
      The device, as its number; 0 for the functions of the instance.

    Returns
    -------

    Any
      The cute object, or None.
    """
    if address is None:
      return None
    noted = self.__function_sides__
    if noted is None:
      noted = self.__function_sides__ = dict()
    for key, reference in [*noted.items()]:
      cuteSide = reference()
      if cuteSide is None:
        del noted[key]
      elif cuteSide.__ugly_side__.getAddress() == address:
        if key == device:
          return cuteSide
        #  Two things cannot be at one address: the older one is gone.
        self._endFunctions(key)
    self._endFunctions(device)
    cuteSide = cls._cuteInside(address, self)
    if device:
      cuteSide.__vulkan_device__ = device
    noted[device] = weakref.ref(cuteSide)
    return cuteSide

  def _endFunctions(self, device: Optional[int] = None) -> None:
    """
    Has the cute objects standing for functions Qt removes refuse every later
    use. Written by hand on 2026-12-17.

    Parameters
    ----------

    device : Optional[int]
      The device whose functions are removed, 0 for those of the instance;
      None for all of them.
    """
    noted = self.__function_sides__
    if not noted:
      return
    for key in [*noted] if device is None else [device]:
      reference = noted.pop(key, None)
      cuteSide = None if reference is None else reference()
      if cuteSide is not None:
        cuteSide.__ugly_side__.setEmptied(
            "Qt has removed these functions of Vulkan, with the instance or "
            "the device they were for")

  @classmethod
  def _cuteFilters(cls) -> tuple:
    """
    Gives what the filters that are functions of Python go through, made once
    and kept by the module, as C++ holds only addresses: the functions Qt
    still has, each by its number, with the address of the C++ object it was
    handed to and how many arguments it takes; the addresses of the two
    functions of C++ Qt is handed, the one asking a filter and the one
    letting go of it, which call Python's while Python runs; and the numbers
    to come.
    """
    state = globals().get('__kept_filters__', None)
    if state is None:
      import atexit
      import ctypes
      import itertools
      kept = dict()

      def ask(number: int, severity: int, kind: int, message: int) -> bool:
        """Asks the filter of a number."""
        entry = kept.get(number, None)
        if entry is None or Rituals.hasKeptException():
          return False
        try:
          if entry[2] == 3:
            severity = cls.DebugMessageSeverityFlags(severity)
            kind = cls.DebugMessageTypeFlags(kind)
            return True if entry[1](severity, kind, message) else False
          return True if entry[1](*cls._sevenOf(message)) else False
        except BaseException as exception:
          Rituals.keepException(exception)
          return False

      def drop(number: int) -> None:
        """Lets go of a filter Qt has no copy of any more."""
        kept.pop(number, None)

      made = (
          ctypes.CFUNCTYPE(
              ctypes.c_bool, ctypes.c_void_p, ctypes.c_int, ctypes.c_int,
              ctypes.c_void_p)(ask),
          ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop))
      state = globals().setdefault('__kept_filters__', (
          kept, Rituals.callFrom('QtGui', 'ritual_cute_vulkan_filter_ask'),
          Rituals.callFrom('QtGui', 'ritual_cute_vulkan_filter_drop'),
          itertools.count(1)))
      #  Of two threads asking at once, the second takes what the first
      #  made.
      if state[0] is kept:
        globals()['__filter_functions__'] = made
        ritual = 'ritual_cute_vulkan_set_filter_functions'
        Rituals.callFrom('QtGui', ritual, *(
            ctypes.cast(one, ctypes.c_void_p).value for one in made))
        atexit.register(Rituals.callFrom, 'QtGui', ritual, None, None)
    return state

  @staticmethod
  def _sevenOf(message: int) -> tuple:
    """Gives the seven arguments Qt hands a filter of the older form, out of
    the message of Vulkan at an address."""
    import ctypes
    thing, code = ctypes.c_ulonglong(), ctypes.c_int()
    text = Rituals.callFrom(
        'QtGui', 'ritual_cute_vulkan_read_message', message,
        ctypes.addressof(thing), ctypes.addressof(code))
    if text is not None:
      text = ctypes.string_at(text).decode(errors='replace')
    return 0, 0, thing.value, 0, code.value, '', text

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
    self._endFunctions()
    return self.uglySide.call('ritual_ZN15QVulkanInstance6createEv')

  def destroy(self) -> None:
    """
    Calls Qt's 'void QVulkanInstance::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#destroy
    """
    #  void QVulkanInstance::destroy()
    self._endFunctions()
    self.uglySide.call('ritual_ZN15QVulkanInstance7destroyEv')

  @overload(int)
  @overload(NoneType)
  def deviceFunctions(
      self,
      device: Optional[int],
  ) -> QVulkanDeviceFunctions:
    """
    Calls Qt's 'QVulkanDeviceFunctions
    *QVulkanInstance::deviceFunctions(VkDevice device)': the functions of
    Vulkan that work on a device, as those that draw.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#deviceFunctions

    Parameters
    ----------

    device : Optional[int]
      The handle of a VkDevice, as its number, such as
      'rhi.nativeHandles().dev' or 'window.device()'. Vulkan reads what
      stands there: a number that is no device ends the program, as in C++.

    Returns
    -------

    QVulkanDeviceFunctions
      The cute object standing for what Qt keeps for that device, which holds
      this QVulkanInstance.

    Raises
    ------

    RuntimeError
      There is no VkInstance yet, or no more: Qt would look the functions up
      through nothing.

    ValueError
      'device' is 0 or None: nearly all of the functions Qt gives then are
      missing, and a call of one that is ends the program.
    """
    #  QVulkanDeviceFunctions *QVulkanInstance::deviceFunctions(VkDevice
    #      device)
    if self.functions() is None:
      raise RuntimeError(
          "'deviceFunctions' of a QVulkanInstance finds nothing before "
          "'create' has succeeded.")
    if not device:
      raise ValueError("'deviceFunctions' of a QVulkanInstance is for one "
                       "device, and %r stands for none." % device)
    address = self.uglySide.call(
        'ritual_ZN15QVulkanInstance15deviceFunctionsEP10VkDevice_T', device,
    )
    from . import QVulkanDeviceFunctions
    return self._cuteFunctions(QVulkanDeviceFunctions, address, device)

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
        self._anAddress(device),
    )
    if device:
      self._endFunctions(device)

  @overload(int, int, QWindow)
  def supportsPresent(
      self,
      physicalDevice: int,
      queueFamilyIndex: int,
      window: QWindow,
  ) -> bool:
    """
    Calls Qt's 'bool QVulkanInstance::supportsPresent(VkPhysicalDevice
    physicalDevice, uint32_t queueFamilyIndex, QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#supportsPresent

    Parameters
    ----------

    physicalDevice : int
      The address of a 'struct VkPhysicalDevice_T', which no cute class
      stands for, as a number: an int, passed on as it is.

    queueFamilyIndex : int
      Passed on as it is.

    window : QWindow
      Passed on as the address of its C++ object, which Qt reads for the call
      alone. None is refused with 'DispatchException', a TypeError: the
      platforms of Qt for X11, Wayland and macOS read it without a check.

    Returns
    -------

    bool
      What Qt gave back. False before 'create' has succeeded.

    Raises
    ------

    ValueError
      'physicalDevice' is 0, or the window has no surface of Vulkan yet:
      Vulkan would end the program.
    """
    #  bool QVulkanInstance::supportsPresent(VkPhysicalDevice physicalDevice,
    #      uint32_t queueFamilyIndex, QWindow *window)
    if not self.isValid():
      return False
    self._checkPresent(physicalDevice, window)
    return self.uglySide.call(
        'ritual_ZN15QVulkanInstance15supportsPresentEP18VkPhysicalDevice_Tj'
        'P7QWindow',
        self._anAddress(physicalDevice), queueFamilyIndex,
        self._lentAddressOf(window),
    )

  @overload(QWindow)
  def presentAboutToBeQueued(self, window: QWindow) -> None:
    """
    Calls Qt's 'void QVulkanInstance::presentAboutToBeQueued(QWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#presentAboutToBeQueued

    Parameters
    ----------

    window : QWindow
      Passed on as the address of its C++ object, which Qt reads for the call
      alone. None is refused with 'DispatchException', a TypeError: the
      platform of Qt for Wayland reads it without a check.
    """
    #  void QVulkanInstance::presentAboutToBeQueued(QWindow *window)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance22presentAboutToBeQueuedEP7QWindow',
        self._lentAddressOf(window),
    )

  @overload(QWindow)
  def presentQueued(self, window: QWindow) -> None:
    """
    Calls Qt's 'void QVulkanInstance::presentQueued(QWindow *window)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkaninstance.html#presentQueued

    Parameters
    ----------

    window : QWindow
      Passed on as the address of its C++ object, which Qt reads for the call
      alone. None is refused with 'DispatchException', a TypeError: the
      platform of Qt for X11 reads it without a check.
    """
    #  void QVulkanInstance::presentQueued(QWindow *window)
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance13presentQueuedEP7QWindow',
        self._lentAddressOf(window),
    )

  @overload(int)
  def installDebugOutputFilter(self, filter: int) -> None:
    """
    Calls Qt's 'void QVulkanInstance::installDebugOutputFilter(DebugFilter
    filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#installDebugOutputFilter

    Parameters
    ----------

    filter : int
      The address of a function of C, a 'bool (*)(VkDebugReportFlagsEXT,
      VkDebugReportObjectTypeEXT, uint64_t, size_t, int32_t, const char *,
      const char *)', passed on as it is. A function of Python is handed over
      itself; see the form taking one.

    Raises
    ------

    ValueError
      'filter' is 0, no address: Qt would call nothing at the next message.
    """
    #  void QVulkanInstance::installDebugOutputFilter(DebugFilter filter)
    if not filter:
      raise ValueError(
          'A filter is the address of a function, and was handed 0.')
    self.uglySide.call(
        'ritual_ZN15QVulkanInstance24installDebugOutputFilterEPFbj26VkDebug'
        'ReportObjectTypeEXTmmiPKcS2_E',
        filter,
    )

  @overload(object)
  def installDebugOutputFilter(self, filter: Callable) -> None:
    """
    Calls Qt's 'void
    QVulkanInstance::installDebugOutputFilter(DebugUtilsFilter filter)' for a
    function of Python, which is asked about each warning and each error of
    Vulkan before Qt writes it out. Written by hand, with its ritual.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkaninstance.html#installDebugOutputFilter-1

    Parameters
    ----------

    filter : Callable
      A function of Python in one of the two forms Qt has, told apart by how
      many arguments it takes; one that takes both is handed three. One
      giving True keeps the message from being written.

      - Three, as Qt's DebugUtilsFilter: how bad it is, a
        DebugMessageSeverityFlags; what it is of, a DebugMessageTypeFlags;
        and the address of Vulkan's VkDebugUtilsMessengerCallbackDataEXT, an
        int, good for the call alone.
      - Seven, as Qt's older DebugFilter: 'flags, objectType, object,
        location, messageCode, layerPrefix, message'. Qt fills in three of
        them: 'object', the handle of the first object the message is of, 0
        for none; 'messageCode', an int; and 'message', the text, a str. The
        others are 0, and an empty text for 'layerPrefix'.

      cutienator keeps the function until it is removed, or until the C++
      QVulkanInstance is gone. Vulkan may have it called on any thread. What
      it raises is raised as the next call of cutienator returns.

    Raises
    ------

    TypeException
      'filter' cannot be called.

    TypeError
      'filter' takes neither three arguments nor seven, or does not say what
      it takes; or it is a function of C made by 'ctypes', whose address the
      other form takes.
    """
    #  void QVulkanInstance::installDebugOutputFilter(DebugUtilsFilter
    #      filter)
    count = self._countOf(filter, 3, 7)
    ugly = self.uglySide
    kept, _, __, numbers = self._cuteFilters()
    number = next(numbers)
    kept[number] = (ugly.getAddress(), filter, count)
    try:
      ugly.call('ritual_cute_vulkan_install_filter', number)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      kept.pop(number, None)
      raise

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
        self._anAddress(filter),
    )

  @overload(object)
  def removeDebugOutputFilter(self, filter: Callable) -> None:
    """
    Takes out a function of Python 'installDebugOutputFilter' was handed, in
    either form: it is asked no more. Written by hand: Qt itself removes
    filters of the older form alone, so what stands for the function in C++
    stays until 'clearDebugOutputFilters', and lets every message through.
    One installed twice is taken out once. Nothing happens for one that is
    not installed, as in Qt.

    Parameters
    ----------

    filter : Callable
      The function handed to 'installDebugOutputFilter'.

    Raises
    ------

    TypeException
      'filter' cannot be called.
    """
    if not callable(filter):
      from types import FunctionType
      from worktoy.waitaminute import TypeException
      raise TypeException('filter', filter, FunctionType)
    address = self.uglySide.getAddress()
    kept = self._cuteFilters()[0]
    for number, (where, held, _) in [*kept.items()]:
      if where == address and held == filter:
        kept.pop(number, None)
        return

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
        CuteMixin._lentAddressOf(window),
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
