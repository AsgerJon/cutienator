"""
QRhiVertexInputBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiVertexInputBinding in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QRhiVertexInputBinding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiVertexInputBinding: how one buffer of
  corners is stepped through: how many bytes lie from one corner to the
  next (the stride), and whether a step is taken for each corner or for
  each instance. 'QRhiVertexInputLayout.setBindings' takes a list of
  them, one for each buffer 'QRhiCommandBuffer.setVertexInput' is
  handed.

  A program makes one, as in C++: 'QRhiVertexInputBinding(stride)'. C++
  hands one around as a copy, so every C++ object behind a cute one is
  Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'stride', 'setStride', 'classification', 'setClassification',
  'instanceStepRate', 'setInstanceStepRate', '__eq__' and '__ne__', and
  the enum 'Classification'. It can be made from Python, in 5 ways; see
  '__init__'.
  """

  class Classification(CuteNum):
    """
    The enum 'QRhiVertexInputBinding::Classification' of Qt, with the 2
    names Qt gives in it.
    """

    PerVertex = Kee[int](0)
    PerInstance = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiVertexInputBinding'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_vertex_binding_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def stride(self) -> int:
    """Calls Qt's 'quint32 QRhiVertexInputBinding::stride() const'."""
    #  quint32 QRhiVertexInputBinding::stride() const
    return self.uglySide.call('ritual_cute_rhi_vertex_binding_stride')

  def classification(self) -> Classification:
    """Calls Qt's 'Classification QRhiVertexInputBinding::classification()
    const'."""
    #  Classification QRhiVertexInputBinding::classification() const
    return QRhiVertexInputBinding.Classification(self.uglySide.call(
        'ritual_cute_rhi_vertex_binding_classification',
    ))

  def instanceStepRate(self) -> int:
    """Calls Qt's 'quint32 QRhiVertexInputBinding::instanceStepRate()
    const'."""
    #  quint32 QRhiVertexInputBinding::instanceStepRate() const
    return self.uglySide.call(
        'ritual_cute_rhi_vertex_binding_instance_step_rate')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setStride(self, s: int) -> None:
    """Calls Qt's 'void QRhiVertexInputBinding::setStride(quint32 s)'."""
    #  void QRhiVertexInputBinding::setStride(quint32 s)
    self.uglySide.call('ritual_cute_rhi_vertex_binding_set_stride', s)

  @overload(Classification)
  def setClassification(self, c: Classification) -> None:
    """Calls Qt's 'void QRhiVertexInputBinding::setClassification(
    Classification c)'."""
    #  void QRhiVertexInputBinding::setClassification(Classification c)
    self.uglySide.call(
        'ritual_cute_rhi_vertex_binding_set_classification',
        self._namedNumber('c', c))

  @overload(int)
  def setInstanceStepRate(self, rate: int) -> None:
    """Calls Qt's 'void QRhiVertexInputBinding::setInstanceStepRate(quint32
    rate)'."""
    #  void QRhiVertexInputBinding::setInstanceStepRate(quint32 rate)
    self.uglySide.call(
        'ritual_cute_rhi_vertex_binding_set_instance_step_rate', rate)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVertexInputBinding:
    """
    Gives a new QRhiVertexInputBinding made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiVertexInputBinding(self)

  def __deepcopy__(self, memo: dict) -> QRhiVertexInputBinding:
    """As '__copy__': C++ copies a QRhiVertexInputBinding whole."""
    return QRhiVertexInputBinding(self)

  @overload(THIS)
  def __eq__(self, rhs: QRhiVertexInputBinding) -> bool:
    """
    Calls Qt's 'bool operator==(const QRhiVertexInputBinding &a, const
    QRhiVertexInputBinding &b)': whether the stride, the classification and
    the step rate are the same.
    """
    #  bool operator==(const QRhiVertexInputBinding &a, const
    #      QRhiVertexInputBinding &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_binding_equal',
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
  def __ne__(self, rhs: QRhiVertexInputBinding) -> bool:
    """
    Calls Qt's 'bool operator!=(const QRhiVertexInputBinding &a, const
    QRhiVertexInputBinding &b)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QRhiVertexInputBinding &a, const
    #      QRhiVertexInputBinding &b)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_binding_equal',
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
    'QRhiVertexInputBinding::QRhiVertexInputBinding()', which is called
    at the first use: a stride of 0, a step for each corner.
    """
    #  QRhiVertexInputBinding::QRhiVertexInputBinding()
    self._noteCreation(QRhiVertexInputBinding, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_binding_new',
    ))

  @overload(int)
  @overload(int, Classification)
  @overload(int, Classification, int)
  def __init__(
      self,
      stride: int,
      cls: Classification = Classification.PerVertex,
      stepRate: int = 1,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVertexInputBinding::QRhiVertexInputBinding(quint32 stride,
    Classification cls, quint32 stepRate)', which is called at the first
    use.

    Parameters
    ----------

    stride : int
      The bytes from one corner to the next, passed on as it is.

    cls : Classification
      Passed on as its number. May be left out, as in Qt: it is then
      Classification.PerVertex.

    stepRate : int
      May be left out, as in Qt: it is then 1.
    """
    #  QRhiVertexInputBinding::QRhiVertexInputBinding(quint32 stride,
    #      Classification cls, quint32 stepRate)
    number = self._namedNumber('cls', cls)
    self._noteCreation(QRhiVertexInputBinding, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_binding_new_of', stride,
        number, stepRate,
    ))

  @overload(THIS)
  def __init__(self, other: QRhiVertexInputBinding) -> None:
    """
    Calls C++'s copy constructor of QRhiVertexInputBinding at once, as
    C++ does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiVertexInputBinding
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QRhiVertexInputBinding::QRhiVertexInputBinding(const
    #      QRhiVertexInputBinding &other)
    self._noteCreation(QRhiVertexInputBinding, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_binding_copy',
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
