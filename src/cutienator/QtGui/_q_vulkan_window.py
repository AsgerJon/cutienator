"""
QVulkanWindow binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qvulkanwindow.h, Qt 6.12.0. Changes made here are lost, save
#  '_fitVulkanIndex', '_holdVulkanModifier', '_takeVulkanCopy',
#  '_vulkanSizeOf', 'availablePhysicalDevices', 'colorFormat',
#  'currentCommandBuffer', 'currentFramebuffer', 'defaultRenderPass',
#  'depthStencilFormat', 'depthStencilImage', 'depthStencilImageView',
#  'device', 'graphicsCommandPool', 'graphicsQueue', 'msaaColorImage',
#  'msaaColorImageView', 'physicalDevice', 'sampleCountFlagBits',
#  'setEnabledFeaturesModifier', 'setPreferredColorFormats',
#  'setQueueCreateInfoModifier', 'supportedDeviceExtensions',
#  'swapChainImage', 'swapChainImageView', written by hand on 2026-12-06, and
#  'MAX_CONCURRENT_FRAME_COUNT', written by hand on 2026-12-17, and
#  '_needInstance', 'supportedSampleCounts', 'availablePhysicalDevices',
#  'supportedDeviceExtensions', written by hand on 2026-12-24, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QWindow

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QEvent, QMetaObject, QSize
  from . import QExposeEvent, QImage, QMatrix4x4, QResizeEvent
  from . import QVulkanWindowRenderer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QEvent = WAIT['QEvent']
  QExposeEvent = WAIT['QExposeEvent']
  QImage = WAIT['QImage']
  QResizeEvent = WAIT['QResizeEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVulkanWindow(QWindow):
  """
  The cute side of Qt's QVulkanWindow: a plain Python object standing in
  front of one C++ QVulkanWindow.

  It is built on the cute 'QWindow', as Qt's QVulkanWindow is built on Qt's
  QWindow, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QVulkanWindow that has a ritual and that Python can
  call so far, 48 names in all: 'metaObject', 'tr', 'setFlags', 'flags',
  'setPhysicalDeviceIndex', 'setDeviceExtensions', 'supportedSampleCounts',
  'setSampleCount', 'isValid', 'createRenderer', 'frameReady',
  'physicalDeviceProperties', 'graphicsQueueFamilyIndex',
  'hostVisibleMemoryIndex', 'deviceLocalMemoryIndex', 'swapChainImageSize',
  'currentFrame', 'concurrentFrameCount', 'swapChainImageCount',
  'currentSwapChainImageIndex', 'supportsGrab', 'grab',
  'clipCorrectionMatrix', 'frameGrabbed', 'exposeEvent', 'resizeEvent',
  'event', 'availablePhysicalDevices', 'supportedDeviceExtensions',
  'setEnabledFeaturesModifier', 'setPreferredColorFormats',
  'setQueueCreateInfoModifier', 'physicalDevice', 'device', 'graphicsQueue',
  'graphicsCommandPool', 'defaultRenderPass', 'colorFormat',
  'depthStencilFormat', 'currentCommandBuffer', 'currentFramebuffer',
  'swapChainImage', 'swapChainImageView', 'depthStencilImage',
  'depthStencilImageView', 'sampleCountFlagBits', 'msaaColorImage',
  'msaaColorImageView'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QVulkanWindow::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QVulkanWindow::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QVulkanWindow::~QVulkanWindow()': the destructor: Python never
    removes a C++ QVulkanWindow.
  - Qt's 'void QVulkanWindow::setEnabledFeaturesModifier(const
    EnabledFeaturesModifier &modifier)': takes a std::function Python has
    no way to make; 'setEnabledFeaturesModifier', written by hand, calls
    the hand ritual 'ritual_cute_vulkan_window_set_features_modifier'.
  - Qt's 'void
    QVulkanWindow::setEnabledFeaturesModifier(EnabledFeatures2Modifier
    modifier)': takes a std::function Python has no way to make;
    'setEnabledFeaturesModifier', written by hand, calls the hand ritual
    'ritual_cute_vulkan_window_set_features2_modifier'.
  - Qt's 'void QVulkanWindow::setPreferredColorFormats(const QList<VkFormat>
    &formats)': takes a QList<VkFormat> Python has no way to make;
    'setPreferredColorFormats', written by hand, calls the hand ritual
    'ritual_cute_vulkan_window_set_preferred_color_formats'.
  - Qt's 'void QVulkanWindow::setQueueCreateInfoModifier(const
    QueueCreateInfoModifier &modifier)': takes a std::function Python has
    no way to make; 'setQueueCreateInfoModifier', written by hand, calls
    the hand ritual
    'ritual_cute_vulkan_window_set_queue_create_info_modifier'.

  What has no ritual
  ------------------

  4 of the 59 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QVulkanWindow is created at the first use, not by
    'QVulkanWindow(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QVulkanWindow.
  - Qt tells when it has removed the C++ QVulkanWindow. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - The functions giving a handle of Vulkan, 'physicalDevice', 'device',
    'graphicsQueue', 'graphicsCommandPool', 'defaultRenderPass',
    'currentCommandBuffer', 'currentFramebuffer', 'swapChainImage',
    'swapChainImageView', 'depthStencilImage', 'depthStencilImageView',
    'msaaColorImage', 'msaaColorImageView', are written by hand, on their
    rituals: each gives the whole number of the handle, 0 for
    VK_NULL_HANDLE. So do those giving an enum of Vulkan, 'colorFormat',
    'depthStencilFormat', 'sampleCountFlagBits', with its number. An index
    that does not fit C++'s 'int' is refused with 'OverflowError'.
  - 'availablePhysicalDevices' and 'supportedDeviceExtensions' are written
    by hand, on their rituals and hand rituals reading Qt's list: each
    gives a list of Python, of the bytes of each VkPhysicalDeviceProperties
    (a 'memoryview') and of cute QVulkanExtension objects.
    'setPreferredColorFormats' is written by hand, on a hand ritual, and
    takes any iterable of the numbers of VkFormat.
  - The modifiers Qt keeps, 'setEnabledFeaturesModifier' and
    'setQueueCreateInfoModifier', are written by hand, on hand rituals:
    each takes any function of Python, which Qt calls as it creates the
    logical device, with the structs of Vulkan as their bytes, and which
    Python holds as long as Qt keeps it. What it raises is raised where
    Python was, by 'Rituals.keepException'. The two forms of
    'setEnabledFeaturesModifier' are told by the hint of the parameter of
    the function, as C++ tells them by its type; see there.
  """

  #  The enums Qt writes inside QVulkanWindow, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags):
    """
    The flags enum 'QVulkanWindow::Flag' of Qt, with the 1 names Qt gives in
    it. Qt names the type of its combinations 'QVulkanWindow::Flags'.
    """

    PersistentResources = 0x1

  Flags = Flag

  #  How many frames a window may have at work at once, at most: 'static
  #  const int MAX_CONCURRENT_FRAME_COUNT'.
  MAX_CONCURRENT_FRAME_COUNT = 3

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QVulkanWindow::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QVulkanWindow::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QVulkanWindow2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVulkanWindow'
  #  The signals Qt declares in QVulkanWindow, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('frameGrabbed',)

  #  A C++ QVulkanWindow Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVulkanWindow'

  #  The functions Qt calls itself that QVulkanWindow is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'createRenderer': (
          ('_ZN13QVulkanWindow14createRendererEv',
           ('address', 'address', 'QtGui:QVulkanWindowRenderer'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QVulkanWindow::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QVulkanWindow::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QVulkanWindow10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QVulkanWindow::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QVulkanWindow::flags() const
    return QVulkanWindow.Flags(self.uglySide.call(
        'ritual_ZNK13QVulkanWindow5flagsEv',
    ))

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QVulkanWindow::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#isValid
    """
    #  bool QVulkanWindow::isValid() const
    return self.uglySide.call('ritual_ZNK13QVulkanWindow7isValidEv')

  def physicalDeviceProperties(self) -> Optional[int]:
    """
    Calls Qt's 'const VkPhysicalDeviceProperties
    *QVulkanWindow::physicalDeviceProperties() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#physicalDeviceProperties

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const VkPhysicalDeviceProperties *', as a
      number; None when Qt gave back no address.
    """
    #  const VkPhysicalDeviceProperties
    #      *QVulkanWindow::physicalDeviceProperties() const
    return self.uglySide.call(
        'ritual_ZNK13QVulkanWindow24physicalDevicePropertiesEv',
    )

  def graphicsQueueFamilyIndex(self) -> int:
    """
    Calls Qt's 'uint32_t QVulkanWindow::graphicsQueueFamilyIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#graphicsQueueFamilyIndex
    """
    #  uint32_t QVulkanWindow::graphicsQueueFamilyIndex() const
    return self.uglySide.call(
        'ritual_ZNK13QVulkanWindow24graphicsQueueFamilyIndexEv',
    )

  def hostVisibleMemoryIndex(self) -> int:
    """
    Calls Qt's 'uint32_t QVulkanWindow::hostVisibleMemoryIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#hostVisibleMemoryIndex
    """
    #  uint32_t QVulkanWindow::hostVisibleMemoryIndex() const
    return self.uglySide.call(
        'ritual_ZNK13QVulkanWindow22hostVisibleMemoryIndexEv',
    )

  def deviceLocalMemoryIndex(self) -> int:
    """
    Calls Qt's 'uint32_t QVulkanWindow::deviceLocalMemoryIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#deviceLocalMemoryIndex
    """
    #  uint32_t QVulkanWindow::deviceLocalMemoryIndex() const
    return self.uglySide.call(
        'ritual_ZNK13QVulkanWindow22deviceLocalMemoryIndexEv',
    )

  def swapChainImageSize(self) -> QSize:
    """
    Calls Qt's 'QSize QVulkanWindow::swapChainImageSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#swapChainImageSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QVulkanWindow::swapChainImageSize() const
    address = self.uglySide.call(
        'ritual_ZNK13QVulkanWindow18swapChainImageSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def currentFrame(self) -> int:
    """
    Calls Qt's 'int QVulkanWindow::currentFrame() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#currentFrame
    """
    #  int QVulkanWindow::currentFrame() const
    return self.uglySide.call('ritual_ZNK13QVulkanWindow12currentFrameEv')

  def concurrentFrameCount(self) -> int:
    """
    Calls Qt's 'int QVulkanWindow::concurrentFrameCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#concurrentFrameCount
    """
    #  int QVulkanWindow::concurrentFrameCount() const
    return self.uglySide.call(
        'ritual_ZNK13QVulkanWindow20concurrentFrameCountEv',
    )

  def swapChainImageCount(self) -> int:
    """
    Calls Qt's 'int QVulkanWindow::swapChainImageCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#swapChainImageCount
    """
    #  int QVulkanWindow::swapChainImageCount() const
    return self.uglySide.call(
        'ritual_ZNK13QVulkanWindow19swapChainImageCountEv',
    )

  def currentSwapChainImageIndex(self) -> int:
    """
    Calls Qt's 'int QVulkanWindow::currentSwapChainImageIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#currentSwapChainImageIndex
    """
    #  int QVulkanWindow::currentSwapChainImageIndex() const
    return self.uglySide.call(
        'ritual_ZNK13QVulkanWindow26currentSwapChainImageIndexEv',
    )

  def supportsGrab(self) -> bool:
    """
    Calls Qt's 'bool QVulkanWindow::supportsGrab() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#supportsGrab
    """
    #  bool QVulkanWindow::supportsGrab() const
    return self.uglySide.call('ritual_ZNK13QVulkanWindow12supportsGrabEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Flags)
  def setFlags(self, flags: Flags) -> None:
    """
    Calls Qt's 'void QVulkanWindow::setFlags(Flags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#setFlags

    Parameters
    ----------

    flags : Flags
      Passed on as its number.
    """
    #  void QVulkanWindow::setFlags(Flags flags)
    self.uglySide.call(
        'ritual_ZN13QVulkanWindow8setFlagsE6QFlagsINS_4FlagEE', flags.value,
    )

  @overload(int)
  def setPhysicalDeviceIndex(self, idx: int) -> None:
    """
    Calls Qt's 'void QVulkanWindow::setPhysicalDeviceIndex(int idx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#setPhysicalDeviceIndex

    Parameters
    ----------

    idx : int
      Passed on as it is.
    """
    #  void QVulkanWindow::setPhysicalDeviceIndex(int idx)
    self.uglySide.call(
        'ritual_ZN13QVulkanWindow22setPhysicalDeviceIndexEi', idx,
    )

  @overload(QList[QByteArray])
  def setDeviceExtensions(self, extensions: QList[QByteArray]) -> None:
    """
    Calls Qt's 'void QVulkanWindow::setDeviceExtensions(const QByteArrayList
    &extensions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#setDeviceExtensions

    Parameters
    ----------

    extensions : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QVulkanWindow::setDeviceExtensions(const QByteArrayList
    #      &extensions)
    self.uglySide.call(
        'ritual_ZN13QVulkanWindow19setDeviceExtensionsERK5QListI10QByteArra'
        'yE',
        self._valueOf(extensions),
    )

  @overload(int)
  def setSampleCount(self, sampleCount: int) -> None:
    """
    Calls Qt's 'void QVulkanWindow::setSampleCount(int sampleCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#setSampleCount

    Parameters
    ----------

    sampleCount : int
      Passed on as it is.
    """
    #  void QVulkanWindow::setSampleCount(int sampleCount)
    self.uglySide.call(
        'ritual_ZN13QVulkanWindow14setSampleCountEi', sampleCount,
    )

  @staticmethod
  def _vulkanSizeOf(name: str) -> int:
    """Gives the size in bytes of a plain struct of Vulkan, as the
    compiler of this system lays it out, asked of the hand ritual
    'ritual_cute_vulkan_window_struct_size'. Written by hand, for the
    functions handing such structs over as their bytes.

    Raises
    ------

    LookupError
      The ritual knows no struct of that name."""
    size = Rituals.callFrom(
        'QtGui', 'ritual_cute_vulkan_window_struct_size', name.encode())
    if size < 0:
      infoSpec = """The rituals of QVulkanWindow know no struct of Vulkan
      named '%s'."""
      raise LookupError(' '.join((infoSpec % name).split()))
    return size

  @staticmethod
  def _fitVulkanIndex(idx: int) -> int:
    """Gives 'idx' back where it fits C++'s 'int', which the functions
    taking the index of a swap chain image take; C++ would cut a larger
    number short. Written by hand.

    Raises
    ------

    OverflowError
      'idx' is below -2**31 or above 2**31 - 1."""
    if not -2 ** 31 <= idx < 2 ** 31:
      infoSpec = """Qt takes the index as C++'s 'int', from -2**31 to
      2**31 - 1, and %d is not."""
      raise OverflowError(' '.join((infoSpec % idx).split()))
    return idx

  def _takeVulkanCopy(self, ritual: str, typeName: str, *args: int) -> int:
    """Calls a ritual of QVulkanWindow giving a copy of a handle or an
    enum of Vulkan, made on the heap for Python, as RitualGenerator
    writes one for a value it has no other way to give, reads the copy as
    its whole number and removes it by the ritual of its type. 'typeName'
    is the name of the type, as 'VkDevice'. An enum of Vulkan is of int's
    size on every system; a handle Vulkan calls dispatchable (VkDevice,
    VkPhysicalDevice, VkQueue, VkCommandBuffer) is a pointer, any other a
    pointer where addresses have 64 bits and a uint64_t where they have
    32, so 8 bytes either way. Written by hand, for the functions giving
    a handle or an enum of Vulkan."""
    import ctypes
    if typeName in ('VkFormat', 'VkSampleCountFlagBits'):
      width = ctypes.c_int
    elif typeName in (
        'VkDevice', 'VkPhysicalDevice', 'VkQueue', 'VkCommandBuffer'):
      width = ctypes.c_void_p
    else:
      width = ctypes.c_uint64
    address = self.uglySide.call(ritual, *args)
    try:
      return width.from_address(address).value or 0
    finally:
      Rituals.callFrom(
          'QtGui', 'ritual_drop_QVulkanWindow__%s' % typeName, address)

  def _holdVulkanModifier(
      self,
      ritual: str,
      modifier: object,
      *structs: str,
  ) -> None:
    """Hands Qt a modifier of Python by one of the hand rituals of the
    modifiers, which makes the std::function Qt keeps of two functions of
    C made here: 'call', which Qt calls with the key of the modifier, and
    'drop', called with the key when the last copy of the std::function
    goes. One struct named in 'structs' is a modifier of the features,
    handed the bytes of that struct as a 'memoryview' of a copy, written
    back to Qt's struct when it returns; two are a modifier of the
    queues, the queue families and the queues to create, read and
    written by the hand rituals 'ritual_cute_vulkan_window_queue_info_*'.
    What a modifier raises is kept by 'Rituals.keepException', and Qt's
    struct or list is left as it was; while an exception is kept, the
    modifier is not called, and Qt's struct or list is left as Qt made
    it, as 'Rituals.keepException' says. Python holds the modifier under
    its key until 'drop'; the module holds the functions of C. Written by
    hand, for 'setEnabledFeaturesModifier' and
    'setQueueCreateInfoModifier'."""
    import ctypes
    import itertools
    sizes = tuple(QVulkanWindow._vulkanSizeOf(name) for name in structs)
    state = globals().get('__vulkan_window_modifiers__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  each modifier and the sizes of its structs by its key, the three
      #  functions of C every modifier calls, and the next key.
      held = dict()

      def callFeatures(key: int, address: int) -> None:
        """Runs a modifier of the features, for Qt."""
        try:
          if Rituals.hasKeptException():
            return
          function, (size,) = held[key]
          copy = bytearray(ctypes.string_at(address, size))
          function(memoryview(copy))
          ctypes.memmove(address, bytes(copy), size)
        except BaseException as exception:
          Rituals.keepException(exception)

      def callQueues(
          key: int,
          properties: int,
          queueCount: int,
          createInfo: int,
      ) -> None:
        """Runs a modifier of the queues, for Qt."""
        try:
          if Rituals.hasKeptException():
            return
          function, (familySize, infoSize) = held[key]
          families = [
              memoryview(ctypes.string_at(
                  properties + index * familySize, familySize))
              for index in range(queueCount)
          ]
          count = Rituals.callFrom(
              'QtGui', 'ritual_cute_vulkan_window_queue_info_count',
              createInfo)
          infos = []
          for index in range(count):
            place = Rituals.callFrom(
                'QtGui', 'ritual_cute_vulkan_window_queue_info_at',
                createInfo, index)
            infos.append(memoryview(bytearray(
                ctypes.string_at(place, infoSize))))
          function(families, queueCount, infos)
          row = bytearray()
          for element in infos:
            try:
              view = memoryview(element)
            except TypeError as typeError:
              infoSpec = """A queue for Qt to create holds the bytes of
              one VkDeviceQueueCreateInfo, and %r holds no bytes."""
              info = infoSpec % (element,)
              raise TypeError(' '.join(info.split())) from typeError
            if view.nbytes != infoSize:
              infoSpec = """A queue for Qt to create holds the %d bytes
              of one VkDeviceQueueCreateInfo, and not %d."""
              info = infoSpec % (infoSize, view.nbytes)
              raise ValueError(' '.join(info.split()))
            row += view.tobytes()
          data = ctypes.create_string_buffer(bytes(row), len(row) or 1)
          Rituals.callFrom(
              'QtGui', 'ritual_cute_vulkan_window_queue_info_assign',
              createInfo, ctypes.addressof(data), len(infos))
        except BaseException as exception:
          Rituals.keepException(exception)

      def drop(key: int) -> None:
        """Lets go of a modifier Qt lets go of."""
        held.pop(key, None)

      featuresShape = ctypes.CFUNCTYPE(
          None, ctypes.c_void_p, ctypes.c_void_p)
      queuesShape = ctypes.CFUNCTYPE(
          None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint32,
          ctypes.c_void_p)
      dropShape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      state = (held, featuresShape(callFeatures), queuesShape(callQueues),
               dropShape(drop), itertools.count(1))
      #  Of two windows asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__vulkan_window_modifiers__', state)
    held, callFeatures, callQueues, drop, keys = state
    call = callQueues if len(structs) == 2 else callFeatures
    #  Asked first, so a window Qt has removed raises 'RuntimeError'
    #  before Python holds a modifier no 'drop' would ever let go of.
    self.uglySide.getAddress()
    key = next(keys)
    held[key] = (modifier, sizes)
    try:
      self.uglySide.call(
          ritual, ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key,
      )
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      held.pop(key, None)
      raise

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
  @overload(QWindow)
  @overload(NoneType)
  def __init__(self, parent: Optional[QWindow] = None) -> None:
    """
    Calls Qt's 'QVulkanWindow::QVulkanWindow(QWindow *parent)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#QVulkanWindow

    Parameters
    ----------

    parent : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QVulkanWindow::QVulkanWindow(QWindow *parent)
    self._noteCreation(QVulkanWindow, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QVulkanWindowC1EP7QWindow',
        self._addressOf(parent),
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

  def _needInstance(self) -> None:
    """
    Refuses to ask Vulkan by a QVulkanInstance that was not created, or could
    not be, as where a machine has no Vulkan and 'create()' gave False: Qt
    calls a function that is not there. By hand on 2026-12-24 (the ledger's
    P280).

    Raises
    ------

    RuntimeError
      It was not.
    """
    from . import QWindow
    instance = QWindow.vulkanInstance(self)
    if instance is None or instance.isValid():
      return
    infoSpec = """The QVulkanInstance of this %s was not created: 'create()'
    gives True where Vulkan is there."""
    raise RuntimeError(' '.join((infoSpec % type(self).__name__).split()))

  def supportedSampleCounts(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QVulkanWindow::supportedSampleCounts()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#supportedSampleCounts

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QVulkanWindow::supportedSampleCounts()
    self._needInstance()
    address = self.uglySide.call(
        'ritual_ZN13QVulkanWindow21supportedSampleCountsEv',
    )
    return QList[int]._cuteOwning(address)

  def createRenderer(self) -> Optional[QVulkanWindowRenderer]:
    """
    Calls Qt's 'QVulkanWindowRenderer *QVulkanWindow::createRenderer()'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#createRenderer

    Returns
    -------

    Optional[QVulkanWindowRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QVulkanWindowRenderer *QVulkanWindow::createRenderer()
    ritual = 'ritual_ZN13QVulkanWindow14createRendererEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QVulkanWindow14createRendererEv'
    address = self.uglySide.call(ritual)
    from . import QVulkanWindowRenderer
    return QVulkanWindowRenderer._cuteAt(address)

  def frameReady(self) -> None:
    """
    Calls Qt's 'void QVulkanWindow::frameReady()'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#frameReady
    """
    #  void QVulkanWindow::frameReady()
    self.uglySide.call('ritual_ZN13QVulkanWindow10frameReadyEv')

  def grab(self) -> QImage:
    """
    Calls Qt's 'QImage QVulkanWindow::grab()'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#grab

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QVulkanWindow::grab()
    address = self.uglySide.call('ritual_ZN13QVulkanWindow4grabEv')
    from . import QImage
    return QImage._cuteOwning(address)

  def clipCorrectionMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QVulkanWindow::clipCorrectionMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#clipCorrectionMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QVulkanWindow::clipCorrectionMatrix()
    address = self.uglySide.call(
        'ritual_ZN13QVulkanWindow20clipCorrectionMatrixEv',
    )
    from . import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @overload(QImage)
  def frameGrabbed(self, image: QImage) -> None:
    """
    Calls Qt's 'void QVulkanWindow::frameGrabbed(const QImage &image)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#frameGrabbed

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QVulkanWindow::frameGrabbed(const QImage &image)
    self.uglySide.call(
        'ritual_ZN13QVulkanWindow12frameGrabbedERK6QImage',
        self._valueOf(image),
    )

  @overload(QExposeEvent)
  def exposeEvent(self, a0: QExposeEvent) -> None:
    """
    Calls Qt's 'void QVulkanWindow::exposeEvent(QExposeEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#exposeEvent

    Parameters
    ----------

    a0 : QExposeEvent
      Passed on as the address of its C++ object.
    """
    #  void QVulkanWindow::exposeEvent(QExposeEvent *a0)
    ritual = 'ritual_ZN13QVulkanWindow11exposeEventEP12QExposeEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QVulkanWindow11exposeEventEP12QExposeEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QResizeEvent)
  @overload(NoneType)
  def resizeEvent(self, a0: Optional[QResizeEvent]) -> None:
    """
    Calls Qt's 'void QVulkanWindow::resizeEvent(QResizeEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#resizeEvent

    Parameters
    ----------

    a0 : Optional[QResizeEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QVulkanWindow::resizeEvent(QResizeEvent *a0)
    ritual = 'ritual_ZN13QVulkanWindow11resizeEventEP12QResizeEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QVulkanWindow11resizeEventEP12QResizeEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QEvent)
  def event(self, e: QEvent) -> bool:
    """
    Calls Qt's 'bool QVulkanWindow::event(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#event

    Parameters
    ----------

    e : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool QVulkanWindow::event(QEvent *a0)
    ritual = 'ritual_ZN13QVulkanWindow5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QVulkanWindow5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))

  def availablePhysicalDevices(self) -> list:
    """
    Calls Qt's 'QList<VkPhysicalDeviceProperties>
    QVulkanWindow::availablePhysicalDevices()'. Written by hand: the list
    Qt gives is read into a list of Python, by the hand rituals
    'ritual_cute_vulkan_window_device_count' and '..._device_at'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#availablePhysicalDevices

    Returns
    -------

    list
      One element for each physical device, in Qt's order, the one
      'setPhysicalDeviceIndex' counts in: the bytes of its
      VkPhysicalDeviceProperties, a copy Python owns, as a 'memoryview' of
      the size of the struct as this system's compiler lays out Vulkan's
      struct. Empty where Qt finds no device, also where the window has no
      QVulkanInstance, which Qt says in a warning.
    """
    #  QList<VkPhysicalDeviceProperties>
    #      QVulkanWindow::availablePhysicalDevices()
    import ctypes
    size = QVulkanWindow._vulkanSizeOf('VkPhysicalDeviceProperties')
    self._needInstance()
    address = self.uglySide.call(
        'ritual_ZN13QVulkanWindow24availablePhysicalDevicesEv',
    )
    try:
      count = Rituals.callFrom(
          'QtGui', 'ritual_cute_vulkan_window_device_count', address)
      devices = []
      for index in range(count):
        place = Rituals.callFrom(
            'QtGui', 'ritual_cute_vulkan_window_device_at', address, index)
        devices.append(memoryview(ctypes.string_at(place, size)))
      return devices
    finally:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QVulkanWindow__QList_VkPhysicalDeviceProperties',
          address)

  def colorFormat(self) -> int:
    """
    Calls Qt's 'VkFormat QVulkanWindow::colorFormat() const'. Written by
    hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#colorFormat

    Returns
    -------

    int
      The number of the VkFormat Qt gave back, as 44 for
      VK_FORMAT_B8G8R8A8_UNORM, which Qt gives before the swap chain is
      made.
    """
    #  VkFormat QVulkanWindow::colorFormat() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow11colorFormatEv', 'VkFormat')

  def currentCommandBuffer(self) -> int:
    """
    Calls Qt's 'VkCommandBuffer QVulkanWindow::currentCommandBuffer()
    const'. Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#currentCommandBuffer

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE,
      which Qt gives, with a warning, outside a frame.
    """
    #  VkCommandBuffer QVulkanWindow::currentCommandBuffer() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow20currentCommandBufferEv',
        'VkCommandBuffer')

  def currentFramebuffer(self) -> int:
    """
    Calls Qt's 'VkFramebuffer QVulkanWindow::currentFramebuffer() const'.
    Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#currentFramebuffer

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE,
      which Qt gives, with a warning, outside a frame.
    """
    #  VkFramebuffer QVulkanWindow::currentFramebuffer() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow18currentFramebufferEv', 'VkFramebuffer')

  def defaultRenderPass(self) -> int:
    """
    Calls Qt's 'VkRenderPass QVulkanWindow::defaultRenderPass() const'.
    Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#defaultRenderPass

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE.
    """
    #  VkRenderPass QVulkanWindow::defaultRenderPass() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow17defaultRenderPassEv', 'VkRenderPass')

  def depthStencilFormat(self) -> int:
    """
    Calls Qt's 'VkFormat QVulkanWindow::depthStencilFormat() const'.
    Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#depthStencilFormat

    Returns
    -------

    int
      The number of the VkFormat Qt gave back, as 129 for
      VK_FORMAT_D24_UNORM_S8_UINT, which Qt gives before the swap chain is
      made.
    """
    #  VkFormat QVulkanWindow::depthStencilFormat() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow18depthStencilFormatEv', 'VkFormat')

  def depthStencilImage(self) -> int:
    """
    Calls Qt's 'VkImage QVulkanWindow::depthStencilImage() const'. Written
    by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#depthStencilImage

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE.
    """
    #  VkImage QVulkanWindow::depthStencilImage() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow17depthStencilImageEv', 'VkImage')

  def depthStencilImageView(self) -> int:
    """
    Calls Qt's 'VkImageView QVulkanWindow::depthStencilImageView() const'.
    Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#depthStencilImageView

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE.
    """
    #  VkImageView QVulkanWindow::depthStencilImageView() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow21depthStencilImageViewEv', 'VkImageView')

  def device(self) -> int:
    """
    Calls Qt's 'VkDevice QVulkanWindow::device() const'. Written by hand,
    on its ritual; see '_takeVulkanCopy'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#device

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE.
    """
    #  VkDevice QVulkanWindow::device() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow6deviceEv', 'VkDevice')

  def graphicsCommandPool(self) -> int:
    """
    Calls Qt's 'VkCommandPool QVulkanWindow::graphicsCommandPool() const'.
    Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#graphicsCommandPool

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE.
    """
    #  VkCommandPool QVulkanWindow::graphicsCommandPool() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow19graphicsCommandPoolEv', 'VkCommandPool')

  def graphicsQueue(self) -> int:
    """
    Calls Qt's 'VkQueue QVulkanWindow::graphicsQueue() const'. Written by
    hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindow.html#graphicsQueue

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE.
    """
    #  VkQueue QVulkanWindow::graphicsQueue() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow13graphicsQueueEv', 'VkQueue')

  @overload(int)
  def msaaColorImage(self, idx: int) -> int:
    """
    Calls Qt's 'VkImage QVulkanWindow::msaaColorImage(int idx) const'.
    Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#msaaColorImage

    Parameters
    ----------

    idx : int
      Passed on as C++'s 'int'; see '_fitVulkanIndex'.

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE,
      which Qt gives without multisampling, and for an index out of range.
    """
    #  VkImage QVulkanWindow::msaaColorImage(int idx) const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow14msaaColorImageEi', 'VkImage',
        QVulkanWindow._fitVulkanIndex(idx))

  @overload(int)
  def msaaColorImageView(self, idx: int) -> int:
    """
    Calls Qt's 'VkImageView QVulkanWindow::msaaColorImageView(int idx)
    const'. Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#msaaColorImageView

    Parameters
    ----------

    idx : int
      Passed on as C++'s 'int'; see '_fitVulkanIndex'.

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE,
      which Qt gives without multisampling, and for an index out of range.
    """
    #  VkImageView QVulkanWindow::msaaColorImageView(int idx) const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow18msaaColorImageViewEi', 'VkImageView',
        QVulkanWindow._fitVulkanIndex(idx))

  def physicalDevice(self) -> int:
    """
    Calls Qt's 'VkPhysicalDevice QVulkanWindow::physicalDevice() const'.
    Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#physicalDevice

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE,
      which Qt gives, with a warning, before it has found the devices.
    """
    #  VkPhysicalDevice QVulkanWindow::physicalDevice() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow14physicalDeviceEv', 'VkPhysicalDevice')

  def sampleCountFlagBits(self) -> int:
    """
    Calls Qt's 'VkSampleCountFlagBits QVulkanWindow::sampleCountFlagBits()
    const'. Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#sampleCountFlagBits

    Returns
    -------

    int
      The number of the VkSampleCountFlagBits Qt gave back, as 1 for
      VK_SAMPLE_COUNT_1_BIT, which Qt gives until 'setSampleCount' asks
      for more.
    """
    #  VkSampleCountFlagBits QVulkanWindow::sampleCountFlagBits() const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow19sampleCountFlagBitsEv',
        'VkSampleCountFlagBits')

  @overload(object)
  def setEnabledFeaturesModifier(self, modifier: object) -> None:
    """
    Calls Qt's 'void QVulkanWindow::setEnabledFeaturesModifier(const
    EnabledFeaturesModifier &modifier)', or Qt's 'void
    QVulkanWindow::setEnabledFeaturesModifier(EnabledFeatures2Modifier
    modifier)', with any function of Python: 'setEnabledFeaturesModifier(
    lambda features: ...)'. Written by hand, on the hand rituals
    'ritual_cute_vulkan_window_set_features_modifier' and
    '..._set_features2_modifier'; see '_holdVulkanModifier'.

    C++ tells the two forms by the type the function takes, and Python by
    the hint of its parameter: a function whose parameter is hinted
    'VkPhysicalDeviceFeatures2' (the text, or a class of that name) is an
    EnabledFeatures2Modifier; any other function, one with no hint as a
    lambda among them, is an EnabledFeaturesModifier. Qt keeps one of each
    and calls the EnabledFeatures2Modifier when it has both.

    Qt calls the function once, as it creates the logical device, with
    the struct of the form, VkPhysicalDeviceFeatures or
    VkPhysicalDeviceFeatures2, as Qt's own words say it is set: its bytes
    as a 'memoryview' that the function may write, as
    'features.cast("I")[n] = 1' for the n-th VkBool32 of Vulkan's struct.
    What the function wrote is what Qt hands Vulkan, when it returns. The
    view is of a copy: it changes nothing for Qt after the call. A
    'pNext' the function writes into a VkPhysicalDeviceFeatures2 has to
    stand at memory the program keeps, as in C++. What the function
    raises is raised where Python was, by 'Rituals.keepException', and Qt
    then gets the struct as it was.

    Qt keeps the function until the next modifier of the same form, or
    until it removes the window, and Python holds it exactly as long.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#setEnabledFeaturesModifier

    Parameters
    ----------

    modifier : Callable
      Called with the one 'memoryview'; what it gives is not read.

    Raises
    ------

    TypeException
      'modifier' cannot be called, None among it: C++ cannot tell which
      of the two forms an empty function is for.

    TypeError
      'modifier' cannot be called with one argument, which the C++
      compiler refuses too. Nothing reaches Qt then.
    """
    #  void QVulkanWindow::setEnabledFeaturesModifier(const
    #      EnabledFeaturesModifier &modifier)
    #  void QVulkanWindow::setEnabledFeaturesModifier(
    #      EnabledFeatures2Modifier modifier)
    import inspect
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    if modifier is None or not callable(modifier):
      raise TypeException('modifier', modifier, Callable)
    form = 'VkPhysicalDeviceFeatures'
    try:
      signature = inspect.signature(modifier)
    except (TypeError, ValueError):
      #  A function Python cannot read the parameters of is taken, as an
      #  EnabledFeaturesModifier.
      signature = None
    if signature is not None:
      try:
        bound = signature.bind(None)
      except TypeError as typeError:
        infoSpec = """Qt calls a modifier of the features with one
        argument, the struct of the features, and %r cannot be called so:
        %s."""
        info = infoSpec % (modifier, typeError)
        raise TypeError(' '.join(info.split())) from typeError
      hint = signature.parameters[next(iter(bound.arguments))].annotation
      if not isinstance(hint, str):
        hint = getattr(hint, '__name__', '')
      if hint.strip().strip('\'"') == 'VkPhysicalDeviceFeatures2':
        form = 'VkPhysicalDeviceFeatures2'
    ritual = 'ritual_cute_vulkan_window_set_features_modifier'
    if form == 'VkPhysicalDeviceFeatures2':
      ritual = 'ritual_cute_vulkan_window_set_features2_modifier'
    self._holdVulkanModifier(ritual, modifier, form)

  @overload(object)
  def setPreferredColorFormats(self, formats: object) -> None:
    """
    Calls Qt's 'void QVulkanWindow::setPreferredColorFormats(const
    QList<VkFormat> &formats)', with any iterable of the numbers of the
    formats, the first the one preferred most:
    'setPreferredColorFormats([44, 50])'. Written by hand, on the hand
    ritual 'ritual_cute_vulkan_window_set_preferred_color_formats', which
    makes Qt's list of them.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#setPreferredColorFormats

    Parameters
    ----------

    formats : Iterable[int]
      Each element the number of a VkFormat, a whole number that fits
      C's 'int', as Vulkan's enums do on every system. Empty, Qt uses the
      format the surface prefers.

    Raises
    ------

    TypeError
      'formats' is no iterable, or an element is no whole number, a bool
      or a float among them. Nothing reaches Qt then.

    OverflowError
      An element does not fit C's 'int'. Nothing reaches Qt then.
    """
    #  void QVulkanWindow::setPreferredColorFormats(const QList<VkFormat>
    #      &formats)
    import ctypes
    try:
      given = list(formats)
    except TypeError as typeError:
      infoSpec = """Qt's 'setPreferredColorFormats' takes the numbers of
      VkFormat, and %r gives none: %s."""
      info = infoSpec % (formats, typeError)
      raise TypeError(' '.join(info.split())) from typeError
    for element in given:
      if isinstance(element, bool) or not isinstance(element, int):
        infoSpec = """Qt's 'setPreferredColorFormats' takes the numbers
        of VkFormat, whole numbers, and not %r."""
        raise TypeError(' '.join((infoSpec % (element,)).split()))
      if not -2 ** 31 <= element < 2 ** 31:
        infoSpec = """A VkFormat is a number of C's 'int', from -2**31 to
        2**31 - 1, and %d is not."""
        raise OverflowError(' '.join((infoSpec % element).split()))
    row = (ctypes.c_int * len(given))(*given)
    self.uglySide.call(
        'ritual_cute_vulkan_window_set_preferred_color_formats',
        ctypes.addressof(row) if given else None, len(given),
    )

  @overload(object)
  def setQueueCreateInfoModifier(self, modifier: object) -> None:
    """
    Calls Qt's 'void QVulkanWindow::setQueueCreateInfoModifier(const
    QueueCreateInfoModifier &modifier)', with any function of Python, or
    None for Qt's empty function, which takes the modifier away:
    'setQueueCreateInfoModifier(modify)'. Written by hand, on the hand
    ritual 'ritual_cute_vulkan_window_set_queue_create_info_modifier'; see
    '_holdVulkanModifier'.

    Qt calls the function once, as it creates the logical device, with
    what C++ hands it, in its order: the queue families of the physical
    device, a list of one VkQueueFamilyProperties for each, as the bytes
    of a copy in a 'memoryview'; their count, an int; and the queues Qt is
    to create, a list of one VkDeviceQueueCreateInfo for each, as the
    bytes of a copy in a 'memoryview' the function may write. The
    function changes that list as C++ changes Qt's: an element written,
    added or taken away; an element added is anything holding the bytes
    of one VkDeviceQueueCreateInfo (bytes, a bytearray, a 'memoryview', a
    'ctypes' struct). When it returns, Qt's list is made of that list. A
    'pQueuePriorities' an added element points to has to stand at memory
    the program keeps until Qt has created the device, as in C++. What
    the function raises is raised where Python was, by
    'Rituals.keepException', and so is 'TypeError' for an element that
    holds no bytes and 'ValueError' for one of another size; Qt's list
    then stays as it was.

    Qt keeps the function until the next modifier, or until it removes
    the window, and Python holds it exactly as long.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#setQueueCreateInfoModifier

    Parameters
    ----------

    modifier : Optional[Callable]
      Called with the three arguments; what it gives is not read.

    Raises
    ------

    TypeException
      'modifier' cannot be called.

    TypeError
      'modifier' cannot be called with three arguments, which the C++
      compiler refuses too. Nothing reaches Qt then.
    """
    #  void QVulkanWindow::setQueueCreateInfoModifier(const
    #      QueueCreateInfoModifier &modifier)
    import inspect
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    if modifier is None:
      self.uglySide.call(
          'ritual_cute_vulkan_window_set_queue_create_info_modifier',
          None, None, None,
      )
      return
    if not callable(modifier):
      raise TypeException('modifier', modifier, Callable)
    try:
      signature = inspect.signature(modifier)
    except (TypeError, ValueError):
      #  A function Python cannot read the parameters of is taken.
      signature = None
    if signature is not None:
      try:
        signature.bind(None, 0, None)
      except TypeError as typeError:
        infoSpec = """Qt calls a modifier of the queues with three
        arguments, the queue families, their count and the queues to
        create, and %r cannot be called so: %s."""
        info = infoSpec % (modifier, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    self._holdVulkanModifier(
        'ritual_cute_vulkan_window_set_queue_create_info_modifier',
        modifier, 'VkQueueFamilyProperties', 'VkDeviceQueueCreateInfo')

  def supportedDeviceExtensions(self) -> list:
    """
    Calls Qt's 'QVulkanInfoVector<QVulkanExtension>
    QVulkanWindow::supportedDeviceExtensions()'. Written by hand: the list
    Qt gives is read into a list of Python, by the hand rituals
    'ritual_cute_vulkan_window_extension_count' and '..._extension_at'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#supportedDeviceExtensions

    Returns
    -------

    list
      A new cute QVulkanExtension for each extension, around a copy
      Python owns, in Qt's order. Empty where Qt finds no physical device,
      which Qt says in a warning.
    """
    #  QVulkanInfoVector<QVulkanExtension>
    #      QVulkanWindow::supportedDeviceExtensions()
    from . import QVulkanExtension
    self._needInstance()
    address = self.uglySide.call(
        'ritual_ZN13QVulkanWindow25supportedDeviceExtensionsEv',
    )
    try:
      count = Rituals.callFrom(
          'QtGui', 'ritual_cute_vulkan_window_extension_count', address)
      return [
          QVulkanExtension._cuteOwning(Rituals.callFrom(
              'QtGui', 'ritual_cute_vulkan_window_extension_at', address,
              index))
          for index in range(count)
      ]
    finally:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QVulkanWindow__QVulkanInfoVector_QVulkanExtension',
          address)

  @overload(int)
  def swapChainImage(self, idx: int) -> int:
    """
    Calls Qt's 'VkImage QVulkanWindow::swapChainImage(int idx) const'.
    Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#swapChainImage

    Parameters
    ----------

    idx : int
      Passed on as C++'s 'int'; see '_fitVulkanIndex'.

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE,
      which Qt gives for an index out of range.
    """
    #  VkImage QVulkanWindow::swapChainImage(int idx) const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow14swapChainImageEi', 'VkImage',
        QVulkanWindow._fitVulkanIndex(idx))

  @overload(int)
  def swapChainImageView(self, idx: int) -> int:
    """
    Calls Qt's 'VkImageView QVulkanWindow::swapChainImageView(int idx)
    const'. Written by hand, on its ritual; see '_takeVulkanCopy'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindow.html#swapChainImageView

    Parameters
    ----------

    idx : int
      Passed on as C++'s 'int'; see '_fitVulkanIndex'.

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE,
      which Qt gives for an index out of range.
    """
    #  VkImageView QVulkanWindow::swapChainImageView(int idx) const
    return self._takeVulkanCopy(
        'ritual_ZNK13QVulkanWindow18swapChainImageViewEi', 'VkImageView',
        QVulkanWindow._fitVulkanIndex(idx))
