"""
QVulkanWindowPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qvulkanwindow_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVulkanWindowPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QVulkanWindow, QWindowPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSize

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVulkanWindowPrivate(QWindowPrivate):
  """
  The cute side of Qt's QVulkanWindowPrivate: a plain Python object standing
  in front of one C++ QVulkanWindowPrivate.

  It is built on the cute 'QWindowPrivate', as Qt's QVulkanWindowPrivate is
  built on Qt's QWindowPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QVulkanWindowPrivate that has a ritual and that
  Python can call so far, 16 names in all: 'q_func', 'ensureStarted', 'init',
  'reset', 'createDefaultRenderPass', 'surfacePixelSize',
  'recreateSwapChain', 'chooseTransientImageMemType',
  'createSwapChainResources', 'destroySwapChainResources',
  'releaseSwapChain', 'beginFrame', 'endFrame', 'addReadback',
  'releaseReadbackResources', 'finishBlockingReadback'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QVulkanWindowPrivate that Python can read are attributes, 42 in all:
  'status', 'renderer', 'inst', 'surface', 'physDevIndex', 'flags',
  'requestedDevExtensions', 'dev', 'devFuncs', 'gfxQueueFamilyIdx',
  'presQueueFamilyIdx', 'gfxQueue', 'presQueue', 'cmdPool', 'presCmdPool',
  'hostVisibleMemIndex', 'deviceLocalMemIndex', 'vkCreateSwapchainKHR',
  'vkDestroySwapchainKHR', 'vkGetSwapchainImagesKHR',
  'vkAcquireNextImageKHR', 'vkQueuePresentKHR',
  'vkGetPhysicalDeviceSurfaceCapabilitiesKHR',
  'vkGetPhysicalDeviceSurfaceFormatsKHR', 'swapChainBufferCount', 'frameLag',
  'swapChainImageSize', 'swapChain', 'swapChainSupportsReadBack',
  'msaaImageMem', 'currentImage', 'currentFrame', 'defaultRenderPass',
  'dsMem', 'dsImage', 'dsView', 'framePending', 'frameGrabbing',
  'frameGrabTargetImage', 'frameGrabImage', 'frameGrabImageMem',
  'm_clipCorrect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QVulkanWindow *QVulkanWindowPrivate::q_func() const': takes
    in Python what 'QVulkanWindow *QVulkanWindowPrivate::q_func()' takes.
  - Qt's 'QVulkanWindowPrivate::~QVulkanWindowPrivate()': the destructor:
    Python never removes a C++ QVulkanWindowPrivate.
  - Qt's 'bool QVulkanWindowPrivate::createTransientImage(VkFormat format,
    VkImageUsageFlags usage, VkImageAspectFlags aspectMask, VkImage *images,
    VkDeviceMemory *mem, VkImageView *views, int count)': takes a type Python
    has no way to hand over yet.
  - Qt's 'bool QVulkanWindowPrivate::checkDeviceLost(VkResult err)': takes a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member VkSurfaceKHR QVulkanWindowPrivate::surface':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkDevice QVulkanWindowPrivate::dev': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QVulkanDeviceFunctions *
    QVulkanWindowPrivate::devFuncs': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member VkQueue QVulkanWindowPrivate::gfxQueue': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkQueue QVulkanWindowPrivate::presQueue': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkCommandPool
    QVulkanWindowPrivate::cmdPool': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member VkCommandPool
    QVulkanWindowPrivate::presCmdPool': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member PFN_vkCreateSwapchainKHR
    QVulkanWindowPrivate::vkCreateSwapchainKHR': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkDestroySwapchainKHR
    QVulkanWindowPrivate::vkDestroySwapchainKHR': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkGetSwapchainImagesKHR
    QVulkanWindowPrivate::vkGetSwapchainImagesKHR': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkAcquireNextImageKHR
    QVulkanWindowPrivate::vkAcquireNextImageKHR': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkQueuePresentKHR
    QVulkanWindowPrivate::vkQueuePresentKHR': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member
    PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR
    QVulkanWindowPrivate::vkGetPhysicalDeviceSurfaceCapabilitiesKHR': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkGetPhysicalDeviceSurfaceFormatsKHR
    QVulkanWindowPrivate::vkGetPhysicalDeviceSurfaceFormatsKHR': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkSwapchainKHR
    QVulkanWindowPrivate::swapChain': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member VkDeviceMemory
    QVulkanWindowPrivate::msaaImageMem': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member VkRenderPass
    QVulkanWindowPrivate::defaultRenderPass': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member VkDeviceMemory QVulkanWindowPrivate::dsMem':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkImage QVulkanWindowPrivate::dsImage': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkImageView QVulkanWindowPrivate::dsView': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkImage
    QVulkanWindowPrivate::frameGrabImage': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member VkDeviceMemory
    QVulkanWindowPrivate::frameGrabImageMem': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QVulkanWindowPrivate is created at the first use, not by
    'QVulkanWindowPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVulkanWindowPrivate.
  - Each name of Qt's QVulkanWindowPrivate that has no cute function yet,
    'checkDeviceLost', 'createTransientImage', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QVulkanWindowPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Status(CuteNum):
    """
    The enum 'QVulkanWindowPrivate::Status' of Qt, with the 5 names Qt gives
    in it.
    """

    StatusUninitialized = Kee[int](0)
    StatusFail = Kee[int](1)
    StatusFailRetry = Kee[int](2)
    StatusDeviceReady = Kee[int](3)
    StatusReady = Kee[int](4)

  #  The classes Qt writes inside QVulkanWindowPrivate, each a class in here
  #  as in C++.

  class FrameResources(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVulkanWindowPrivate::FrameResources: a plain
    Python object standing in front of one C++
    QVulkanWindowPrivate::FrameResources.

    C++ hands a QVulkanWindowPrivate::FrameResources around as a copy, so
    every C++ QVulkanWindowPrivate::FrameResources behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QVulkanWindowPrivate::FrameResources yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QVulkanWindowPrivate::FrameResources that Python can read are attributes,
    8 in all: 'imageSem', 'drawSem', 'presTransSem', 'cmdFence', 'cmdBuf',
    'imageAcquired', 'imageSemWaitable', 'cmdFenceWaitable'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVulkanWindowPrivate::FrameResources::~FrameResources()': the
      destructor: Python removes its C++ QVulkanWindowPrivate::FrameResources
      by it, and has no other use for it.
    - Qt's 'writes the data member VkSemaphore
      QVulkanWindowPrivate::FrameResources::imageSem': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member VkSemaphore
      QVulkanWindowPrivate::FrameResources::drawSem': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member VkSemaphore
      QVulkanWindowPrivate::FrameResources::presTransSem': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member VkFence
      QVulkanWindowPrivate::FrameResources::cmdFence': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member VkCommandBuffer
      QVulkanWindowPrivate::FrameResources::cmdBuf': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QVulkanWindowPrivate::FrameResources is created at the first
      use, not by 'QVulkanWindowPrivate::FrameResources(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVulkanWindowPrivate::FrameResources back gives a
      copy the ritual made for Python, in a new cute
      QVulkanWindowPrivate::FrameResources.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVulkanWindowPrivate::FrameResources'

    #  Qt's '~QVulkanWindowPrivate::FrameResources()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QVulkanWindowPrivate::FrameResources behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN20QVulkanWindowPrivate14FrameResourcesD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVulkanWindowPrivate::FrameResources, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    imageSem = Field()
    drawSem = Field()
    presTransSem = Field()
    cmdFence = Field()
    cmdBuf = Field()
    imageAcquired = Field()
    imageSemWaitable = Field()
    cmdFenceWaitable = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @imageSem.GET
    def _getImageSem(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkSemaphore
      QVulkanWindowPrivate::FrameResources::imageSem'.
      """
      #  reads the data member VkSemaphore
      #      QVulkanWindowPrivate::FrameResources::imageSem
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14FrameResources8imageSem',
      )

    @drawSem.GET
    def _getDrawSem(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkSemaphore
      QVulkanWindowPrivate::FrameResources::drawSem'.
      """
      #  reads the data member VkSemaphore
      #      QVulkanWindowPrivate::FrameResources::drawSem
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14FrameResources7drawSem',
      )

    @presTransSem.GET
    def _getPresTransSem(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkSemaphore
      QVulkanWindowPrivate::FrameResources::presTransSem'.
      """
      #  reads the data member VkSemaphore
      #      QVulkanWindowPrivate::FrameResources::presTransSem
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14FrameResources12presTransSem',
      )

    @cmdFence.GET
    def _getCmdFence(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkFence
      QVulkanWindowPrivate::FrameResources::cmdFence'.
      """
      #  reads the data member VkFence
      #      QVulkanWindowPrivate::FrameResources::cmdFence
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14FrameResources8cmdFence',
      )

    @cmdBuf.GET
    def _getCmdBuf(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkCommandBuffer
      QVulkanWindowPrivate::FrameResources::cmdBuf'.
      """
      #  reads the data member VkCommandBuffer
      #      QVulkanWindowPrivate::FrameResources::cmdBuf
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14FrameResources6cmdBuf',
      )

    @imageAcquired.GET
    def _getImageAcquired(self) -> bool:
      """
      Reads Qt's data member 'bool
      QVulkanWindowPrivate::FrameResources::imageAcquired'.
      """
      #  reads the data member bool
      #      QVulkanWindowPrivate::FrameResources::imageAcquired
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14FrameResources13imageAcquired',
      )

    @imageSemWaitable.GET
    def _getImageSemWaitable(self) -> bool:
      """
      Reads Qt's data member 'bool
      QVulkanWindowPrivate::FrameResources::imageSemWaitable'.
      """
      #  reads the data member bool
      #      QVulkanWindowPrivate::FrameResources::imageSemWaitable
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14FrameResources16imageSemWaita'
          'ble',
      )

    @cmdFenceWaitable.GET
    def _getCmdFenceWaitable(self) -> bool:
      """
      Reads Qt's data member 'bool
      QVulkanWindowPrivate::FrameResources::cmdFenceWaitable'.
      """
      #  reads the data member bool
      #      QVulkanWindowPrivate::FrameResources::cmdFenceWaitable
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14FrameResources16cmdFenceWaita'
          'ble',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @imageAcquired.SET
    def _setImageAcquired(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QVulkanWindowPrivate::FrameResources::imageAcquired'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('imageAcquired', value, bool)
      #  writes the data member bool
      #      QVulkanWindowPrivate::FrameResources::imageAcquired
      self.uglySide.call(
          'ritual_set_20QVulkanWindowPrivate14FrameResources13imageAcquired',
          value,
      )

    @imageSemWaitable.SET
    def _setImageSemWaitable(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QVulkanWindowPrivate::FrameResources::imageSemWaitable'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('imageSemWaitable', value, bool)
      #  writes the data member bool
      #      QVulkanWindowPrivate::FrameResources::imageSemWaitable
      self.uglySide.call(
          'ritual_set_20QVulkanWindowPrivate14FrameResources16imageSemWaita'
          'ble',
          value,
      )

    @cmdFenceWaitable.SET
    def _setCmdFenceWaitable(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QVulkanWindowPrivate::FrameResources::cmdFenceWaitable'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('cmdFenceWaitable', value, bool)
      #  writes the data member bool
      #      QVulkanWindowPrivate::FrameResources::cmdFenceWaitable
      self.uglySide.call(
          'ritual_set_20QVulkanWindowPrivate14FrameResources16cmdFenceWaita'
          'ble',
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
      Gives a new QVulkanWindowPrivate::FrameResources made by Qt's copy
      constructor: a C++ QVulkanWindowPrivate::FrameResources of its own,
      which Python owns, holding what this one holds.
      """
      return QVulkanWindowPrivate.FrameResources(self)

    def __deepcopy__(self, memo: dict) -> FrameResources:
      """As '__copy__': C++ copies a QVulkanWindowPrivate::FrameResources whole."""
      return QVulkanWindowPrivate.FrameResources(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVulkanWindowPrivate::FrameResources::FrameResources()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvulkanwindowprivate-frameresources.html
      """
      #  QVulkanWindowPrivate::FrameResources::FrameResources()
      self._noteCreation(
          QVulkanWindowPrivate.FrameResources, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN20QVulkanWindowPrivate14FrameResourcesC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QVulkanWindowPrivate.FrameResources) -> None:
      """
      Notes what was given, for Qt's
      'QVulkanWindowPrivate::FrameResources::FrameResources(const
      QVulkanWindowPrivate::FrameResources &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvulkanwindowprivate-frameresources.html

      Parameters
      ----------

      other : QVulkanWindowPrivate.FrameResources
        Passed on as a value: Qt reads the C++
        QVulkanWindowPrivate::FrameResources, which stays Python's own.
      """
      #  QVulkanWindowPrivate::FrameResources::FrameResources(const
      #      QVulkanWindowPrivate::FrameResources &other)
      self._noteCreation(
          QVulkanWindowPrivate.FrameResources, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN20QVulkanWindowPrivate14FrameResourcesC1ERKS0_',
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
    The cute side of Qt's QVulkanWindowPrivate::ImageResources: a plain
    Python object standing in front of one C++
    QVulkanWindowPrivate::ImageResources.

    C++ hands a QVulkanWindowPrivate::ImageResources around as a copy, so
    every C++ QVulkanWindowPrivate::ImageResources behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QVulkanWindowPrivate::ImageResources yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QVulkanWindowPrivate::ImageResources that Python can read are attributes,
    6 in all: 'image', 'imageView', 'fb', 'presTransCmdBuf', 'msaaImage',
    'msaaImageView'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVulkanWindowPrivate::ImageResources::~ImageResources()': the
      destructor: Python removes its C++ QVulkanWindowPrivate::ImageResources
      by it, and has no other use for it.
    - Qt's 'writes the data member VkImage
      QVulkanWindowPrivate::ImageResources::image': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member VkImageView
      QVulkanWindowPrivate::ImageResources::imageView': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member VkFramebuffer
      QVulkanWindowPrivate::ImageResources::fb': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member VkCommandBuffer
      QVulkanWindowPrivate::ImageResources::presTransCmdBuf': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member VkImage
      QVulkanWindowPrivate::ImageResources::msaaImage': a data member of a
      type Python has no way to hand over yet.
    - Qt's 'writes the data member VkImageView
      QVulkanWindowPrivate::ImageResources::msaaImageView': a data member of
      a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QVulkanWindowPrivate::ImageResources is created at the first
      use, not by 'QVulkanWindowPrivate::ImageResources(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVulkanWindowPrivate::ImageResources back gives a
      copy the ritual made for Python, in a new cute
      QVulkanWindowPrivate::ImageResources.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVulkanWindowPrivate::ImageResources'

    #  Qt's '~QVulkanWindowPrivate::ImageResources()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QVulkanWindowPrivate::ImageResources behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN20QVulkanWindowPrivate14ImageResourcesD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVulkanWindowPrivate::ImageResources, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    image = Field()
    imageView = Field()
    fb = Field()
    presTransCmdBuf = Field()
    msaaImage = Field()
    msaaImageView = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @image.GET
    def _getImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkImage
      QVulkanWindowPrivate::ImageResources::image'.
      """
      #  reads the data member VkImage
      #      QVulkanWindowPrivate::ImageResources::image
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14ImageResources5image',
      )

    @imageView.GET
    def _getImageView(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkImageView
      QVulkanWindowPrivate::ImageResources::imageView'.
      """
      #  reads the data member VkImageView
      #      QVulkanWindowPrivate::ImageResources::imageView
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14ImageResources9imageView',
      )

    @fb.GET
    def _getFb(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkFramebuffer
      QVulkanWindowPrivate::ImageResources::fb'.
      """
      #  reads the data member VkFramebuffer
      #      QVulkanWindowPrivate::ImageResources::fb
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14ImageResources2fb',
      )

    @presTransCmdBuf.GET
    def _getPresTransCmdBuf(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkCommandBuffer
      QVulkanWindowPrivate::ImageResources::presTransCmdBuf'.
      """
      #  reads the data member VkCommandBuffer
      #      QVulkanWindowPrivate::ImageResources::presTransCmdBuf
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14ImageResources15presTransCmdB'
          'uf',
      )

    @msaaImage.GET
    def _getMsaaImage(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkImage
      QVulkanWindowPrivate::ImageResources::msaaImage'.
      """
      #  reads the data member VkImage
      #      QVulkanWindowPrivate::ImageResources::msaaImage
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14ImageResources9msaaImage',
      )

    @msaaImageView.GET
    def _getMsaaImageView(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkImageView
      QVulkanWindowPrivate::ImageResources::msaaImageView'.
      """
      #  reads the data member VkImageView
      #      QVulkanWindowPrivate::ImageResources::msaaImageView
      return self.uglySide.call(
          'ritual_get_20QVulkanWindowPrivate14ImageResources13msaaImageView',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ImageResources:
      """
      Gives a new QVulkanWindowPrivate::ImageResources made by Qt's copy
      constructor: a C++ QVulkanWindowPrivate::ImageResources of its own,
      which Python owns, holding what this one holds.
      """
      return QVulkanWindowPrivate.ImageResources(self)

    def __deepcopy__(self, memo: dict) -> ImageResources:
      """As '__copy__': C++ copies a QVulkanWindowPrivate::ImageResources whole."""
      return QVulkanWindowPrivate.ImageResources(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVulkanWindowPrivate::ImageResources::ImageResources()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvulkanwindowprivate-imageresources.html
      """
      #  QVulkanWindowPrivate::ImageResources::ImageResources()
      self._noteCreation(
          QVulkanWindowPrivate.ImageResources, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN20QVulkanWindowPrivate14ImageResourcesC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QVulkanWindowPrivate.ImageResources) -> None:
      """
      Notes what was given, for Qt's
      'QVulkanWindowPrivate::ImageResources::ImageResources(const
      QVulkanWindowPrivate::ImageResources &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvulkanwindowprivate-imageresources.html

      Parameters
      ----------

      other : QVulkanWindowPrivate.ImageResources
        Passed on as a value: Qt reads the C++
        QVulkanWindowPrivate::ImageResources, which stays Python's own.
      """
      #  QVulkanWindowPrivate::ImageResources::ImageResources(const
      #      QVulkanWindowPrivate::ImageResources &other)
      self._noteCreation(
          QVulkanWindowPrivate.ImageResources, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN20QVulkanWindowPrivate14ImageResourcesC1ERKS0_',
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
  __qt_class__ = 'QVulkanWindowPrivate'

  #  A C++ QVulkanWindowPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVulkanWindowPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVulkanWindowPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  status = Field()
  renderer = Field()
  inst = Field()
  surface = Field()
  physDevIndex = Field()
  flags = Field()
  requestedDevExtensions = Field()
  dev = Field()
  devFuncs = Field()
  gfxQueueFamilyIdx = Field()
  presQueueFamilyIdx = Field()
  gfxQueue = Field()
  presQueue = Field()
  cmdPool = Field()
  presCmdPool = Field()
  hostVisibleMemIndex = Field()
  deviceLocalMemIndex = Field()
  vkCreateSwapchainKHR = Field()
  vkDestroySwapchainKHR = Field()
  vkGetSwapchainImagesKHR = Field()
  vkAcquireNextImageKHR = Field()
  vkQueuePresentKHR = Field()
  vkGetPhysicalDeviceSurfaceCapabilitiesKHR = Field()
  vkGetPhysicalDeviceSurfaceFormatsKHR = Field()
  swapChainBufferCount = Field()
  frameLag = Field()
  swapChainImageSize = Field()
  swapChain = Field()
  swapChainSupportsReadBack = Field()
  msaaImageMem = Field()
  currentImage = Field()
  currentFrame = Field()
  defaultRenderPass = Field()
  dsMem = Field()
  dsImage = Field()
  dsView = Field()
  framePending = Field()
  frameGrabbing = Field()
  frameGrabTargetImage = Field()
  frameGrabImage = Field()
  frameGrabImageMem = Field()
  m_clipCorrect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @status.GET
  def _getStatus(self) -> Status:
    """
    Reads Qt's data member 'QVulkanWindowPrivate::Status
    QVulkanWindowPrivate::status'.
    """
    #  reads the data member Status QVulkanWindowPrivate::status
    return QVulkanWindowPrivate.Status(self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate6status',
    ))

  @renderer.GET
  def _getRenderer(self) -> Optional[QVulkanWindowRenderer]:
    """
    Reads Qt's data member 'QVulkanWindowRenderer *
    QVulkanWindowPrivate::renderer'.
    """
    #  reads the data member QVulkanWindowRenderer *
    #      QVulkanWindowPrivate::renderer
    address = self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate8renderer',
    )
    from . import QVulkanWindowRenderer
    return QVulkanWindowRenderer._cuteAt(address)

  @inst.GET
  def _getInst(self) -> Optional[QVulkanInstance]:
    """
    Reads Qt's data member 'QVulkanInstance * QVulkanWindowPrivate::inst'.
    """
    #  reads the data member QVulkanInstance * QVulkanWindowPrivate::inst
    address = self.uglySide.call('ritual_get_20QVulkanWindowPrivate4inst')
    from . import QVulkanInstance
    return QVulkanInstance._cuteAt(address)

  @surface.GET
  def _getSurface(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkSurfaceKHR QVulkanWindowPrivate::surface'.
    """
    #  reads the data member VkSurfaceKHR QVulkanWindowPrivate::surface
    return self.uglySide.call('ritual_get_20QVulkanWindowPrivate7surface')

  @physDevIndex.GET
  def _getPhysDevIndex(self) -> int:
    """
    Reads Qt's data member 'int QVulkanWindowPrivate::physDevIndex'.
    """
    #  reads the data member int QVulkanWindowPrivate::physDevIndex
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate12physDevIndex',
    )

  @flags.GET
  def _getFlags(self) -> QVulkanWindow.Flags:
    """
    Reads Qt's data member 'QVulkanWindow::Flags
    QVulkanWindowPrivate::flags'.
    """
    #  reads the data member QVulkanWindow::Flags QVulkanWindowPrivate::flags
    return QVulkanWindow.Flags(self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate5flags',
    ))

  @requestedDevExtensions.GET
  def _getRequestedDevExtensions(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QByteArrayList
    QVulkanWindowPrivate::requestedDevExtensions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QVulkanWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArrayList
    #      QVulkanWindowPrivate::requestedDevExtensions
    address = self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate22requestedDevExtensions',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  @dev.GET
  def _getDev(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkDevice QVulkanWindowPrivate::dev'.
    """
    #  reads the data member VkDevice QVulkanWindowPrivate::dev
    return self.uglySide.call('ritual_get_20QVulkanWindowPrivate3dev')

  @devFuncs.GET
  def _getDevFuncs(self) -> Optional[int]:
    """
    Reads Qt's data member 'QVulkanDeviceFunctions *
    QVulkanWindowPrivate::devFuncs'.
    """
    #  reads the data member QVulkanDeviceFunctions *
    #      QVulkanWindowPrivate::devFuncs
    return self.uglySide.call('ritual_get_20QVulkanWindowPrivate8devFuncs')

  @gfxQueueFamilyIdx.GET
  def _getGfxQueueFamilyIdx(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QVulkanWindowPrivate::gfxQueueFamilyIdx'.
    """
    #  reads the data member uint32_t QVulkanWindowPrivate::gfxQueueFamilyIdx
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate17gfxQueueFamilyIdx',
    )

  @presQueueFamilyIdx.GET
  def _getPresQueueFamilyIdx(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QVulkanWindowPrivate::presQueueFamilyIdx'.
    """
    #  reads the data member uint32_t
    #      QVulkanWindowPrivate::presQueueFamilyIdx
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate18presQueueFamilyIdx',
    )

  @gfxQueue.GET
  def _getGfxQueue(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkQueue QVulkanWindowPrivate::gfxQueue'.
    """
    #  reads the data member VkQueue QVulkanWindowPrivate::gfxQueue
    return self.uglySide.call('ritual_get_20QVulkanWindowPrivate8gfxQueue')

  @presQueue.GET
  def _getPresQueue(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkQueue QVulkanWindowPrivate::presQueue'.
    """
    #  reads the data member VkQueue QVulkanWindowPrivate::presQueue
    return self.uglySide.call('ritual_get_20QVulkanWindowPrivate9presQueue')

  @cmdPool.GET
  def _getCmdPool(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkCommandPool QVulkanWindowPrivate::cmdPool'.
    """
    #  reads the data member VkCommandPool QVulkanWindowPrivate::cmdPool
    return self.uglySide.call('ritual_get_20QVulkanWindowPrivate7cmdPool')

  @presCmdPool.GET
  def _getPresCmdPool(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkCommandPool QVulkanWindowPrivate::presCmdPool'.
    """
    #  reads the data member VkCommandPool QVulkanWindowPrivate::presCmdPool
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate11presCmdPool',
    )

  @hostVisibleMemIndex.GET
  def _getHostVisibleMemIndex(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QVulkanWindowPrivate::hostVisibleMemIndex'.
    """
    #  reads the data member uint32_t
    #      QVulkanWindowPrivate::hostVisibleMemIndex
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate19hostVisibleMemIndex',
    )

  @deviceLocalMemIndex.GET
  def _getDeviceLocalMemIndex(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QVulkanWindowPrivate::deviceLocalMemIndex'.
    """
    #  reads the data member uint32_t
    #      QVulkanWindowPrivate::deviceLocalMemIndex
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate19deviceLocalMemIndex',
    )

  @vkCreateSwapchainKHR.GET
  def _getVkCreateSwapchainKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkCreateSwapchainKHR
    QVulkanWindowPrivate::vkCreateSwapchainKHR'.
    """
    #  reads the data member PFN_vkCreateSwapchainKHR
    #      QVulkanWindowPrivate::vkCreateSwapchainKHR
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate20vkCreateSwapchainKHR',
    )

  @vkDestroySwapchainKHR.GET
  def _getVkDestroySwapchainKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkDestroySwapchainKHR
    QVulkanWindowPrivate::vkDestroySwapchainKHR'.
    """
    #  reads the data member PFN_vkDestroySwapchainKHR
    #      QVulkanWindowPrivate::vkDestroySwapchainKHR
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate21vkDestroySwapchainKHR',
    )

  @vkGetSwapchainImagesKHR.GET
  def _getVkGetSwapchainImagesKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkGetSwapchainImagesKHR
    QVulkanWindowPrivate::vkGetSwapchainImagesKHR'.
    """
    #  reads the data member PFN_vkGetSwapchainImagesKHR
    #      QVulkanWindowPrivate::vkGetSwapchainImagesKHR
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate23vkGetSwapchainImagesKHR',
    )

  @vkAcquireNextImageKHR.GET
  def _getVkAcquireNextImageKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkAcquireNextImageKHR
    QVulkanWindowPrivate::vkAcquireNextImageKHR'.
    """
    #  reads the data member PFN_vkAcquireNextImageKHR
    #      QVulkanWindowPrivate::vkAcquireNextImageKHR
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate21vkAcquireNextImageKHR',
    )

  @vkQueuePresentKHR.GET
  def _getVkQueuePresentKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkQueuePresentKHR
    QVulkanWindowPrivate::vkQueuePresentKHR'.
    """
    #  reads the data member PFN_vkQueuePresentKHR
    #      QVulkanWindowPrivate::vkQueuePresentKHR
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate17vkQueuePresentKHR',
    )

  @vkGetPhysicalDeviceSurfaceCapabilitiesKHR.GET
  def _getVkGetPhysicalDeviceSurfaceCapabilitiesKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR
    QVulkanWindowPrivate::vkGetPhysicalDeviceSurfaceCapabilitiesKHR'.
    """
    #  reads the data member PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR
    #      QVulkanWindowPrivate::vkGetPhysicalDeviceSurfaceCapabilitiesKHR
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate41vkGetPhysicalDeviceSurfaceCapab'
        'ilitiesKHR',
    )

  @vkGetPhysicalDeviceSurfaceFormatsKHR.GET
  def _getVkGetPhysicalDeviceSurfaceFormatsKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkGetPhysicalDeviceSurfaceFormatsKHR
    QVulkanWindowPrivate::vkGetPhysicalDeviceSurfaceFormatsKHR'.
    """
    #  reads the data member PFN_vkGetPhysicalDeviceSurfaceFormatsKHR
    #      QVulkanWindowPrivate::vkGetPhysicalDeviceSurfaceFormatsKHR
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate36vkGetPhysicalDeviceSurfaceForma'
        'tsKHR',
    )

  @swapChainBufferCount.GET
  def _getSwapChainBufferCount(self) -> int:
    """
    Reads Qt's data member 'int QVulkanWindowPrivate::swapChainBufferCount'.
    """
    #  reads the data member int QVulkanWindowPrivate::swapChainBufferCount
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate20swapChainBufferCount',
    )

  @frameLag.GET
  def _getFrameLag(self) -> int:
    """
    Reads Qt's data member 'int QVulkanWindowPrivate::frameLag'.
    """
    #  reads the data member int QVulkanWindowPrivate::frameLag
    return self.uglySide.call('ritual_get_20QVulkanWindowPrivate8frameLag')

  @swapChainImageSize.GET
  def _getSwapChainImageSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QVulkanWindowPrivate::swapChainImageSize'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QVulkanWindowPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QVulkanWindowPrivate::swapChainImageSize
    address = self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate18swapChainImageSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @swapChain.GET
  def _getSwapChain(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkSwapchainKHR QVulkanWindowPrivate::swapChain'.
    """
    #  reads the data member VkSwapchainKHR QVulkanWindowPrivate::swapChain
    return self.uglySide.call('ritual_get_20QVulkanWindowPrivate9swapChain')

  @swapChainSupportsReadBack.GET
  def _getSwapChainSupportsReadBack(self) -> bool:
    """
    Reads Qt's data member 'bool
    QVulkanWindowPrivate::swapChainSupportsReadBack'.
    """
    #  reads the data member bool
    #      QVulkanWindowPrivate::swapChainSupportsReadBack
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate25swapChainSupportsReadBack',
    )

  @msaaImageMem.GET
  def _getMsaaImageMem(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkDeviceMemory
    QVulkanWindowPrivate::msaaImageMem'.
    """
    #  reads the data member VkDeviceMemory
    #      QVulkanWindowPrivate::msaaImageMem
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate12msaaImageMem',
    )

  @currentImage.GET
  def _getCurrentImage(self) -> int:
    """
    Reads Qt's data member 'uint32_t QVulkanWindowPrivate::currentImage'.
    """
    #  reads the data member uint32_t QVulkanWindowPrivate::currentImage
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate12currentImage',
    )

  @currentFrame.GET
  def _getCurrentFrame(self) -> int:
    """
    Reads Qt's data member 'uint32_t QVulkanWindowPrivate::currentFrame'.
    """
    #  reads the data member uint32_t QVulkanWindowPrivate::currentFrame
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate12currentFrame',
    )

  @defaultRenderPass.GET
  def _getDefaultRenderPass(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkRenderPass
    QVulkanWindowPrivate::defaultRenderPass'.
    """
    #  reads the data member VkRenderPass
    #      QVulkanWindowPrivate::defaultRenderPass
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate17defaultRenderPass',
    )

  @dsMem.GET
  def _getDsMem(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkDeviceMemory QVulkanWindowPrivate::dsMem'.
    """
    #  reads the data member VkDeviceMemory QVulkanWindowPrivate::dsMem
    return self.uglySide.call('ritual_get_20QVulkanWindowPrivate5dsMem')

  @dsImage.GET
  def _getDsImage(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkImage QVulkanWindowPrivate::dsImage'.
    """
    #  reads the data member VkImage QVulkanWindowPrivate::dsImage
    return self.uglySide.call('ritual_get_20QVulkanWindowPrivate7dsImage')

  @dsView.GET
  def _getDsView(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkImageView QVulkanWindowPrivate::dsView'.
    """
    #  reads the data member VkImageView QVulkanWindowPrivate::dsView
    return self.uglySide.call('ritual_get_20QVulkanWindowPrivate6dsView')

  @framePending.GET
  def _getFramePending(self) -> bool:
    """
    Reads Qt's data member 'bool QVulkanWindowPrivate::framePending'.
    """
    #  reads the data member bool QVulkanWindowPrivate::framePending
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate12framePending',
    )

  @frameGrabbing.GET
  def _getFrameGrabbing(self) -> bool:
    """
    Reads Qt's data member 'bool QVulkanWindowPrivate::frameGrabbing'.
    """
    #  reads the data member bool QVulkanWindowPrivate::frameGrabbing
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate13frameGrabbing',
    )

  @frameGrabTargetImage.GET
  def _getFrameGrabTargetImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage
    QVulkanWindowPrivate::frameGrabTargetImage' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QVulkanWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QImage
    #      QVulkanWindowPrivate::frameGrabTargetImage
    address = self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate20frameGrabTargetImage',
    )
    from . import QImage
    return QImage._cuteInside(address, self)

  @frameGrabImage.GET
  def _getFrameGrabImage(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkImage QVulkanWindowPrivate::frameGrabImage'.
    """
    #  reads the data member VkImage QVulkanWindowPrivate::frameGrabImage
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate14frameGrabImage',
    )

  @frameGrabImageMem.GET
  def _getFrameGrabImageMem(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkDeviceMemory
    QVulkanWindowPrivate::frameGrabImageMem'.
    """
    #  reads the data member VkDeviceMemory
    #      QVulkanWindowPrivate::frameGrabImageMem
    return self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate17frameGrabImageMem',
    )

  @m_clipCorrect.GET
  def _getM_clipCorrect(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QVulkanWindowPrivate::m_clipCorrect'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QVulkanWindowPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMatrix4x4 QVulkanWindowPrivate::m_clipCorrect
    address = self.uglySide.call(
        'ritual_get_20QVulkanWindowPrivate13m_clipCorrect',
    )
    from . import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  def surfacePixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QVulkanWindowPrivate::surfacePixelSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html#surfacePixelSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QVulkanWindowPrivate::surfacePixelSize() const
    address = self.uglySide.call(
        'ritual_ZNK20QVulkanWindowPrivate16surfacePixelSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @status.SET
  def _setStatus(self, value: Status) -> None:
    """
    Writes Qt's data member 'QVulkanWindowPrivate::Status
    QVulkanWindowPrivate::status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QVulkanWindowPrivate.Status):
      raise TypeException('status', value, QVulkanWindowPrivate.Status)
    #  writes the data member Status QVulkanWindowPrivate::status
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate6status', value.value,
    )

  @renderer.SET
  def _setRenderer(self, value: QVulkanWindowRenderer) -> None:
    """
    Writes Qt's data member 'QVulkanWindowRenderer *
    QVulkanWindowPrivate::renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QVulkanWindowRenderer
    if not isinstance(value, (QVulkanWindowRenderer, NoneType)):
      raise TypeException('renderer', value, QVulkanWindowRenderer, NoneType)
    #  writes the data member QVulkanWindowRenderer *
    #      QVulkanWindowPrivate::renderer
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate8renderer', self._addressOf(value),
    )

  @inst.SET
  def _setInst(self, value: QVulkanInstance) -> None:
    """
    Writes Qt's data member 'QVulkanInstance * QVulkanWindowPrivate::inst'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVulkanInstance
    if not isinstance(value, (QVulkanInstance, NoneType)):
      raise TypeException('inst', value, QVulkanInstance, NoneType)
    #  writes the data member QVulkanInstance * QVulkanWindowPrivate::inst
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate4inst', self._addressOf(value),
    )

  @physDevIndex.SET
  def _setPhysDevIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVulkanWindowPrivate::physDevIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('physDevIndex', value, int)
    #  writes the data member int QVulkanWindowPrivate::physDevIndex
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate12physDevIndex', value,
    )

  @flags.SET
  def _setFlags(self, value: QVulkanWindow.Flags) -> None:
    """
    Writes Qt's data member 'QVulkanWindow::Flags
    QVulkanWindowPrivate::flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QVulkanWindow.Flags):
      raise TypeException('flags', value, QVulkanWindow.Flags)
    #  writes the data member QVulkanWindow::Flags
    #      QVulkanWindowPrivate::flags
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate5flags', value.value,
    )

  @requestedDevExtensions.SET
  def _setRequestedDevExtensions(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QByteArrayList
    QVulkanWindowPrivate::requestedDevExtensions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('requestedDevExtensions', value, QList[QByteArray])
    #  writes the data member QByteArrayList
    #      QVulkanWindowPrivate::requestedDevExtensions
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate22requestedDevExtensions',
        self._valueOf(value),
    )

  @gfxQueueFamilyIdx.SET
  def _setGfxQueueFamilyIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t
    QVulkanWindowPrivate::gfxQueueFamilyIdx'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gfxQueueFamilyIdx', value, int)
    #  writes the data member uint32_t
    #      QVulkanWindowPrivate::gfxQueueFamilyIdx
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate17gfxQueueFamilyIdx', value,
    )

  @presQueueFamilyIdx.SET
  def _setPresQueueFamilyIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t
    QVulkanWindowPrivate::presQueueFamilyIdx'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('presQueueFamilyIdx', value, int)
    #  writes the data member uint32_t
    #      QVulkanWindowPrivate::presQueueFamilyIdx
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate18presQueueFamilyIdx', value,
    )

  @hostVisibleMemIndex.SET
  def _setHostVisibleMemIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t
    QVulkanWindowPrivate::hostVisibleMemIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hostVisibleMemIndex', value, int)
    #  writes the data member uint32_t
    #      QVulkanWindowPrivate::hostVisibleMemIndex
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate19hostVisibleMemIndex', value,
    )

  @deviceLocalMemIndex.SET
  def _setDeviceLocalMemIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t
    QVulkanWindowPrivate::deviceLocalMemIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('deviceLocalMemIndex', value, int)
    #  writes the data member uint32_t
    #      QVulkanWindowPrivate::deviceLocalMemIndex
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate19deviceLocalMemIndex', value,
    )

  @swapChainBufferCount.SET
  def _setSwapChainBufferCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVulkanWindowPrivate::swapChainBufferCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('swapChainBufferCount', value, int)
    #  writes the data member int QVulkanWindowPrivate::swapChainBufferCount
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate20swapChainBufferCount', value,
    )

  @frameLag.SET
  def _setFrameLag(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVulkanWindowPrivate::frameLag'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frameLag', value, int)
    #  writes the data member int QVulkanWindowPrivate::frameLag
    self.uglySide.call('ritual_set_20QVulkanWindowPrivate8frameLag', value)

  @swapChainImageSize.SET
  def _setSwapChainImageSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QVulkanWindowPrivate::swapChainImageSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('swapChainImageSize', value, QSize)
    #  writes the data member QSize QVulkanWindowPrivate::swapChainImageSize
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate18swapChainImageSize',
        self._valueOf(value),
    )

  @swapChainSupportsReadBack.SET
  def _setSwapChainSupportsReadBack(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QVulkanWindowPrivate::swapChainSupportsReadBack'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('swapChainSupportsReadBack', value, bool)
    #  writes the data member bool
    #      QVulkanWindowPrivate::swapChainSupportsReadBack
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate25swapChainSupportsReadBack',
        value,
    )

  @currentImage.SET
  def _setCurrentImage(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t QVulkanWindowPrivate::currentImage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentImage', value, int)
    #  writes the data member uint32_t QVulkanWindowPrivate::currentImage
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate12currentImage', value,
    )

  @currentFrame.SET
  def _setCurrentFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t QVulkanWindowPrivate::currentFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentFrame', value, int)
    #  writes the data member uint32_t QVulkanWindowPrivate::currentFrame
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate12currentFrame', value,
    )

  @framePending.SET
  def _setFramePending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVulkanWindowPrivate::framePending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('framePending', value, bool)
    #  writes the data member bool QVulkanWindowPrivate::framePending
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate12framePending', value,
    )

  @frameGrabbing.SET
  def _setFrameGrabbing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVulkanWindowPrivate::frameGrabbing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('frameGrabbing', value, bool)
    #  writes the data member bool QVulkanWindowPrivate::frameGrabbing
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate13frameGrabbing', value,
    )

  @frameGrabTargetImage.SET
  def _setFrameGrabTargetImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage
    QVulkanWindowPrivate::frameGrabTargetImage'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QImage
    if not isinstance(value, QImage):
      raise TypeException('frameGrabTargetImage', value, QImage)
    #  writes the data member QImage
    #      QVulkanWindowPrivate::frameGrabTargetImage
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate20frameGrabTargetImage',
        self._valueOf(value),
    )

  @m_clipCorrect.SET
  def _setM_clipCorrect(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 QVulkanWindowPrivate::m_clipCorrect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_clipCorrect', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QVulkanWindowPrivate::m_clipCorrect
    self.uglySide.call(
        'ritual_set_20QVulkanWindowPrivate13m_clipCorrect',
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
    'QVulkanWindowPrivate::QVulkanWindowPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html#QVulkanWindowPrivate
    """
    #  QVulkanWindowPrivate::QVulkanWindowPrivate()
    self._noteCreation(QVulkanWindowPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QVulkanWindowPrivateC1Ev',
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

  def q_func(self) -> Optional[QVulkanWindow]:
    """
    Calls Qt's 'QVulkanWindow *QVulkanWindowPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindowprivate.html#q_func

    Returns
    -------

    Optional[QVulkanWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QVulkanWindow *QVulkanWindowPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QVulkanWindowPrivate6q_funcEv')
    return QVulkanWindow._cuteAt(address)

  def ensureStarted(self) -> None:
    """
    Calls Qt's 'void QVulkanWindowPrivate::ensureStarted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html#ensureStarted
    """
    #  void QVulkanWindowPrivate::ensureStarted()
    self.uglySide.call('ritual_ZN20QVulkanWindowPrivate13ensureStartedEv')

  def init(self) -> None:
    """
    Calls Qt's 'void QVulkanWindowPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindowprivate.html#init
    """
    #  void QVulkanWindowPrivate::init()
    self.uglySide.call('ritual_ZN20QVulkanWindowPrivate4initEv')

  def reset(self) -> None:
    """
    Calls Qt's 'void QVulkanWindowPrivate::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindowprivate.html#reset
    """
    #  void QVulkanWindowPrivate::reset()
    self.uglySide.call('ritual_ZN20QVulkanWindowPrivate5resetEv')

  def createDefaultRenderPass(self) -> bool:
    """
    Calls Qt's 'bool QVulkanWindowPrivate::createDefaultRenderPass()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html#createDefaultRenderPass
    """
    #  bool QVulkanWindowPrivate::createDefaultRenderPass()
    return self.uglySide.call(
        'ritual_ZN20QVulkanWindowPrivate23createDefaultRenderPassEv',
    )

  def recreateSwapChain(self) -> None:
    """
    Calls Qt's 'void QVulkanWindowPrivate::recreateSwapChain()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html#recreateSwapChain
    """
    #  void QVulkanWindowPrivate::recreateSwapChain()
    self.uglySide.call(
        'ritual_ZN20QVulkanWindowPrivate17recreateSwapChainEv',
    )

  @overload(int, int)
  @overload(NoneType, int)
  def chooseTransientImageMemType(
      self,
      img: Optional[int],
      startIndex: int,
  ) -> int:
    """
    Calls Qt's 'uint32_t
    QVulkanWindowPrivate::chooseTransientImageMemType(VkImage img, uint32_t
    startIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html

    Parameters
    ----------

    img : Optional[int]
      The address of a 'struct VkImage_T', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    startIndex : int
      Passed on as it is.
    """
    #  uint32_t QVulkanWindowPrivate::chooseTransientImageMemType(VkImage
    #      img, uint32_t startIndex)
    return self.uglySide.call(
        'ritual_ZN20QVulkanWindowPrivate27chooseTransientImageMemTypeEP9VkI'
        'mage_Tj',
        img, startIndex,
    )

  def createSwapChainResources(self) -> bool:
    """
    Calls Qt's 'bool QVulkanWindowPrivate::createSwapChainResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html#createSwapChainResources
    """
    #  bool QVulkanWindowPrivate::createSwapChainResources()
    return self.uglySide.call(
        'ritual_ZN20QVulkanWindowPrivate24createSwapChainResourcesEv',
    )

  def destroySwapChainResources(self) -> None:
    """
    Calls Qt's 'void QVulkanWindowPrivate::destroySwapChainResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html
    """
    #  void QVulkanWindowPrivate::destroySwapChainResources()
    self.uglySide.call(
        'ritual_ZN20QVulkanWindowPrivate25destroySwapChainResourcesEv',
    )

  def releaseSwapChain(self) -> None:
    """
    Calls Qt's 'void QVulkanWindowPrivate::releaseSwapChain()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html#releaseSwapChain
    """
    #  void QVulkanWindowPrivate::releaseSwapChain()
    self.uglySide.call('ritual_ZN20QVulkanWindowPrivate16releaseSwapChainEv')

  def beginFrame(self) -> None:
    """
    Calls Qt's 'void QVulkanWindowPrivate::beginFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html#beginFrame
    """
    #  void QVulkanWindowPrivate::beginFrame()
    self.uglySide.call('ritual_ZN20QVulkanWindowPrivate10beginFrameEv')

  def endFrame(self) -> None:
    """
    Calls Qt's 'void QVulkanWindowPrivate::endFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanwindowprivate.html#endFrame
    """
    #  void QVulkanWindowPrivate::endFrame()
    self.uglySide.call('ritual_ZN20QVulkanWindowPrivate8endFrameEv')

  def addReadback(self) -> bool:
    """
    Calls Qt's 'bool QVulkanWindowPrivate::addReadback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html#addReadback
    """
    #  bool QVulkanWindowPrivate::addReadback()
    return self.uglySide.call(
        'ritual_ZN20QVulkanWindowPrivate11addReadbackEv',
    )

  def releaseReadbackResources(self) -> None:
    """
    Calls Qt's 'void QVulkanWindowPrivate::releaseReadbackResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html#releaseReadbackResources
    """
    #  void QVulkanWindowPrivate::releaseReadbackResources()
    self.uglySide.call(
        'ritual_ZN20QVulkanWindowPrivate24releaseReadbackResourcesEv',
    )

  def finishBlockingReadback(self) -> None:
    """
    Calls Qt's 'void QVulkanWindowPrivate::finishBlockingReadback()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanwindowprivate.html#finishBlockingReadback
    """
    #  void QVulkanWindowPrivate::finishBlockingReadback()
    self.uglySide.call(
        'ritual_ZN20QVulkanWindowPrivate22finishBlockingReadbackEv',
    )

  @staticmethod
  def checkDeviceLost(*__, **_) -> Never:
    """
    Qt's 'bool QVulkanWindowPrivate::checkDeviceLost(VkResult err)': takes a
    type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QVulkanWindowPrivate.checkDeviceLost' has no cute function yet. "
        "Qt's 'bool QVulkanWindowPrivate::checkDeviceLost(VkResult err)': "
        "takes a type Python has no way to hand over yet.")

  @staticmethod
  def createTransientImage(*__, **_) -> Never:
    """
    Qt's 'bool QVulkanWindowPrivate::createTransientImage(VkFormat format,
    VkImageUsageFlags usage, VkImageAspectFlags aspectMask, VkImage *images,
    VkDeviceMemory *mem, VkImageView *views, int count)': takes a type Python
    has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QVulkanWindowPrivate.createTransientImage' has no cute function "
        "yet. Qt's 'bool "
        "QVulkanWindowPrivate::createTransientImage(VkFormat format, "
        "VkImageUsageFlags usage, VkImageAspectFlags aspectMask, VkImage "
        "*images, VkDeviceMemory *mem, VkImageView *views, int count)': "
        "takes a type Python has no way to hand over yet.")
