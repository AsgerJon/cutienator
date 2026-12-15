"""
QRhiVulkanRenderPassNativeHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiVulkanRenderPassNativeHandles
#  in 'rhi/qrhi_platform.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QRhiNativeHandles


class QRhiVulkanRenderPassNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiVulkanRenderPassNativeHandles: what Vulkan knows
  a QRhiRenderPassDescriptor by, for a program that makes a pipeline of its
  own for the same pass. With a QRhi that draws by Vulkan:

    renderPass = descriptor.nativeHandles().renderPass

  It is built on the cute 'QRhiNativeHandles', as Qt's is on Qt's. A struct
  of C++, which C++ hands around as a copy, so the C++ object behind one a
  program makes is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data member of Qt's struct is an attribute, named here with what it
  holds in one just made: 'renderPass' (0). It can be made from Python, in 2
  ways; see '__init__'.

  What to expect
  --------------

  - The 'VkRenderPass' is its whole number, 0 for VK_NULL_HANDLE. It goes
    with the QRhiRenderPassDescriptor.
  - One a QRhiRenderPassDescriptor gives is inside that descriptor: it keeps
    it alive while it is held, and its member cannot be set
    ('ReadOnlyError'), as in C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiVulkanRenderPassNativeHandles'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_vulkan_rp_handles_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data member of the struct, read and written where the C++
  #  object is.
  renderPass = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderPass.GET
  def _getRenderPass(self) -> int:
    """
    Reads Qt's data member 'VkRenderPass
    QRhiVulkanRenderPassNativeHandles::renderPass': the pass, as Vulkan knows
    it.
    """
    #  reads the data member VkRenderPass
    #      QRhiVulkanRenderPassNativeHandles::renderPass
    return self.uglySide.call(
        'ritual_cute_rhi_vulkan_rp_handles_render_pass')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderPass.SET
  def _setRenderPass(self, value: int) -> None:
    """
    Writes Qt's data member 'VkRenderPass
    QRhiVulkanRenderPassNativeHandles::renderPass'. Anything but a whole
    number is refused with 'TypeException', one no handle can be with
    'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('renderPass', value, 0, 2 ** 64 - 1)
    #  writes the data member VkRenderPass
    #      QRhiVulkanRenderPassNativeHandles::renderPass
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_rp_handles_set_render_pass', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVulkanRenderPassNativeHandles:
    """
    Gives a new QRhiVulkanRenderPassNativeHandles made by C++'s copy
    constructor: a C++ object of its own, which Python owns, holding what
    this one holds.
    """
    return QRhiVulkanRenderPassNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiVulkanRenderPassNativeHandles:
    """As '__copy__': C++ copies a QRhiVulkanRenderPassNativeHandles
    whole."""
    return QRhiVulkanRenderPassNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls C++'s default constructor of QRhiVulkanRenderPassNativeHandles at
    once: one whose members are as the docstring of the class says.

    Raises
    ------

    NotImplementedError
      This Qt knows nothing of Vulkan, as Qt for macOS, or the computer had
      no headers of Vulkan when cutienator was summoned.
    """
    #  QRhiVulkanRenderPassNativeHandles::
    #      QRhiVulkanRenderPassNativeHandles()
    self._noteCreation(
        QRhiVulkanRenderPassNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_vulkan_rp_handles_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiVulkanRenderPassNativeHandles) -> None:
    """
    Calls C++'s copy constructor of QRhiVulkanRenderPassNativeHandles at
    once, as C++ does. The copy is the program's own, also where 'other' is
    what Qt gave.

    Parameters
    ----------

    other : QRhiVulkanRenderPassNativeHandles
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiVulkanRenderPassNativeHandles::
    #      QRhiVulkanRenderPassNativeHandles(const
    #      QRhiVulkanRenderPassNativeHandles &other)
    self._noteCreation(
        QRhiVulkanRenderPassNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_vulkan_rp_handles_copy',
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
