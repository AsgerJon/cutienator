"""
QRhiDepthStencilClearValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiDepthStencilClearValue in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QRhiDepthStencilClearValue(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiDepthStencilClearValue: the two numbers a
  pass of Qt's rendering layer clears its depth and its stencil buffer
  to, which 'QRhiCommandBuffer.beginPass' takes.

  A program makes one, as in C++: 'QRhiDepthStencilClearValue()' for
  depth 1.0 and stencil 0, or 'QRhiDepthStencilClearValue(depth,
  stencil)'. C++ hands one around as a copy, so every C++ object behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'depthClearValue', 'setDepthClearValue', 'stencilClearValue',
  'setStencilClearValue', '__eq__' and '__ne__'. It can be made from
  Python, in 3 ways; see '__init__'.

  What to expect
  --------------

  - Qt keeps the depth as C's 'float': a number given is brought to the
    nearest one of those, and 'depthClearValue' gives that one back.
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
  __qt_class__ = 'QRhiDepthStencilClearValue'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_clear_value_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def depthClearValue(self) -> float:
    """Calls Qt's 'float QRhiDepthStencilClearValue::depthClearValue()
    const'."""
    #  float QRhiDepthStencilClearValue::depthClearValue() const
    return self.uglySide.call('ritual_cute_rhi_clear_value_depth')

  def stencilClearValue(self) -> int:
    """Calls Qt's 'quint32 QRhiDepthStencilClearValue::stencilClearValue()
    const'."""
    #  quint32 QRhiDepthStencilClearValue::stencilClearValue() const
    return self.uglySide.call('ritual_cute_rhi_clear_value_stencil')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setDepthClearValue(self, d: float) -> None:
    """Calls Qt's 'void QRhiDepthStencilClearValue::setDepthClearValue(float
    d)'."""
    #  void QRhiDepthStencilClearValue::setDepthClearValue(float d)
    self.uglySide.call('ritual_cute_rhi_clear_value_set_depth', d)

  @overload(int)
  def setStencilClearValue(self, s: int) -> None:
    """Calls Qt's 'void
    QRhiDepthStencilClearValue::setStencilClearValue(quint32 s)'."""
    #  void QRhiDepthStencilClearValue::setStencilClearValue(quint32 s)
    self.uglySide.call('ritual_cute_rhi_clear_value_set_stencil', s)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiDepthStencilClearValue:
    """
    Gives a new QRhiDepthStencilClearValue made by C++'s copy constructor:
    a C++ object of its own, which Python owns, holding what this one
    holds.
    """
    return QRhiDepthStencilClearValue(self)

  def __deepcopy__(self, memo: dict) -> QRhiDepthStencilClearValue:
    """As '__copy__': C++ copies a QRhiDepthStencilClearValue whole."""
    return QRhiDepthStencilClearValue(self)

  @overload(THIS)
  def __eq__(self, rhs: QRhiDepthStencilClearValue) -> bool:
    """
    Calls Qt's 'bool operator==(const QRhiDepthStencilClearValue &a, const
    QRhiDepthStencilClearValue &b)': whether both numbers are the same.
    """
    #  bool operator==(const QRhiDepthStencilClearValue &a, const
    #      QRhiDepthStencilClearValue &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_clear_value_equal',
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
  def __ne__(self, rhs: QRhiDepthStencilClearValue) -> bool:
    """
    Calls Qt's 'bool operator!=(const QRhiDepthStencilClearValue &a, const
    QRhiDepthStencilClearValue &b)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QRhiDepthStencilClearValue &a, const
    #      QRhiDepthStencilClearValue &b)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_clear_value_equal',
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
    Notes what was given, for Qt's
    'QRhiDepthStencilClearValue::QRhiDepthStencilClearValue()', which is
    called at the first use: depth 1.0 and stencil 0.
    """
    #  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue()
    self._noteCreation(QRhiDepthStencilClearValue, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_clear_value_new',
    ))

  @overload(float, int)
  def __init__(self, d: float, s: int) -> None:
    """
    Notes what was given, for Qt's
    'QRhiDepthStencilClearValue::QRhiDepthStencilClearValue(float d,
    quint32 s)', which is called at the first use.

    Parameters
    ----------

    d : float
      The depth, passed on as a number of C's 'float'.

    s : int
      The stencil, passed on as it is.
    """
    #  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue(float d,
    #      quint32 s)
    self._noteCreation(QRhiDepthStencilClearValue, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_clear_value_new_of', d, s,
    ))

  @overload(THIS)
  def __init__(self, other: QRhiDepthStencilClearValue) -> None:
    """
    Calls C++'s copy constructor of QRhiDepthStencilClearValue at once, as
    C++ does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiDepthStencilClearValue
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue(const
    #      QRhiDepthStencilClearValue &other)
    self._noteCreation(QRhiDepthStencilClearValue, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_clear_value_copy', self._valueOf(other),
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
