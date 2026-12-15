"""
QRhiD3D12NativeHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiD3D12NativeHandles in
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


class QRhiD3D12NativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiD3D12NativeHandles: the device of Direct 3D 12 a
  QRhi draws with. A QRhi that draws by Direct 3D 12 gives one:

    device = rhi.nativeHandles().dev

  And a program makes one to have a QRhi draw with a device that is there
  already, or on a graphics card the program names, and hands it to
  'QRhi.create' as 'importDevice'.

  It is built on the cute 'QRhiNativeHandles', as Qt's is on Qt's. A struct
  of C++, which C++ hands around as a copy, so the C++ object behind one a
  program makes is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data members of Qt's struct are attributes, 5 in all, named here with
  what each holds in one just made: 'dev' (None), 'minimumFeatureLevel' (0),
  'adapterLuidLow' (0), 'adapterLuidHigh' (0) and 'commandQueue' (None). It
  can be made from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - 'dev' and 'commandQueue' are addresses, of an 'ID3D12Device' and of an
    'ID3D12CommandQueue', or None. The queue is for a program that has one
    the QRhi is to use too.
  - With no 'dev', the QRhi makes its own device, on the graphics card whose
    number (its 'LUID', in two halves) is in 'adapterLuidLow' and
    'adapterLuidHigh', and of at least the 'minimumFeatureLevel'; 0 in each
    leaves the choice to Qt.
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
  __qt_class__ = 'QRhiD3D12NativeHandles'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_d3d12_native_handles_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of the struct, read and written where the C++
  #  object is.
  dev = Field()
  minimumFeatureLevel = Field()
  adapterLuidLow = Field()
  adapterLuidHigh = Field()
  commandQueue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev.GET
  def _getDev(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *QRhiD3D12NativeHandles::dev': where the
    'ID3D12Device' is, or None.
    """
    #  reads the data member void *QRhiD3D12NativeHandles::dev
    return self.uglySide.call('ritual_cute_rhi_d3d12_native_handles_dev')

  @minimumFeatureLevel.GET
  def _getMinimumFeatureLevel(self) -> int:
    """
    Reads Qt's data member 'int QRhiD3D12NativeHandles::minimumFeatureLevel':
    the number of the lowest 'D3D_FEATURE_LEVEL' that will do, 0 for what Qt
    asks for itself.
    """
    #  reads the data member int QRhiD3D12NativeHandles::minimumFeatureLevel
    return self.uglySide.call(
        'ritual_cute_rhi_d3d12_native_handles_minimum_feature_level')

  @adapterLuidLow.GET
  def _getAdapterLuidLow(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiD3D12NativeHandles::adapterLuidLow':
    the low half of the number of the graphics card.
    """
    #  reads the data member quint32 QRhiD3D12NativeHandles::adapterLuidLow
    return self.uglySide.call(
        'ritual_cute_rhi_d3d12_native_handles_adapter_luid_low')

  @adapterLuidHigh.GET
  def _getAdapterLuidHigh(self) -> int:
    """
    Reads Qt's data member 'qint32 QRhiD3D12NativeHandles::adapterLuidHigh':
    the high half of the number of the graphics card.
    """
    #  reads the data member qint32 QRhiD3D12NativeHandles::adapterLuidHigh
    return self.uglySide.call(
        'ritual_cute_rhi_d3d12_native_handles_adapter_luid_high')

  @commandQueue.GET
  def _getCommandQueue(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *QRhiD3D12NativeHandles::commandQueue':
    where the 'ID3D12CommandQueue' is, or None.
    """
    #  reads the data member void *QRhiD3D12NativeHandles::commandQueue
    return self.uglySide.call(
        'ritual_cute_rhi_d3d12_native_handles_command_queue')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev.SET
  def _setDev(self, value: Optional[int]) -> None:
    """
    Writes Qt's data member 'void *QRhiD3D12NativeHandles::dev'. Anything but
    a whole number or None is refused with 'TypeException', one no address
    can be with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkAddress('dev', value)
    #  writes the data member void *QRhiD3D12NativeHandles::dev
    self.uglySide.call('ritual_cute_rhi_d3d12_native_handles_set_dev', value)

  @minimumFeatureLevel.SET
  def _setMinimumFeatureLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QRhiD3D12NativeHandles::minimumFeatureLevel'. Anything but a whole number
    is refused with 'TypeException', one that does not fit with
    'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('minimumFeatureLevel', value, -2 ** 31, 2 ** 31 - 1)
    #  writes the data member int QRhiD3D12NativeHandles::minimumFeatureLevel
    self.uglySide.call(
        'ritual_cute_rhi_d3d12_native_handles_set_minimum_feature_level',
        value,
    )

  @adapterLuidLow.SET
  def _setAdapterLuidLow(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiD3D12NativeHandles::adapterLuidLow'.
    Anything but a whole number is refused with 'TypeException', one that
    does not fit with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('adapterLuidLow', value, 0, 2 ** 32 - 1)
    #  writes the data member quint32 QRhiD3D12NativeHandles::adapterLuidLow
    self.uglySide.call(
        'ritual_cute_rhi_d3d12_native_handles_set_adapter_luid_low', value)

  @adapterLuidHigh.SET
  def _setAdapterLuidHigh(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QRhiD3D12NativeHandles::adapterLuidHigh'.
    Anything but a whole number is refused with 'TypeException', one that
    does not fit with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('adapterLuidHigh', value, -2 ** 31, 2 ** 31 - 1)
    #  writes the data member qint32 QRhiD3D12NativeHandles::adapterLuidHigh
    self.uglySide.call(
        'ritual_cute_rhi_d3d12_native_handles_set_adapter_luid_high', value)

  @commandQueue.SET
  def _setCommandQueue(self, value: Optional[int]) -> None:
    """
    Writes Qt's data member 'void *QRhiD3D12NativeHandles::commandQueue'.
    Anything but a whole number or None is refused with 'TypeException', one
    no address can be with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkAddress('commandQueue', value)
    #  writes the data member void *QRhiD3D12NativeHandles::commandQueue
    self.uglySide.call(
        'ritual_cute_rhi_d3d12_native_handles_set_command_queue', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiD3D12NativeHandles:
    """
    Gives a new QRhiD3D12NativeHandles made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiD3D12NativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiD3D12NativeHandles:
    """As '__copy__': C++ copies a QRhiD3D12NativeHandles whole."""
    return QRhiD3D12NativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls C++'s default constructor of QRhiD3D12NativeHandles at once: one
    whose members are as the docstring of the class says.

    Raises
    ------

    NotImplementedError
      This is not Windows: Qt has Direct 3D there alone.
    """
    #  QRhiD3D12NativeHandles::QRhiD3D12NativeHandles()
    self._noteCreation(
        QRhiD3D12NativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_d3d12_native_handles_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiD3D12NativeHandles) -> None:
    """
    Calls C++'s copy constructor of QRhiD3D12NativeHandles at once, as C++
    does. The copy is the program's own, also where 'other' is what Qt gave.

    Parameters
    ----------

    other : QRhiD3D12NativeHandles
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiD3D12NativeHandles::QRhiD3D12NativeHandles(const
    #      QRhiD3D12NativeHandles &other)
    self._noteCreation(
        QRhiD3D12NativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_d3d12_native_handles_copy',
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
