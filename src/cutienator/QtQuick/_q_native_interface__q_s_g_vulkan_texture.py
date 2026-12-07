"""
QNativeInterface::QSGVulkanTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgtexture_platform.h, Qt 6.12.0. Changes made here are lost,
#  save 'fromNative', 'nativeImage', 'nativeImageLayout', written by hand
#  on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QSGVulkanTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeInterface::QSGVulkanTexture: a plain Python
  object standing in front of one C++ QNativeInterface::QSGVulkanTexture.

  What exists
  -----------

  Every function of Qt's QNativeInterface::QSGVulkanTexture that has a
  ritual and that Python can call so far, 3 names in all: 'nativeImage',
  'nativeImageLayout', 'fromNative', each written by hand. None can be made
  from Python: one comes out of a function of another class that gives one
  back, as 'QSGTexture.nativeInterface(QNativeInterface.QSGVulkanTexture)'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeInterface::QSGVulkanTexture::~QSGVulkanTexture()': the
    destructor: Python never removes a C++
    QNativeInterface::QSGVulkanTexture.

  What has no ritual
  ------------------

  5 of the 9 functions Qt declares: 4 forbidden; 1 the class is abstract, so
  C++ cannot make one, and the Cute++ class does not fill in every function
  it leaves open.

  What to expect
  --------------

  - The C++ QNativeInterface::QSGVulkanTexture is created at the first use,
    not by 'QNativeInterface::QSGVulkanTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNativeInterface::QSGVulkanTexture.
  - 'nativeImage', 'nativeImageLayout' and 'fromNative' are written by
    hand, on their rituals: a handle of Vulkan (VkImage) is its whole
    number, 0 for VK_NULL_HANDLE, and an enum of Vulkan (VkImageLayout) is
    its number, given back as an int and taken as one;
    'QNativeInterface.QSGVulkanTexture.fromNative(image, layout, window,
    size)' or with the options last. A number too large for the C++ type
    raises 'OverflowError'.
  - Each name of Qt's QNativeInterface::QSGVulkanTexture that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QNativeInterface::QSGVulkanTexture, each a
  #  class in here as in C++.

  class TypeInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QNativeInterface::QSGVulkanTexture::TypeInfo: a
    plain Python object standing in front of one C++
    QNativeInterface::QSGVulkanTexture::TypeInfo.

    C++ hands a QNativeInterface::QSGVulkanTexture::TypeInfo around as a
    copy, so every C++ QNativeInterface::QSGVulkanTexture::TypeInfo behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QNativeInterface::QSGVulkanTexture::TypeInfo yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QNativeInterface::QSGVulkanTexture::TypeInfo::~TypeInfo()': the
      destructor: Python removes its C++
      QNativeInterface::QSGVulkanTexture::TypeInfo by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QNativeInterface::QSGVulkanTexture::TypeInfo is created at the
      first use, not by 'QNativeInterface::QSGVulkanTexture::TypeInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QNativeInterface::QSGVulkanTexture::TypeInfo back
      gives a copy the ritual made for Python, in a new cute
      QNativeInterface::QSGVulkanTexture::TypeInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeInterface::QSGVulkanTexture::TypeInfo'

    #  Qt's '~QNativeInterface::QSGVulkanTexture::TypeInfo()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QNativeInterface::QSGVulkanTexture::TypeInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QNativeInterface16QSGVulkanTexture8TypeInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TypeInfo:
      """
      Gives a new QNativeInterface::QSGVulkanTexture::TypeInfo made by Qt's
      copy constructor: a C++ QNativeInterface::QSGVulkanTexture::TypeInfo of
      its own, which Python owns, holding what this one holds.
      """
      return QSGVulkanTexture.TypeInfo(self)

    def __deepcopy__(self, memo: dict) -> TypeInfo:
      """As '__copy__': C++ copies a QNativeInterface::QSGVulkanTexture::TypeInfo whole."""
      return QSGVulkanTexture.TypeInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::QSGVulkanTexture::TypeInfo::TypeInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qsgvulkantexture-typeinfo.html
      """
      #  QNativeInterface::QSGVulkanTexture::TypeInfo::TypeInfo()
      self._noteCreation(QSGVulkanTexture.TypeInfo, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QNativeInterface16QSGVulkanTexture8TypeInfoC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGVulkanTexture.TypeInfo) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::QSGVulkanTexture::TypeInfo::TypeInfo(const
      QNativeInterface::QSGVulkanTexture::TypeInfo &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qsgvulkantexture-typeinfo.html

      Parameters
      ----------

      other : QSGVulkanTexture.TypeInfo
        Passed on as a value: Qt reads the C++
        QNativeInterface::QSGVulkanTexture::TypeInfo, which stays Python's
        own.
      """
      #  QNativeInterface::QSGVulkanTexture::TypeInfo::TypeInfo(const
      #      QNativeInterface::QSGVulkanTexture::TypeInfo &other)
      self._noteCreation(QSGVulkanTexture.TypeInfo, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QNativeInterface16QSGVulkanTexture8TypeInfoC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeInterface::QSGVulkanTexture'

  #  The functions Qt calls itself that QNativeInterface::QSGVulkanTexture is
  #  the first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'nativeImage': (
          'VkImage QNativeInterface::QSGVulkanTexture::nativeImage() const',
      ),
      'nativeImageLayout': (
          'VkImageLayout '
          'QNativeInterface::QSGVulkanTexture::nativeImageLayout() const',
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QNativeInterface::QSGVulkanTexture::QSGVulkanTexture()': the class
    is abstract, so C++ cannot make one, and the Cute++ class does not fill
    in every function it leaves open.
    """
    raise NotImplementedError(
        "'QNativeInterface.QSGVulkanTexture.__init__' has no cute function "
        "yet. Qt's "
        "'QNativeInterface::QSGVulkanTexture::QSGVulkanTexture()': the "
        "class is abstract, so C++ cannot make one, and the Cute++ class "
        "does not fill in every function it leaves open.")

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

  @staticmethod
  @overload(int, int, object, object, object)
  def fromNative(
      image: int,
      layout: int,
      window: QQuickWindow,
      size: QSize,
      options: QQuickWindow.CreateTextureOptions,
  ) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QNativeInterface::QSGVulkanTexture::fromNative(
    VkImage image, VkImageLayout layout, QQuickWindow *window, const QSize
    &size, QQuickWindow::CreateTextureOptions options)'. Written by hand,
    on its ritual: the handle crosses as the address C++ holds it in, the
    layout as the address of a number of C's 'int' made for the call.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qsgvulkantexture.html#fromNative

    Parameters
    ----------

    image : int
      The whole number of the handle of the VkImage, 0 for VK_NULL_HANDLE.
      Qt wraps the image and never owns it.

    layout : int
      The number of the VkImageLayout the image is in now, as 5 for
      VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL.

    window : QQuickWindow
      Passed on as the address of its C++ object. None is refused: Qt
      reads the window without looking whether there is one.

    size : QSize
      The size in pixels. Passed on as a value: Qt reads the C++ QSize,
      which stays Python's own.

    options : QQuickWindow.CreateTextureOptions
      Passed on as its number. May be left out, as in Qt: it is then
      'QQuickWindow.CreateTextureOptions()'.

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for the texture Qt made. As Qt says, the
      caller deletes it ('deleteLater'): Python never removes it. None
      when the scene graph of the window is not made yet, as Qt gives.

    Raises
    ------

    TypeError
      'window' is no QQuickWindow, 'size' no QSize or 'options' no
      'QQuickWindow.CreateTextureOptions'.

    OverflowError
      'image' is below 0 or above 2**64 - 1, the 64 bits of a handle of
      Vulkan, or 'layout' does not fit C's 'int', as a VkImageLayout is.
    """
    #  QSGTexture *QNativeInterface::QSGVulkanTexture::fromNative(VkImage
    #      image, VkImageLayout layout, QQuickWindow *window, const QSize
    #      &size, QQuickWindow::CreateTextureOptions options)
    import ctypes
    from worktoy.waitaminute import TypeException
    from ..QtCore import QSize
    from . import QQuickWindow, QSGTexture
    if not isinstance(window, QQuickWindow):
      raise TypeException('window', window, QQuickWindow)
    if not isinstance(size, QSize):
      raise TypeException('size', size, QSize)
    flags = QQuickWindow.CreateTextureOptions
    if not isinstance(options, flags):
      raise TypeException('options', options, flags)
    if not 0 <= image < 2 ** 64:
      infoSpec = """A handle of Vulkan has 64 bits without a sign, from 0
      to 2**64 - 1, and %d is not one."""
      raise OverflowError(' '.join((infoSpec % image).split()))
    if not -2 ** 31 <= layout < 2 ** 31:
      infoSpec = """A VkImageLayout is a number of C's 'int', from -2**31
      to 2**31 - 1, and %d is not."""
      raise OverflowError(' '.join((infoSpec % layout).split()))
    #  The ritual takes the VkImageLayout by its address, and reads it
    #  while 'heldLayout' is here.
    heldLayout = ctypes.c_int32(layout)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN16QNativeInterface16QSGVulkanTexture10fromNativeEP9VkIm'
        'age_T13VkImageLayoutP12QQuickWindowRK5QSize6QFlagsINS4_19CreateT'
        'extureOptionEE',
        image, ctypes.addressof(heldLayout), CuteMixin._addressOf(window),
        CuteMixin._valueOf(size), options.value,
    )
    return QSGTexture._cuteAt(address)

  @staticmethod
  @overload(int, int, object, object)
  def fromNative(
      image: int,
      layout: int,
      window: QQuickWindow,
      size: QSize,
  ) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QNativeInterface::QSGVulkanTexture::fromNative(
    VkImage image, VkImageLayout layout, QQuickWindow *window, const QSize
    &size, QQuickWindow::CreateTextureOptions options)' with the options
    left out, which Qt fills in as 'QQuickWindow.CreateTextureOptions()'.
    Written by hand; see the form taking 'options'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qsgvulkantexture.html#fromNative
    """
    from . import QQuickWindow
    return QSGVulkanTexture.fromNative(
        image, layout, window, size, QQuickWindow.CreateTextureOptions())

  def nativeImage(self) -> int:
    """
    Calls Qt's 'VkImage QNativeInterface::QSGVulkanTexture::nativeImage()
    const'. Written by hand, on its ritual, which gives a copy of the
    handle made on the heap for Python: read as its 64 bits, the size of a
    handle of Vulkan on every system, and removed by the ritual of its
    type.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qsgvulkantexture.html#nativeImage

    Returns
    -------

    int
      The whole number of the handle Qt gave back, 0 for VK_NULL_HANDLE,
      which Qt gives while the texture has no image.
    """
    #  VkImage QNativeInterface::QSGVulkanTexture::nativeImage() const
    import ctypes
    address = self.uglySide.call(
        'ritual_ZNK16QNativeInterface16QSGVulkanTexture11nativeImageEv')
    try:
      return ctypes.c_uint64.from_address(address).value
    finally:
      Rituals.callFrom(
          'QtQuick',
          'ritual_drop_QNativeInterface_QSGVulkanTexture__VkImage',
          address,
      )

  def nativeImageLayout(self) -> int:
    """
    Calls Qt's 'VkImageLayout
    QNativeInterface::QSGVulkanTexture::nativeImageLayout() const'.
    Written by hand, on its ritual, which gives a copy of the enum made on
    the heap for Python: read as a number of C's 'int', the size of an
    enum of Vulkan on every system, and removed by the ritual of its type.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qsgvulkantexture.html

    Returns
    -------

    int
      The number of the VkImageLayout Qt gave back, 0 for
      VK_IMAGE_LAYOUT_UNDEFINED, which Qt gives while the texture has no
      image.
    """
    #  VkImageLayout
    #      QNativeInterface::QSGVulkanTexture::nativeImageLayout() const
    import ctypes
    address = self.uglySide.call(
        'ritual_ZNK16QNativeInterface16QSGVulkanTexture17nativeImageLayou'
        'tEv')
    try:
      return ctypes.c_int32.from_address(address).value
    finally:
      Rituals.callFrom(
          'QtQuick',
          'ritual_drop_QNativeInterface_QSGVulkanTexture__VkImageLayout',
          address,
      )
