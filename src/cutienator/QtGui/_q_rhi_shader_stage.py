"""
QRhiShaderStage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiShaderStage in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import QShader


class QRhiShaderStage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiShaderStage: a shader with the stage of a
  pipeline it is for, as the vertex stage or the fragment stage.
  'QRhiGraphicsPipeline.setShaderStages' takes a list of them. Qt also
  names the class 'QRhiGraphicsShaderStage'.

  A program makes one, as in C++: 'QRhiShaderStage(type, shader)', with
  the variant of the shader after them where it is not the standard
  one. C++ hands one around as a copy, so every C++ object behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'type', 'setType', 'shader', 'setShader', 'shaderVariant',
  'setShaderVariant', '__eq__' and '__ne__', and the enum 'Type'. It can
  be made from Python, in 4 ways; see '__init__'.
  """

  class Type(CuteNum):
    """
    The enum 'QRhiShaderStage::Type' of Qt, with the 6 names Qt gives in
    it.
    """

    Vertex = Kee[int](0)
    TessellationControl = Kee[int](1)
    TessellationEvaluation = Kee[int](2)
    Geometry = Kee[int](3)
    Fragment = Kee[int](4)
    Compute = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiShaderStage'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_shader_stage_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def type(self) -> Type:
    """Calls Qt's 'Type QRhiShaderStage::type() const'."""
    #  Type QRhiShaderStage::type() const
    return QRhiShaderStage.Type(self.uglySide.call(
        'ritual_cute_rhi_shader_stage_type',
    ))

  def shader(self) -> QShader:
    """
    Calls Qt's 'QShader QRhiShaderStage::shader() const'.

    Returns
    -------

    QShader
      A new cute QShader around the copy Qt gave back. Python owns it.
    """
    #  QShader QRhiShaderStage::shader() const
    address = self.uglySide.call('ritual_cute_rhi_shader_stage_shader')
    return QShader._cuteOwning(address)

  def shaderVariant(self) -> QShader.Variant:
    """Calls Qt's 'QShader::Variant QRhiShaderStage::shaderVariant()
    const'."""
    #  QShader::Variant QRhiShaderStage::shaderVariant() const
    return QShader.Variant(self.uglySide.call(
        'ritual_cute_rhi_shader_stage_shader_variant',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Type)
  def setType(self, t: Type) -> None:
    """Calls Qt's 'void QRhiShaderStage::setType(Type t)'."""
    #  void QRhiShaderStage::setType(Type t)
    self.uglySide.call(
        'ritual_cute_rhi_shader_stage_set_type', self._namedNumber('t', t))

  @overload(QShader)
  def setShader(self, s: QShader) -> None:
    """
    Calls Qt's 'void QRhiShaderStage::setShader(const QShader &s)'.

    Parameters
    ----------

    s : QShader
      Passed on as a value: Qt reads the C++ QShader, which stays
      Python's own.
    """
    #  void QRhiShaderStage::setShader(const QShader &s)
    self.uglySide.call(
        'ritual_cute_rhi_shader_stage_set_shader', self._valueOf(s))

  @overload(QShader.Variant)
  def setShaderVariant(self, v: QShader.Variant) -> None:
    """Calls Qt's 'void QRhiShaderStage::setShaderVariant(QShader::Variant
    v)'."""
    #  void QRhiShaderStage::setShaderVariant(QShader::Variant v)
    self.uglySide.call(
        'ritual_cute_rhi_shader_stage_set_shader_variant',
        self._namedNumber('v', v))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiShaderStage:
    """
    Gives a new QRhiShaderStage made by C++'s copy constructor: a C++ object
    of its own, which Python owns, holding what this one holds.
    """
    return QRhiShaderStage(self)

  def __deepcopy__(self, memo: dict) -> QRhiShaderStage:
    """As '__copy__': C++ copies a QRhiShaderStage whole."""
    return QRhiShaderStage(self)

  @overload(THIS)
  def __eq__(self, rhs: QRhiShaderStage) -> bool:
    """
    Calls Qt's 'bool operator==(const QRhiShaderStage &a, const
    QRhiShaderStage &b)': whether the type, the shader and the variant are
    the same.
    """
    #  bool operator==(const QRhiShaderStage &a, const QRhiShaderStage &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_shader_stage_equal',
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
  def __ne__(self, rhs: QRhiShaderStage) -> bool:
    """
    Calls Qt's 'bool operator!=(const QRhiShaderStage &a, const
    QRhiShaderStage &b)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QRhiShaderStage &a, const QRhiShaderStage &b)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_shader_stage_equal',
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
    Notes what was given, for Qt's 'QRhiShaderStage::QRhiShaderStage()',
    which is called at the first use: the vertex stage with a shader
    that is not valid.
    """
    #  QRhiShaderStage::QRhiShaderStage()
    self._noteCreation(QRhiShaderStage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_shader_stage_new',
    ))

  @overload(Type, QShader)
  @overload(Type, QShader, QShader.Variant)
  def __init__(
      self,
      type: Type,
      shader: QShader,
      v: QShader.Variant = QShader.Variant.StandardShader,
  ) -> None:
    """
    Notes what was given, for Qt's 'QRhiShaderStage::QRhiShaderStage(Type
    type, const QShader &shader, QShader::Variant v)', which is called at
    the first use.

    Parameters
    ----------

    type : Type
      Passed on as its number.

    shader : QShader
      Passed on as a value: Qt copies the C++ QShader, which stays
      Python's own.

    v : QShader.Variant
      Passed on as its number. May be left out, as in Qt: it is then
      QShader.Variant.StandardShader.
    """
    #  QRhiShaderStage::QRhiShaderStage(Type type, const QShader &shader,
    #      QShader::Variant v)
    number = self._namedNumber('type', type)
    variant = self._namedNumber('v', v)
    self._noteCreation(QRhiShaderStage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_shader_stage_new_of', number,
        self._valueOf(shader), variant,
    ))

  @overload(THIS)
  def __init__(self, other: QRhiShaderStage) -> None:
    """
    Calls C++'s copy constructor of QRhiShaderStage at once, as C++ does:
    it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiShaderStage
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QRhiShaderStage::QRhiShaderStage(const QRhiShaderStage &other)
    self._noteCreation(QRhiShaderStage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_shader_stage_copy', self._valueOf(other),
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
