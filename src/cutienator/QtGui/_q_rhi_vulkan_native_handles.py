"""
QRhiVulkanNativeHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QRhiNativeHandles

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiVulkanNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiVulkanNativeHandles: a plain Python object
  standing in front of one C++ QRhiVulkanNativeHandles.

  It is built on the cute 'QRhiNativeHandles', as Qt's
  QRhiVulkanNativeHandles is built on Qt's QRhiNativeHandles, and has
  everything that class has.

  C++ hands a QRhiVulkanNativeHandles around as a copy, so every C++
  QRhiVulkanNativeHandles behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiVulkanNativeHandles yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QRhiVulkanNativeHandles that Python can read are attributes, 7 in all:
  'physDev', 'dev', 'gfxQueueFamilyIdx', 'gfxQueueIdx', 'vmemAllocator',
  'gfxQueue', 'inst'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiVulkanNativeHandles::~QRhiVulkanNativeHandles()': the
    destructor: Python removes its C++ QRhiVulkanNativeHandles by it, and has
    no other use for it.
  - Qt's 'writes the data member VkPhysicalDevice
    QRhiVulkanNativeHandles::physDev': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member VkDevice QRhiVulkanNativeHandles::dev': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void *
    QRhiVulkanNativeHandles::vmemAllocator': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member VkQueue QRhiVulkanNativeHandles::gfxQueue':
    a data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QRhiVulkanNativeHandles is created at the first use, not by
    'QRhiVulkanNativeHandles(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiVulkanNativeHandles back gives a copy the ritual
    made for Python, in a new cute QRhiVulkanNativeHandles.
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

  #  Qt's '~QRhiVulkanNativeHandles()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiVulkanNativeHandles behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QRhiVulkanNativeHandlesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiVulkanNativeHandles, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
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
  def _getPhysDev(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkPhysicalDevice
    QRhiVulkanNativeHandles::physDev'.
    """
    #  reads the data member VkPhysicalDevice
    #      QRhiVulkanNativeHandles::physDev
    return self.uglySide.call('ritual_get_23QRhiVulkanNativeHandles7physDev')

  @dev.GET
  def _getDev(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkDevice QRhiVulkanNativeHandles::dev'.
    """
    #  reads the data member VkDevice QRhiVulkanNativeHandles::dev
    return self.uglySide.call('ritual_get_23QRhiVulkanNativeHandles3dev')

  @gfxQueueFamilyIdx.GET
  def _getGfxQueueFamilyIdx(self) -> int:
    """
    Reads Qt's data member 'quint32
    QRhiVulkanNativeHandles::gfxQueueFamilyIdx'.
    """
    #  reads the data member quint32
    #      QRhiVulkanNativeHandles::gfxQueueFamilyIdx
    return self.uglySide.call(
        'ritual_get_23QRhiVulkanNativeHandles17gfxQueueFamilyIdx',
    )

  @gfxQueueIdx.GET
  def _getGfxQueueIdx(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiVulkanNativeHandles::gfxQueueIdx'.
    """
    #  reads the data member quint32 QRhiVulkanNativeHandles::gfxQueueIdx
    return self.uglySide.call(
        'ritual_get_23QRhiVulkanNativeHandles11gfxQueueIdx',
    )

  @vmemAllocator.GET
  def _getVmemAllocator(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QRhiVulkanNativeHandles::vmemAllocator'.
    """
    #  reads the data member void * QRhiVulkanNativeHandles::vmemAllocator
    return self.uglySide.call(
        'ritual_get_23QRhiVulkanNativeHandles13vmemAllocator',
    )

  @gfxQueue.GET
  def _getGfxQueue(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkQueue QRhiVulkanNativeHandles::gfxQueue'.
    """
    #  reads the data member VkQueue QRhiVulkanNativeHandles::gfxQueue
    return self.uglySide.call(
        'ritual_get_23QRhiVulkanNativeHandles8gfxQueue',
    )

  @inst.GET
  def _getInst(self) -> Optional[QVulkanInstance]:
    """
    Reads Qt's data member 'QVulkanInstance * QRhiVulkanNativeHandles::inst'.
    """
    #  reads the data member QVulkanInstance * QRhiVulkanNativeHandles::inst
    address = self.uglySide.call('ritual_get_23QRhiVulkanNativeHandles4inst')
    from . import QVulkanInstance
    return QVulkanInstance._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @gfxQueueFamilyIdx.SET
  def _setGfxQueueFamilyIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QRhiVulkanNativeHandles::gfxQueueFamilyIdx'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gfxQueueFamilyIdx', value, int)
    #  writes the data member quint32
    #      QRhiVulkanNativeHandles::gfxQueueFamilyIdx
    self.uglySide.call(
        'ritual_set_23QRhiVulkanNativeHandles17gfxQueueFamilyIdx', value,
    )

  @gfxQueueIdx.SET
  def _setGfxQueueIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiVulkanNativeHandles::gfxQueueIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gfxQueueIdx', value, int)
    #  writes the data member quint32 QRhiVulkanNativeHandles::gfxQueueIdx
    self.uglySide.call(
        'ritual_set_23QRhiVulkanNativeHandles11gfxQueueIdx', value,
    )

  @inst.SET
  def _setInst(self, value: QVulkanInstance) -> None:
    """
    Writes Qt's data member 'QVulkanInstance *
    QRhiVulkanNativeHandles::inst'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QVulkanInstance
    if not isinstance(value, (QVulkanInstance, NoneType)):
      raise TypeException('inst', value, QVulkanInstance, NoneType)
    #  writes the data member QVulkanInstance * QRhiVulkanNativeHandles::inst
    self.uglySide.call(
        'ritual_set_23QRhiVulkanNativeHandles4inst', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVulkanNativeHandles:
    """
    Gives a new QRhiVulkanNativeHandles made by Qt's copy constructor: a C++
    QRhiVulkanNativeHandles of its own, which Python owns, holding what this
    one holds.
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
    Notes what was given, for Qt's
    'QRhiVulkanNativeHandles::QRhiVulkanNativeHandles()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkannativehandles.html
    """
    #  QRhiVulkanNativeHandles::QRhiVulkanNativeHandles()
    self._noteCreation(QRhiVulkanNativeHandles, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QRhiVulkanNativeHandlesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiVulkanNativeHandles) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVulkanNativeHandles::QRhiVulkanNativeHandles(const
    QRhiVulkanNativeHandles &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkannativehandles.html

    Parameters
    ----------

    other : QRhiVulkanNativeHandles
      Passed on as a value: Qt reads the C++ QRhiVulkanNativeHandles, which
      stays Python's own.
    """
    #  QRhiVulkanNativeHandles::QRhiVulkanNativeHandles(const
    #      QRhiVulkanNativeHandles &other)
    self._noteCreation(QRhiVulkanNativeHandles, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QRhiVulkanNativeHandlesC1ERKS_',
        self._valueOf(other),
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
