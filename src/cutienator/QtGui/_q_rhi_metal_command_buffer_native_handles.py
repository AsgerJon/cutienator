"""
QRhiMetalCommandBufferNativeHandles binding of the Qt C++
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


class QRhiMetalCommandBufferNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiMetalCommandBufferNativeHandles: a plain Python
  object standing in front of one C++ QRhiMetalCommandBufferNativeHandles.

  It is built on the cute 'QRhiNativeHandles', as Qt's
  QRhiMetalCommandBufferNativeHandles is built on Qt's QRhiNativeHandles, and
  has everything that class has.

  C++ hands a QRhiMetalCommandBufferNativeHandles around as a copy, so every
  C++ QRhiMetalCommandBufferNativeHandles behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QRhiMetalCommandBufferNativeHandles yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRhiMetalCommandBufferNativeHandles that Python can read are attributes, 2
  in all: 'commandBuffer', 'encoder'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiMetalCommandBufferNativeHandles::
    ~QRhiMetalCommandBufferNativeHandles()': the destructor: Python removes
    its C++ QRhiMetalCommandBufferNativeHandles by it, and has no other use
    for it.
  - Qt's 'writes the data member MTLCommandBuffer *
    QRhiMetalCommandBufferNativeHandles::commandBuffer': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member MTLRenderCommandEncoder *
    QRhiMetalCommandBufferNativeHandles::encoder': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QRhiMetalCommandBufferNativeHandles is created at the first use,
    not by 'QRhiMetalCommandBufferNativeHandles(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiMetalCommandBufferNativeHandles back gives a copy
    the ritual made for Python, in a new cute
    QRhiMetalCommandBufferNativeHandles.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiMetalCommandBufferNativeHandles'

  #  Qt's '~QRhiMetalCommandBufferNativeHandles()'. Naming it makes this a
  #  value class: Python owns every C++ QRhiMetalCommandBufferNativeHandles
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN35QRhiMetalCommandBufferNativeHandlesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiMetalCommandBufferNativeHandles, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  commandBuffer = Field()
  encoder = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @commandBuffer.GET
  def _getCommandBuffer(self) -> Optional[int]:
    """
    Reads Qt's data member 'MTLCommandBuffer *
    QRhiMetalCommandBufferNativeHandles::commandBuffer'.
    """
    #  reads the data member MTLCommandBuffer *
    #      QRhiMetalCommandBufferNativeHandles::commandBuffer
    return self.uglySide.call(
        'ritual_get_35QRhiMetalCommandBufferNativeHandles13commandBuffer',
    )

  @encoder.GET
  def _getEncoder(self) -> Optional[int]:
    """
    Reads Qt's data member 'MTLRenderCommandEncoder *
    QRhiMetalCommandBufferNativeHandles::encoder'.
    """
    #  reads the data member MTLRenderCommandEncoder *
    #      QRhiMetalCommandBufferNativeHandles::encoder
    return self.uglySide.call(
        'ritual_get_35QRhiMetalCommandBufferNativeHandles7encoder',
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

  def __copy__(self) -> QRhiMetalCommandBufferNativeHandles:
    """
    Gives a new QRhiMetalCommandBufferNativeHandles made by Qt's copy
    constructor: a C++ QRhiMetalCommandBufferNativeHandles of its own, which
    Python owns, holding what this one holds.
    """
    return QRhiMetalCommandBufferNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiMetalCommandBufferNativeHandles:
    """As '__copy__': C++ copies a QRhiMetalCommandBufferNativeHandles whole."""
    return QRhiMetalCommandBufferNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRhiMetalCommandBufferNativeHandles::
    QRhiMetalCommandBufferNativeHandles()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhimetalcommandbuffernativehandles.html
    """
    #  QRhiMetalCommandBufferNativeHandles::
    #      QRhiMetalCommandBufferNativeHandles()
    self._noteCreation(
        QRhiMetalCommandBufferNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN35QRhiMetalCommandBufferNativeHandlesC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiMetalCommandBufferNativeHandles) -> None:
    """
    Notes what was given, for Qt's 'QRhiMetalCommandBufferNativeHandles::
    QRhiMetalCommandBufferNativeHandles(const
    QRhiMetalCommandBufferNativeHandles &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhimetalcommandbuffernativehandles.html

    Parameters
    ----------

    other : QRhiMetalCommandBufferNativeHandles
      Passed on as a value: Qt reads the C++
      QRhiMetalCommandBufferNativeHandles, which stays Python's own.
    """
    #  QRhiMetalCommandBufferNativeHandles::
    #      QRhiMetalCommandBufferNativeHandles(const
    #      QRhiMetalCommandBufferNativeHandles &other)
    self._noteCreation(
        QRhiMetalCommandBufferNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN35QRhiMetalCommandBufferNativeHandlesC1ERKS_',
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
