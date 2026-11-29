"""
QRhiVulkanCommandBufferNativeHandles binding of the Qt C++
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

from ..occult import Rituals
from . import QRhiNativeHandles


class QRhiVulkanCommandBufferNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiVulkanCommandBufferNativeHandles: a plain Python
  object standing in front of one C++ QRhiVulkanCommandBufferNativeHandles.

  It is built on the cute 'QRhiNativeHandles', as Qt's
  QRhiVulkanCommandBufferNativeHandles is built on Qt's QRhiNativeHandles,
  and has everything that class has.

  C++ hands a QRhiVulkanCommandBufferNativeHandles around as a copy, so every
  C++ QRhiVulkanCommandBufferNativeHandles behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QRhiVulkanCommandBufferNativeHandles yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiVulkanCommandBufferNativeHandles::
    ~QRhiVulkanCommandBufferNativeHandles()': the destructor: Python removes
    its C++ QRhiVulkanCommandBufferNativeHandles by it, and has no other use
    for it.
  - Qt's 'reads the data member VkCommandBuffer
    QRhiVulkanCommandBufferNativeHandles::commandBuffer': gives
    'VkCommandBuffer', which has no cute class yet.

  What to expect
  --------------

  - The C++ QRhiVulkanCommandBufferNativeHandles is created at the first use,
    not by 'QRhiVulkanCommandBufferNativeHandles(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiVulkanCommandBufferNativeHandles back gives a
    copy the ritual made for Python, in a new cute
    QRhiVulkanCommandBufferNativeHandles.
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

  #  Qt's '~QRhiVulkanCommandBufferNativeHandles()'. Naming it makes this a
  #  value class: Python owns every C++ QRhiVulkanCommandBufferNativeHandles
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN36QRhiVulkanCommandBufferNativeHandlesD1Ev'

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

  def __copy__(self) -> QRhiVulkanCommandBufferNativeHandles:
    """
    Gives a new QRhiVulkanCommandBufferNativeHandles made by Qt's copy
    constructor: a C++ QRhiVulkanCommandBufferNativeHandles of its own, which
    Python owns, holding what this one holds.
    """
    return QRhiVulkanCommandBufferNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiVulkanCommandBufferNativeHandles:
    """As '__copy__': C++ copies a QRhiVulkanCommandBufferNativeHandles whole."""
    return QRhiVulkanCommandBufferNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRhiVulkanCommandBufferNativeHandles::
    QRhiVulkanCommandBufferNativeHandles()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkancommandbuffernativehandles.html
    """
    #  QRhiVulkanCommandBufferNativeHandles::
    #      QRhiVulkanCommandBufferNativeHandles()
    self._noteCreation(
        QRhiVulkanCommandBufferNativeHandles, lambda: Rituals.call(
            'ritual_ZN36QRhiVulkanCommandBufferNativeHandlesC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiVulkanCommandBufferNativeHandles) -> None:
    """
    Notes what was given, for Qt's 'QRhiVulkanCommandBufferNativeHandles::
    QRhiVulkanCommandBufferNativeHandles(const
    QRhiVulkanCommandBufferNativeHandles &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkancommandbuffernativehandles.html

    Parameters
    ----------

    other : QRhiVulkanCommandBufferNativeHandles
      Passed on as a value: Qt reads the C++
      QRhiVulkanCommandBufferNativeHandles, which stays Python's own.
    """
    #  QRhiVulkanCommandBufferNativeHandles::
    #      QRhiVulkanCommandBufferNativeHandles(const
    #      QRhiVulkanCommandBufferNativeHandles &other)
    self._noteCreation(
        QRhiVulkanCommandBufferNativeHandles, lambda: Rituals.call(
            'ritual_ZN36QRhiVulkanCommandBufferNativeHandlesC1ERKS_',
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
