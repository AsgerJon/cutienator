"""
QRhiVulkanCommandBufferNativeHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares
#  QRhiVulkanCommandBufferNativeHandles in 'rhi/qrhi_platform.h', a folder of
#  headers ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QRhiNativeHandles


class QRhiVulkanCommandBufferNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiVulkanCommandBufferNativeHandles: what Vulkan
  records the drawing of a QRhiCommandBuffer into, for a program that records
  commands of its own beside Qt's. With a QRhi that draws by Vulkan:

    cb.beginExternal()
    commands = cb.nativeHandles().commandBuffer
    cb.endExternal()

  It is built on the cute 'QRhiNativeHandles', as Qt's is on Qt's. A struct
  of C++, which C++ hands around as a copy, so the C++ object behind one a
  program makes is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data member of Qt's struct is an attribute, named here with what it
  holds in one just made: 'commandBuffer' (0). It can be made from Python, in
  2 ways; see '__init__'.

  What to expect
  --------------

  - The 'VkCommandBuffer' is its whole number, 0 for VK_NULL_HANDLE.
  - What the members name is good while a frame is recorded alone, between
    'beginFrame' and 'endFrame', or between 'beginOffscreenFrame' and
    'endOffscreenFrame'. Ask for it anew in each frame.
  - Between 'beginExternal' and 'endExternal' inside a pass it can be another
    one than outside: ask after 'beginExternal'.
  - One a QRhiCommandBuffer gives is inside that command buffer: it keeps it
    alive while it is held, and its members cannot be set ('ReadOnlyError'),
    as in C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiVulkanCommandBufferNativeHandles'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_vulkan_cb_handles_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data member of the struct, read and written where the C++
  #  object is.
  commandBuffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @commandBuffer.GET
  def _getCommandBuffer(self) -> int:
    """
    Reads Qt's data member 'VkCommandBuffer
    QRhiVulkanCommandBufferNativeHandles::commandBuffer': what Vulkan records
    into.
    """
    #  reads the data member VkCommandBuffer
    #      QRhiVulkanCommandBufferNativeHandles::commandBuffer
    return self.uglySide.call(
        'ritual_cute_rhi_vulkan_cb_handles_command_buffer')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @commandBuffer.SET
  def _setCommandBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'VkCommandBuffer
    QRhiVulkanCommandBufferNativeHandles::commandBuffer'. Anything but a
    whole number is refused with 'TypeException', one no handle can be with
    'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('commandBuffer', value, 0, 2 ** 64 - 1)
    #  writes the data member VkCommandBuffer
    #      QRhiVulkanCommandBufferNativeHandles::commandBuffer
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_cb_handles_set_command_buffer', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVulkanCommandBufferNativeHandles:
    """
    Gives a new QRhiVulkanCommandBufferNativeHandles made by C++'s copy
    constructor: a C++ object of its own, which Python owns, holding what
    this one holds.
    """
    return QRhiVulkanCommandBufferNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiVulkanCommandBufferNativeHandles:
    """As '__copy__': C++ copies a QRhiVulkanCommandBufferNativeHandles
    whole."""
    return QRhiVulkanCommandBufferNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls C++'s default constructor of QRhiVulkanCommandBufferNativeHandles
    at once: one whose members are as the docstring of the class says.

    Raises
    ------

    NotImplementedError
      This Qt knows nothing of Vulkan, as Qt for macOS, or the computer had
      no headers of Vulkan when cutienator was summoned.
    """
    #  QRhiVulkanCommandBufferNativeHandles::
    #      QRhiVulkanCommandBufferNativeHandles()
    self._noteCreation(
        QRhiVulkanCommandBufferNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_vulkan_cb_handles_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiVulkanCommandBufferNativeHandles) -> None:
    """
    Calls C++'s copy constructor of QRhiVulkanCommandBufferNativeHandles at
    once, as C++ does. The copy is the program's own, also where 'other' is
    what Qt gave.

    Parameters
    ----------

    other : QRhiVulkanCommandBufferNativeHandles
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiVulkanCommandBufferNativeHandles::
    #      QRhiVulkanCommandBufferNativeHandles(const
    #      QRhiVulkanCommandBufferNativeHandles &other)
    self._noteCreation(
        QRhiVulkanCommandBufferNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_vulkan_cb_handles_copy',
            self._valueOf(other),
        ))
    self._getUglySide()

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
