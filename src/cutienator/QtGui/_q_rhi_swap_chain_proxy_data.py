"""
QRhiSwapChainProxyData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiSwapChainProxyData in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

import ctypes

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QRhiSwapChainProxyData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiSwapChainProxyData: what Qt asked a window on
  the main thread, for a swap chain that is used on another thread and may
  not ask there. A program hands it on and reads nothing in it:

    data = QRhi.updateSwapChainProxyData(rhi.backend(), window)
    swapChain.setProxyData(data)

  A struct of C++ with one data member, which a program can make as well.
  C++ hands one around as a copy, so every C++ object behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  The data member of Qt's struct is an attribute, named here with what it
  holds in one just made: 'reserved' (twice None); see the section
  'NAMESPACE'. It can be made from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - Only Metal has a use for it: with every other backend
    'QRhi.updateSwapChainProxyData' gives one that holds nothing.
  - 'reserved' is a tuple of two, where C++ has an array of two addresses:
    each an address, a whole number, or None for no address. Writing it
    takes a tuple or a list of two; 0 is no address there, and is read as
    None. What the two lead to is Qt's alone to say.
  - Qt writes no '==' for the struct: two cute objects are equal where they
    are one object, as Python has it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiSwapChainProxyData'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_proxy_data_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data member of the struct, read and written where the C++ object
  #  is.
  reserved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reserved.GET
  def _getReserved(self) -> tuple:
    """
    Reads Qt's data member 'void *QRhiSwapChainProxyData::reserved[2]'.

    Returns
    -------

    tuple
      The two addresses, each a whole number, or None for no address.
    """
    #  reads the data member void *QRhiSwapChainProxyData::reserved[2]
    return (*(self.uglySide.call(
        'ritual_cute_rhi_proxy_data_reserved_at', index,
    ) for index in range(2)),)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reserved.SET
  def _setReserved(self, value: tuple) -> None:
    """
    Writes Qt's data member 'void *QRhiSwapChainProxyData::reserved[2]':
    two addresses, in a tuple or a list, each a whole number or None for no
    address. Anything else is refused with 'TypeException', another count
    than two with 'ValueError', and a whole number that is no address, as
    one below 0, with 'OverflowError'; nothing is written then.
    """
    if not isinstance(value, (tuple, list)):
      raise TypeException('reserved', value, tuple, list)
    if len(value) != 2:
      infoSpec = """QRhiSwapChainProxyData.reserved holds two addresses, and
      was handed %d."""
      raise ValueError(' '.join((infoSpec % len(value)).split()))
    top = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1
    for one in value:
      if one is None:
        continue
      if not isinstance(one, int):
        raise TypeException('address', one, int, type(None))
      if not 0 <= one <= top:
        infoSpec = """QRhiSwapChainProxyData.reserved takes addresses, whole
        numbers from 0 to %d, and was handed %d."""
        raise OverflowError(' '.join((infoSpec % (top, one)).split()))
    #  writes the data member void *QRhiSwapChainProxyData::reserved[2]
    for index, one in enumerate(value):
      self.uglySide.call(
          'ritual_cute_rhi_proxy_data_set_reserved_at', index, one)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiSwapChainProxyData:
    """
    Gives a new QRhiSwapChainProxyData made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiSwapChainProxyData(self)

  def __deepcopy__(self, memo: dict) -> QRhiSwapChainProxyData:
    """As '__copy__': C++ copies a QRhiSwapChainProxyData whole."""
    return QRhiSwapChainProxyData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiSwapChainProxyData::QRhiSwapChainProxyData()', which is called at
    the first use: neither address is set then.
    """
    #  QRhiSwapChainProxyData::QRhiSwapChainProxyData()
    self._noteCreation(
        QRhiSwapChainProxyData, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_proxy_data_new',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiSwapChainProxyData) -> None:
    """
    Calls C++'s copy constructor of QRhiSwapChainProxyData at once, as C++
    does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiSwapChainProxyData
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiSwapChainProxyData::QRhiSwapChainProxyData(const
    #      QRhiSwapChainProxyData &other)
    self._noteCreation(
        QRhiSwapChainProxyData, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_proxy_data_copy',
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
