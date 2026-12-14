"""
QShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QShader in 'rhi/qshader.h', a
#  folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QByteArray, QList

#  The cute classes this file names and is not built on. Each is brought
#  in by the program that uses it, and a signature naming it waits until
#  then; see 'WAIT'.
QShaderCode = WAIT['QShaderCode']
QShaderDescription = WAIT['QShaderDescription']
QShaderKey = WAIT['QShaderKey']


class QShader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShader: one shader in every form the backends
  of Qt's rendering layer take (SPIR-V, GLSL, HLSL, Metal), with what it
  reads and writes, as Qt's tool 'qsb' bakes it of a shader's source.

  A program makes one of the bytes of a '.qsb' file:
  'QShader.fromSerialized(data)', and hands it to a pipeline in a
  'QRhiShaderStage'. 'QShader()' is a shader that is not valid. C++
  hands one around as a copy, so every C++ object behind a cute one is
  Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'fromSerialized', 'serialized', 'isValid', 'stage', 'setStage',
  'description', 'setDescription', 'detach', 'availableShaders',
  'shader', 'setShader', 'removeShader', '__eq__' and '__ne__', and the
  enumerating classes 'Stage', 'Source', 'Variant' and
  'SerializedFormatVersion'. It can be made from Python, in 2 ways; see
  '__init__'.

  What to expect
  --------------

  - 'availableShaders()' gives the key of every form the shader holds,
    each a 'QShaderKey' (the language, its version, the variant), in a
    'QList[QShaderKey]'; 'shader(key)' gives the form a key names, a
    'QShaderCode' (the text or the bytes, and the name of the function
    it begins at), and one that holds nothing where the shader has no
    form of that key.
  - 'setShader' and 'removeShader' change this QShader alone: a copy
    made before keeps what it held.
  - 'description()' gives what the shader reads and writes, a
    'QShaderDescription': its inputs and outputs, its blocks of
    uniforms, its samplers. It is a copy: nothing changes in the
    QShader until one is handed to 'setDescription'.

  What is left out, and why
  -------------------------

  - Qt's 'nativeResourceBindingMap', 'setResourceBindingMap',
    'removeResourceBindingMap', the three functions of
    'separateToCombinedImageSamplerMappingList' and the three of
    'nativeShaderInfo': what Qt's tool 'qsb' notes for the backends of
    Direct3D, Metal and OpenGL about one form of a shader, in a map of
    pairs and in two structs written inside the class; not written yet.
  """

  class Stage(CuteNum):
    """
    The enum 'QShader::Stage' of Qt, with the 6 names Qt gives in it.
    """

    VertexStage = Kee[int](0)
    TessellationControlStage = Kee[int](1)
    TessellationEvaluationStage = Kee[int](2)
    GeometryStage = Kee[int](3)
    FragmentStage = Kee[int](4)
    ComputeStage = Kee[int](5)

  class Source(CuteNum):
    """
    The enum 'QShader::Source' of Qt, with the 8 names Qt gives in it.
    """

    SpirvShader = Kee[int](0)
    GlslShader = Kee[int](1)
    HlslShader = Kee[int](2)
    DxbcShader = Kee[int](3)
    MslShader = Kee[int](4)
    DxilShader = Kee[int](5)
    MetalLibShader = Kee[int](6)
    WgslShader = Kee[int](7)

  class Variant(CuteNum):
    """
    The enum 'QShader::Variant' of Qt, with the 6 names Qt gives in it.
    """

    StandardShader = Kee[int](0)
    BatchableVertexShader = Kee[int](1)
    UInt16IndexedVertexAsComputeShader = Kee[int](2)
    UInt32IndexedVertexAsComputeShader = Kee[int](3)
    NonIndexedVertexAsComputeShader = Kee[int](4)
    HdrCapableFragmentShader = Kee[int](5)

  class SerializedFormatVersion(CuteNum):
    """
    The enum 'QShader::SerializedFormatVersion' of Qt, with the 3 names
    Qt gives in it.
    """

    Latest = Kee[int](0)
    Qt_6_5 = Kee[int](1)
    Qt_6_4 = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArray)
  def fromSerialized(data: QByteArray) -> QShader:
    """
    Calls Qt's 'static QShader QShader::fromSerialized(const QByteArray
    &data)': the shader the bytes of a '.qsb' file hold.
    'QShader.fromSerialized(QByteArray(open(path, "rb").read()))'.

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays
      Python's own.

    Returns
    -------

    QShader
      A new cute QShader, which Python owns. It is not valid where the
      bytes are no shader: see 'isValid'.
    """
    #  static QShader QShader::fromSerialized(const QByteArray &data)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_from_serialized',
        CuteMixin._valueOf(data))
    return QShader._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShader'

  #  Qt's destructor of the class. Naming it makes this a value class:
  #  Python owns every C++ object behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_cute_shader_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """Calls Qt's 'bool QShader::isValid() const': whether it holds a
    shader in at least one form."""
    #  bool QShader::isValid() const
    return self.uglySide.call('ritual_cute_shader_is_valid')

  def stage(self) -> Stage:
    """Calls Qt's 'Stage QShader::stage() const'."""
    #  Stage QShader::stage() const
    return QShader.Stage(self.uglySide.call('ritual_cute_shader_stage'))

  def description(self) -> QShaderDescription:
    """
    Calls Qt's 'QShaderDescription QShader::description() const': what
    the shader reads and writes, as Qt's tool 'qsb' noted it.

    Returns
    -------

    QShaderDescription
      A new cute QShaderDescription around the copy Qt gave back, which
      Python owns. It is not valid where the QShader is not.
    """
    #  QShaderDescription QShader::description() const
    address = self.uglySide.call('ritual_cute_shader_description')
    from . import QShaderDescription
    return QShaderDescription._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Stage)
  def setStage(self, stage: Stage) -> None:
    """Calls Qt's 'void QShader::setStage(Stage stage)'."""
    #  void QShader::setStage(Stage stage)
    self.uglySide.call('ritual_cute_shader_set_stage', stage.value)

  @overload(QShaderDescription)
  def setDescription(self, desc: QShaderDescription) -> None:
    """
    Calls Qt's 'void QShader::setDescription(const QShaderDescription
    &desc)': 'desc' becomes what the QShader says it reads and writes.

    Parameters
    ----------

    desc : QShaderDescription
      Passed on as a value: the QShader keeps a copy of the C++ object,
      which stays Python's own.
    """
    #  void QShader::setDescription(const QShaderDescription &desc)
    self.uglySide.call(
        'ritual_cute_shader_set_description', self._valueOf(desc))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShader:
    """
    Gives a new QShader made by C++'s copy constructor: a C++ object of its
    own, which Python owns, holding what this one holds.
    """
    return QShader(self)

  def __deepcopy__(self, memo: dict) -> QShader:
    """As '__copy__': C++ copies a QShader whole."""
    return QShader(self)

  @overload(THIS)
  def __eq__(self, rhs: QShader) -> bool:
    """
    Calls Qt's 'bool operator==(const QShader &a, const QShader &b)': whether
    both hold the same shader in the same forms.
    """
    #  bool operator==(const QShader &a, const QShader &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_equal',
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
  def __ne__(self, rhs: QShader) -> bool:
    """
    Calls Qt's 'bool operator!=(const QShader &a, const QShader &b)', which
    is Qt's '==' turned round.
    """
    #  bool operator!=(const QShader &a, const QShader &b)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_equal',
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
    Notes what was given, for Qt's 'QShader::QShader()', which is called
    at the first use: a shader that is not valid.
    """
    #  QShader::QShader()
    self._noteCreation(QShader, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_new',
    ))

  @overload(THIS)
  def __init__(self, other: QShader) -> None:
    """
    Calls Qt's 'QShader::QShader(const QShader &other)' at once, as C++
    does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QShader
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QShader::QShader(const QShader &other)
    self._noteCreation(QShader, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_copy', self._valueOf(other),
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

  def detach(self) -> None:
    """Calls Qt's 'void QShader::detach()': the shader gets what it
    holds for itself, where it shares it with a copy."""
    #  void QShader::detach()
    self.uglySide.call('ritual_cute_shader_detach')

  @overload()
  @overload(SerializedFormatVersion)
  def serialized(
      self,
      version: SerializedFormatVersion = SerializedFormatVersion.Latest,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QShader::serialized(SerializedFormatVersion
    version) const': the bytes 'fromSerialized' makes the shader of
    again.

    Parameters
    ----------

    version : SerializedFormatVersion
      Passed on as its number. May be left out, as in Qt: it is then
      SerializedFormatVersion.Latest.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QShader::serialized(SerializedFormatVersion version) const
    address = self.uglySide.call(
        'ritual_cute_shader_serialized', version.value)
    return QByteArray._cuteOwning(address)

  def availableShaders(self) -> QList[QShaderKey]:
    """
    Calls Qt's 'QList<QShaderKey> QShader::availableShaders() const':
    the key of every form of the shader this QShader holds.

    Returns
    -------

    QList[QShaderKey]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QShaderKey> QShader::availableShaders() const
    address = self.uglySide.call('ritual_cute_shader_available_shaders')
    from . import QShaderKey
    return QList[QShaderKey]._cuteOwning(address)

  @overload(QShaderKey)
  def shader(self, key: QShaderKey) -> QShaderCode:
    """
    Calls Qt's 'QShaderCode QShader::shader(const QShaderKey &key)
    const': the form of the shader 'key' names.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ object, which stays
      Python's own.

    Returns
    -------

    QShaderCode
      A new cute QShaderCode around the copy Qt gave back, which Python
      owns. It holds nothing where the shader has no form of that key.
    """
    #  QShaderCode QShader::shader(const QShaderKey &key) const
    address = self.uglySide.call(
        'ritual_cute_shader_shader', self._valueOf(key))
    from . import QShaderCode
    return QShaderCode._cuteOwning(address)

  @overload(QShaderKey, QShaderCode)
  def setShader(self, key: QShaderKey, shader: QShaderCode) -> None:
    """
    Calls Qt's 'void QShader::setShader(const QShaderKey &key, const
    QShaderCode &shader)': 'shader' becomes the form 'key' names, in the
    place of the one the QShader held of that key, if any.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: the QShader keeps a copy of the C++ object,
      which stays Python's own.

    shader : QShaderCode
      Passed on as a value: the QShader keeps a copy of the C++ object,
      which stays Python's own.
    """
    #  void QShader::setShader(const QShaderKey &key, const QShaderCode
    #      &shader)
    self.uglySide.call(
        'ritual_cute_shader_set_shader', self._valueOf(key),
        self._valueOf(shader))

  @overload(QShaderKey)
  def removeShader(self, key: QShaderKey) -> None:
    """
    Calls Qt's 'void QShader::removeShader(const QShaderKey &key)': the
    QShader no longer holds the form 'key' names. Nothing happens where
    it held none.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ object, which stays
      Python's own.
    """
    #  void QShader::removeShader(const QShaderKey &key)
    self.uglySide.call(
        'ritual_cute_shader_remove_shader', self._valueOf(key))
