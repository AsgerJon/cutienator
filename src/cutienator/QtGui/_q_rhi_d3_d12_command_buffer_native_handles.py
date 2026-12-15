"""
QRhiD3D12CommandBufferNativeHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares
#  QRhiD3D12CommandBufferNativeHandles in 'rhi/qrhi_platform.h', a folder of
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


class QRhiD3D12CommandBufferNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiD3D12CommandBufferNativeHandles: what Direct 3D
  12 records the drawing of a QRhiCommandBuffer into, for a program that
  records commands of its own beside Qt's. With a QRhi that draws by Direct
  3D 12:

    cb.beginExternal()
    commands = cb.nativeHandles().commandList
    cb.endExternal()

  It is built on the cute 'QRhiNativeHandles', as Qt's is on Qt's. A struct
  of C++, which C++ hands around as a copy, so the C++ object behind one a
  program makes is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data member of Qt's struct is an attribute, named here with what it
  holds in one just made: 'commandList' (None). It can be made from Python,
  in 2 ways; see '__init__'.

  What to expect
  --------------

  - 'commandList' is the address of an 'ID3D12GraphicsCommandList1', or None.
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
  __qt_class__ = 'QRhiD3D12CommandBufferNativeHandles'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_d3d12_cb_handles_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data member of the struct, read and written where the C++
  #  object is.
  commandList = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @commandList.GET
  def _getCommandList(self) -> Optional[int]:
    """
    Reads Qt's data member 'void
    *QRhiD3D12CommandBufferNativeHandles::commandList': where the
    'ID3D12GraphicsCommandList1' is, or None.
    """
    #  reads the data member void
    #      *QRhiD3D12CommandBufferNativeHandles::commandList
    return self.uglySide.call(
        'ritual_cute_rhi_d3d12_cb_handles_command_list')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @commandList.SET
  def _setCommandList(self, value: Optional[int]) -> None:
    """
    Writes Qt's data member 'void
    *QRhiD3D12CommandBufferNativeHandles::commandList'. Anything but a whole
    number or None is refused with 'TypeException', one no address can be
    with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkAddress('commandList', value)
    #  writes the data member void
    #      *QRhiD3D12CommandBufferNativeHandles::commandList
    self.uglySide.call(
        'ritual_cute_rhi_d3d12_cb_handles_set_command_list', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiD3D12CommandBufferNativeHandles:
    """
    Gives a new QRhiD3D12CommandBufferNativeHandles made by C++'s copy
    constructor: a C++ object of its own, which Python owns, holding what
    this one holds.
    """
    return QRhiD3D12CommandBufferNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiD3D12CommandBufferNativeHandles:
    """As '__copy__': C++ copies a QRhiD3D12CommandBufferNativeHandles
    whole."""
    return QRhiD3D12CommandBufferNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls C++'s default constructor of QRhiD3D12CommandBufferNativeHandles at
    once: one whose members are as the docstring of the class says.

    Raises
    ------

    NotImplementedError
      This is not Windows: Qt has Direct 3D there alone.
    """
    #  QRhiD3D12CommandBufferNativeHandles::
    #      QRhiD3D12CommandBufferNativeHandles()
    self._noteCreation(
        QRhiD3D12CommandBufferNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_d3d12_cb_handles_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiD3D12CommandBufferNativeHandles) -> None:
    """
    Calls C++'s copy constructor of QRhiD3D12CommandBufferNativeHandles at
    once, as C++ does. The copy is the program's own, also where 'other' is
    what Qt gave.

    Parameters
    ----------

    other : QRhiD3D12CommandBufferNativeHandles
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiD3D12CommandBufferNativeHandles::
    #      QRhiD3D12CommandBufferNativeHandles(const
    #      QRhiD3D12CommandBufferNativeHandles &other)
    self._noteCreation(
        QRhiD3D12CommandBufferNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_d3d12_cb_handles_copy',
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
