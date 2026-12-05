"""
QRhiVulkanRenderPassNativeHandles binding of the Qt C++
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

from ..occult import Rituals
from . import QRhiNativeHandles

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QRhiVulkanRenderPassNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiVulkanRenderPassNativeHandles: a plain Python
  object standing in front of one C++ QRhiVulkanRenderPassNativeHandles.

  It is built on the cute 'QRhiNativeHandles', as Qt's
  QRhiVulkanRenderPassNativeHandles is built on Qt's QRhiNativeHandles, and
  has everything that class has.

  C++ hands a QRhiVulkanRenderPassNativeHandles around as a copy, so every
  C++ QRhiVulkanRenderPassNativeHandles behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QRhiVulkanRenderPassNativeHandles yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRhiVulkanRenderPassNativeHandles that Python can read are attributes, 1 in
  all: 'renderPass'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QRhiVulkanRenderPassNativeHandles::~QRhiVulkanRenderPassNativeHandles(
    )': the destructor: Python removes its C++
    QRhiVulkanRenderPassNativeHandles by it, and has no other use for it.
  - Qt's 'writes the data member VkRenderPass
    QRhiVulkanRenderPassNativeHandles::renderPass': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QRhiVulkanRenderPassNativeHandles is created at the first use,
    not by 'QRhiVulkanRenderPassNativeHandles(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiVulkanRenderPassNativeHandles back gives a copy
    the ritual made for Python, in a new cute
    QRhiVulkanRenderPassNativeHandles.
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

  #  Qt's '~QRhiVulkanRenderPassNativeHandles()'. Naming it makes this a
  #  value class: Python owns every C++ QRhiVulkanRenderPassNativeHandles
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QRhiVulkanRenderPassNativeHandlesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiVulkanRenderPassNativeHandles, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  renderPass = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderPass.GET
  def _getRenderPass(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkRenderPass
    QRhiVulkanRenderPassNativeHandles::renderPass'.
    """
    #  reads the data member VkRenderPass
    #      QRhiVulkanRenderPassNativeHandles::renderPass
    return self.uglySide.call(
        'ritual_get_33QRhiVulkanRenderPassNativeHandles10renderPass',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVulkanRenderPassNativeHandles:
    """
    Gives a new QRhiVulkanRenderPassNativeHandles made by Qt's copy
    constructor: a C++ QRhiVulkanRenderPassNativeHandles of its own, which
    Python owns, holding what this one holds.
    """
    return QRhiVulkanRenderPassNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiVulkanRenderPassNativeHandles:
    """As '__copy__': C++ copies a QRhiVulkanRenderPassNativeHandles whole."""
    return QRhiVulkanRenderPassNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVulkanRenderPassNativeHandles::QRhiVulkanRenderPassNativeHandles()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkanrenderpassnativehandles.html
    """
    #  QRhiVulkanRenderPassNativeHandles::QRhiVulkanRenderPassNativeHandles()
    self._noteCreation(
        QRhiVulkanRenderPassNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN33QRhiVulkanRenderPassNativeHandlesC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiVulkanRenderPassNativeHandles) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVulkanRenderPassNativeHandles::QRhiVulkanRenderPassNativeHandles(
    const QRhiVulkanRenderPassNativeHandles &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkanrenderpassnativehandles.html

    Parameters
    ----------

    other : QRhiVulkanRenderPassNativeHandles
      Passed on as a value: Qt reads the C++
      QRhiVulkanRenderPassNativeHandles, which stays Python's own.
    """
    #  QRhiVulkanRenderPassNativeHandles::
    #      QRhiVulkanRenderPassNativeHandles(const
    #      QRhiVulkanRenderPassNativeHandles &other)
    self._noteCreation(
        QRhiVulkanRenderPassNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN33QRhiVulkanRenderPassNativeHandlesC1ERKS_',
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
