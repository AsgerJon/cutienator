"""
QPlatformVulkanInstance binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformVulkanInstance in
#  'qpa/qplatformvulkaninstance.h', a folder of headers ClassGenerator
#  writes no class file for.
from __future__ import annotations

import atexit
import ctypes
import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Optional

  from ..QtCore import QByteArray, QVersionNumber
  from . import QVulkanInstance, QWindow
else:
  #  The cute class the signatures below name, brought in by the program that
  #  uses it; see 'WAIT'.
  QWindow = WAIT['QWindow']


class QPlatformVulkanInstance(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformVulkanInstance: what the platform of Qt (the
  part of it that talks to X11, Wayland, macOS or Windows) has behind a
  QVulkanInstance, the library of Vulkan and the VkInstance made by it:

    instance = QVulkanInstance()
    instance.create()
    side = instance.handle()
    print([each.data() for each in side.enabledExtensions()])

  An eldritch class: a program cannot make one, and Qt hands them out, by its
  public 'QVulkanInstance.handle()'.

  What exists
  -----------

  Every function Qt's QPlatformVulkanInstance offers a program, 17 in all:
  'supportedLayers', 'supportedExtensions', 'supportedApiVersion',
  'createOrAdoptInstance', 'isValid', 'errorCode', 'vkInstance',
  'enabledLayers', 'enabledExtensions', 'getInstanceProcAddr',
  'supportsPresent', 'presentAboutToBeQueued', 'presentQueued',
  'setDebugFilters', 'setDebugUtilsFilters', 'beginFrame' and 'endFrame'.

  What to expect
  --------------

  - QVulkanInstance has a function for nearly all of it, which a program
    uses in the first place. Only here are 'beginFrame' and 'endFrame'.
  - A handle of Vulkan is its whole number, 0 for 'VK_NULL_HANDLE', as in
    QVulkanInstance; VkResult is its number, 0 for 'VK_SUCCESS'.
  - Qt removes it at 'destroy()' of its QVulkanInstance, at a 'create()' of
    one that was created already, and at a 'create()' that fails, and says
    nothing of it. The cute object holds its QVulkanInstance, which tells:
    every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++. Where Qt made the next
    one at the very same address, the cute object stands for that one, as
    'handle()' gives it back.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++. None is refused for a window, which the platforms of
    Qt for X11 and Wayland read without a check.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformVulkanInstance'

  #  A program may use a QPlatformVulkanInstance and may not make one of its
  #  own: the class is abstract in C++, and each platform of Qt has its own
  #  built on it. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def supportedLayers(self) -> list:
    """
    Calls Qt's 'QVulkanInfoVector<QVulkanLayer>
    QPlatformVulkanInstance::supportedLayers() const'.

    Returns
    -------

    list
      A list of Python of new cute QVulkanLayer objects, each around a copy
      of one element of Qt's list; Python owns them.
    """
    #  QVulkanInfoVector<QVulkanLayer> supportedLayers() const
    from . import QVulkanLayer
    return self._listOf(QVulkanLayer, 'layer')

  def supportedExtensions(self) -> list:
    """
    Calls Qt's 'QVulkanInfoVector<QVulkanExtension>
    QPlatformVulkanInstance::supportedExtensions() const'.

    Returns
    -------

    list
      A list of Python of new cute QVulkanExtension objects, each around a
      copy of one element of Qt's list; Python owns them.
    """
    #  QVulkanInfoVector<QVulkanExtension> supportedExtensions() const
    from . import QVulkanExtension
    return self._listOf(QVulkanExtension, 'extension')

  def supportedApiVersion(self) -> QVersionNumber:
    """
    Calls Qt's 'QVersionNumber
    QPlatformVulkanInstance::supportedApiVersion() const': the newest version
    of Vulkan the library on this machine has.

    Returns
    -------

    QVersionNumber
      A new cute QVersionNumber around the copy Qt gave back. Python owns it.
    """
    #  QVersionNumber supportedApiVersion() const
    address = self.uglySide.call(
        'ritual_cute_platform_vulkan_supported_api_version')
    from ..QtCore import QVersionNumber
    return QVersionNumber._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QPlatformVulkanInstance::isValid() const': whether there
    is a VkInstance, made here or handed over by the program.
    """
    #  bool isValid() const
    return self.uglySide.call('ritual_cute_platform_vulkan_is_valid')

  def errorCode(self) -> int:
    """
    Calls Qt's 'VkResult QPlatformVulkanInstance::errorCode() const'.

    Returns
    -------

    int
      The number of the VkResult: 0 for 'VK_SUCCESS', below 0 for an error.
    """
    #  VkResult errorCode() const
    return self.uglySide.call('ritual_cute_platform_vulkan_error_code')

  def vkInstance(self) -> int:
    """
    Calls Qt's 'VkInstance QPlatformVulkanInstance::vkInstance() const'.

    Returns
    -------

    int
      The whole number of the VkInstance, 0 for 'VK_NULL_HANDLE' where there
      is none yet.
    """
    #  VkInstance vkInstance() const
    return self.uglySide.call('ritual_cute_platform_vulkan_vk_instance')

  def enabledLayers(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QByteArrayList QPlatformVulkanInstance::enabledLayers()
    const': the names of the layers the VkInstance was made with.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayList enabledLayers() const
    address = self.uglySide.call(
        'ritual_cute_platform_vulkan_enabled_layers')
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def enabledExtensions(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QByteArrayList QPlatformVulkanInstance::enabledExtensions()
    const': the names of the extensions the VkInstance was made with, those
    the platform of Qt asks for itself among them.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayList enabledExtensions() const
    address = self.uglySide.call(
        'ritual_cute_platform_vulkan_enabled_extensions')
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(list)
  def setDebugFilters(self, filters: list) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::setDebugFilters(const
    QList<QVulkanInstance::DebugFilter> &filters)': the functions asked about
    each warning and each error of Vulkan before Qt writes it out, in the
    place of those set before. 'create' of the QVulkanInstance puts those
    installed there in their place, as does every install and removal there
    of a filter of this form given by its address.

    Qt's own words on such a function:
    https://doc.qt.io/qt-6/qvulkaninstance.html#DebugFilter-typedef

    Parameters
    ----------

    filters : list
      Functions of Python taking the seven arguments Qt hands them: 'flags,
      objectType, object, location, messageCode, layerPrefix, message'. Qt
      fills in three of them: 'object', the handle of the first object the
      message is of, 0 for none; 'messageCode', an int; and 'message', the
      text, a str. The others are 0, and an empty text for 'layerPrefix'. One
      giving True keeps the message from being written. cutienator keeps them
      for as long as Qt has them. Vulkan may have them called on any thread.
      What one raises is raised as the next call of cutienator returns.

    Raises
    ------

    TypeException
      An entry of 'filters' cannot be called.

    TypeError
      An entry does not take seven arguments, or does not say what it takes.
    """
    #  void setDebugFilters(const QList<QVulkanInstance::DebugFilter>
    #      &filters)
    from . import QVulkanInstance
    for entry in filters:
      QVulkanInstance._countOf(entry, 7)
    Filter = ctypes.CFUNCTYPE(
        ctypes.c_bool, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint64,
        ctypes.c_size_t, ctypes.c_int32, ctypes.c_char_p, ctypes.c_char_p)
    made = [Filter(self._textFilter(entry)) for entry in filters]
    addresses = (ctypes.c_void_p * len(made))(*[
        ctypes.cast(one, ctypes.c_void_p).value for one in made])
    ugly = self.uglySide
    ugly.call(
        'ritual_cute_platform_vulkan_set_debug_filters',
        ctypes.addressof(addresses), len(made))
    #  Only now does Qt call the older ones no more.
    self._cuteTextFilters()[ugly.getAddress()] = (
        weakref.ref(self.__held_inside__), made)

  @overload(list)
  def setDebugUtilsFilters(self, filters: list) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::setDebugUtilsFilters(const
    QList<QVulkanInstance::DebugUtilsFilter> &filters)': as
    'setDebugFilters', for functions handed all that Vulkan says of a
    message. 'create' of the QVulkanInstance, and every function of Python
    installed there, put those installed there in their place.

    Qt's own words on such a function:
    https://doc.qt.io/qt-6/qvulkaninstance.html#DebugUtilsFilter-typedef

    Parameters
    ----------

    filters : list
      Functions of Python taking three arguments: how bad it is, a
      QVulkanInstance.DebugMessageSeverityFlags; what it is of, a
      QVulkanInstance.DebugMessageTypeFlags; and the address of Vulkan's
      VkDebugUtilsMessengerCallbackDataEXT, an int, good for the call alone.
      One giving True keeps the message from being written. cutienator keeps
      them for as long as Qt has them. Vulkan may have them called on any
      thread. What one raises is raised as the next call of cutienator
      returns.

    Raises
    ------

    TypeException
      An entry of 'filters' cannot be called.

    TypeError
      An entry does not take three arguments, or does not say what it takes.
    """
    #  void setDebugUtilsFilters(const
    #      QList<QVulkanInstance::DebugUtilsFilter> &filters)
    from . import QVulkanInstance
    for entry in filters:
      QVulkanInstance._countOf(entry, 3)
    ugly = self.uglySide
    kept, ask, drop, numbers = QVulkanInstance._cuteFilters()
    helds = (ctypes.c_void_p * len(filters))()
    for index, entry in enumerate(filters):
      helds[index] = next(numbers)
      #  No address: 'removeDebugOutputFilter' takes out none of these.
      kept[helds[index]] = (None, entry, 3)
    ugly.call(
        'ritual_cute_platform_vulkan_set_debug_utils_filters',
        ctypes.addressof(helds), len(filters), ask, drop)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteOf(
      cls,
      address: Optional[int],
      instance: QVulkanInstance,
  ) -> Optional[QPlatformVulkanInstance]:
    """
    Gives the cute object standing for what is behind a QVulkanInstance. It
    is found by that, which notes the one made for it, and never by its
    address alone: Qt says nothing when it removes one, and may have another
    object at the same address soon after.

    Parameters
    ----------

    address : Optional[int]
      What 'handle' of the QVulkanInstance gave back: an address, or None.

    instance : QVulkanInstance
      The QVulkanInstance asked, which the cute object holds.

    Returns
    -------

    Optional[QPlatformVulkanInstance]
      The cute object, or None.
    """
    if address is None:
      return None
    noted = instance.__platform_side__
    cuteSide = None if noted is None else noted()
    if cuteSide is not None:
      if cuteSide.__ugly_side__.getAddress() == address:
        return cuteSide
    cuteSide = cls._cuteInside(address, instance)
    instance.__platform_side__ = weakref.ref(cuteSide)
    return cuteSide

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call and every
    use as an argument asks for, once the QVulkanInstance has said that it
    still has this one.

    Raises
    ------

    RuntimeError
      Qt has removed the C++ object.
    """
    ugly = super()._getUglySide(**kwargs)
    address = self.__held_inside__.uglySide.call('ritual_cute_vulkan_handle')
    if address != ugly.getAddress():
      infoSpec = """Qt has removed the QPlatformVulkanInstance this stood
      for, as its QVulkanInstance was destroyed or created anew. 'handle()'
      of the QVulkanInstance gives the one there is now."""
      raise RuntimeError(' '.join(infoSpec.split()))
    return ugly

  def _listOf(self, cls: Any, what: str) -> list:
    """
    Gives a list of Python of what Qt gives in a QVulkanInfoVector, which has
    no cute class: each element a copy Python owns.

    Parameters
    ----------

    cls : Any
      The cute class of the elements.

    what : str
      'layer' or 'extension', as the rituals are named.
    """
    ritual = 'ritual_cute_platform_vulkan_%s'
    address = self.uglySide.call(ritual % ('%ss' % what))
    try:
      count = Rituals.callFrom(
          'QtGui', ritual % ('%s_count' % what), address)
      return [
          cls._cuteOwning(Rituals.callFrom(
              'QtGui', ritual % ('%s_at' % what), address, index))
          for index in range(count)
      ]
    finally:
      Rituals.callFrom('QtGui', ritual % ('drop_%ss' % what), address)

  @staticmethod
  def _textFilter(entry: Callable) -> Callable:
    """Gives what Qt calls for a filter of 'setDebugFilters'. The two texts
    come as bytes, or as None. What the filter raises is kept for where
    Python was, and Qt is told to write the message."""

    def asked(*args) -> bool:
      """Asks the filter with the texts as a str."""
      if Rituals.hasKeptException():
        return False
      try:
        texts = [
            None if one is None else one.decode(errors='replace')
            for one in args[5:]]
        return True if entry(*args[:5], *texts) else False
      except BaseException as exception:
        Rituals.keepException(exception)
        return False

    return asked

  @classmethod
  def _cuteTextFilters(cls) -> dict:
    """
    Gives the functions of C made for 'setDebugFilters', made once and kept
    by the module, as C++ holds only their addresses: by the address of the
    C++ object they were handed to, with its QVulkanInstance, held weakly.
    Another C++ object at the address takes the place of one that is gone.
    """
    kept = globals().get('__text_filters__', None)
    if kept is None:
      kept = globals().setdefault('__text_filters__', dict())
      atexit.register(cls._endTextFilters)
    return kept

  @staticmethod
  def _endTextFilters() -> None:
    """Python is ending: Qt lets go of every function of it, which nothing
    could answer any more."""
    for address, (held, _) in [*globals()['__text_filters__'].items()]:
      instance = held()
      if instance is None:
        continue
      found = instance.uglySide.call('ritual_cute_vulkan_handle')
      if found == address:
        Rituals.callFrom(
            'QtGui', 'ritual_cute_platform_vulkan_set_debug_filters',
            address, None, 0)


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

  def createOrAdoptInstance(self) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::createOrAdoptInstance()', as
    'QVulkanInstance.create()' does: it makes the VkInstance, with the layers
    and extensions the QVulkanInstance asks for, or takes the one the program
    handed that. 'isValid' says whether there is one after. Qt's to call: one
    called here leaves the QVulkanInstance without the new VkInstance.
    """
    #  void createOrAdoptInstance()
    self.uglySide.call('ritual_cute_platform_vulkan_create_or_adopt')

  @overload(str)
  def getInstanceProcAddr(self, name: str) -> Optional[int]:
    """
    Calls Qt's 'PFN_vkVoidFunction
    QPlatformVulkanInstance::getInstanceProcAddr(const char *name)'.

    Parameters
    ----------

    name : str
      The name of the function of Vulkan, as 'vkCreateDevice', passed on as
      the bytes of the text.

    Returns
    -------

    Optional[int]
      The address of the function as a number; None for one Vulkan does not
      know, for nearly all of them before 'create' of the QVulkanInstance,
      and for all where this machine has no library of Vulkan.

    Raises
    ------

    ValueError
      'name' holds the letter of code 0, where C would end the text.
    """
    #  PFN_vkVoidFunction getInstanceProcAddr(const char *name)
    if '\0' in name:
      infoSpec = """The name of a function holds the letter of code 0, where
      C would end the text: %r"""
      raise ValueError(' '.join((infoSpec % name).split()))
    return self.uglySide.call(
        'ritual_cute_platform_vulkan_proc_addr', self._bytesOf(name))

  @overload(int, int, QWindow)
  def supportsPresent(
      self,
      physicalDevice: int,
      queueFamilyIndex: int,
      window: QWindow,
  ) -> bool:
    """
    Calls Qt's 'bool QPlatformVulkanInstance::supportsPresent(
    VkPhysicalDevice physicalDevice, uint32_t queueFamilyIndex, QWindow
    *window)': whether the queues of a family of a graphics card can show
    pictures in a window. False before there is a VkInstance.

    Parameters
    ----------

    physicalDevice : int
      The whole number of the VkPhysicalDevice.

    queueFamilyIndex : int
      Passed on as it is.

    window : QWindow
      Passed on as the address of its C++ object.

    Raises
    ------

    ValueError
      'physicalDevice' is 0, or the window has no surface of Vulkan yet:
      Vulkan would end the program.
    """
    #  bool supportsPresent(VkPhysicalDevice physicalDevice, uint32_t
    #      queueFamilyIndex, QWindow *window)
    if not self.isValid():
      return False
    from . import QVulkanInstance
    QVulkanInstance._checkPresent(physicalDevice, window)
    return self.uglySide.call(
        'ritual_cute_platform_vulkan_supports_present', physicalDevice,
        queueFamilyIndex, self._lentAddressOf(window))

  @overload(QWindow)
  def presentAboutToBeQueued(self, window: QWindow) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::presentAboutToBeQueued(QWindow
    *window)': tells the platform that a picture for a window is about to be
    handed to Vulkan. A program that draws by Vulkan itself calls it; Qt does
    so for what Qt draws.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of its C++ object.
    """
    #  void presentAboutToBeQueued(QWindow *window)
    self.uglySide.call(
        'ritual_cute_platform_vulkan_present_about_to_be_queued',
        self._lentAddressOf(window))

  @overload(QWindow)
  def presentQueued(self, window: QWindow) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::presentQueued(QWindow
    *window)': tells the platform that the picture has been handed over.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of its C++ object.
    """
    #  void presentQueued(QWindow *window)
    self.uglySide.call(
        'ritual_cute_platform_vulkan_present_queued',
        self._lentAddressOf(window))

  @overload(QWindow)
  def beginFrame(self, window: QWindow) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::beginFrame(QWindow *window)':
    tells the platform that the drawing of a picture for a window begins.
    Among the platforms of Qt the one for Wayland alone does something then.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of its C++ object.
    """
    #  void beginFrame(QWindow *window)
    self.uglySide.call(
        'ritual_cute_platform_vulkan_begin_frame',
        self._lentAddressOf(window))

  @overload(QWindow)
  def endFrame(self, window: QWindow) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::endFrame(QWindow *window)':
    tells the platform that the drawing of the picture is over.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of its C++ object.
    """
    #  void endFrame(QWindow *window)
    self.uglySide.call(
        'ritual_cute_platform_vulkan_end_frame',
        self._lentAddressOf(window))
