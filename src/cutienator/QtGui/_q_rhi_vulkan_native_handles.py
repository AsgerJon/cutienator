"""
QRhiVulkanNativeHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiVulkanNativeHandles in
#  'rhi/qrhi_platform.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QRhiNativeHandles, QVulkanInstance

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QRhiVulkanNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiVulkanNativeHandles: the device, the queue and
  the other objects of Vulkan a QRhi draws with. A QRhi that draws by Vulkan
  gives one:

    device = rhi.nativeHandles().dev

  And a program makes one to have a QRhi draw with a device of Vulkan that is
  there already, as that of another library, in the place of one the QRhi
  makes:

    handles = QRhiVulkanNativeHandles()
    handles.physDev = physicalDevice
    handles.dev = device
    handles.gfxQueueFamilyIdx = family
    rhi = QRhi.create(
        QRhi.Implementation.Vulkan, params, QRhi.Flag.NULL, handles)

  It is built on the cute 'QRhiNativeHandles', as Qt's is on Qt's. A struct
  of C++, which C++ hands around as a copy, so the C++ object behind one a
  program makes is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data members of Qt's struct are attributes, 7 in all, named here with
  what each holds in one just made: 'physDev' (0), 'dev' (0),
  'gfxQueueFamilyIdx' (0), 'gfxQueueIdx' (0), 'vmemAllocator' (None),
  'gfxQueue' (0) and 'inst' (None). It can be made from Python, in 2 ways;
  see '__init__'.

  What to expect
  --------------

  - A handle of Vulkan ('physDev', 'dev', 'gfxQueue') is its whole number, 0
    for VK_NULL_HANDLE, as 'QVulkanInstance.vkInstance()' gives one.
  - With 'physDev' alone, the QRhi makes its own device on that graphics
    card. 'dev' is heeded only where 'physDev' is set too.
  - 'gfxQueue' and 'inst' say what a QRhi draws with; 'create' does not read
    them.
  - Nothing here is removed by Qt or by Python: what a member names is the
    program's, and has to be there until the QRhi is gone.
  - One a QRhi gives is inside that QRhi: it keeps the QRhi alive while it is
    held, and its members cannot be set ('ReadOnlyError'), as in C++. A copy
    of it is the program's own.
  - A number that does not fit is refused with 'OverflowError', and anything
    but what a member holds with 'TypeException'; neither reaches C++.
    Whether a number is what it says it is cannot be told: a wrong one ends
    the program, as in C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiVulkanNativeHandles'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_vulkan_native_handles_drop'

  #  Fallback Variables

  #  Private Variables
  #  The cute object whose address the C++ object of a program holds.
  __kept_instance__: Optional[QVulkanInstance] = None

  #  Public Variables
  #  The data members of the struct, read and written where the C++
  #  object is.
  physDev = Field()
  dev = Field()
  gfxQueueFamilyIdx = Field()
  gfxQueueIdx = Field()
  vmemAllocator = Field()
  gfxQueue = Field()
  inst = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @physDev.GET
  def _getPhysDev(self) -> int:
    """
    Reads Qt's data member 'VkPhysicalDevice
    QRhiVulkanNativeHandles::physDev': the graphics card, as Vulkan knows it.
    """
    #  reads the data member VkPhysicalDevice
    #      QRhiVulkanNativeHandles::physDev
    return self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_phys_dev')

  @dev.GET
  def _getDev(self) -> int:
    """
    Reads Qt's data member 'VkDevice QRhiVulkanNativeHandles::dev': the
    device made on it.
    """
    #  reads the data member VkDevice QRhiVulkanNativeHandles::dev
    return self.uglySide.call('ritual_cute_rhi_vulkan_native_handles_dev')

  @gfxQueueFamilyIdx.GET
  def _getGfxQueueFamilyIdx(self) -> int:
    """
    Reads Qt's data member 'quint32
    QRhiVulkanNativeHandles::gfxQueueFamilyIdx': which family of queues the
    queue that draws is of.
    """
    #  reads the data member quint32
    #      QRhiVulkanNativeHandles::gfxQueueFamilyIdx
    return self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_gfx_queue_family_idx')

  @gfxQueueIdx.GET
  def _getGfxQueueIdx(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiVulkanNativeHandles::gfxQueueIdx':
    which queue of that family it is.
    """
    #  reads the data member quint32 QRhiVulkanNativeHandles::gfxQueueIdx
    return self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_gfx_queue_idx')

  @vmemAllocator.GET
  def _getVmemAllocator(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *QRhiVulkanNativeHandles::vmemAllocator':
    where the 'VmaAllocator' is that gives out the memory of the graphics
    card, or None.
    """
    #  reads the data member void *QRhiVulkanNativeHandles::vmemAllocator
    return self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_vmem_allocator')

  @gfxQueue.GET
  def _getGfxQueue(self) -> int:
    """
    Reads Qt's data member 'VkQueue QRhiVulkanNativeHandles::gfxQueue': the
    queue that draws.
    """
    #  reads the data member VkQueue QRhiVulkanNativeHandles::gfxQueue
    return self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_gfx_queue')

  @inst.GET
  def _getInst(self) -> Optional[QVulkanInstance]:
    """
    Reads Qt's data member 'QVulkanInstance *QRhiVulkanNativeHandles::inst':
    the instance of Vulkan the QRhi draws with.

    Returns
    -------

    Optional[QVulkanInstance]
      The cute object that was set, or, in what a QRhi gave, the cute object
      standing for the instance of that QRhi. None for no instance.
    """
    #  reads the data member QVulkanInstance *QRhiVulkanNativeHandles::inst
    address = self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_inst')
    if address is None or self.__held_inside__ is None:
      return self.__kept_instance__
    return QVulkanInstance._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @physDev.SET
  def _setPhysDev(self, value: int) -> None:
    """
    Writes Qt's data member 'VkPhysicalDevice
    QRhiVulkanNativeHandles::physDev'. Anything but a whole number is refused
    with 'TypeException', one no handle can be with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('physDev', value, 0, 2 ** 64 - 1)
    #  writes the data member VkPhysicalDevice
    #      QRhiVulkanNativeHandles::physDev
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_set_phys_dev', value)

  @dev.SET
  def _setDev(self, value: int) -> None:
    """
    Writes Qt's data member 'VkDevice QRhiVulkanNativeHandles::dev'. Anything
    but a whole number is refused with 'TypeException', one no handle can be
    with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('dev', value, 0, 2 ** 64 - 1)
    #  writes the data member VkDevice QRhiVulkanNativeHandles::dev
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_set_dev', value)

  @gfxQueueFamilyIdx.SET
  def _setGfxQueueFamilyIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QRhiVulkanNativeHandles::gfxQueueFamilyIdx'. Anything but a whole number
    is refused with 'TypeException', one that does not fit with
    'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('gfxQueueFamilyIdx', value, 0, 2 ** 32 - 1)
    #  writes the data member quint32
    #      QRhiVulkanNativeHandles::gfxQueueFamilyIdx
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_set_gfx_queue_family_idx',
        value,
    )

  @gfxQueueIdx.SET
  def _setGfxQueueIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiVulkanNativeHandles::gfxQueueIdx'.
    Anything but a whole number is refused with 'TypeException', one that
    does not fit with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('gfxQueueIdx', value, 0, 2 ** 32 - 1)
    #  writes the data member quint32 QRhiVulkanNativeHandles::gfxQueueIdx
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_set_gfx_queue_idx', value)

  @vmemAllocator.SET
  def _setVmemAllocator(self, value: Optional[int]) -> None:
    """
    Writes Qt's data member 'void *QRhiVulkanNativeHandles::vmemAllocator'.
    Anything but a whole number or None is refused with 'TypeException', one
    no address can be with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkAddress('vmemAllocator', value)
    #  writes the data member void *QRhiVulkanNativeHandles::vmemAllocator
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_set_vmem_allocator', value)

  @gfxQueue.SET
  def _setGfxQueue(self, value: int) -> None:
    """
    Writes Qt's data member 'VkQueue QRhiVulkanNativeHandles::gfxQueue'.
    Anything but a whole number is refused with 'TypeException', one no
    handle can be with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('gfxQueue', value, 0, 2 ** 64 - 1)
    #  writes the data member VkQueue QRhiVulkanNativeHandles::gfxQueue
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_set_gfx_queue', value)

  @inst.SET
  def _setInst(self, value: Optional[QVulkanInstance]) -> None:
    """
    Writes Qt's data member 'QVulkanInstance
    *QRhiVulkanNativeHandles::inst', and holds the cute object. Anything but
    a QVulkanInstance or None is refused with 'TypeException'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkOwn('inst', value)
    if value is not None and not isinstance(value, QVulkanInstance):
      raise TypeException('inst', value, QVulkanInstance, type(None))
    #  writes the data member QVulkanInstance *QRhiVulkanNativeHandles::inst
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_native_handles_set_inst',
        self._lentAddressOf(value),
    )
    self.__kept_instance__ = value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVulkanNativeHandles:
    """
    Gives a new QRhiVulkanNativeHandles made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiVulkanNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiVulkanNativeHandles:
    """As '__copy__': C++ copies a QRhiVulkanNativeHandles whole."""
    return QRhiVulkanNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls C++'s default constructor of QRhiVulkanNativeHandles at once: one
    whose members are as the docstring of the class says.

    Raises
    ------

    NotImplementedError
      This Qt knows nothing of Vulkan, as Qt for macOS, or the computer had
      no headers of Vulkan when cutienator was summoned.
    """
    #  QRhiVulkanNativeHandles::QRhiVulkanNativeHandles()
    self._noteCreation(
        QRhiVulkanNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_vulkan_native_handles_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiVulkanNativeHandles) -> None:
    """
    Calls C++'s copy constructor of QRhiVulkanNativeHandles at once, as C++
    does. The copy is the program's own, also where 'other' is what Qt gave.

    Parameters
    ----------

    other : QRhiVulkanNativeHandles
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiVulkanNativeHandles::QRhiVulkanNativeHandles(const
    #      QRhiVulkanNativeHandles &other)
    self._noteCreation(
        QRhiVulkanNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_vulkan_native_handles_copy',
            self._valueOf(other),
        ))
    self._getUglySide()
    self.__kept_instance__ = other.inst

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
