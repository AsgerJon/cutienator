"""
QRhiMetalNativeHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiMetalNativeHandles in
#  'rhi/qrhi_platform.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QRhiNativeHandles

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QRhiMetalNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiMetalNativeHandles: the device of Metal a QRhi
  draws with. A QRhi that draws by Metal gives one:

    device = rhi.nativeHandles().dev

  And a program makes one to have a QRhi draw with a device that is there
  already, and hands it to 'QRhi.create' as 'importDevice'.

  It is built on the cute 'QRhiNativeHandles', as Qt's is on Qt's. A struct
  of C++, which C++ hands around as a copy, so the C++ object behind one a
  program makes is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data members of Qt's struct are attributes, 2 in all, named here with
  what each holds in one just made: 'dev' (None) and 'cmdQueue' (None). It
  can be made from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - 'dev' and 'cmdQueue' are addresses, of an 'MTLDevice' and of an
    'MTLCommandQueue', or None. With no 'dev' the QRhi makes its own device,
    with a warning; with no 'cmdQueue' its own queue.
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
  __qt_class__ = 'QRhiMetalNativeHandles'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_metal_native_handles_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of the struct, read and written where the C++
  #  object is.
  dev = Field()
  cmdQueue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev.GET
  def _getDev(self) -> Optional[int]:
    """
    Reads Qt's data member 'MTLDevice *QRhiMetalNativeHandles::dev': where
    the 'MTLDevice' is, or None.
    """
    #  reads the data member MTLDevice *QRhiMetalNativeHandles::dev
    return self.uglySide.call('ritual_cute_rhi_metal_native_handles_dev')

  @cmdQueue.GET
  def _getCmdQueue(self) -> Optional[int]:
    """
    Reads Qt's data member 'MTLCommandQueue
    *QRhiMetalNativeHandles::cmdQueue': where the 'MTLCommandQueue' is, or
    None.
    """
    #  reads the data member MTLCommandQueue
    #      *QRhiMetalNativeHandles::cmdQueue
    return self.uglySide.call(
        'ritual_cute_rhi_metal_native_handles_cmd_queue')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev.SET
  def _setDev(self, value: Optional[int]) -> None:
    """
    Writes Qt's data member 'MTLDevice *QRhiMetalNativeHandles::dev'.
    Anything but a whole number or None is refused with 'TypeException', one
    no address can be with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkAddress('dev', value)
    #  writes the data member MTLDevice *QRhiMetalNativeHandles::dev
    self.uglySide.call('ritual_cute_rhi_metal_native_handles_set_dev', value)

  @cmdQueue.SET
  def _setCmdQueue(self, value: Optional[int]) -> None:
    """
    Writes Qt's data member 'MTLCommandQueue
    *QRhiMetalNativeHandles::cmdQueue'. Anything but a whole number or None
    is refused with 'TypeException', one no address can be with
    'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkAddress('cmdQueue', value)
    #  writes the data member MTLCommandQueue
    #      *QRhiMetalNativeHandles::cmdQueue
    self.uglySide.call(
        'ritual_cute_rhi_metal_native_handles_set_cmd_queue', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiMetalNativeHandles:
    """
    Gives a new QRhiMetalNativeHandles made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiMetalNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiMetalNativeHandles:
    """As '__copy__': C++ copies a QRhiMetalNativeHandles whole."""
    return QRhiMetalNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls C++'s default constructor of QRhiMetalNativeHandles at once: one
    whose members are as the docstring of the class says.

    Raises
    ------

    NotImplementedError
      This is not macOS: Qt has Metal on Apple's systems alone.
    """
    #  QRhiMetalNativeHandles::QRhiMetalNativeHandles()
    self._noteCreation(
        QRhiMetalNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_metal_native_handles_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiMetalNativeHandles) -> None:
    """
    Calls C++'s copy constructor of QRhiMetalNativeHandles at once, as C++
    does. The copy is the program's own, also where 'other' is what Qt gave.

    Parameters
    ----------

    other : QRhiMetalNativeHandles
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiMetalNativeHandles::QRhiMetalNativeHandles(const
    #      QRhiMetalNativeHandles &other)
    self._noteCreation(
        QRhiMetalNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_metal_native_handles_copy',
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
