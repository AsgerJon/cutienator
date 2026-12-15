"""
QRhiNativeHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiNativeHandles in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException
from worktoy.waitaminute.desc import ReadOnlyError

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Tuple


class QRhiNativeHandles(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiNativeHandles: the base of what a QRhi draws
  with, as the graphics API itself knows it. Each graphics API has a class of
  its own built on it, and 'QRhi.nativeHandles()' gives an object of that
  class: 'QRhiGles2NativeHandles' for OpenGL, with the OpenGL context;
  'QRhiVulkanNativeHandles', 'QRhiD3D11NativeHandles',
  'QRhiD3D12NativeHandles' and 'QRhiMetalNativeHandles', each with the
  device; 'QRhiNullNativeHandles' for the Null backend.

  A struct of C++ that holds nothing. A program can make one, and no graphics
  API takes it. C++ hands one around as a copy, so every C++ object behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  One a QRhi gives is inside that QRhi: it keeps the QRhi alive while it is
  held, and is for reading alone, as in C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiNativeHandles'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_native_handles_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _keptForRhi(self) -> Tuple[Any, ...]:
    """
    Gives the cute objects a QRhi made on these handles goes on using, which
    'QRhi.create' holds until the QRhi is gone: none here. A class built on
    this one writes it anew where its handles name such objects.
    """
    return ()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _checkOwn(self, name: str, value: Any) -> None:
    """
    Looks whether a data member may be set: a class built on this one asks
    before it writes one.

    Parameters
    ----------

    name : str
      The name of the data member.

    value : Any
      What it is to be set to.

    Raises
    ------

    ReadOnlyError
      This object is what Qt gave, for reading alone, as in C++.
    """
    if self.__held_inside__ is not None:
      raise ReadOnlyError(self, getattr(type(self), name), value)

  def _checkNumber(
      self, name: str, value: Any, least: int, most: int) -> None:
    """
    As '_checkOwn', for a data member that is a whole number.

    Parameters
    ----------

    name : str
      The name of the data member.

    value : Any
      What it is to be set to.

    least : int
      The smallest number the data member can hold.

    most : int
      The largest.

    Raises
    ------

    ReadOnlyError
      As for '_checkOwn'.

    TypeException
      'value' is no whole number; a bool is none.

    OverflowError
      'value' does not fit the data member.
    """
    self._checkOwn(name, value)
    if isinstance(value, bool) or not isinstance(value, int):
      raise TypeException(name, value, int)
    if not least <= value <= most:
      infoSpec = """'%s.%s' takes a whole number from %d to %d, and was
      handed %d."""
      info = infoSpec % (type(self).__name__, name, least, most, value)
      raise OverflowError(' '.join(info.split()))

  def _checkAddress(self, name: str, value: Any) -> None:
    """
    As '_checkNumber', for a data member that is an address: None, which is
    no address, is taken too.

    Parameters
    ----------

    name : str
      The name of the data member.

    value : Any
      What it is to be set to.
    """
    self._checkOwn(name, value)
    if value is None:
      return
    if isinstance(value, bool) or not isinstance(value, int):
      raise TypeException(name, value, int, type(None))
    top = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1
    self._checkNumber(name, value, 0, top)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiNativeHandles:
    """
    Gives a new QRhiNativeHandles made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiNativeHandles:
    """As '__copy__': C++ copies a QRhiNativeHandles whole."""
    return QRhiNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRhiNativeHandles::QRhiNativeHandles()',
    which is called at the first use.
    """
    #  QRhiNativeHandles::QRhiNativeHandles()
    self._noteCreation(
        QRhiNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_native_handles_new',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiNativeHandles) -> None:
    """
    Calls C++'s copy constructor of QRhiNativeHandles at once, as C++
    does.

    Parameters
    ----------

    other : QRhiNativeHandles
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiNativeHandles::QRhiNativeHandles(const QRhiNativeHandles &other)
    self._noteCreation(
        QRhiNativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_native_handles_copy',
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
