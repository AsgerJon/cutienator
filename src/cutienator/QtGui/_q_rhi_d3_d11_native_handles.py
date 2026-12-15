"""
QRhiD3D11NativeHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiD3D11NativeHandles in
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


class QRhiD3D11NativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiD3D11NativeHandles: the device of Direct 3D 11 a
  QRhi draws with. A QRhi that draws by Direct 3D 11 gives one:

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
  what each holds in one just made: 'dev' (None), 'context' (None),
  'featureLevel' (0), 'adapterLuidLow' (0) and 'adapterLuidHigh' (0). It can
  be made from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - 'dev' and 'context' are addresses, of an 'ID3D11Device' and of its
    immediate 'ID3D11DeviceContext', or None. Set both or neither.
  - With neither set, the QRhi makes its own device, on the graphics card
    whose number (its 'LUID', in two halves) is in 'adapterLuidLow' and
    'adapterLuidHigh', and of the 'featureLevel' asked for; 0 in each leaves
    the choice to Qt.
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
  __qt_class__ = 'QRhiD3D11NativeHandles'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_d3d11_native_handles_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of the struct, read and written where the C++
  #  object is.
  dev = Field()
  context = Field()
  featureLevel = Field()
  adapterLuidLow = Field()
  adapterLuidHigh = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev.GET
  def _getDev(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *QRhiD3D11NativeHandles::dev': where the
    'ID3D11Device' is, or None.
    """
    #  reads the data member void *QRhiD3D11NativeHandles::dev
    return self.uglySide.call('ritual_cute_rhi_d3d11_native_handles_dev')

  @context.GET
  def _getContext(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *QRhiD3D11NativeHandles::context': where the
    'ID3D11DeviceContext' is, or None.
    """
    #  reads the data member void *QRhiD3D11NativeHandles::context
    return self.uglySide.call('ritual_cute_rhi_d3d11_native_handles_context')

  @featureLevel.GET
  def _getFeatureLevel(self) -> int:
    """
    Reads Qt's data member 'int QRhiD3D11NativeHandles::featureLevel': the
    number of the 'D3D_FEATURE_LEVEL', 0 for none asked for.
    """
    #  reads the data member int QRhiD3D11NativeHandles::featureLevel
    return self.uglySide.call(
        'ritual_cute_rhi_d3d11_native_handles_feature_level')

  @adapterLuidLow.GET
  def _getAdapterLuidLow(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiD3D11NativeHandles::adapterLuidLow':
    the low half of the number of the graphics card.
    """
    #  reads the data member quint32 QRhiD3D11NativeHandles::adapterLuidLow
    return self.uglySide.call(
        'ritual_cute_rhi_d3d11_native_handles_adapter_luid_low')

  @adapterLuidHigh.GET
  def _getAdapterLuidHigh(self) -> int:
    """
    Reads Qt's data member 'qint32 QRhiD3D11NativeHandles::adapterLuidHigh':
    the high half of the number of the graphics card.
    """
    #  reads the data member qint32 QRhiD3D11NativeHandles::adapterLuidHigh
    return self.uglySide.call(
        'ritual_cute_rhi_d3d11_native_handles_adapter_luid_high')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev.SET
  def _setDev(self, value: Optional[int]) -> None:
    """
    Writes Qt's data member 'void *QRhiD3D11NativeHandles::dev'. Anything but
    a whole number or None is refused with 'TypeException', one no address
    can be with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkAddress('dev', value)
    #  writes the data member void *QRhiD3D11NativeHandles::dev
    self.uglySide.call('ritual_cute_rhi_d3d11_native_handles_set_dev', value)

  @context.SET
  def _setContext(self, value: Optional[int]) -> None:
    """
    Writes Qt's data member 'void *QRhiD3D11NativeHandles::context'. Anything
    but a whole number or None is refused with 'TypeException', one no
    address can be with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkAddress('context', value)
    #  writes the data member void *QRhiD3D11NativeHandles::context
    self.uglySide.call(
        'ritual_cute_rhi_d3d11_native_handles_set_context', value)

  @featureLevel.SET
  def _setFeatureLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiD3D11NativeHandles::featureLevel'.
    Anything but a whole number is refused with 'TypeException', one that
    does not fit with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('featureLevel', value, -2 ** 31, 2 ** 31 - 1)
    #  writes the data member int QRhiD3D11NativeHandles::featureLevel
    self.uglySide.call(
        'ritual_cute_rhi_d3d11_native_handles_set_feature_level', value)

  @adapterLuidLow.SET
  def _setAdapterLuidLow(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiD3D11NativeHandles::adapterLuidLow'.
    Anything but a whole number is refused with 'TypeException', one that
    does not fit with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('adapterLuidLow', value, 0, 2 ** 32 - 1)
    #  writes the data member quint32 QRhiD3D11NativeHandles::adapterLuidLow
    self.uglySide.call(
        'ritual_cute_rhi_d3d11_native_handles_set_adapter_luid_low', value)

  @adapterLuidHigh.SET
  def _setAdapterLuidHigh(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QRhiD3D11NativeHandles::adapterLuidHigh'.
    Anything but a whole number is refused with 'TypeException', one that
    does not fit with 'OverflowError'.

    Raises
    ------

    ReadOnlyError
      This is what Qt gave, for reading alone.
    """
    self._checkNumber('adapterLuidHigh', value, -2 ** 31, 2 ** 31 - 1)
    #  writes the data member qint32 QRhiD3D11NativeHandles::adapterLuidHigh
    self.uglySide.call(
        'ritual_cute_rhi_d3d11_native_handles_set_adapter_luid_high', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiD3D11NativeHandles:
    """
    Gives a new QRhiD3D11NativeHandles made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiD3D11NativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiD3D11NativeHandles:
    """As '__copy__': C++ copies a QRhiD3D11NativeHandles whole."""
    return QRhiD3D11NativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls C++'s default constructor of QRhiD3D11NativeHandles at once: one
    whose members are as the docstring of the class says.

    Raises
    ------

    NotImplementedError
      This is not Windows: Qt has Direct 3D there alone.
    """
    #  QRhiD3D11NativeHandles::QRhiD3D11NativeHandles()
    self._noteCreation(
        QRhiD3D11NativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_d3d11_native_handles_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiD3D11NativeHandles) -> None:
    """
    Calls C++'s copy constructor of QRhiD3D11NativeHandles at once, as C++
    does. The copy is the program's own, also where 'other' is what Qt gave.

    Parameters
    ----------

    other : QRhiD3D11NativeHandles
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiD3D11NativeHandles::QRhiD3D11NativeHandles(const
    #      QRhiD3D11NativeHandles &other)
    self._noteCreation(
        QRhiD3D11NativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_d3d11_native_handles_copy',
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
