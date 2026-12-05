"""
QRhiVulkanQueueSubmitParams binding of the Qt C++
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


class QRhiVulkanQueueSubmitParams(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiVulkanQueueSubmitParams: a plain Python object
  standing in front of one C++ QRhiVulkanQueueSubmitParams.

  It is built on the cute 'QRhiNativeHandles', as Qt's
  QRhiVulkanQueueSubmitParams is built on Qt's QRhiNativeHandles, and has
  everything that class has.

  C++ hands a QRhiVulkanQueueSubmitParams around as a copy, so every C++
  QRhiVulkanQueueSubmitParams behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QRhiVulkanQueueSubmitParams yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QRhiVulkanQueueSubmitParams that Python can read are attributes, 6 in all:
  'waitSemaphoreCount', 'waitSemaphores', 'signalSemaphoreCount',
  'signalSemaphores', 'presentWaitSemaphoreCount', 'presentWaitSemaphores';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiVulkanQueueSubmitParams::~QRhiVulkanQueueSubmitParams()': the
    destructor: Python removes its C++ QRhiVulkanQueueSubmitParams by it, and
    has no other use for it.
  - Qt's 'writes the data member VkSemaphore *
    QRhiVulkanQueueSubmitParams::waitSemaphores': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member VkSemaphore *
    QRhiVulkanQueueSubmitParams::signalSemaphores': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member VkSemaphore *
    QRhiVulkanQueueSubmitParams::presentWaitSemaphores': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QRhiVulkanQueueSubmitParams is created at the first use, not by
    'QRhiVulkanQueueSubmitParams(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiVulkanQueueSubmitParams back gives a copy the
    ritual made for Python, in a new cute QRhiVulkanQueueSubmitParams.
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

  #  Qt's '~QRhiVulkanQueueSubmitParams()'. Naming it makes this a value
  #  class: Python owns every C++ QRhiVulkanQueueSubmitParams behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QRhiVulkanQueueSubmitParamsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiVulkanQueueSubmitParams, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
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
    QRhiVulkanQueueSubmitParams::waitSemaphoreCount'.
    """
    #  reads the data member uint32_t
    #      QRhiVulkanQueueSubmitParams::waitSemaphoreCount
    return self.uglySide.call(
        'ritual_get_27QRhiVulkanQueueSubmitParams18waitSemaphoreCount',
    )

  @waitSemaphores.GET
  def _getWaitSemaphores(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkSemaphore *
    QRhiVulkanQueueSubmitParams::waitSemaphores'.
    """
    #  reads the data member VkSemaphore *
    #      QRhiVulkanQueueSubmitParams::waitSemaphores
    return self.uglySide.call(
        'ritual_get_27QRhiVulkanQueueSubmitParams14waitSemaphores',
    )

  @signalSemaphoreCount.GET
  def _getSignalSemaphoreCount(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QRhiVulkanQueueSubmitParams::signalSemaphoreCount'.
    """
    #  reads the data member uint32_t
    #      QRhiVulkanQueueSubmitParams::signalSemaphoreCount
    return self.uglySide.call(
        'ritual_get_27QRhiVulkanQueueSubmitParams20signalSemaphoreCount',
    )

  @signalSemaphores.GET
  def _getSignalSemaphores(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkSemaphore *
    QRhiVulkanQueueSubmitParams::signalSemaphores'.
    """
    #  reads the data member VkSemaphore *
    #      QRhiVulkanQueueSubmitParams::signalSemaphores
    return self.uglySide.call(
        'ritual_get_27QRhiVulkanQueueSubmitParams16signalSemaphores',
    )

  @presentWaitSemaphoreCount.GET
  def _getPresentWaitSemaphoreCount(self) -> int:
    """
    Reads Qt's data member 'uint32_t
    QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount'.
    """
    #  reads the data member uint32_t
    #      QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount
    return self.uglySide.call(
        'ritual_get_27QRhiVulkanQueueSubmitParams25presentWaitSemaphoreCoun'
        't',
    )

  @presentWaitSemaphores.GET
  def _getPresentWaitSemaphores(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkSemaphore *
    QRhiVulkanQueueSubmitParams::presentWaitSemaphores'.
    """
    #  reads the data member VkSemaphore *
    #      QRhiVulkanQueueSubmitParams::presentWaitSemaphores
    return self.uglySide.call(
        'ritual_get_27QRhiVulkanQueueSubmitParams21presentWaitSemaphores',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @waitSemaphoreCount.SET
  def _setWaitSemaphoreCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t
    QRhiVulkanQueueSubmitParams::waitSemaphoreCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('waitSemaphoreCount', value, int)
    #  writes the data member uint32_t
    #      QRhiVulkanQueueSubmitParams::waitSemaphoreCount
    self.uglySide.call(
        'ritual_set_27QRhiVulkanQueueSubmitParams18waitSemaphoreCount',
        value,
    )

  @signalSemaphoreCount.SET
  def _setSignalSemaphoreCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t
    QRhiVulkanQueueSubmitParams::signalSemaphoreCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('signalSemaphoreCount', value, int)
    #  writes the data member uint32_t
    #      QRhiVulkanQueueSubmitParams::signalSemaphoreCount
    self.uglySide.call(
        'ritual_set_27QRhiVulkanQueueSubmitParams20signalSemaphoreCount',
        value,
    )

  @presentWaitSemaphoreCount.SET
  def _setPresentWaitSemaphoreCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t
    QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('presentWaitSemaphoreCount', value, int)
    #  writes the data member uint32_t
    #      QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount
    self.uglySide.call(
        'ritual_set_27QRhiVulkanQueueSubmitParams25presentWaitSemaphoreCoun'
        't',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVulkanQueueSubmitParams:
    """
    Gives a new QRhiVulkanQueueSubmitParams made by Qt's copy constructor: a
    C++ QRhiVulkanQueueSubmitParams of its own, which Python owns, holding
    what this one holds.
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
    Notes what was given, for Qt's
    'QRhiVulkanQueueSubmitParams::QRhiVulkanQueueSubmitParams()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkanqueuesubmitparams.html
    """
    #  QRhiVulkanQueueSubmitParams::QRhiVulkanQueueSubmitParams()
    self._noteCreation(QRhiVulkanQueueSubmitParams, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN27QRhiVulkanQueueSubmitParamsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiVulkanQueueSubmitParams) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVulkanQueueSubmitParams::QRhiVulkanQueueSubmitParams(const
    QRhiVulkanQueueSubmitParams &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkanqueuesubmitparams.html

    Parameters
    ----------

    other : QRhiVulkanQueueSubmitParams
      Passed on as a value: Qt reads the C++ QRhiVulkanQueueSubmitParams,
      which stays Python's own.
    """
    #  QRhiVulkanQueueSubmitParams::QRhiVulkanQueueSubmitParams(const
    #      QRhiVulkanQueueSubmitParams &other)
    self._noteCreation(QRhiVulkanQueueSubmitParams, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN27QRhiVulkanQueueSubmitParamsC1ERKS_',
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
