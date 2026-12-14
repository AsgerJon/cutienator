"""
QRhiScissor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiScissor in 'rhi/qrhi.h', a
#  folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple


class QRhiScissor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiScissor: the rectangle outside which a pass
  of Qt's rendering layer draws nothing. 'QRhiCommandBuffer.setScissor'
  takes one, for a pipeline that has the flag 'UsesScissor'.

  A program makes one, as in C++: 'QRhiScissor(x, y, w, h)', or
  'QRhiScissor()' for a rectangle of nothing. C++ hands one around as a
  copy, so every C++ object behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  'scissor', 'setScissor', '__eq__' and '__ne__'. It can be made from
  Python, in 3 ways; see '__init__'.

  What to expect
  --------------

  - 'x' and 'y' are the corner at the bottom left, as OpenGL counts,
    whatever the backend: Qt turns them where a backend counts from the
    top.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiScissor'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_scissor_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def scissor(self) -> Tuple[int, int, int, int]:
    """
    Calls Qt's 'std::array<int, 4> QRhiScissor::scissor() const'.

    Returns
    -------

    Tuple[int, int, int, int]
      'x', 'y', the width and the height, in that order.
    """
    #  std::array<int, 4> QRhiScissor::scissor() const
    out = (ctypes.c_int * 4)()
    self.uglySide.call(
        'ritual_cute_rhi_scissor_scissor', ctypes.addressof(out))
    return out[0], out[1], out[2], out[3]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, int, int, int)
  def setScissor(self, x: int, y: int, w: int, h: int) -> None:
    """Calls Qt's 'void QRhiScissor::setScissor(int x, int y, int w, int
    h)'."""
    #  void QRhiScissor::setScissor(int x, int y, int w, int h)
    self.uglySide.call('ritual_cute_rhi_scissor_set_scissor', x, y, w, h)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiScissor:
    """
    Gives a new QRhiScissor made by C++'s copy constructor: a C++ object
    of its own, which Python owns, holding what this one holds.
    """
    return QRhiScissor(self)

  def __deepcopy__(self, memo: dict) -> QRhiScissor:
    """As '__copy__': C++ copies a QRhiScissor whole."""
    return QRhiScissor(self)

  @overload(THIS)
  def __eq__(self, rhs: QRhiScissor) -> bool:
    """
    Calls Qt's 'bool operator==(const QRhiScissor &a, const QRhiScissor
    &b)': whether the four numbers are the same.
    """
    #  bool operator==(const QRhiScissor &a, const QRhiScissor &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_scissor_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QRhiScissor) -> bool:
    """
    Calls Qt's 'bool operator!=(const QRhiScissor &a, const QRhiScissor
    &b)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QRhiScissor &a, const QRhiScissor &b)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_scissor_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRhiScissor::QRhiScissor()', which is
    called at the first use: a rectangle of nothing at 0, 0.
    """
    #  QRhiScissor::QRhiScissor()
    self._noteCreation(QRhiScissor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_scissor_new',
    ))

  @overload(int, int, int, int)
  def __init__(self, x: int, y: int, w: int, h: int) -> None:
    """
    Notes what was given, for Qt's 'QRhiScissor::QRhiScissor(int x, int y,
    int w, int h)', which is called at the first use.

    Parameters
    ----------

    x : int
      The left edge, passed on as it is.

    y : int
      The bottom edge, passed on as it is.

    w : int
      The width, passed on as it is.

    h : int
      The height, passed on as it is.
    """
    #  QRhiScissor::QRhiScissor(int x, int y, int w, int h)
    self._noteCreation(QRhiScissor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_scissor_new_of', x, y, w, h,
    ))

  @overload(THIS)
  def __init__(self, other: QRhiScissor) -> None:
    """
    Calls C++'s copy constructor of QRhiScissor at once, as C++ does: it
    reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiScissor
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QRhiScissor::QRhiScissor(const QRhiScissor &other)
    self._noteCreation(QRhiScissor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_scissor_copy', self._valueOf(other),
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
