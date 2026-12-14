"""
QRhiViewport binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiViewport in 'rhi/qrhi.h',
#  a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple


class QRhiViewport(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiViewport: the rectangle, of what a pass of
  Qt's rendering layer draws into, that the pass draws to, and the range
  its depth is brought to. 'QRhiCommandBuffer.setViewport' takes one.

  A program makes one, as in C++: 'QRhiViewport(x, y, w, h)', with
  'minDepth' and 'maxDepth' after them where they are not 0.0 and 1.0,
  or 'QRhiViewport()' for a rectangle of nothing. C++ hands one around
  as a copy, so every C++ object behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  'viewport', 'setViewport', 'minDepth', 'setMinDepth', 'maxDepth',
  'setMaxDepth', '__eq__' and '__ne__'. It can be made from Python, in 5
  ways; see '__init__'.

  What to expect
  --------------

  - 'x' and 'y' are the corner at the bottom left, as OpenGL counts,
    whatever the backend: Qt turns them where a backend counts from the
    top.
  - Qt keeps the six numbers as C's 'float': a number given is brought
    to the nearest one of those, and the getters give that one back.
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
  __qt_class__ = 'QRhiViewport'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_viewport_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def viewport(self) -> Tuple[float, float, float, float]:
    """
    Calls Qt's 'std::array<float, 4> QRhiViewport::viewport() const'.

    Returns
    -------

    Tuple[float, float, float, float]
      'x', 'y', the width and the height, in that order.
    """
    #  std::array<float, 4> QRhiViewport::viewport() const
    out = (ctypes.c_double * 4)()
    self.uglySide.call(
        'ritual_cute_rhi_viewport_viewport', ctypes.addressof(out))
    return out[0], out[1], out[2], out[3]

  def minDepth(self) -> float:
    """Calls Qt's 'float QRhiViewport::minDepth() const'."""
    #  float QRhiViewport::minDepth() const
    return self.uglySide.call('ritual_cute_rhi_viewport_min_depth')

  def maxDepth(self) -> float:
    """Calls Qt's 'float QRhiViewport::maxDepth() const'."""
    #  float QRhiViewport::maxDepth() const
    return self.uglySide.call('ritual_cute_rhi_viewport_max_depth')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float, float, float, float)
  def setViewport(self, x: float, y: float, w: float, h: float) -> None:
    """Calls Qt's 'void QRhiViewport::setViewport(float x, float y, float
    w, float h)'."""
    #  void QRhiViewport::setViewport(float x, float y, float w, float h)
    self.uglySide.call('ritual_cute_rhi_viewport_set_viewport', x, y, w, h)

  @overload(float)
  def setMinDepth(self, minDepth: float) -> None:
    """Calls Qt's 'void QRhiViewport::setMinDepth(float minDepth)'."""
    #  void QRhiViewport::setMinDepth(float minDepth)
    self.uglySide.call('ritual_cute_rhi_viewport_set_min_depth', minDepth)

  @overload(float)
  def setMaxDepth(self, maxDepth: float) -> None:
    """Calls Qt's 'void QRhiViewport::setMaxDepth(float maxDepth)'."""
    #  void QRhiViewport::setMaxDepth(float maxDepth)
    self.uglySide.call('ritual_cute_rhi_viewport_set_max_depth', maxDepth)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiViewport:
    """
    Gives a new QRhiViewport made by C++'s copy constructor: a C++ object
    of its own, which Python owns, holding what this one holds.
    """
    return QRhiViewport(self)

  def __deepcopy__(self, memo: dict) -> QRhiViewport:
    """As '__copy__': C++ copies a QRhiViewport whole."""
    return QRhiViewport(self)

  @overload(THIS)
  def __eq__(self, rhs: QRhiViewport) -> bool:
    """
    Calls Qt's 'bool operator==(const QRhiViewport &a, const QRhiViewport
    &b)': whether the six numbers are the same.
    """
    #  bool operator==(const QRhiViewport &a, const QRhiViewport &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_viewport_equal',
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
  def __ne__(self, rhs: QRhiViewport) -> bool:
    """
    Calls Qt's 'bool operator!=(const QRhiViewport &a, const QRhiViewport
    &b)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QRhiViewport &a, const QRhiViewport &b)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_viewport_equal',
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
    Notes what was given, for Qt's 'QRhiViewport::QRhiViewport()', which
    is called at the first use: a rectangle of nothing at 0, 0, and the
    depth from 0.0 to 1.0.
    """
    #  QRhiViewport::QRhiViewport()
    self._noteCreation(QRhiViewport, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_viewport_new',
    ))

  @overload(float, float, float, float)
  @overload(float, float, float, float, float)
  @overload(float, float, float, float, float, float)
  def __init__(
      self,
      x: float,
      y: float,
      w: float,
      h: float,
      minDepth: float = 0.0,
      maxDepth: float = 1.0,
  ) -> None:
    """
    Notes what was given, for Qt's 'QRhiViewport::QRhiViewport(float x,
    float y, float w, float h, float minDepth, float maxDepth)', which is
    called at the first use.

    Parameters
    ----------

    x : float
      The left edge, passed on as a number of C's 'float'.

    y : float
      The bottom edge, passed on as a number of C's 'float'.

    w : float
      The width, passed on as a number of C's 'float'.

    h : float
      The height, passed on as a number of C's 'float'.

    minDepth : float
      May be left out, as in Qt: it is then 0.0.

    maxDepth : float
      May be left out, as in Qt: it is then 1.0.
    """
    #  QRhiViewport::QRhiViewport(float x, float y, float w, float h, float
    #      minDepth, float maxDepth)
    self._noteCreation(QRhiViewport, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_viewport_new_of', x, y, w, h, minDepth,
        maxDepth,
    ))

  @overload(THIS)
  def __init__(self, other: QRhiViewport) -> None:
    """
    Calls C++'s copy constructor of QRhiViewport at once, as C++ does: it
    reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiViewport
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QRhiViewport::QRhiViewport(const QRhiViewport &other)
    self._noteCreation(QRhiViewport, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_viewport_copy', self._valueOf(other),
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
