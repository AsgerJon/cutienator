"""
QRhiVulkanQueueSubmitParams binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiVulkanQueueSubmitParams in
#  'rhi/qrhi_platform.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QRhiNativeHandles

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple


class QRhiVulkanQueueSubmitParams(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiVulkanQueueSubmitParams: the semaphores of
  Vulkan the next work a QRhi hands to the graphics card waits for and
  signals, for a program that has the graphics card do work of its own
  beside Qt's and needs the two in order. With a QRhi that draws by Vulkan:

    params = QRhiVulkanQueueSubmitParams()
    params.waitSemaphores = [mineIsDone]
    params.signalSemaphores = [qtIsDone]
    rhi.setQueueSubmitParams(params)

  It is built on the cute 'QRhiNativeHandles', as Qt's is on Qt's. A struct
  of C++, which C++ hands around as a copy, so the C++ object behind one a
  program makes is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data members of Qt's struct are attributes, 6 in all:
  'waitSemaphores', 'signalSemaphores' and 'presentWaitSemaphores', each ()
  in one just made, and beside each how many there are,
  'waitSemaphoreCount', 'signalSemaphoreCount' and
  'presentWaitSemaphoreCount', each 0. It can be made from Python, in 2
  ways; see '__init__'.

  What each is for
  ----------------

  - 'waitSemaphores': the graphics card begins the work once each of these
    is signalled.
  - 'signalSemaphores': it signals each of these once the work is done.
  - 'presentWaitSemaphores': what was drawn into a window is shown once
    each of these is signalled.

  What to expect
  --------------

  - Other than in C++, where a program hands over where an array is and, in
    another member, how many it holds: here a list or tuple of whole numbers
    is set, each the number of a 'VkSemaphore', and the count follows it. A
    count cannot be set ('ReadOnlyError'). What is read is a tuple.
  - A semaphore of 0, which is VK_NULL_HANDLE, is refused with
    'ValueError', as Vulkan knows none; a number no handle can be with
    'OverflowError'; anything else that is no list or tuple of whole
    numbers with 'TypeException'. Nothing is written then.
  - Qt copies the numbers as 'setQueueSubmitParams' is called. The
    semaphores are the program's, and have to be there until the graphics
    card is done with them.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiVulkanQueueSubmitParams'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_vulkan_submit_params_drop'

  #  Fallback Variables

  #  Private Variables
  #  The arrays of C whose addresses the C++ object holds. None is written
  #  to after it was made, so a copy of this object shares them.
  __kept_wait__: Optional[ctypes.Array] = None
  __kept_signal__: Optional[ctypes.Array] = None
  __kept_present__: Optional[ctypes.Array] = None

  #  Public Variables
  #  The data members of the struct, read and written where the C++
  #  object is.
  waitSemaphoreCount = Field()
  waitSemaphores = Field()
  signalSemaphoreCount = Field()
  signalSemaphores = Field()
  presentWaitSemaphoreCount = Field()
  presentWaitSemaphores = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @waitSemaphoreCount.GET
  def _getWaitSemaphoreCount(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QRhiVulkanQueueSubmitParams::waitSemaphoreCount': how many semaphores
    'waitSemaphores' holds.
    """
    #  reads the data member uint32_t
    #      QRhiVulkanQueueSubmitParams::waitSemaphoreCount
    return self.uglySide.call(
        'ritual_cute_rhi_vulkan_submit_params_wait_semaphore_count')

  @waitSemaphores.GET
  def _getWaitSemaphores(self) -> Tuple[int, ...]:
    """
    Reads Qt's data member 'VkSemaphore
    *QRhiVulkanQueueSubmitParams::waitSemaphores': what the work waits for,
    each semaphore as its whole number.
    """
    #  reads the data member VkSemaphore
    #      *QRhiVulkanQueueSubmitParams::waitSemaphores
    return self._numbersAt(self.uglySide.call(
        'ritual_cute_rhi_vulkan_submit_params_wait_semaphores',
    ), self.waitSemaphoreCount)

  @signalSemaphoreCount.GET
  def _getSignalSemaphoreCount(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QRhiVulkanQueueSubmitParams::signalSemaphoreCount': how many semaphores
    'signalSemaphores' holds.
    """
    #  reads the data member uint32_t
    #      QRhiVulkanQueueSubmitParams::signalSemaphoreCount
    return self.uglySide.call(
        'ritual_cute_rhi_vulkan_submit_params_signal_semaphore_count')

  @signalSemaphores.GET
  def _getSignalSemaphores(self) -> Tuple[int, ...]:
    """
    Reads Qt's data member 'VkSemaphore
    *QRhiVulkanQueueSubmitParams::signalSemaphores': what is signalled once
    the work is done, each semaphore as its whole number.
    """
    #  reads the data member VkSemaphore
    #      *QRhiVulkanQueueSubmitParams::signalSemaphores
    return self._numbersAt(self.uglySide.call(
        'ritual_cute_rhi_vulkan_submit_params_signal_semaphores',
    ), self.signalSemaphoreCount)

  @presentWaitSemaphoreCount.GET
  def _getPresentWaitSemaphoreCount(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount': how many
    semaphores 'presentWaitSemaphores' holds.
    """
    #  reads the data member uint32_t
    #      QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount
    return self.uglySide.call(
        'ritual_cute_rhi_vulkan_submit_params_present_wait_semaphore_count')

  @presentWaitSemaphores.GET
  def _getPresentWaitSemaphores(self) -> Tuple[int, ...]:
    """
    Reads Qt's data member 'VkSemaphore
    *QRhiVulkanQueueSubmitParams::presentWaitSemaphores': what showing the
    window waits for, each semaphore as its whole number.
    """
    #  reads the data member VkSemaphore
    #      *QRhiVulkanQueueSubmitParams::presentWaitSemaphores
    return self._numbersAt(self.uglySide.call(
        'ritual_cute_rhi_vulkan_submit_params_present_wait_semaphores',
    ), self.presentWaitSemaphoreCount)

  @staticmethod
  def _numbersAt(address: Optional[int], count: int) -> Tuple[int, ...]:
    """Reads as many numbers of 64 bits as there are at an address."""
    if address is None:
      return ()
    return (*(ctypes.c_uint64 * count).from_address(address),)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @waitSemaphores.SET
  def _setWaitSemaphores(self, value: Tuple[int, ...]) -> None:
    """
    Writes Qt's data members 'VkSemaphore
    *QRhiVulkanQueueSubmitParams::waitSemaphores' and 'uint32_t
    QRhiVulkanQueueSubmitParams::waitSemaphoreCount'. The class docstring
    says what is refused.
    """
    array = self._arrayOf('waitSemaphores', value)
    #  writes the data members VkSemaphore
    #      *QRhiVulkanQueueSubmitParams::waitSemaphores and uint32_t
    #      QRhiVulkanQueueSubmitParams::waitSemaphoreCount
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_submit_params_set_wait_semaphores',
        ctypes.addressof(array) if array else None, len(array),
    )
    self.__kept_wait__ = array

  @signalSemaphores.SET
  def _setSignalSemaphores(self, value: Tuple[int, ...]) -> None:
    """
    Writes Qt's data members 'VkSemaphore
    *QRhiVulkanQueueSubmitParams::signalSemaphores' and 'uint32_t
    QRhiVulkanQueueSubmitParams::signalSemaphoreCount'. The class docstring
    says what is refused.
    """
    array = self._arrayOf('signalSemaphores', value)
    #  writes the data members VkSemaphore
    #      *QRhiVulkanQueueSubmitParams::signalSemaphores and uint32_t
    #      QRhiVulkanQueueSubmitParams::signalSemaphoreCount
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_submit_params_set_signal_semaphores',
        ctypes.addressof(array) if array else None, len(array),
    )
    self.__kept_signal__ = array

  @presentWaitSemaphores.SET
  def _setPresentWaitSemaphores(self, value: Tuple[int, ...]) -> None:
    """
    Writes Qt's data members 'VkSemaphore
    *QRhiVulkanQueueSubmitParams::presentWaitSemaphores' and 'uint32_t
    QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount'. The class
    docstring says what is refused.
    """
    array = self._arrayOf('presentWaitSemaphores', value)
    #  writes the data members VkSemaphore
    #      *QRhiVulkanQueueSubmitParams::presentWaitSemaphores and uint32_t
    #      QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_submit_params_set_present_wait_semaphores',
        ctypes.addressof(array) if array else None, len(array),
    )
    self.__kept_present__ = array

  def _arrayOf(self, name: str, value: Any) -> ctypes.Array:
    """
    Makes an array of C of the semaphores a data member is set to.

    Raises
    ------

    TypeException
      'value' is no list or tuple, or holds what is no whole number.

    OverflowError
      A number is below 0 or has more than 64 bits.

    ValueError
      A number is 0, which is no semaphore.
    """
    if not isinstance(value, (list, tuple)):
      raise TypeException(name, value, list, tuple)
    for one in value:
      self._checkNumber(name, one, 0, 2 ** 64 - 1)
      if not one:
        infoSpec = """'%s.%s' was handed a semaphore of 0, which is
        VK_NULL_HANDLE, and Vulkan takes semaphores alone there."""
        info = infoSpec % (type(self).__name__, name)
        raise ValueError(' '.join(info.split()))
    return (ctypes.c_uint64 * len(value))(*value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVulkanQueueSubmitParams:
    """
    Gives a new QRhiVulkanQueueSubmitParams made by C++'s copy constructor: a
    C++ object of its own, which Python owns, holding what this one holds.
    """
    return QRhiVulkanQueueSubmitParams(self)

  def __deepcopy__(self, memo: dict) -> QRhiVulkanQueueSubmitParams:
    """As '__copy__': C++ copies a QRhiVulkanQueueSubmitParams whole."""
    return QRhiVulkanQueueSubmitParams(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls Qt's 'QRhiVulkanQueueSubmitParams::QRhiVulkanQueueSubmitParams()'
    at once: one with no semaphores.

    Raises
    ------

    NotImplementedError
      This Qt knows nothing of Vulkan, as Qt for macOS, or the computer had
      no headers of Vulkan when cutienator was summoned.
    """
    #  QRhiVulkanQueueSubmitParams::QRhiVulkanQueueSubmitParams()
    self._noteCreation(
        QRhiVulkanQueueSubmitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_vulkan_submit_params_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiVulkanQueueSubmitParams) -> None:
    """
    Calls C++'s copy constructor of QRhiVulkanQueueSubmitParams at once, as
    C++ does. The copy names the same semaphores, and goes on naming them
    when 'other' is set to others.

    Parameters
    ----------

    other : QRhiVulkanQueueSubmitParams
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiVulkanQueueSubmitParams::QRhiVulkanQueueSubmitParams(const
    #      QRhiVulkanQueueSubmitParams &other)
    self._noteCreation(
        QRhiVulkanQueueSubmitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_vulkan_submit_params_copy',
            self._valueOf(other),
        ))
    self._getUglySide()
    self.__kept_wait__ = other.__kept_wait__
    self.__kept_signal__ = other.__kept_signal__
    self.__kept_present__ = other.__kept_present__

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
