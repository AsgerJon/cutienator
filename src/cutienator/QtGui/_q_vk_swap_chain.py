"""
QVkSwapChain binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVkSwapChain to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QSet
from . import QRhiSwapChain

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSize
  from . import QRhiCommandBuffer, QRhiRenderPassDescriptor, QRhiRenderTarget
  from . import QRhiSwapChainHdrInfo

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVkSwapChain(QRhiSwapChain):
  """
  The cute side of Qt's QVkSwapChain: a plain Python object standing in front
  of one C++ QVkSwapChain.

  It is built on the cute 'QRhiSwapChain', as Qt's QVkSwapChain is built on
  Qt's QRhiSwapChain, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QVkSwapChain that has a ritual and that Python can
  call so far, 8 names in all: 'destroy', 'currentFrameCommandBuffer',
  'currentFrameRenderTarget', 'surfacePixelSize', 'isFormatSupported',
  'hdrInfo', 'newCompatibleRenderPassDescriptor', 'createOrResize'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QVkSwapChain that Python can read
  are attributes, 13 in all: 'window', 'pixelSize', 'supportsReadback',
  'stereo', 'sc', 'bufferCount', 'surface', 'lastConnectedSurface', 'ds',
  'msaaImageMem', 'shadingRateMapView', 'currentImageIndex', 'frameCount';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVkSwapChain::~QVkSwapChain()': the destructor: Python never
    removes a C++ QVkSwapChain.
  - Qt's 'writes the data member VkSwapchainKHR QVkSwapChain::sc': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkSurfaceKHR QVkSwapChain::surface': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkSurfaceKHR
    QVkSwapChain::lastConnectedSurface': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member VkDeviceMemory QVkSwapChain::msaaImageMem':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkImageView
    QVkSwapChain::shadingRateMapView': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 leans on 'QRhiVulkan.

  What to expect
  --------------

  - The C++ QVkSwapChain is created at the first use, not by
    'QVkSwapChain(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVkSwapChain.
  - Each name of Qt's QVkSwapChain that has no cute function yet, '__init__',
    'ensureSurface', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QVkSwapChain, each a class in here as in
  #  C++.

  class FrameResources(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkSwapChain::FrameResources: a plain Python object
    standing in front of one C++ QVkSwapChain::FrameResources.

    C++ hands a QVkSwapChain::FrameResources around as a copy, so every C++
    QVkSwapChain::FrameResources behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QVkSwapChain::FrameResources yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QVkSwapChain::FrameResources that Python can read are attributes, 7 in
    all: 'imageSem', 'imageAcquired', 'imageSemWaitable', 'cmdFence',
    'cmdFenceWaitable', 'cmdBuf', 'timestampQueryIndex'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVkSwapChain::FrameResources::~FrameResources()': the destructor:
      Python removes its C++ QVkSwapChain::FrameResources by it, and has no
      other use for it.
    - Qt's 'writes the data member VkSemaphore
      QVkSwapChain::FrameResources::imageSem': a data member of a type Python
      has no way to hand over yet.
    - Qt's 'writes the data member VkFence
      QVkSwapChain::FrameResources::cmdFence': a data member of a type Python
      has no way to hand over yet.
    - Qt's 'writes the data member VkCommandBuffer
      QVkSwapChain::FrameResources::cmdBuf': a data member of a type Python
      has no way to hand over yet.

    What to expect
    --------------

    - The C++ QVkSwapChain::FrameResources is created at the first use, not
      by 'QVkSwapChain::FrameResources(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkSwapChain::FrameResources back gives a copy the
      ritual made for Python, in a new cute QVkSwapChain::FrameResources.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkSwapChain::FrameResources'

    #  Qt's '~QVkSwapChain::FrameResources()'. Naming it makes this a value
    #  class: Python owns every C++ QVkSwapChain::FrameResources behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QVkSwapChain14FrameResourcesD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVkSwapChain::FrameResources, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    imageSem = Field()
    imageAcquired = Field()
    imageSemWaitable = Field()
    cmdFence = Field()
    cmdFenceWaitable = Field()
    cmdBuf = Field()
    timestampQueryIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @imageSem.GET
    def _getImageSem(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkSemaphore
      QVkSwapChain::FrameResources::imageSem'.
      """
      #  reads the data member VkSemaphore
      #      QVkSwapChain::FrameResources::imageSem
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14FrameResources8imageSem',
      )

    @imageAcquired.GET
    def _getImageAcquired(self) -> bool:
      """
      Reads Qt's data member 'bool
      QVkSwapChain::FrameResources::imageAcquired'.
      """
      #  reads the data member bool
      #      QVkSwapChain::FrameResources::imageAcquired
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14FrameResources13imageAcquired',
      )

    @imageSemWaitable.GET
    def _getImageSemWaitable(self) -> bool:
      """
      Reads Qt's data member 'bool
      QVkSwapChain::FrameResources::imageSemWaitable'.
      """
      #  reads the data member bool
      #      QVkSwapChain::FrameResources::imageSemWaitable
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14FrameResources16imageSemWaitable',
      )

    @cmdFence.GET
    def _getCmdFence(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkFence
      QVkSwapChain::FrameResources::cmdFence'.
      """
      #  reads the data member VkFence QVkSwapChain::FrameResources::cmdFence
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14FrameResources8cmdFence',
      )

    @cmdFenceWaitable.GET
    def _getCmdFenceWaitable(self) -> bool:
      """
      Reads Qt's data member 'bool
      QVkSwapChain::FrameResources::cmdFenceWaitable'.
      """
      #  reads the data member bool
      #      QVkSwapChain::FrameResources::cmdFenceWaitable
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14FrameResources16cmdFenceWaitable',
      )

    @cmdBuf.GET
    def _getCmdBuf(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkCommandBuffer
      QVkSwapChain::FrameResources::cmdBuf'.
      """
      #  reads the data member VkCommandBuffer
      #      QVkSwapChain::FrameResources::cmdBuf
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14FrameResources6cmdBuf',
      )

    @timestampQueryIndex.GET
    def _getTimestampQueryIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QVkSwapChain::FrameResources::timestampQueryIndex'.
      """
      #  reads the data member int
      #      QVkSwapChain::FrameResources::timestampQueryIndex
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14FrameResources19timestampQueryIndex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @imageAcquired.SET
    def _setImageAcquired(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QVkSwapChain::FrameResources::imageAcquired'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('imageAcquired', value, bool)
      #  writes the data member bool
      #      QVkSwapChain::FrameResources::imageAcquired
      self.uglySide.call(
          'ritual_set_12QVkSwapChain14FrameResources13imageAcquired', value,
      )

    @imageSemWaitable.SET
    def _setImageSemWaitable(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QVkSwapChain::FrameResources::imageSemWaitable'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('imageSemWaitable', value, bool)
      #  writes the data member bool
      #      QVkSwapChain::FrameResources::imageSemWaitable
      self.uglySide.call(
          'ritual_set_12QVkSwapChain14FrameResources16imageSemWaitable',
          value,
      )

    @cmdFenceWaitable.SET
    def _setCmdFenceWaitable(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QVkSwapChain::FrameResources::cmdFenceWaitable'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('cmdFenceWaitable', value, bool)
      #  writes the data member bool
      #      QVkSwapChain::FrameResources::cmdFenceWaitable
      self.uglySide.call(
          'ritual_set_12QVkSwapChain14FrameResources16cmdFenceWaitable',
          value,
      )

    @timestampQueryIndex.SET
    def _setTimestampQueryIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QVkSwapChain::FrameResources::timestampQueryIndex'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timestampQueryIndex', value, int)
      #  writes the data member int
      #      QVkSwapChain::FrameResources::timestampQueryIndex
      self.uglySide.call(
          'ritual_set_12QVkSwapChain14FrameResources19timestampQueryIndex',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FrameResources:
      """
      Gives a new QVkSwapChain::FrameResources made by Qt's copy constructor:
      a C++ QVkSwapChain::FrameResources of its own, which Python owns,
      holding what this one holds.
      """
      return QVkSwapChain.FrameResources(self)

    def __deepcopy__(self, memo: dict) -> FrameResources:
      """As '__copy__': C++ copies a QVkSwapChain::FrameResources whole."""
      return QVkSwapChain.FrameResources(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVkSwapChain::FrameResources::FrameResources()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkswapchain-frameresources.html#FrameResources
      """
      #  QVkSwapChain::FrameResources::FrameResources()
      self._noteCreation(
          QVkSwapChain.FrameResources, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN12QVkSwapChain14FrameResourcesC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QVkSwapChain.FrameResources) -> None:
      """
      Notes what was given, for Qt's
      'QVkSwapChain::FrameResources::FrameResources(const
      QVkSwapChain::FrameResources &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkswapchain-frameresources.html#FrameResources

      Parameters
      ----------

      other : QVkSwapChain.FrameResources
        Passed on as a value: Qt reads the C++ QVkSwapChain::FrameResources,
        which stays Python's own.
      """
      #  QVkSwapChain::FrameResources::FrameResources(const
      #      QVkSwapChain::FrameResources &other)
      self._noteCreation(
          QVkSwapChain.FrameResources, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN12QVkSwapChain14FrameResourcesC1ERKS0_',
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

  class ImageResources(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkSwapChain::ImageResources: a plain Python object
    standing in front of one C++ QVkSwapChain::ImageResources.

    C++ hands a QVkSwapChain::ImageResources around as a copy, so every C++
    QVkSwapChain::ImageResources behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QVkSwapChain::ImageResources yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QVkSwapChain::ImageResources that Python can read are attributes, 7 in
    all: 'image', 'imageView', 'fb', 'msaaImage', 'msaaImageView', 'drawSem',
    'lastUse'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVkSwapChain::ImageResources::~ImageResources()': the destructor:
      Python removes its C++ QVkSwapChain::ImageResources by it, and has no
      other use for it.
    - Qt's 'writes the data member VkImage
      QVkSwapChain::ImageResources::image': a data member of a type Python
      has no way to hand over yet.
    - Qt's 'writes the data member VkImageView
      QVkSwapChain::ImageResources::imageView': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member VkFramebuffer
      QVkSwapChain::ImageResources::fb': a data member of a type Python has
      no way to hand over yet.
    - Qt's 'writes the data member VkImage
      QVkSwapChain::ImageResources::msaaImage': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member VkImageView
      QVkSwapChain::ImageResources::msaaImageView': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member VkSemaphore
      QVkSwapChain::ImageResources::drawSem': a data member of a type Python
      has no way to hand over yet.

    What to expect
    --------------

    - The C++ QVkSwapChain::ImageResources is created at the first use, not
      by 'QVkSwapChain::ImageResources(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkSwapChain::ImageResources back gives a copy the
      ritual made for Python, in a new cute QVkSwapChain::ImageResources.
    """

    #  The enums Qt writes inside QVkSwapChain::ImageResources, each a class
    #  in here as in C++, and the names Qt has for the combinations of its
    #  flags enums.

    class LastUse(CuteNum):
      """
      The enum 'QVkSwapChain::ImageResources::LastUse' of Qt, with the 3
      names Qt gives in it.
      """

      ScImageUseNone = Kee[int](0)
      ScImageUseRender = Kee[int](1)
      ScImageUseTransferSource = Kee[int](2)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkSwapChain::ImageResources'

    #  Qt's '~QVkSwapChain::ImageResources()'. Naming it makes this a value
    #  class: Python owns every C++ QVkSwapChain::ImageResources behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QVkSwapChain14ImageResourcesD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVkSwapChain::ImageResources, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    image = Field()
    imageView = Field()
    fb = Field()
    msaaImage = Field()
    msaaImageView = Field()
    drawSem = Field()
    lastUse = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @image.GET
    def _getImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkImage QVkSwapChain::ImageResources::image'.
      """
      #  reads the data member VkImage QVkSwapChain::ImageResources::image
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14ImageResources5image',
      )

    @imageView.GET
    def _getImageView(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkImageView
      QVkSwapChain::ImageResources::imageView'.
      """
      #  reads the data member VkImageView
      #      QVkSwapChain::ImageResources::imageView
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14ImageResources9imageView',
      )

    @fb.GET
    def _getFb(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkFramebuffer
      QVkSwapChain::ImageResources::fb'.
      """
      #  reads the data member VkFramebuffer QVkSwapChain::ImageResources::fb
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14ImageResources2fb',
      )

    @msaaImage.GET
    def _getMsaaImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkImage
      QVkSwapChain::ImageResources::msaaImage'.
      """
      #  reads the data member VkImage
      #      QVkSwapChain::ImageResources::msaaImage
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14ImageResources9msaaImage',
      )

    @msaaImageView.GET
    def _getMsaaImageView(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkImageView
      QVkSwapChain::ImageResources::msaaImageView'.
      """
      #  reads the data member VkImageView
      #      QVkSwapChain::ImageResources::msaaImageView
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14ImageResources13msaaImageView',
      )

    @drawSem.GET
    def _getDrawSem(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkSemaphore
      QVkSwapChain::ImageResources::drawSem'.
      """
      #  reads the data member VkSemaphore
      #      QVkSwapChain::ImageResources::drawSem
      return self.uglySide.call(
          'ritual_get_12QVkSwapChain14ImageResources7drawSem',
      )

    @lastUse.GET
    def _getLastUse(self) -> LastUse:
      """
      Reads Qt's data member 'QVkSwapChain::ImageResources::LastUse
      QVkSwapChain::ImageResources::lastUse'.
      """
      #  reads the data member LastUse QVkSwapChain::ImageResources::lastUse
      return QVkSwapChain.ImageResources.LastUse(self.uglySide.call(
          'ritual_get_12QVkSwapChain14ImageResources7lastUse',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @lastUse.SET
    def _setLastUse(self, value: LastUse) -> None:
      """
      Writes Qt's data member 'QVkSwapChain::ImageResources::LastUse
      QVkSwapChain::ImageResources::lastUse'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QVkSwapChain.ImageResources.LastUse):
        raise TypeException(
            'lastUse', value, QVkSwapChain.ImageResources.LastUse)
      #  writes the data member LastUse QVkSwapChain::ImageResources::lastUse
      self.uglySide.call(
          'ritual_set_12QVkSwapChain14ImageResources7lastUse', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ImageResources:
      """
      Gives a new QVkSwapChain::ImageResources made by Qt's copy constructor:
      a C++ QVkSwapChain::ImageResources of its own, which Python owns,
      holding what this one holds.
      """
      return QVkSwapChain.ImageResources(self)

    def __deepcopy__(self, memo: dict) -> ImageResources:
      """As '__copy__': C++ copies a QVkSwapChain::ImageResources whole."""
      return QVkSwapChain.ImageResources(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVkSwapChain::ImageResources::ImageResources()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkswapchain-imageresources.html#ImageResources
      """
      #  QVkSwapChain::ImageResources::ImageResources()
      self._noteCreation(
          QVkSwapChain.ImageResources, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN12QVkSwapChain14ImageResourcesC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QVkSwapChain.ImageResources) -> None:
      """
      Notes what was given, for Qt's
      'QVkSwapChain::ImageResources::ImageResources(const
      QVkSwapChain::ImageResources &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkswapchain-imageresources.html#ImageResources

      Parameters
      ----------

      other : QVkSwapChain.ImageResources
        Passed on as a value: Qt reads the C++ QVkSwapChain::ImageResources,
        which stays Python's own.
      """
      #  QVkSwapChain::ImageResources::ImageResources(const
      #      QVkSwapChain::ImageResources &other)
      self._noteCreation(
          QVkSwapChain.ImageResources, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN12QVkSwapChain14ImageResourcesC1ERKS0_',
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
  __qt_class__ = 'QVkSwapChain'

  #  A C++ QVkSwapChain Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVkSwapChain'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVkSwapChain, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  window = Field()
  pixelSize = Field()
  supportsReadback = Field()
  stereo = Field()
  sc = Field()
  bufferCount = Field()
  surface = Field()
  lastConnectedSurface = Field()
  ds = Field()
  msaaImageMem = Field()
  shadingRateMapView = Field()
  currentImageIndex = Field()
  frameCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @window.GET
  def _getWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow * QVkSwapChain::window'.
    """
    #  reads the data member QWindow * QVkSwapChain::window
    address = self.uglySide.call('ritual_get_12QVkSwapChain6window')
    from . import QWindow
    return QWindow._cuteAt(address)

  @pixelSize.GET
  def _getPixelSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QVkSwapChain::pixelSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QVkSwapChain. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QVkSwapChain::pixelSize
    address = self.uglySide.call('ritual_get_12QVkSwapChain9pixelSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @supportsReadback.GET
  def _getSupportsReadback(self) -> bool:
    """
    Reads Qt's data member 'bool QVkSwapChain::supportsReadback'.
    """
    #  reads the data member bool QVkSwapChain::supportsReadback
    return self.uglySide.call('ritual_get_12QVkSwapChain16supportsReadback')

  @stereo.GET
  def _getStereo(self) -> bool:
    """
    Reads Qt's data member 'bool QVkSwapChain::stereo'.
    """
    #  reads the data member bool QVkSwapChain::stereo
    return self.uglySide.call('ritual_get_12QVkSwapChain6stereo')

  @sc.GET
  def _getSc(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkSwapchainKHR QVkSwapChain::sc'.
    """
    #  reads the data member VkSwapchainKHR QVkSwapChain::sc
    return self.uglySide.call('ritual_get_12QVkSwapChain2sc')

  @bufferCount.GET
  def _getBufferCount(self) -> int:
    """
    Reads Qt's data member 'int QVkSwapChain::bufferCount'.
    """
    #  reads the data member int QVkSwapChain::bufferCount
    return self.uglySide.call('ritual_get_12QVkSwapChain11bufferCount')

  @surface.GET
  def _getSurface(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkSurfaceKHR QVkSwapChain::surface'.
    """
    #  reads the data member VkSurfaceKHR QVkSwapChain::surface
    return self.uglySide.call('ritual_get_12QVkSwapChain7surface')

  @lastConnectedSurface.GET
  def _getLastConnectedSurface(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkSurfaceKHR QVkSwapChain::lastConnectedSurface'.
    """
    #  reads the data member VkSurfaceKHR QVkSwapChain::lastConnectedSurface
    return self.uglySide.call(
        'ritual_get_12QVkSwapChain20lastConnectedSurface',
    )

  @ds.GET
  def _getDs(self) -> Optional[QVkRenderBuffer]:
    """
    Reads Qt's data member 'QVkRenderBuffer * QVkSwapChain::ds'.
    """
    #  reads the data member QVkRenderBuffer * QVkSwapChain::ds
    address = self.uglySide.call('ritual_get_12QVkSwapChain2ds')
    from . import QVkRenderBuffer
    return QVkRenderBuffer._cuteAt(address)

  @msaaImageMem.GET
  def _getMsaaImageMem(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkDeviceMemory QVkSwapChain::msaaImageMem'.
    """
    #  reads the data member VkDeviceMemory QVkSwapChain::msaaImageMem
    return self.uglySide.call('ritual_get_12QVkSwapChain12msaaImageMem')

  @shadingRateMapView.GET
  def _getShadingRateMapView(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkImageView QVkSwapChain::shadingRateMapView'.
    """
    #  reads the data member VkImageView QVkSwapChain::shadingRateMapView
    return self.uglySide.call(
        'ritual_get_12QVkSwapChain18shadingRateMapView',
    )

  @currentImageIndex.GET
  def _getCurrentImageIndex(self) -> int:
    """
    Reads Qt's data member 'quint32 QVkSwapChain::currentImageIndex'.
    """
    #  reads the data member quint32 QVkSwapChain::currentImageIndex
    return self.uglySide.call('ritual_get_12QVkSwapChain17currentImageIndex')

  @frameCount.GET
  def _getFrameCount(self) -> int:
    """
    Reads Qt's data member 'int QVkSwapChain::frameCount'.
    """
    #  reads the data member int QVkSwapChain::frameCount
    return self.uglySide.call('ritual_get_12QVkSwapChain10frameCount')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @window.SET
  def _setWindow(self, value: QWindow) -> None:
    """
    Writes Qt's data member 'QWindow * QVkSwapChain::window'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QWindow
    if not isinstance(value, (QWindow, NoneType)):
      raise TypeException('window', value, QWindow, NoneType)
    #  writes the data member QWindow * QVkSwapChain::window
    self.uglySide.call(
        'ritual_set_12QVkSwapChain6window', self._addressOf(value),
    )

  @pixelSize.SET
  def _setPixelSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QVkSwapChain::pixelSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('pixelSize', value, QSize)
    #  writes the data member QSize QVkSwapChain::pixelSize
    self.uglySide.call(
        'ritual_set_12QVkSwapChain9pixelSize', self._valueOf(value),
    )

  @supportsReadback.SET
  def _setSupportsReadback(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVkSwapChain::supportsReadback'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('supportsReadback', value, bool)
    #  writes the data member bool QVkSwapChain::supportsReadback
    self.uglySide.call('ritual_set_12QVkSwapChain16supportsReadback', value)

  @stereo.SET
  def _setStereo(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVkSwapChain::stereo'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stereo', value, bool)
    #  writes the data member bool QVkSwapChain::stereo
    self.uglySide.call('ritual_set_12QVkSwapChain6stereo', value)

  @bufferCount.SET
  def _setBufferCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkSwapChain::bufferCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bufferCount', value, int)
    #  writes the data member int QVkSwapChain::bufferCount
    self.uglySide.call('ritual_set_12QVkSwapChain11bufferCount', value)

  @ds.SET
  def _setDs(self, value: QVkRenderBuffer) -> None:
    """
    Writes Qt's data member 'QVkRenderBuffer * QVkSwapChain::ds'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QVkRenderBuffer
    if not isinstance(value, (QVkRenderBuffer, NoneType)):
      raise TypeException('ds', value, QVkRenderBuffer, NoneType)
    #  writes the data member QVkRenderBuffer * QVkSwapChain::ds
    self.uglySide.call(
        'ritual_set_12QVkSwapChain2ds', self._addressOf(value),
    )

  @currentImageIndex.SET
  def _setCurrentImageIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QVkSwapChain::currentImageIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentImageIndex', value, int)
    #  writes the data member quint32 QVkSwapChain::currentImageIndex
    self.uglySide.call('ritual_set_12QVkSwapChain17currentImageIndex', value)

  @frameCount.SET
  def _setFrameCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkSwapChain::frameCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frameCount', value, int)
    #  writes the data member int QVkSwapChain::frameCount
    self.uglySide.call('ritual_set_12QVkSwapChain10frameCount', value)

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
    Qt's 'QVkSwapChain::QVkSwapChain(QRhiImplementation *rhi)': leans on
    'QRhiVulkan::effectiveSampleCountBits(int)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QVkSwapChain.__init__' has no cute function yet. Qt's "
        "'QVkSwapChain::QVkSwapChain(QRhiImplementation *rhi)': leans on "
        "'QRhiVulkan::effectiveSampleCountBits(int)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QVkSwapChain::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkswapchain.html#destroy
    """
    #  void QVkSwapChain::destroy()
    self.uglySide.call('ritual_ZN12QVkSwapChain7destroyEv')

  def currentFrameCommandBuffer(self) -> Optional[QRhiCommandBuffer]:
    """
    Calls Qt's 'QRhiCommandBuffer
    *QVkSwapChain::currentFrameCommandBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkswapchain.html#currentFrameCommandBuffer

    Returns
    -------

    Optional[QRhiCommandBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiCommandBuffer *QVkSwapChain::currentFrameCommandBuffer()
    ritual = 'ritual_ZN12QVkSwapChain25currentFrameCommandBufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QVkSwapChain25currentFrameCommandBufferEv'
    address = self.uglySide.call(ritual)
    from . import QRhiCommandBuffer
    return QRhiCommandBuffer._cuteAt(address)

  @overload()
  def currentFrameRenderTarget(self) -> Optional[QRhiRenderTarget]:
    """
    Calls Qt's 'QRhiRenderTarget *QVkSwapChain::currentFrameRenderTarget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkswapchain.html#currentFrameRenderTarget

    Returns
    -------

    Optional[QRhiRenderTarget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderTarget *QVkSwapChain::currentFrameRenderTarget()
    ritual = 'ritual_ZN12QVkSwapChain24currentFrameRenderTargetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QVkSwapChain24currentFrameRenderTargetEv'
    address = self.uglySide.call(ritual)
    from . import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  @overload(QRhiSwapChain.StereoTargetBuffer)
  def currentFrameRenderTarget(
      self,
      targetBuffer: QRhiSwapChain.StereoTargetBuffer,
  ) -> Optional[QRhiRenderTarget]:
    """
    Calls Qt's 'QRhiRenderTarget
    *QVkSwapChain::currentFrameRenderTarget(StereoTargetBuffer
    targetBuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkswapchain.html#currentFrameRenderTarget

    Parameters
    ----------

    targetBuffer : QRhiSwapChain.StereoTargetBuffer
      Passed on as its number.

    Returns
    -------

    Optional[QRhiRenderTarget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderTarget
    #      *QVkSwapChain::currentFrameRenderTarget(StereoTargetBuffer
    #      targetBuffer)
    ritual = (
        'ritual_ZN12QVkSwapChain24currentFrameRenderTargetEN13QRhiSwapChain'
        '18StereoTargetBufferE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QVkSwapChain24currentFrameRenderTargetEN13QRhiSwa'
          'pChain18StereoTargetBufferE')
    address = self.uglySide.call(ritual, targetBuffer.value)
    from . import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  def surfacePixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QVkSwapChain::surfacePixelSize()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkswapchain.html#surfacePixelSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QVkSwapChain::surfacePixelSize()
    address = self.uglySide.call(
        'ritual_ZN12QVkSwapChain16surfacePixelSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QRhiSwapChain.Format)
  def isFormatSupported(self, f: QRhiSwapChain.Format) -> bool:
    """
    Calls Qt's 'bool QVkSwapChain::isFormatSupported(Format f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkswapchain.html#isFormatSupported

    Parameters
    ----------

    f : QRhiSwapChain.Format
      Passed on as its number.
    """
    #  bool QVkSwapChain::isFormatSupported(Format f)
    ritual = (
        'ritual_ZN12QVkSwapChain17isFormatSupportedEN13QRhiSwapChain6Format'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QVkSwapChain17isFormatSupportedEN13QRhiSwapChain6'
          'FormatE')
    return self.uglySide.call(ritual, f.value)

  def hdrInfo(self) -> QRhiSwapChainHdrInfo:
    """
    Calls Qt's 'QRhiSwapChainHdrInfo QVkSwapChain::hdrInfo()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkswapchain.html#hdrInfo

    Returns
    -------

    QRhiSwapChainHdrInfo
      A new cute QRhiSwapChainHdrInfo around the copy Qt gave back. Python
      owns it.
    """
    #  QRhiSwapChainHdrInfo QVkSwapChain::hdrInfo()
    ritual = 'ritual_ZN12QVkSwapChain7hdrInfoEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QVkSwapChain7hdrInfoEv'
    address = self.uglySide.call(ritual)
    from . import QRhiSwapChainHdrInfo
    return QRhiSwapChainHdrInfo._cuteOwning(address)

  def newCompatibleRenderPassDescriptor(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QVkSwapChain::newCompatibleRenderPassDescriptor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkswapchain.html

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderPassDescriptor
    #      *QVkSwapChain::newCompatibleRenderPassDescriptor()
    address = self.uglySide.call(
        'ritual_ZN12QVkSwapChain33newCompatibleRenderPassDescriptorEv',
    )
    from . import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  def createOrResize(self) -> bool:
    """
    Calls Qt's 'bool QVkSwapChain::createOrResize()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkswapchain.html#createOrResize
    """
    #  bool QVkSwapChain::createOrResize()
    return self.uglySide.call('ritual_ZN12QVkSwapChain14createOrResizeEv')

  @staticmethod
  def ensureSurface(*__, **_) -> Never:
    """
    Qt's 'bool QVkSwapChain::ensureSurface()': leans on
    'QRhiVulkan::effectiveSampleCountBits(int)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QVkSwapChain.ensureSurface' has no cute function yet. Qt's 'bool "
        "QVkSwapChain::ensureSurface()': leans on "
        "'QRhiVulkan::effectiveSampleCountBits(int)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")


#  Qt's 'QSet<QVkSwapChain *>': the set of QVkSwapChain, which
#  'QSet[QVkSwapChain]' gives. It is made here, so that there is one as soon
#  as there can be a QVkSwapChain.
QSet.createSpecialization(
    QVkSwapChain, 'address',
    make='ritual_qset_make_QVkSwapChain_ptr',
    add='ritual_qset_add_QVkSwapChain_ptr',
    size='ritual_qset_size_QVkSwapChain_ptr',
    at='ritual_qset_at_QVkSwapChain_ptr',
    drop='ritual_qset_drop_QVkSwapChain_ptr',
)
