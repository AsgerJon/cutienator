"""
QRhiMetalCommandBufferNativeHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares
#  QRhiMetalCommandBufferNativeHandles in 'rhi/qrhi_platform.h', a folder of
#  headers ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QRhiNativeHandles

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QRhiMetalCommandBufferNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiMetalCommandBufferNativeHandles: what Metal
  records the drawing of a QRhiCommandBuffer into, for a program that records
  commands of its own beside Qt's. With a QRhi that draws by Metal:

    cb.beginExternal()
    encoder = cb.nativeHandles().encoder
    cb.endExternal()

  It is built on the cute 'QRhiNativeHandles', as Qt's is on Qt's. A struct
  of C++, which C++ hands around as a copy, so the C++ object behind one a
  program makes is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data members of Qt's struct are attributes, 2 in all, named here with
  what each holds in one just made: 'commandBuffer' (None) and 'encoder'
  (None). It can be made from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - 'commandBuffer' and 'encoder' are addresses, of an 'MTLCommandBuffer' and
    of an 'MTLRenderCommandEncoder', or None. There is an 'encoder' inside a
    pass alone, between 'beginPass' and 'endPass'.
  - What the members name is good while a frame is recorded alone, between
    'beginFrame' and 'endFrame', or between 'beginOffscreenFrame' and
    'endOffscreenFrame'. Ask for it anew in each frame.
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
  __qt_class__ = 'QRhiMetalCommandBufferNativeHandles'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_metal_cb_handles_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of the struct, read and written where the C++
  #  object is.
  commandBuffer = Field()
  encoder = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @commandBuffer.GET
  def _getCommandBuffer(self) -> Optional[int]:
    """
    Reads Qt's data member 'MTLCommandBuffer
    *QRhiMetalCommandBufferNativeHandles::commandBuffer': where the
    'MTLCommandBuffer' is, or None.
    """
    #  reads the data member MTLCommandBuffer
    #      *QRhiMetalCommandBufferNativeHandles::commandBuffer
    return self.uglySide.call(
        'ritual_cute_rhi_metal_cb_handles_command_buffer')

  @encoder.GET
  def _getEncoder(self) -> Optional[int]:
    """
    Reads Qt's data member 'MTLRenderCommandEncoder
    *QRhiMetalCommandBufferNativeHandles::encoder': where the
    'MTLRenderCommandEncoder' is, or None.
    """
    #  reads the data member MTLRenderCommandEncoder
    #      *QRhiMetalCommandBufferNativeHandles::encoder
    return self.uglySide.call('ritual_cute_rhi_metal_cb_handles_encoder')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @commandBuffer.SET
  def _setCommandBuffer(self, value: Optional[int]) -> None:
    """
    Writes Qt's data member 'MTLCommandBuffer
    *QRhiMetalCommandBufferNativeHandles::commandBuffer'. Anything but a
    whole number or None is refused with 'TypeException', one no address can
    be with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkAddress('commandBuffer', value)
    #  writes the data member MTLCommandBuffer
    #      *QRhiMetalCommandBufferNativeHandles::commandBuffer
    self.uglySide.call(
        'ritual_cute_rhi_metal_cb_handles_set_command_buffer', value)

  @encoder.SET
  def _setEncoder(self, value: Optional[int]) -> None:
    """
    Writes Qt's data member 'MTLRenderCommandEncoder
    *QRhiMetalCommandBufferNativeHandles::encoder'. Anything but a whole
    number or None is refused with 'TypeException', one no address can be
    with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkAddress('encoder', value)
    #  writes the data member MTLRenderCommandEncoder
    #      *QRhiMetalCommandBufferNativeHandles::encoder
    self.uglySide.call('ritual_cute_rhi_metal_cb_handles_set_encoder', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiMetalCommandBufferNativeHandles:
    """
    Gives a new QRhiMetalCommandBufferNativeHandles made by C++'s copy
    constructor: a C++ object of its own, which Python owns, holding what
    this one holds.
    """
    return QRhiMetalCommandBufferNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiMetalCommandBufferNativeHandles:
    """As '__copy__': C++ copies a QRhiMetalCommandBufferNativeHandles
    whole."""
    return QRhiMetalCommandBufferNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls C++'s default constructor of QRhiMetalCommandBufferNativeHandles at
    once: one whose members are as the docstring of the class says.

    Raises
    ------

    NotImplementedError
      This is not macOS: Qt has Metal on Apple's systems alone.
    """
    #  QRhiMetalCommandBufferNativeHandles::
    #      QRhiMetalCommandBufferNativeHandles()
    self._noteCreation(
        QRhiMetalCommandBufferNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_metal_cb_handles_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiMetalCommandBufferNativeHandles) -> None:
    """
    Calls C++'s copy constructor of QRhiMetalCommandBufferNativeHandles at
    once, as C++ does. The copy is the program's own, also where 'other' is
    what Qt gave.

    Parameters
    ----------

    other : QRhiMetalCommandBufferNativeHandles
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiMetalCommandBufferNativeHandles::
    #      QRhiMetalCommandBufferNativeHandles(const
    #      QRhiMetalCommandBufferNativeHandles &other)
    self._noteCreation(
        QRhiMetalCommandBufferNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_metal_cb_handles_copy',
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
