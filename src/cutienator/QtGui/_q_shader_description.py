"""
QShaderDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QShaderDescription in
#  'rhi/qshaderdescription.h', a folder of headers ClassGenerator writes
#  no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import BytesLike, CuteFlags, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QByteArray, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple

#  The cute class this file names and is not built on. It is brought in
#  by the program that uses it, and a signature naming it waits until
#  then; see 'WAIT'.
QDataStream = WAIT['QDataStream']


class QShaderDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShaderDescription: what a shader reads and
  writes, as Qt's tool 'qsb' notes it when it bakes the shader: its
  inputs and outputs, its blocks of uniforms, the samplers and images it
  names. 'QShader.description()' gives the one of a shader. With it a
  program finds, without reading the source of the shader, at which
  location an input is, how large a block of uniforms is, and at which
  byte of it each variable lies.

  A program makes one, as in C++: 'QShaderDescription()' is an empty
  one, which is not valid. C++ hands one around as a copy, so every C++
  object behind a cute one is Python's own: it is removed, by the ritual
  named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'isValid', 'toJson', 'serialize', 'deserialize', 'detach', '__eq__'
  and '__ne__'; the eleven lists 'inputVariables', 'outputVariables',
  'uniformBlocks', 'pushConstantBlocks', 'storageBlocks',
  'combinedImageSamplers', 'separateImages', 'separateSamplers',
  'storageImages', 'inputBuiltinVariables' and
  'outputBuiltinVariables'; 'computeShaderLocalSize',
  'tessellationOutputVertexCount', 'tessellationMode',
  'tessellationWindingOrder' and 'tessellationPartitioning'; the
  enumerating classes 'VariableType', 'ImageFormat', 'ImageFlag',
  'QualifierFlag', 'BuiltinType', 'TessellationMode',
  'TessellationWindingOrder' and 'TessellationPartitioning'; and the six
  structs Qt writes inside the class, 'BlockVariable', 'InOutVariable',
  'UniformBlock', 'PushConstantBlock', 'StorageBlock' and
  'BuiltinVariable', each a class in here with Qt's data members as
  attributes. Every function Qt's QShaderDescription has is here. It can
  be made from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - Each of the eleven lists is a copy, a 'QList' of one of the structs,
    as 'QList[QShaderDescription.InOutVariable]': 'len', an index and
    'for' work on it, and each element it gives is a copy again. Qt has
    no function that puts a struct into a description: changing a list
    or a struct changes nothing in the description it came from.
  - 'toJson()' gives the whole description as the text of a JSON
    document, in a QByteArray; Qt has no function that reads that text
    back. 'serialize' and 'deserialize' write and read Qt's own bytes.
  - Two are equal where every list and every number of them is: Qt's
    '=='.
  - 'computeShaderLocalSize()' gives a tuple of three numbers, where
    C++ gives a 'std::array<uint, 3>'.
  - A wrong argument is refused in Python, with 'DispatchException',
    and never reaches C++.
  """

  class VariableType(CuteNum):
    """
    The enum 'QShaderDescription::VariableType' of Qt, with the 70 names Qt
    gives in it.
    """

    Unknown = Kee[int](0)
    Float = Kee[int](1)
    Vec2 = Kee[int](2)
    Vec3 = Kee[int](3)
    Vec4 = Kee[int](4)
    Mat2 = Kee[int](5)
    Mat2x3 = Kee[int](6)
    Mat2x4 = Kee[int](7)
    Mat3 = Kee[int](8)
    Mat3x2 = Kee[int](9)
    Mat3x4 = Kee[int](10)
    Mat4 = Kee[int](11)
    Mat4x2 = Kee[int](12)
    Mat4x3 = Kee[int](13)
    Int = Kee[int](14)
    Int2 = Kee[int](15)
    Int3 = Kee[int](16)
    Int4 = Kee[int](17)
    Uint = Kee[int](18)
    Uint2 = Kee[int](19)
    Uint3 = Kee[int](20)
    Uint4 = Kee[int](21)
    Bool = Kee[int](22)
    Bool2 = Kee[int](23)
    Bool3 = Kee[int](24)
    Bool4 = Kee[int](25)
    Double = Kee[int](26)
    Double2 = Kee[int](27)
    Double3 = Kee[int](28)
    Double4 = Kee[int](29)
    DMat2 = Kee[int](30)
    DMat2x3 = Kee[int](31)
    DMat2x4 = Kee[int](32)
    DMat3 = Kee[int](33)
    DMat3x2 = Kee[int](34)
    DMat3x4 = Kee[int](35)
    DMat4 = Kee[int](36)
    DMat4x2 = Kee[int](37)
    DMat4x3 = Kee[int](38)
    Sampler1D = Kee[int](39)
    Sampler2D = Kee[int](40)
    Sampler2DMS = Kee[int](41)
    Sampler3D = Kee[int](42)
    SamplerCube = Kee[int](43)
    Sampler1DArray = Kee[int](44)
    Sampler2DArray = Kee[int](45)
    Sampler2DMSArray = Kee[int](46)
    Sampler3DArray = Kee[int](47)
    SamplerCubeArray = Kee[int](48)
    SamplerRect = Kee[int](49)
    SamplerBuffer = Kee[int](50)
    SamplerExternalOES = Kee[int](51)
    Sampler = Kee[int](52)
    Image1D = Kee[int](53)
    Image2D = Kee[int](54)
    Image2DMS = Kee[int](55)
    Image3D = Kee[int](56)
    ImageCube = Kee[int](57)
    Image1DArray = Kee[int](58)
    Image2DArray = Kee[int](59)
    Image2DMSArray = Kee[int](60)
    Image3DArray = Kee[int](61)
    ImageCubeArray = Kee[int](62)
    ImageRect = Kee[int](63)
    ImageBuffer = Kee[int](64)
    Struct = Kee[int](65)
    Half = Kee[int](66)
    Half2 = Kee[int](67)
    Half3 = Kee[int](68)
    Half4 = Kee[int](69)

  class ImageFormat(CuteNum):
    """
    The enum 'QShaderDescription::ImageFormat' of Qt, with the 40 names Qt
    gives in it.
    """

    ImageFormatUnknown = Kee[int](0)
    ImageFormatRgba32f = Kee[int](1)
    ImageFormatRgba16f = Kee[int](2)
    ImageFormatR32f = Kee[int](3)
    ImageFormatRgba8 = Kee[int](4)
    ImageFormatRgba8Snorm = Kee[int](5)
    ImageFormatRg32f = Kee[int](6)
    ImageFormatRg16f = Kee[int](7)
    ImageFormatR11fG11fB10f = Kee[int](8)
    ImageFormatR16f = Kee[int](9)
    ImageFormatRgba16 = Kee[int](10)
    ImageFormatRgb10A2 = Kee[int](11)
    ImageFormatRg16 = Kee[int](12)
    ImageFormatRg8 = Kee[int](13)
    ImageFormatR16 = Kee[int](14)
    ImageFormatR8 = Kee[int](15)
    ImageFormatRgba16Snorm = Kee[int](16)
    ImageFormatRg16Snorm = Kee[int](17)
    ImageFormatRg8Snorm = Kee[int](18)
    ImageFormatR16Snorm = Kee[int](19)
    ImageFormatR8Snorm = Kee[int](20)
    ImageFormatRgba32i = Kee[int](21)
    ImageFormatRgba16i = Kee[int](22)
    ImageFormatRgba8i = Kee[int](23)
    ImageFormatR32i = Kee[int](24)
    ImageFormatRg32i = Kee[int](25)
    ImageFormatRg16i = Kee[int](26)
    ImageFormatRg8i = Kee[int](27)
    ImageFormatR16i = Kee[int](28)
    ImageFormatR8i = Kee[int](29)
    ImageFormatRgba32ui = Kee[int](30)
    ImageFormatRgba16ui = Kee[int](31)
    ImageFormatRgba8ui = Kee[int](32)
    ImageFormatR32ui = Kee[int](33)
    ImageFormatRgb10a2ui = Kee[int](34)
    ImageFormatRg32ui = Kee[int](35)
    ImageFormatRg16ui = Kee[int](36)
    ImageFormatRg8ui = Kee[int](37)
    ImageFormatR16ui = Kee[int](38)
    ImageFormatR8ui = Kee[int](39)

  class ImageFlag(CuteFlags):
    """
    The flags enum 'QShaderDescription::ImageFlag' of Qt, with the 2 names Qt
    gives in it. Qt names the type of its combinations
    'QShaderDescription::ImageFlags'.
    """

    ReadOnlyImage = 0x1
    WriteOnlyImage = 0x2

  ImageFlags = ImageFlag

  class QualifierFlag(CuteFlags):
    """
    The flags enum 'QShaderDescription::QualifierFlag' of Qt, with the 5
    names Qt gives in it. Qt names the type of its combinations
    'QShaderDescription::QualifierFlags'.
    """

    QualifierReadOnly = 0x1
    QualifierWriteOnly = 0x2
    QualifierCoherent = 0x4
    QualifierVolatile = 0x8
    QualifierRestrict = 0x10

  QualifierFlags = QualifierFlag

  class BuiltinType(CuteNum):
    """
    The enum 'QShaderDescription::BuiltinType' of Qt, with the 30 names Qt
    gives in it.
    """

    PositionBuiltin = Kee[int](0)
    PointSizeBuiltin = Kee[int](1)
    ClipDistanceBuiltin = Kee[int](3)
    CullDistanceBuiltin = Kee[int](4)
    VertexIdBuiltin = Kee[int](5)
    InstanceIdBuiltin = Kee[int](6)
    PrimitiveIdBuiltin = Kee[int](7)
    InvocationIdBuiltin = Kee[int](8)
    LayerBuiltin = Kee[int](9)
    ViewportIndexBuiltin = Kee[int](10)
    TessLevelOuterBuiltin = Kee[int](11)
    TessLevelInnerBuiltin = Kee[int](12)
    TessCoordBuiltin = Kee[int](13)
    PatchVerticesBuiltin = Kee[int](14)
    FragCoordBuiltin = Kee[int](15)
    PointCoordBuiltin = Kee[int](16)
    FrontFacingBuiltin = Kee[int](17)
    SampleIdBuiltin = Kee[int](18)
    SamplePositionBuiltin = Kee[int](19)
    SampleMaskBuiltin = Kee[int](20)
    FragDepthBuiltin = Kee[int](22)
    NumWorkGroupsBuiltin = Kee[int](24)
    WorkgroupSizeBuiltin = Kee[int](25)
    WorkgroupIdBuiltin = Kee[int](26)
    LocalInvocationIdBuiltin = Kee[int](27)
    GlobalInvocationIdBuiltin = Kee[int](28)
    LocalInvocationIndexBuiltin = Kee[int](29)
    VertexIndexBuiltin = Kee[int](42)
    InstanceIndexBuiltin = Kee[int](43)
    ViewIndexBuiltin = Kee[int](4440)

  class TessellationMode(CuteNum):
    """
    The enum 'QShaderDescription::TessellationMode' of Qt, with the 4 names
    Qt gives in it.
    """

    UnknownTessellationMode = Kee[int](0)
    TrianglesTessellationMode = Kee[int](1)
    QuadTessellationMode = Kee[int](2)
    IsolineTessellationMode = Kee[int](3)

  class TessellationWindingOrder(CuteNum):
    """
    The enum 'QShaderDescription::TessellationWindingOrder' of Qt, with the 3
    names Qt gives in it.
    """

    UnknownTessellationWindingOrder = Kee[int](0)
    CwTessellationWindingOrder = Kee[int](1)
    CcwTessellationWindingOrder = Kee[int](2)

  class TessellationPartitioning(CuteNum):
    """
    The enum 'QShaderDescription::TessellationPartitioning' of Qt, with the 4
    names Qt gives in it.
    """

    UnknownTessellationPartitioning = Kee[int](0)
    EqualTessellationPartitioning = Kee[int](1)
    FractionalEvenTessellationPartitioning = Kee[int](2)
    FractionalOddTessellationPartitioning = Kee[int](3)

  #  The structs Qt writes inside QShaderDescription, each a class in
  #  here as in C++, with the list of them after it.

  class BlockVariable(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::BlockVariable: one variable of
    a block of uniforms, of a block of push constants or of a storage block:
    its name, its type, at which byte of the block it begins and how many
    bytes it takes. The data member 'members' of 'UniformBlock',
    'PushConstantBlock' and 'StorageBlock' is a list of them, and so is
    'structMembers' of a variable that is a struct of the shading language:
    the variables of that struct.

    A struct of C++ with data members alone, which a program makes,
    'QShaderDescription.BlockVariable()', and whose attributes it then sets.
    C++ hands one around as a copy, so every C++ object behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 9 in all, named here with
    what each holds in one just made: 'name' (a QByteArray: empty), 'type'
    ('VariableType.Unknown'), 'offset' (0), 'size' (0), 'arrayDims' (a
    'QList[int]': empty), 'arrayStride' (0), 'matrixStride' (0),
    'matrixIsRowMajor' (False), 'structMembers' (a 'QList[BlockVariable]':
    empty); see the section 'NAMESPACE'. '__eq__' and '__ne__' are Qt's. It
    can be made from Python, in 2 ways; see '__init__'.
    'QList[QShaderDescription.BlockVariable]' is the list of them.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once. Anything
      but what the member holds is refused with 'TypeException', and never
      reaches C++: a 'bytes' and a 'str' are no QByteArray.
    - 'name', 'arrayDims' and 'structMembers' give what stands for the member
      itself, not a copy: a change made through it changes this
      BlockVariable. Writing one of them hands Qt a copy; a list of Python is
      taken where the member is a list.
    - The enumerating classes are those of the class it is written in, as
      'QShaderDescription.VariableType'.
    - Two are equal where every data member of them is: Qt's '=='.
    - Qt has no function that puts one into a QShaderDescription: what a
      description gives is a copy, and changing it changes nothing in the
      description.
    - 'offset', 'size', 'arrayStride' and 'matrixStride' count bytes.
      'arrayDims' holds one number for each dimension of an array, and is
      empty for a variable that is no array.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QShaderDescription::BlockVariable'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_shader_block_var_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::BlockVariable, each read
    #  and written by rituals of its own.
    name = Field()
    type = Field()
    offset = Field()
    size = Field()
    arrayDims = Field()
    arrayStride = Field()
    matrixStride = Field()
    matrixIsRowMajor = Field()
    structMembers = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QShaderDescription::BlockVariable::name' in place: what it gives stands
      for the member itself, and a change made through it changes this
      BlockVariable. It keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::BlockVariable::name
      address = self.uglySide.call('ritual_cute_shader_block_var_name')
      return QByteArray._cuteInside(address, self)

    @type.GET
    def _getType(self) -> VariableType:
      """
      Reads Qt's data member 'VariableType
      QShaderDescription::BlockVariable::type'.
      """
      #  reads the data member VariableType
      #      QShaderDescription::BlockVariable::type
      return QShaderDescription.VariableType(self.uglySide.call(
          'ritual_cute_shader_block_var_type',
      ))

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'int QShaderDescription::BlockVariable::offset'.
      """
      #  reads the data member int QShaderDescription::BlockVariable::offset
      return self.uglySide.call('ritual_cute_shader_block_var_offset')

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'int QShaderDescription::BlockVariable::size'.
      """
      #  reads the data member int QShaderDescription::BlockVariable::size
      return self.uglySide.call('ritual_cute_shader_block_var_size')

    @arrayDims.GET
    def _getArrayDims(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QShaderDescription::BlockVariable::arrayDims' in place: what it gives
      stands for the member itself, and a change made through it changes this
      BlockVariable. It keeps this object alive while it is held.
      """
      #  reads the data member QList<int>
      #      QShaderDescription::BlockVariable::arrayDims
      address = self.uglySide.call('ritual_cute_shader_block_var_array_dims')
      return QList[int]._cuteInside(address, self)

    @arrayStride.GET
    def _getArrayStride(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::BlockVariable::arrayStride'.
      """
      #  reads the data member int
      #      QShaderDescription::BlockVariable::arrayStride
      return self.uglySide.call('ritual_cute_shader_block_var_array_stride')

    @matrixStride.GET
    def _getMatrixStride(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::BlockVariable::matrixStride'.
      """
      #  reads the data member int
      #      QShaderDescription::BlockVariable::matrixStride
      return self.uglySide.call('ritual_cute_shader_block_var_matrix_stride')

    @matrixIsRowMajor.GET
    def _getMatrixIsRowMajor(self) -> bool:
      """
      Reads Qt's data member 'bool
      QShaderDescription::BlockVariable::matrixIsRowMajor'.
      """
      #  reads the data member bool
      #      QShaderDescription::BlockVariable::matrixIsRowMajor
      return self.uglySide.call(
          'ritual_cute_shader_block_var_matrix_is_row_major',
      )

    @structMembers.GET
    def _getStructMembers(self) -> QList[BlockVariable]:
      """
      Reads Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::BlockVariable::structMembers' in place: what it
      gives stands for the member itself, and a change made through it
      changes this BlockVariable. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QShaderDescription::BlockVariable>
      #      QShaderDescription::BlockVariable::structMembers
      address = self.uglySide.call(
          'ritual_cute_shader_block_var_struct_members',
      )
      return QList[QShaderDescription.BlockVariable]._cuteInside(
          address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QShaderDescription::BlockVariable::name'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      value = BytesLike.fit(QByteArray, value)
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::BlockVariable::name
      self.uglySide.call(
          'ritual_cute_shader_block_var_set_name', self._valueOf(value),
      )

    @type.SET
    def _setType(self, value: VariableType) -> None:
      """
      Writes Qt's data member 'VariableType
      QShaderDescription::BlockVariable::type'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QShaderDescription.VariableType):
        raise TypeException('type', value, QShaderDescription.VariableType)
      #  writes the data member VariableType
      #      QShaderDescription::BlockVariable::type
      self.uglySide.call(
          'ritual_cute_shader_block_var_set_type',
          self._namedNumber('type', value),
      )

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::BlockVariable::offset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member int QShaderDescription::BlockVariable::offset
      self.uglySide.call(
          'ritual_cute_shader_block_var_set_offset', value,
      )

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int QShaderDescription::BlockVariable::size'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member int QShaderDescription::BlockVariable::size
      self.uglySide.call(
          'ritual_cute_shader_block_var_set_size', value,
      )

    @arrayDims.SET
    def _setArrayDims(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QShaderDescription::BlockVariable::arrayDims'. A list of Python is made
      a list of Qt first. Anything but what the member holds is refused with
      'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('arrayDims', value, QList[int])
      #  writes the data member QList<int>
      #      QShaderDescription::BlockVariable::arrayDims
      self.uglySide.call(
          'ritual_cute_shader_block_var_set_array_dims',
          self._valueOf(value),
      )

    @arrayStride.SET
    def _setArrayStride(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::BlockVariable::arrayStride'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('arrayStride', value, int)
      #  writes the data member int
      #      QShaderDescription::BlockVariable::arrayStride
      self.uglySide.call(
          'ritual_cute_shader_block_var_set_array_stride', value,
      )

    @matrixStride.SET
    def _setMatrixStride(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::BlockVariable::matrixStride'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('matrixStride', value, int)
      #  writes the data member int
      #      QShaderDescription::BlockVariable::matrixStride
      self.uglySide.call(
          'ritual_cute_shader_block_var_set_matrix_stride', value,
      )

    @matrixIsRowMajor.SET
    def _setMatrixIsRowMajor(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QShaderDescription::BlockVariable::matrixIsRowMajor'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('matrixIsRowMajor', value, bool)
      #  writes the data member bool
      #      QShaderDescription::BlockVariable::matrixIsRowMajor
      self.uglySide.call(
          'ritual_cute_shader_block_var_set_matrix_is_row_major', value,
      )

    @structMembers.SET
    def _setStructMembers(self, value: QList[BlockVariable]) -> None:
      """
      Writes Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::BlockVariable::structMembers'. A list of Python is
      made a list of Qt first. Anything but what the member holds is refused
      with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QShaderDescription.BlockVariable](value)
      if not isinstance(value, QList[QShaderDescription.BlockVariable]):
        raise TypeException(
            'structMembers', value, QList[QShaderDescription.BlockVariable])
      #  writes the data member QList<QShaderDescription::BlockVariable>
      #      QShaderDescription::BlockVariable::structMembers
      self.uglySide.call(
          'ritual_cute_shader_block_var_set_struct_members',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BlockVariable:
      """
      Gives a new BlockVariable made by C++'s copy constructor: a C++ object
      of its own, which Python owns, holding what this one holds.
      """
      return QShaderDescription.BlockVariable(self)

    def __deepcopy__(self, memo: dict) -> BlockVariable:
      """As '__copy__': C++ copies a BlockVariable whole."""
      return QShaderDescription.BlockVariable(self)

    @overload(THIS)
    def __eq__(self, rhs: BlockVariable) -> bool:
      """
      Calls Qt's 'bool operator==(const QShaderDescription::BlockVariable
      &lhs, const QShaderDescription::BlockVariable &rhs)': whether every
      data member of the two is equal.
      """
      #  bool operator==(const QShaderDescription::BlockVariable &lhs, const
      #      QShaderDescription::BlockVariable &rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_block_var_equal',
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
    def __ne__(self, rhs: BlockVariable) -> bool:
      """
      Calls Qt's 'bool operator!=(const QShaderDescription::BlockVariable
      &lhs, const QShaderDescription::BlockVariable &rhs)', which is Qt's
      '==' turned round.
      """
      #  bool operator!=(const QShaderDescription::BlockVariable &lhs, const
      #      QShaderDescription::BlockVariable &rhs)
      return not Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_block_var_equal',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::BlockVariable::BlockVariable()', which is called
      at the first use: every data member as the docstring of the class says
      it.
      """
      #  QShaderDescription::BlockVariable::BlockVariable()
      self._noteCreation(
          QShaderDescription.BlockVariable, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_block_var_new',
          ))

    @overload(THIS)
    def __init__(self, other: BlockVariable) -> None:
      """
      Calls Qt's 'QShaderDescription::BlockVariable::BlockVariable(const
      QShaderDescription::BlockVariable &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Parameters
      ----------

      other : BlockVariable
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QShaderDescription::BlockVariable::BlockVariable(const
      #      QShaderDescription::BlockVariable &other)
      self._noteCreation(
          QShaderDescription.BlockVariable, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_block_var_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QShaderDescription::BlockVariable>': the list of
  #  QShaderDescription::BlockVariable, which 'QList[BlockVariable]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QShaderDescription::BlockVariable.
  QList.createSpecialization(
      BlockVariable, 'value',
      make='ritual_cute_shader_block_var_list_make',
      add='ritual_cute_shader_block_var_list_add',
      size='ritual_cute_shader_block_var_list_size',
      at='ritual_cute_shader_block_var_list_at',
      drop='ritual_cute_shader_block_var_list_drop',
  )

  class InOutVariable(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::InOutVariable: one input or
    output of a shader, or one sampler or image it reads: its name, its type,
    and the location or the binding it is at.
    'QShaderDescription.inputVariables', 'outputVariables',
    'combinedImageSamplers', 'separateImages', 'separateSamplers' and
    'storageImages' each give a list of them.

    A struct of C++ with data members alone, which a program makes,
    'QShaderDescription.InOutVariable()', and whose attributes it then sets.
    C++ hands one around as a copy, so every C++ object behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 10 in all, named here
    with what each holds in one just made: 'name' (a QByteArray: empty),
    'type' ('VariableType.Unknown'), 'location' (-1), 'binding' (-1),
    'descriptorSet' (-1), 'imageFormat' ('ImageFormat.ImageFormatUnknown'),
    'imageFlags' (an 'ImageFlags': none set), 'arrayDims' (a 'QList[int]':
    empty), 'perPatch' (False), 'structMembers' (a 'QList[BlockVariable]':
    empty); see the section 'NAMESPACE'. '__eq__' and '__ne__' are Qt's. It
    can be made from Python, in 2 ways; see '__init__'.
    'QList[QShaderDescription.InOutVariable]' is the list of them.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once. Anything
      but what the member holds is refused with 'TypeException', and never
      reaches C++: a 'bytes' and a 'str' are no QByteArray.
    - 'name', 'arrayDims' and 'structMembers' give what stands for the member
      itself, not a copy: a change made through it changes this
      InOutVariable. Writing one of them hands Qt a copy; a list of Python is
      taken where the member is a list.
    - The enumerating classes are those of the class it is written in, as
      'QShaderDescription.VariableType'.
    - Two are equal where every data member of them is: Qt's '=='.
    - Qt has no function that puts one into a QShaderDescription: what a
      description gives is a copy, and changing it changes nothing in the
      description.
    - 'location', 'binding' and 'descriptorSet' are -1 where the shader says
      none: an input or output has a location, a sampler or image a binding.
      'imageFormat' and 'imageFlags' say something for a storage image alone.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QShaderDescription::InOutVariable'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_shader_in_out_var_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::InOutVariable, each read
    #  and written by rituals of its own.
    name = Field()
    type = Field()
    location = Field()
    binding = Field()
    descriptorSet = Field()
    imageFormat = Field()
    imageFlags = Field()
    arrayDims = Field()
    perPatch = Field()
    structMembers = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QShaderDescription::InOutVariable::name' in place: what it gives stands
      for the member itself, and a change made through it changes this
      InOutVariable. It keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::InOutVariable::name
      address = self.uglySide.call('ritual_cute_shader_in_out_var_name')
      return QByteArray._cuteInside(address, self)

    @type.GET
    def _getType(self) -> VariableType:
      """
      Reads Qt's data member 'VariableType
      QShaderDescription::InOutVariable::type'.
      """
      #  reads the data member VariableType
      #      QShaderDescription::InOutVariable::type
      return QShaderDescription.VariableType(self.uglySide.call(
          'ritual_cute_shader_in_out_var_type',
      ))

    @location.GET
    def _getLocation(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::InOutVariable::location'.
      """
      #  reads the data member int
      #      QShaderDescription::InOutVariable::location
      return self.uglySide.call('ritual_cute_shader_in_out_var_location')

    @binding.GET
    def _getBinding(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::InOutVariable::binding'.
      """
      #  reads the data member int QShaderDescription::InOutVariable::binding
      return self.uglySide.call('ritual_cute_shader_in_out_var_binding')

    @descriptorSet.GET
    def _getDescriptorSet(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::InOutVariable::descriptorSet'.
      """
      #  reads the data member int
      #      QShaderDescription::InOutVariable::descriptorSet
      return self.uglySide.call(
          'ritual_cute_shader_in_out_var_descriptor_set',
      )

    @imageFormat.GET
    def _getImageFormat(self) -> ImageFormat:
      """
      Reads Qt's data member 'ImageFormat
      QShaderDescription::InOutVariable::imageFormat'.
      """
      #  reads the data member ImageFormat
      #      QShaderDescription::InOutVariable::imageFormat
      return QShaderDescription.ImageFormat(self.uglySide.call(
          'ritual_cute_shader_in_out_var_image_format',
      ))

    @imageFlags.GET
    def _getImageFlags(self) -> ImageFlags:
      """
      Reads Qt's data member 'ImageFlags
      QShaderDescription::InOutVariable::imageFlags'.
      """
      #  reads the data member ImageFlags
      #      QShaderDescription::InOutVariable::imageFlags
      return QShaderDescription.ImageFlags(self.uglySide.call(
          'ritual_cute_shader_in_out_var_image_flags',
      ))

    @arrayDims.GET
    def _getArrayDims(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QShaderDescription::InOutVariable::arrayDims' in place: what it gives
      stands for the member itself, and a change made through it changes this
      InOutVariable. It keeps this object alive while it is held.
      """
      #  reads the data member QList<int>
      #      QShaderDescription::InOutVariable::arrayDims
      address = self.uglySide.call(
          'ritual_cute_shader_in_out_var_array_dims',
      )
      return QList[int]._cuteInside(address, self)

    @perPatch.GET
    def _getPerPatch(self) -> bool:
      """
      Reads Qt's data member 'bool
      QShaderDescription::InOutVariable::perPatch'.
      """
      #  reads the data member bool
      #      QShaderDescription::InOutVariable::perPatch
      return self.uglySide.call('ritual_cute_shader_in_out_var_per_patch')

    @structMembers.GET
    def _getStructMembers(self) -> QList[BlockVariable]:
      """
      Reads Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::InOutVariable::structMembers' in place: what it
      gives stands for the member itself, and a change made through it
      changes this InOutVariable. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QShaderDescription::BlockVariable>
      #      QShaderDescription::InOutVariable::structMembers
      address = self.uglySide.call(
          'ritual_cute_shader_in_out_var_struct_members',
      )
      return QList[QShaderDescription.BlockVariable]._cuteInside(
          address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QShaderDescription::InOutVariable::name'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      value = BytesLike.fit(QByteArray, value)
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::InOutVariable::name
      self.uglySide.call(
          'ritual_cute_shader_in_out_var_set_name', self._valueOf(value),
      )

    @type.SET
    def _setType(self, value: VariableType) -> None:
      """
      Writes Qt's data member 'VariableType
      QShaderDescription::InOutVariable::type'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QShaderDescription.VariableType):
        raise TypeException('type', value, QShaderDescription.VariableType)
      #  writes the data member VariableType
      #      QShaderDescription::InOutVariable::type
      self.uglySide.call(
          'ritual_cute_shader_in_out_var_set_type',
          self._namedNumber('type', value),
      )

    @location.SET
    def _setLocation(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::InOutVariable::location'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('location', value, int)
      #  writes the data member int
      #      QShaderDescription::InOutVariable::location
      self.uglySide.call(
          'ritual_cute_shader_in_out_var_set_location', value,
      )

    @binding.SET
    def _setBinding(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::InOutVariable::binding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('binding', value, int)
      #  writes the data member int
      #      QShaderDescription::InOutVariable::binding
      self.uglySide.call(
          'ritual_cute_shader_in_out_var_set_binding', value,
      )

    @descriptorSet.SET
    def _setDescriptorSet(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::InOutVariable::descriptorSet'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('descriptorSet', value, int)
      #  writes the data member int
      #      QShaderDescription::InOutVariable::descriptorSet
      self.uglySide.call(
          'ritual_cute_shader_in_out_var_set_descriptor_set', value,
      )

    @imageFormat.SET
    def _setImageFormat(self, value: ImageFormat) -> None:
      """
      Writes Qt's data member 'ImageFormat
      QShaderDescription::InOutVariable::imageFormat'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QShaderDescription.ImageFormat):
        raise TypeException(
            'imageFormat', value, QShaderDescription.ImageFormat)
      #  writes the data member ImageFormat
      #      QShaderDescription::InOutVariable::imageFormat
      self.uglySide.call(
          'ritual_cute_shader_in_out_var_set_image_format',
          self._namedNumber('imageFormat', value),
      )

    @imageFlags.SET
    def _setImageFlags(self, value: ImageFlags) -> None:
      """
      Writes Qt's data member 'ImageFlags
      QShaderDescription::InOutVariable::imageFlags'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QShaderDescription.ImageFlags):
        raise TypeException(
            'imageFlags', value, QShaderDescription.ImageFlags)
      #  writes the data member ImageFlags
      #      QShaderDescription::InOutVariable::imageFlags
      self.uglySide.call(
          'ritual_cute_shader_in_out_var_set_image_flags',
          self._namedNumber('imageFlags', value),
      )

    @arrayDims.SET
    def _setArrayDims(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QShaderDescription::InOutVariable::arrayDims'. A list of Python is made
      a list of Qt first. Anything but what the member holds is refused with
      'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('arrayDims', value, QList[int])
      #  writes the data member QList<int>
      #      QShaderDescription::InOutVariable::arrayDims
      self.uglySide.call(
          'ritual_cute_shader_in_out_var_set_array_dims',
          self._valueOf(value),
      )

    @perPatch.SET
    def _setPerPatch(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QShaderDescription::InOutVariable::perPatch'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('perPatch', value, bool)
      #  writes the data member bool
      #      QShaderDescription::InOutVariable::perPatch
      self.uglySide.call(
          'ritual_cute_shader_in_out_var_set_per_patch', value,
      )

    @structMembers.SET
    def _setStructMembers(self, value: QList[BlockVariable]) -> None:
      """
      Writes Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::InOutVariable::structMembers'. A list of Python is
      made a list of Qt first. Anything but what the member holds is refused
      with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QShaderDescription.BlockVariable](value)
      if not isinstance(value, QList[QShaderDescription.BlockVariable]):
        raise TypeException(
            'structMembers', value, QList[QShaderDescription.BlockVariable])
      #  writes the data member QList<QShaderDescription::BlockVariable>
      #      QShaderDescription::InOutVariable::structMembers
      self.uglySide.call(
          'ritual_cute_shader_in_out_var_set_struct_members',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InOutVariable:
      """
      Gives a new InOutVariable made by C++'s copy constructor: a C++ object
      of its own, which Python owns, holding what this one holds.
      """
      return QShaderDescription.InOutVariable(self)

    def __deepcopy__(self, memo: dict) -> InOutVariable:
      """As '__copy__': C++ copies a InOutVariable whole."""
      return QShaderDescription.InOutVariable(self)

    @overload(THIS)
    def __eq__(self, rhs: InOutVariable) -> bool:
      """
      Calls Qt's 'bool operator==(const QShaderDescription::InOutVariable
      &lhs, const QShaderDescription::InOutVariable &rhs)': whether every
      data member of the two is equal.
      """
      #  bool operator==(const QShaderDescription::InOutVariable &lhs, const
      #      QShaderDescription::InOutVariable &rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_in_out_var_equal',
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
    def __ne__(self, rhs: InOutVariable) -> bool:
      """
      Calls Qt's 'bool operator!=(const QShaderDescription::InOutVariable
      &lhs, const QShaderDescription::InOutVariable &rhs)', which is Qt's
      '==' turned round.
      """
      #  bool operator!=(const QShaderDescription::InOutVariable &lhs, const
      #      QShaderDescription::InOutVariable &rhs)
      return not Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_in_out_var_equal',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::InOutVariable::InOutVariable()', which is called
      at the first use: every data member as the docstring of the class says
      it.
      """
      #  QShaderDescription::InOutVariable::InOutVariable()
      self._noteCreation(
          QShaderDescription.InOutVariable, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_in_out_var_new',
          ))

    @overload(THIS)
    def __init__(self, other: InOutVariable) -> None:
      """
      Calls Qt's 'QShaderDescription::InOutVariable::InOutVariable(const
      QShaderDescription::InOutVariable &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Parameters
      ----------

      other : InOutVariable
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QShaderDescription::InOutVariable::InOutVariable(const
      #      QShaderDescription::InOutVariable &other)
      self._noteCreation(
          QShaderDescription.InOutVariable, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_in_out_var_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QShaderDescription::InOutVariable>': the list of
  #  QShaderDescription::InOutVariable, which 'QList[InOutVariable]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QShaderDescription::InOutVariable.
  QList.createSpecialization(
      InOutVariable, 'value',
      make='ritual_cute_shader_in_out_var_list_make',
      add='ritual_cute_shader_in_out_var_list_add',
      size='ritual_cute_shader_in_out_var_list_size',
      at='ritual_cute_shader_in_out_var_list_at',
      drop='ritual_cute_shader_in_out_var_list_drop',
  )

  class UniformBlock(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::UniformBlock: one block of
    uniforms a shader reads: the name of the block and the name the shader
    uses it by, how many bytes it takes, the binding it is at, and its
    variables. 'QShaderDescription.uniformBlocks' gives a list of them. With
    it a program knows how large the buffer of uniforms has to be, and at
    which byte each variable is written.

    A struct of C++ with data members alone, which a program makes,
    'QShaderDescription.UniformBlock()', and whose attributes it then sets.
    C++ hands one around as a copy, so every C++ object behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 6 in all, named here with
    what each holds in one just made: 'blockName' (a QByteArray: empty),
    'structName' (a QByteArray: empty), 'size' (0), 'binding' (-1),
    'descriptorSet' (-1), 'members' (a 'QList[BlockVariable]': empty); see
    the section 'NAMESPACE'. '__eq__' and '__ne__' are Qt's. It can be made
    from Python, in 2 ways; see '__init__'.
    'QList[QShaderDescription.UniformBlock]' is the list of them.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once. Anything
      but what the member holds is refused with 'TypeException', and never
      reaches C++: a 'bytes' and a 'str' are no QByteArray.
    - 'blockName', 'structName' and 'members' give what stands for the member
      itself, not a copy: a change made through it changes this UniformBlock.
      Writing one of them hands Qt a copy; a list of Python is taken where
      the member is a list.
    - Two are equal where every data member of them is: Qt's '=='.
    - Qt has no function that puts one into a QShaderDescription: what a
      description gives is a copy, and changing it changes nothing in the
      description.
    - 'size' counts bytes. 'binding' and 'descriptorSet' are -1 where the
      shader says none.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QShaderDescription::UniformBlock'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_shader_uniform_block_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::UniformBlock, each read
    #  and written by rituals of its own.
    blockName = Field()
    structName = Field()
    size = Field()
    binding = Field()
    descriptorSet = Field()
    members = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blockName.GET
    def _getBlockName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QShaderDescription::UniformBlock::blockName' in place: what it gives
      stands for the member itself, and a change made through it changes this
      UniformBlock. It keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::UniformBlock::blockName
      address = self.uglySide.call(
          'ritual_cute_shader_uniform_block_block_name',
      )
      return QByteArray._cuteInside(address, self)

    @structName.GET
    def _getStructName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QShaderDescription::UniformBlock::structName' in place: what it gives
      stands for the member itself, and a change made through it changes this
      UniformBlock. It keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::UniformBlock::structName
      address = self.uglySide.call(
          'ritual_cute_shader_uniform_block_struct_name',
      )
      return QByteArray._cuteInside(address, self)

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'int QShaderDescription::UniformBlock::size'.
      """
      #  reads the data member int QShaderDescription::UniformBlock::size
      return self.uglySide.call('ritual_cute_shader_uniform_block_size')

    @binding.GET
    def _getBinding(self) -> int:
      """
      Reads Qt's data member 'int QShaderDescription::UniformBlock::binding'.
      """
      #  reads the data member int QShaderDescription::UniformBlock::binding
      return self.uglySide.call('ritual_cute_shader_uniform_block_binding')

    @descriptorSet.GET
    def _getDescriptorSet(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::UniformBlock::descriptorSet'.
      """
      #  reads the data member int
      #      QShaderDescription::UniformBlock::descriptorSet
      return self.uglySide.call(
          'ritual_cute_shader_uniform_block_descriptor_set',
      )

    @members.GET
    def _getMembers(self) -> QList[BlockVariable]:
      """
      Reads Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::UniformBlock::members' in place: what it gives
      stands for the member itself, and a change made through it changes this
      UniformBlock. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QShaderDescription::BlockVariable>
      #      QShaderDescription::UniformBlock::members
      address = self.uglySide.call(
          'ritual_cute_shader_uniform_block_members',
      )
      return QList[QShaderDescription.BlockVariable]._cuteInside(
          address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blockName.SET
    def _setBlockName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QShaderDescription::UniformBlock::blockName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      value = BytesLike.fit(QByteArray, value)
      if not isinstance(value, QByteArray):
        raise TypeException('blockName', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::UniformBlock::blockName
      self.uglySide.call(
          'ritual_cute_shader_uniform_block_set_block_name',
          self._valueOf(value),
      )

    @structName.SET
    def _setStructName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QShaderDescription::UniformBlock::structName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      value = BytesLike.fit(QByteArray, value)
      if not isinstance(value, QByteArray):
        raise TypeException('structName', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::UniformBlock::structName
      self.uglySide.call(
          'ritual_cute_shader_uniform_block_set_struct_name',
          self._valueOf(value),
      )

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int QShaderDescription::UniformBlock::size'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member int QShaderDescription::UniformBlock::size
      self.uglySide.call(
          'ritual_cute_shader_uniform_block_set_size', value,
      )

    @binding.SET
    def _setBinding(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::UniformBlock::binding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('binding', value, int)
      #  writes the data member int QShaderDescription::UniformBlock::binding
      self.uglySide.call(
          'ritual_cute_shader_uniform_block_set_binding', value,
      )

    @descriptorSet.SET
    def _setDescriptorSet(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::UniformBlock::descriptorSet'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('descriptorSet', value, int)
      #  writes the data member int
      #      QShaderDescription::UniformBlock::descriptorSet
      self.uglySide.call(
          'ritual_cute_shader_uniform_block_set_descriptor_set', value,
      )

    @members.SET
    def _setMembers(self, value: QList[BlockVariable]) -> None:
      """
      Writes Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::UniformBlock::members'. A list of Python is made a
      list of Qt first. Anything but what the member holds is refused with
      'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QShaderDescription.BlockVariable](value)
      if not isinstance(value, QList[QShaderDescription.BlockVariable]):
        raise TypeException(
            'members', value, QList[QShaderDescription.BlockVariable])
      #  writes the data member QList<QShaderDescription::BlockVariable>
      #      QShaderDescription::UniformBlock::members
      self.uglySide.call(
          'ritual_cute_shader_uniform_block_set_members',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> UniformBlock:
      """
      Gives a new UniformBlock made by C++'s copy constructor: a C++ object
      of its own, which Python owns, holding what this one holds.
      """
      return QShaderDescription.UniformBlock(self)

    def __deepcopy__(self, memo: dict) -> UniformBlock:
      """As '__copy__': C++ copies a UniformBlock whole."""
      return QShaderDescription.UniformBlock(self)

    @overload(THIS)
    def __eq__(self, rhs: UniformBlock) -> bool:
      """
      Calls Qt's 'bool operator==(const QShaderDescription::UniformBlock
      &lhs, const QShaderDescription::UniformBlock &rhs)': whether every data
      member of the two is equal.
      """
      #  bool operator==(const QShaderDescription::UniformBlock &lhs, const
      #      QShaderDescription::UniformBlock &rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_uniform_block_equal',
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
    def __ne__(self, rhs: UniformBlock) -> bool:
      """
      Calls Qt's 'bool operator!=(const QShaderDescription::UniformBlock
      &lhs, const QShaderDescription::UniformBlock &rhs)', which is Qt's '=='
      turned round.
      """
      #  bool operator!=(const QShaderDescription::UniformBlock &lhs, const
      #      QShaderDescription::UniformBlock &rhs)
      return not Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_uniform_block_equal',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::UniformBlock::UniformBlock()', which is called at
      the first use: every data member as the docstring of the class says it.
      """
      #  QShaderDescription::UniformBlock::UniformBlock()
      self._noteCreation(
          QShaderDescription.UniformBlock, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_uniform_block_new',
          ))

    @overload(THIS)
    def __init__(self, other: UniformBlock) -> None:
      """
      Calls Qt's 'QShaderDescription::UniformBlock::UniformBlock(const
      QShaderDescription::UniformBlock &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Parameters
      ----------

      other : UniformBlock
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QShaderDescription::UniformBlock::UniformBlock(const
      #      QShaderDescription::UniformBlock &other)
      self._noteCreation(
          QShaderDescription.UniformBlock, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_uniform_block_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QShaderDescription::UniformBlock>': the list of
  #  QShaderDescription::UniformBlock, which 'QList[UniformBlock]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QShaderDescription::UniformBlock.
  QList.createSpecialization(
      UniformBlock, 'value',
      make='ritual_cute_shader_uniform_block_list_make',
      add='ritual_cute_shader_uniform_block_list_add',
      size='ritual_cute_shader_uniform_block_list_size',
      at='ritual_cute_shader_uniform_block_list_at',
      drop='ritual_cute_shader_uniform_block_list_drop',
  )

  class PushConstantBlock(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::PushConstantBlock: one block of
    push constants a shader reads: its name, how many bytes it takes, and its
    variables. 'QShaderDescription.pushConstantBlocks' gives a list of them.
    Qt's rendering layer has no support for push constants: a shader that is
    to be drawn with it has none.

    A struct of C++ with data members alone, which a program makes,
    'QShaderDescription.PushConstantBlock()', and whose attributes it then
    sets. C++ hands one around as a copy, so every C++ object behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 3 in all, named here with
    what each holds in one just made: 'name' (a QByteArray: empty), 'size'
    (0), 'members' (a 'QList[BlockVariable]': empty); see the section
    'NAMESPACE'. '__eq__' and '__ne__' are Qt's. It can be made from Python,
    in 2 ways; see '__init__'. 'QList[QShaderDescription.PushConstantBlock]'
    is the list of them.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once. Anything
      but what the member holds is refused with 'TypeException', and never
      reaches C++: a 'bytes' and a 'str' are no QByteArray.
    - 'name' and 'members' give what stands for the member itself, not a
      copy: a change made through it changes this PushConstantBlock. Writing
      one of them hands Qt a copy; a list of Python is taken where the member
      is a list.
    - Two are equal where every data member of them is: Qt's '=='.
    - Qt has no function that puts one into a QShaderDescription: what a
      description gives is a copy, and changing it changes nothing in the
      description.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QShaderDescription::PushConstantBlock'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_shader_push_block_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::PushConstantBlock, each
    #  read and written by rituals of its own.
    name = Field()
    size = Field()
    members = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QShaderDescription::PushConstantBlock::name' in place: what it gives
      stands for the member itself, and a change made through it changes this
      PushConstantBlock. It keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::PushConstantBlock::name
      address = self.uglySide.call('ritual_cute_shader_push_block_name')
      return QByteArray._cuteInside(address, self)

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::PushConstantBlock::size'.
      """
      #  reads the data member int
      #      QShaderDescription::PushConstantBlock::size
      return self.uglySide.call('ritual_cute_shader_push_block_size')

    @members.GET
    def _getMembers(self) -> QList[BlockVariable]:
      """
      Reads Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::PushConstantBlock::members' in place: what it gives
      stands for the member itself, and a change made through it changes this
      PushConstantBlock. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QShaderDescription::BlockVariable>
      #      QShaderDescription::PushConstantBlock::members
      address = self.uglySide.call('ritual_cute_shader_push_block_members')
      return QList[QShaderDescription.BlockVariable]._cuteInside(
          address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QShaderDescription::PushConstantBlock::name'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      value = BytesLike.fit(QByteArray, value)
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::PushConstantBlock::name
      self.uglySide.call(
          'ritual_cute_shader_push_block_set_name', self._valueOf(value),
      )

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::PushConstantBlock::size'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member int
      #      QShaderDescription::PushConstantBlock::size
      self.uglySide.call(
          'ritual_cute_shader_push_block_set_size', value,
      )

    @members.SET
    def _setMembers(self, value: QList[BlockVariable]) -> None:
      """
      Writes Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::PushConstantBlock::members'. A list of Python is
      made a list of Qt first. Anything but what the member holds is refused
      with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QShaderDescription.BlockVariable](value)
      if not isinstance(value, QList[QShaderDescription.BlockVariable]):
        raise TypeException(
            'members', value, QList[QShaderDescription.BlockVariable])
      #  writes the data member QList<QShaderDescription::BlockVariable>
      #      QShaderDescription::PushConstantBlock::members
      self.uglySide.call(
          'ritual_cute_shader_push_block_set_members', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PushConstantBlock:
      """
      Gives a new PushConstantBlock made by C++'s copy constructor: a C++
      object of its own, which Python owns, holding what this one holds.
      """
      return QShaderDescription.PushConstantBlock(self)

    def __deepcopy__(self, memo: dict) -> PushConstantBlock:
      """As '__copy__': C++ copies a PushConstantBlock whole."""
      return QShaderDescription.PushConstantBlock(self)

    @overload(THIS)
    def __eq__(self, rhs: PushConstantBlock) -> bool:
      """
      Calls Qt's 'bool operator==(const QShaderDescription::PushConstantBlock
      &lhs, const QShaderDescription::PushConstantBlock &rhs)': whether every
      data member of the two is equal.
      """
      #  bool operator==(const QShaderDescription::PushConstantBlock &lhs,
      #      const QShaderDescription::PushConstantBlock &rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_push_block_equal',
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
    def __ne__(self, rhs: PushConstantBlock) -> bool:
      """
      Calls Qt's 'bool operator!=(const QShaderDescription::PushConstantBlock
      &lhs, const QShaderDescription::PushConstantBlock &rhs)', which is Qt's
      '==' turned round.
      """
      #  bool operator!=(const QShaderDescription::PushConstantBlock &lhs,
      #      const QShaderDescription::PushConstantBlock &rhs)
      return not Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_push_block_equal',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::PushConstantBlock::PushConstantBlock()', which is
      called at the first use: every data member as the docstring of the
      class says it.
      """
      #  QShaderDescription::PushConstantBlock::PushConstantBlock()
      self._noteCreation(
          QShaderDescription.PushConstantBlock, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_push_block_new',
          ))

    @overload(THIS)
    def __init__(self, other: PushConstantBlock) -> None:
      """
      Calls Qt's
      'QShaderDescription::PushConstantBlock::PushConstantBlock(const
      QShaderDescription::PushConstantBlock &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Parameters
      ----------

      other : PushConstantBlock
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QShaderDescription::PushConstantBlock::PushConstantBlock(const
      #      QShaderDescription::PushConstantBlock &other)
      self._noteCreation(
          QShaderDescription.PushConstantBlock, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_push_block_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QShaderDescription::PushConstantBlock>': the list of
  #  QShaderDescription::PushConstantBlock, which 'QList[PushConstantBlock]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QShaderDescription::PushConstantBlock.
  QList.createSpecialization(
      PushConstantBlock, 'value',
      make='ritual_cute_shader_push_block_list_make',
      add='ritual_cute_shader_push_block_list_add',
      size='ritual_cute_shader_push_block_list_size',
      at='ritual_cute_shader_push_block_list_at',
      drop='ritual_cute_shader_push_block_list_drop',
  )

  class StorageBlock(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::StorageBlock: one storage block
    a shader reads or writes, as a compute shader has them: the name of the
    block and the name the shader uses it by, how many bytes of it are known,
    the binding it is at, and its variables.
    'QShaderDescription.storageBlocks' gives a list of them.

    A struct of C++ with data members alone, which a program makes,
    'QShaderDescription.StorageBlock()', and whose attributes it then sets.
    C++ hands one around as a copy, so every C++ object behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 8 in all, named here with
    what each holds in one just made: 'blockName' (a QByteArray: empty),
    'instanceName' (a QByteArray: empty), 'knownSize' (0), 'binding' (-1),
    'descriptorSet' (-1), 'members' (a 'QList[BlockVariable]': empty),
    'runtimeArrayStride' (0), 'qualifierFlags' (a 'QualifierFlags': none
    set); see the section 'NAMESPACE'. '__eq__' and '__ne__' are Qt's. It can
    be made from Python, in 2 ways; see '__init__'.
    'QList[QShaderDescription.StorageBlock]' is the list of them.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once. Anything
      but what the member holds is refused with 'TypeException', and never
      reaches C++: a 'bytes' and a 'str' are no QByteArray.
    - 'blockName', 'instanceName' and 'members' give what stands for the
      member itself, not a copy: a change made through it changes this
      StorageBlock. Writing one of them hands Qt a copy; a list of Python is
      taken where the member is a list.
    - The enumerating classes are those of the class it is written in, as
      'QShaderDescription.VariableType'.
    - Two are equal where every data member of them is: Qt's '=='.
    - Qt has no function that puts one into a QShaderDescription: what a
      description gives is a copy, and changing it changes nothing in the
      description.
    - 'knownSize' counts the bytes of the block without its last variable
      where that is an array whose length is known only when the shader runs;
      'runtimeArrayStride' is then the bytes from one element of that array
      to the next.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QShaderDescription::StorageBlock'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_shader_storage_block_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::StorageBlock, each read
    #  and written by rituals of its own.
    blockName = Field()
    instanceName = Field()
    knownSize = Field()
    binding = Field()
    descriptorSet = Field()
    members = Field()
    runtimeArrayStride = Field()
    qualifierFlags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blockName.GET
    def _getBlockName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QShaderDescription::StorageBlock::blockName' in place: what it gives
      stands for the member itself, and a change made through it changes this
      StorageBlock. It keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::StorageBlock::blockName
      address = self.uglySide.call(
          'ritual_cute_shader_storage_block_block_name',
      )
      return QByteArray._cuteInside(address, self)

    @instanceName.GET
    def _getInstanceName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QShaderDescription::StorageBlock::instanceName' in place: what it gives
      stands for the member itself, and a change made through it changes this
      StorageBlock. It keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::StorageBlock::instanceName
      address = self.uglySide.call(
          'ritual_cute_shader_storage_block_instance_name',
      )
      return QByteArray._cuteInside(address, self)

    @knownSize.GET
    def _getKnownSize(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::StorageBlock::knownSize'.
      """
      #  reads the data member int
      #      QShaderDescription::StorageBlock::knownSize
      return self.uglySide.call(
          'ritual_cute_shader_storage_block_known_size',
      )

    @binding.GET
    def _getBinding(self) -> int:
      """
      Reads Qt's data member 'int QShaderDescription::StorageBlock::binding'.
      """
      #  reads the data member int QShaderDescription::StorageBlock::binding
      return self.uglySide.call('ritual_cute_shader_storage_block_binding')

    @descriptorSet.GET
    def _getDescriptorSet(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::StorageBlock::descriptorSet'.
      """
      #  reads the data member int
      #      QShaderDescription::StorageBlock::descriptorSet
      return self.uglySide.call(
          'ritual_cute_shader_storage_block_descriptor_set',
      )

    @members.GET
    def _getMembers(self) -> QList[BlockVariable]:
      """
      Reads Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::StorageBlock::members' in place: what it gives
      stands for the member itself, and a change made through it changes this
      StorageBlock. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QShaderDescription::BlockVariable>
      #      QShaderDescription::StorageBlock::members
      address = self.uglySide.call(
          'ritual_cute_shader_storage_block_members',
      )
      return QList[QShaderDescription.BlockVariable]._cuteInside(
          address, self)

    @runtimeArrayStride.GET
    def _getRuntimeArrayStride(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::StorageBlock::runtimeArrayStride'.
      """
      #  reads the data member int
      #      QShaderDescription::StorageBlock::runtimeArrayStride
      return self.uglySide.call(
          'ritual_cute_shader_storage_block_runtime_array_stride',
      )

    @qualifierFlags.GET
    def _getQualifierFlags(self) -> QualifierFlags:
      """
      Reads Qt's data member 'QualifierFlags
      QShaderDescription::StorageBlock::qualifierFlags'.
      """
      #  reads the data member QualifierFlags
      #      QShaderDescription::StorageBlock::qualifierFlags
      return QShaderDescription.QualifierFlags(self.uglySide.call(
          'ritual_cute_shader_storage_block_qualifier_flags',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blockName.SET
    def _setBlockName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QShaderDescription::StorageBlock::blockName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      value = BytesLike.fit(QByteArray, value)
      if not isinstance(value, QByteArray):
        raise TypeException('blockName', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::StorageBlock::blockName
      self.uglySide.call(
          'ritual_cute_shader_storage_block_set_block_name',
          self._valueOf(value),
      )

    @instanceName.SET
    def _setInstanceName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QShaderDescription::StorageBlock::instanceName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      value = BytesLike.fit(QByteArray, value)
      if not isinstance(value, QByteArray):
        raise TypeException('instanceName', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::StorageBlock::instanceName
      self.uglySide.call(
          'ritual_cute_shader_storage_block_set_instance_name',
          self._valueOf(value),
      )

    @knownSize.SET
    def _setKnownSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::StorageBlock::knownSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('knownSize', value, int)
      #  writes the data member int
      #      QShaderDescription::StorageBlock::knownSize
      self.uglySide.call(
          'ritual_cute_shader_storage_block_set_known_size', value,
      )

    @binding.SET
    def _setBinding(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::StorageBlock::binding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('binding', value, int)
      #  writes the data member int QShaderDescription::StorageBlock::binding
      self.uglySide.call(
          'ritual_cute_shader_storage_block_set_binding', value,
      )

    @descriptorSet.SET
    def _setDescriptorSet(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::StorageBlock::descriptorSet'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('descriptorSet', value, int)
      #  writes the data member int
      #      QShaderDescription::StorageBlock::descriptorSet
      self.uglySide.call(
          'ritual_cute_shader_storage_block_set_descriptor_set', value,
      )

    @members.SET
    def _setMembers(self, value: QList[BlockVariable]) -> None:
      """
      Writes Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::StorageBlock::members'. A list of Python is made a
      list of Qt first. Anything but what the member holds is refused with
      'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QShaderDescription.BlockVariable](value)
      if not isinstance(value, QList[QShaderDescription.BlockVariable]):
        raise TypeException(
            'members', value, QList[QShaderDescription.BlockVariable])
      #  writes the data member QList<QShaderDescription::BlockVariable>
      #      QShaderDescription::StorageBlock::members
      self.uglySide.call(
          'ritual_cute_shader_storage_block_set_members',
          self._valueOf(value),
      )

    @runtimeArrayStride.SET
    def _setRuntimeArrayStride(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShaderDescription::StorageBlock::runtimeArrayStride'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('runtimeArrayStride', value, int)
      #  writes the data member int
      #      QShaderDescription::StorageBlock::runtimeArrayStride
      self.uglySide.call(
          'ritual_cute_shader_storage_block_set_runtime_array_stride', value,
      )

    @qualifierFlags.SET
    def _setQualifierFlags(self, value: QualifierFlags) -> None:
      """
      Writes Qt's data member 'QualifierFlags
      QShaderDescription::StorageBlock::qualifierFlags'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QShaderDescription.QualifierFlags):
        raise TypeException(
            'qualifierFlags', value, QShaderDescription.QualifierFlags)
      #  writes the data member QualifierFlags
      #      QShaderDescription::StorageBlock::qualifierFlags
      self.uglySide.call(
          'ritual_cute_shader_storage_block_set_qualifier_flags',
          self._namedNumber('qualifierFlags', value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StorageBlock:
      """
      Gives a new StorageBlock made by C++'s copy constructor: a C++ object
      of its own, which Python owns, holding what this one holds.
      """
      return QShaderDescription.StorageBlock(self)

    def __deepcopy__(self, memo: dict) -> StorageBlock:
      """As '__copy__': C++ copies a StorageBlock whole."""
      return QShaderDescription.StorageBlock(self)

    @overload(THIS)
    def __eq__(self, rhs: StorageBlock) -> bool:
      """
      Calls Qt's 'bool operator==(const QShaderDescription::StorageBlock
      &lhs, const QShaderDescription::StorageBlock &rhs)': whether every data
      member of the two is equal.
      """
      #  bool operator==(const QShaderDescription::StorageBlock &lhs, const
      #      QShaderDescription::StorageBlock &rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_storage_block_equal',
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
    def __ne__(self, rhs: StorageBlock) -> bool:
      """
      Calls Qt's 'bool operator!=(const QShaderDescription::StorageBlock
      &lhs, const QShaderDescription::StorageBlock &rhs)', which is Qt's '=='
      turned round.
      """
      #  bool operator!=(const QShaderDescription::StorageBlock &lhs, const
      #      QShaderDescription::StorageBlock &rhs)
      return not Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_storage_block_equal',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::StorageBlock::StorageBlock()', which is called at
      the first use: every data member as the docstring of the class says it.
      """
      #  QShaderDescription::StorageBlock::StorageBlock()
      self._noteCreation(
          QShaderDescription.StorageBlock, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_storage_block_new',
          ))

    @overload(THIS)
    def __init__(self, other: StorageBlock) -> None:
      """
      Calls Qt's 'QShaderDescription::StorageBlock::StorageBlock(const
      QShaderDescription::StorageBlock &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Parameters
      ----------

      other : StorageBlock
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QShaderDescription::StorageBlock::StorageBlock(const
      #      QShaderDescription::StorageBlock &other)
      self._noteCreation(
          QShaderDescription.StorageBlock, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_storage_block_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QShaderDescription::StorageBlock>': the list of
  #  QShaderDescription::StorageBlock, which 'QList[StorageBlock]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QShaderDescription::StorageBlock.
  QList.createSpecialization(
      StorageBlock, 'value',
      make='ritual_cute_shader_storage_block_list_make',
      add='ritual_cute_shader_storage_block_list_add',
      size='ritual_cute_shader_storage_block_list_size',
      at='ritual_cute_shader_storage_block_list_at',
      drop='ritual_cute_shader_storage_block_list_drop',
  )

  class BuiltinVariable(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::BuiltinVariable: one variable
    the shading language itself has that a shader reads or writes, as the
    position of a corner ('gl_Position'): which one, and its type.
    'QShaderDescription.inputBuiltinVariables' and 'outputBuiltinVariables'
    each give a list of them.

    A struct of C++ with data members alone, which a program makes,
    'QShaderDescription.BuiltinVariable()', and whose attributes it then
    sets. C++ hands one around as a copy, so every C++ object behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 3 in all, named here with
    what each holds in one just made: 'type' ('BuiltinType.PositionBuiltin',
    the member of the number 0: Qt's declaration sets nothing), 'varType'
    ('VariableType.Unknown'), 'arrayDims' (a 'QList[int]': empty); see the
    section 'NAMESPACE'. '__eq__' and '__ne__' are Qt's. It can be made from
    Python, in 2 ways; see '__init__'.
    'QList[QShaderDescription.BuiltinVariable]' is the list of them.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once. Anything
      but what the member holds is refused with 'TypeException', and never
      reaches C++: a number is no 'BuiltinType'.
    - 'arrayDims' gives what stands for the member itself, not a copy: a
      change made through it changes this BuiltinVariable. Writing one of
      them hands Qt a copy; a list of Python is taken where the member is a
      list.
    - The enumerating classes are those of the class it is written in, as
      'QShaderDescription.VariableType'.
    - Two are equal where every data member of them is: Qt's '=='.
    - Qt has no function that puts one into a QShaderDescription: what a
      description gives is a copy, and changing it changes nothing in the
      description.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QShaderDescription::BuiltinVariable'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_shader_builtin_var_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::BuiltinVariable, each
    #  read and written by rituals of its own.
    type = Field()
    varType = Field()
    arrayDims = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> BuiltinType:
      """
      Reads Qt's data member 'BuiltinType
      QShaderDescription::BuiltinVariable::type'.
      """
      #  reads the data member BuiltinType
      #      QShaderDescription::BuiltinVariable::type
      return QShaderDescription.BuiltinType(self.uglySide.call(
          'ritual_cute_shader_builtin_var_type',
      ))

    @varType.GET
    def _getVarType(self) -> VariableType:
      """
      Reads Qt's data member 'VariableType
      QShaderDescription::BuiltinVariable::varType'.
      """
      #  reads the data member VariableType
      #      QShaderDescription::BuiltinVariable::varType
      return QShaderDescription.VariableType(self.uglySide.call(
          'ritual_cute_shader_builtin_var_var_type',
      ))

    @arrayDims.GET
    def _getArrayDims(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QShaderDescription::BuiltinVariable::arrayDims' in place: what it gives
      stands for the member itself, and a change made through it changes this
      BuiltinVariable. It keeps this object alive while it is held.
      """
      #  reads the data member QList<int>
      #      QShaderDescription::BuiltinVariable::arrayDims
      address = self.uglySide.call(
          'ritual_cute_shader_builtin_var_array_dims',
      )
      return QList[int]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: BuiltinType) -> None:
      """
      Writes Qt's data member 'BuiltinType
      QShaderDescription::BuiltinVariable::type'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QShaderDescription.BuiltinType):
        raise TypeException('type', value, QShaderDescription.BuiltinType)
      #  writes the data member BuiltinType
      #      QShaderDescription::BuiltinVariable::type
      self.uglySide.call(
          'ritual_cute_shader_builtin_var_set_type',
          self._namedNumber('type', value),
      )

    @varType.SET
    def _setVarType(self, value: VariableType) -> None:
      """
      Writes Qt's data member 'VariableType
      QShaderDescription::BuiltinVariable::varType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QShaderDescription.VariableType):
        raise TypeException(
            'varType', value, QShaderDescription.VariableType)
      #  writes the data member VariableType
      #      QShaderDescription::BuiltinVariable::varType
      self.uglySide.call(
          'ritual_cute_shader_builtin_var_set_var_type',
          self._namedNumber('varType', value),
      )

    @arrayDims.SET
    def _setArrayDims(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QShaderDescription::BuiltinVariable::arrayDims'. A list of Python is
      made a list of Qt first. Anything but what the member holds is refused
      with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('arrayDims', value, QList[int])
      #  writes the data member QList<int>
      #      QShaderDescription::BuiltinVariable::arrayDims
      self.uglySide.call(
          'ritual_cute_shader_builtin_var_set_array_dims',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BuiltinVariable:
      """
      Gives a new BuiltinVariable made by C++'s copy constructor: a C++
      object of its own, which Python owns, holding what this one holds.
      """
      return QShaderDescription.BuiltinVariable(self)

    def __deepcopy__(self, memo: dict) -> BuiltinVariable:
      """As '__copy__': C++ copies a BuiltinVariable whole."""
      return QShaderDescription.BuiltinVariable(self)

    @overload(THIS)
    def __eq__(self, rhs: BuiltinVariable) -> bool:
      """
      Calls Qt's 'bool operator==(const QShaderDescription::BuiltinVariable
      &lhs, const QShaderDescription::BuiltinVariable &rhs)': whether every
      data member of the two is equal.
      """
      #  bool operator==(const QShaderDescription::BuiltinVariable &lhs,
      #      const QShaderDescription::BuiltinVariable &rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_builtin_var_equal',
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
    def __ne__(self, rhs: BuiltinVariable) -> bool:
      """
      Calls Qt's 'bool operator!=(const QShaderDescription::BuiltinVariable
      &lhs, const QShaderDescription::BuiltinVariable &rhs)', which is Qt's
      '==' turned round.
      """
      #  bool operator!=(const QShaderDescription::BuiltinVariable &lhs,
      #      const QShaderDescription::BuiltinVariable &rhs)
      return not Rituals.callFrom(
          'QtGui', 'ritual_cute_shader_builtin_var_equal',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::BuiltinVariable::BuiltinVariable()', which is
      called at the first use: every data member as the docstring of the
      class says it.
      """
      #  QShaderDescription::BuiltinVariable::BuiltinVariable()
      self._noteCreation(
          QShaderDescription.BuiltinVariable, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_builtin_var_new',
          ))

    @overload(THIS)
    def __init__(self, other: BuiltinVariable) -> None:
      """
      Calls Qt's 'QShaderDescription::BuiltinVariable::BuiltinVariable(const
      QShaderDescription::BuiltinVariable &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Parameters
      ----------

      other : BuiltinVariable
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QShaderDescription::BuiltinVariable::BuiltinVariable(const
      #      QShaderDescription::BuiltinVariable &other)
      self._noteCreation(
          QShaderDescription.BuiltinVariable, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_builtin_var_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QShaderDescription::BuiltinVariable>': the list of
  #  QShaderDescription::BuiltinVariable, which 'QList[BuiltinVariable]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QShaderDescription::BuiltinVariable.
  QList.createSpecialization(
      BuiltinVariable, 'value',
      make='ritual_cute_shader_builtin_var_list_make',
      add='ritual_cute_shader_builtin_var_list_add',
      size='ritual_cute_shader_builtin_var_list_size',
      at='ritual_cute_shader_builtin_var_list_at',
      drop='ritual_cute_shader_builtin_var_list_drop',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QDataStream, int)
  def deserialize(stream: QDataStream, version: int) -> QShaderDescription:
    """
    Calls Qt's 'static QShaderDescription
    QShaderDescription::deserialize(QDataStream *stream, int version)':
    the description 'serialize' wrote into a stream, read with the
    'version' it was written with.

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object: Qt reads from it, and
      the stream stands after what was read.

    version : int
      Passed on as it is: the number of the form of the bytes, that of
      Qt's '.qsb' files. Qt 6.12 writes the form 9.

    Returns
    -------

    QShaderDescription
      A new cute QShaderDescription, which Python owns. It is not valid
      where the stream holds no description.
    """
    #  static QShaderDescription QShaderDescription::deserialize(QDataStream
    #      *stream, int version)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_description_deserialize',
        CuteMixin._addressOf(stream), version)
    return QShaderDescription._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShaderDescription'

  #  Qt's destructor of the class. Naming it makes this a value class:
  #  Python owns every C++ object behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_cute_shader_description_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """Calls Qt's 'bool QShaderDescription::isValid() const': whether at
    least one of the eleven lists holds something."""
    #  bool QShaderDescription::isValid() const
    return self.uglySide.call('ritual_cute_shader_description_is_valid')

  def inputVariables(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<QShaderDescription::InOutVariable>
    QShaderDescription::inputVariables() const': what the shader takes in:
    for the vertex stage what it reads of the buffers of corners, for a later
    stage what the stage before hands it.

    Returns
    -------

    QList[QShaderDescription.InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it; each
      element it gives is a copy again.
    """
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::inputVariables() const
    address = self.uglySide.call(
        'ritual_cute_shader_description_input_variables')
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def outputVariables(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<QShaderDescription::InOutVariable>
    QShaderDescription::outputVariables() const': what the shader hands on to
    the next stage, and for the fragment stage the colours it writes.

    Returns
    -------

    QList[QShaderDescription.InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it; each
      element it gives is a copy again.
    """
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::outputVariables() const
    address = self.uglySide.call(
        'ritual_cute_shader_description_output_variables')
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def uniformBlocks(self) -> QList[UniformBlock]:
    """
    Calls Qt's 'QList<QShaderDescription::UniformBlock>
    QShaderDescription::uniformBlocks() const': the blocks of uniforms the
    shader reads.

    Returns
    -------

    QList[QShaderDescription.UniformBlock]
      A new cute list around the copy Qt gave back. Python owns it; each
      element it gives is a copy again.
    """
    #  QList<QShaderDescription::UniformBlock>
    #      QShaderDescription::uniformBlocks() const
    address = self.uglySide.call(
        'ritual_cute_shader_description_uniform_blocks')
    return QList[QShaderDescription.UniformBlock]._cuteOwning(address)

  def pushConstantBlocks(self) -> QList[PushConstantBlock]:
    """
    Calls Qt's 'QList<QShaderDescription::PushConstantBlock>
    QShaderDescription::pushConstantBlocks() const': the blocks of push
    constants the shader reads. Qt's rendering layer has no support for push
    constants.

    Returns
    -------

    QList[QShaderDescription.PushConstantBlock]
      A new cute list around the copy Qt gave back. Python owns it; each
      element it gives is a copy again.
    """
    #  QList<QShaderDescription::PushConstantBlock>
    #      QShaderDescription::pushConstantBlocks() const
    address = self.uglySide.call(
        'ritual_cute_shader_description_push_constant_blocks')
    return QList[QShaderDescription.PushConstantBlock]._cuteOwning(address)

  def storageBlocks(self) -> QList[StorageBlock]:
    """
    Calls Qt's 'QList<QShaderDescription::StorageBlock>
    QShaderDescription::storageBlocks() const': the storage blocks the shader
    reads or writes, as a compute shader has them.

    Returns
    -------

    QList[QShaderDescription.StorageBlock]
      A new cute list around the copy Qt gave back. Python owns it; each
      element it gives is a copy again.
    """
    #  QList<QShaderDescription::StorageBlock>
    #      QShaderDescription::storageBlocks() const
    address = self.uglySide.call(
        'ritual_cute_shader_description_storage_blocks')
    return QList[QShaderDescription.StorageBlock]._cuteOwning(address)

  def combinedImageSamplers(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<QShaderDescription::InOutVariable>
    QShaderDescription::combinedImageSamplers() const': the samplers the
    shader reads, each a texture together with how it is sampled, as a
    'sampler2D'.

    Returns
    -------

    QList[QShaderDescription.InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it; each
      element it gives is a copy again.
    """
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::combinedImageSamplers() const
    address = self.uglySide.call(
        'ritual_cute_shader_description_combined_image_samplers')
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def separateImages(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<QShaderDescription::InOutVariable>
    QShaderDescription::separateImages() const': the textures the shader
    names apart from how they are sampled, as a 'texture2D'.

    Returns
    -------

    QList[QShaderDescription.InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it; each
      element it gives is a copy again.
    """
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::separateImages() const
    address = self.uglySide.call(
        'ritual_cute_shader_description_separate_images')
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def separateSamplers(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<QShaderDescription::InOutVariable>
    QShaderDescription::separateSamplers() const': the samplers the shader
    names apart from a texture, as a 'sampler'.

    Returns
    -------

    QList[QShaderDescription.InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it; each
      element it gives is a copy again.
    """
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::separateSamplers() const
    address = self.uglySide.call(
        'ritual_cute_shader_description_separate_samplers')
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def storageImages(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<QShaderDescription::InOutVariable>
    QShaderDescription::storageImages() const': the images the shader reads
    or writes without sampling, as an 'image2D' of a compute shader.

    Returns
    -------

    QList[QShaderDescription.InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it; each
      element it gives is a copy again.
    """
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::storageImages() const
    address = self.uglySide.call(
        'ritual_cute_shader_description_storage_images')
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def inputBuiltinVariables(self) -> QList[BuiltinVariable]:
    """
    Calls Qt's 'QList<QShaderDescription::BuiltinVariable>
    QShaderDescription::inputBuiltinVariables() const': the variables of the
    shading language itself the shader reads, as 'gl_VertexIndex'.

    Returns
    -------

    QList[QShaderDescription.BuiltinVariable]
      A new cute list around the copy Qt gave back. Python owns it; each
      element it gives is a copy again.
    """
    #  QList<QShaderDescription::BuiltinVariable>
    #      QShaderDescription::inputBuiltinVariables() const
    address = self.uglySide.call(
        'ritual_cute_shader_description_input_builtin_variables')
    return QList[QShaderDescription.BuiltinVariable]._cuteOwning(address)

  def outputBuiltinVariables(self) -> QList[BuiltinVariable]:
    """
    Calls Qt's 'QList<QShaderDescription::BuiltinVariable>
    QShaderDescription::outputBuiltinVariables() const': the variables of the
    shading language itself the shader writes, as 'gl_Position'.

    Returns
    -------

    QList[QShaderDescription.BuiltinVariable]
      A new cute list around the copy Qt gave back. Python owns it; each
      element it gives is a copy again.
    """
    #  QList<QShaderDescription::BuiltinVariable>
    #      QShaderDescription::outputBuiltinVariables() const
    address = self.uglySide.call(
        'ritual_cute_shader_description_output_builtin_variables')
    return QList[QShaderDescription.BuiltinVariable]._cuteOwning(address)

  def computeShaderLocalSize(self) -> Tuple[int, int, int]:
    """
    Calls Qt's 'std::array<uint, 3>
    QShaderDescription::computeShaderLocalSize() const': the size of one
    work group of a compute shader, as its source says it by
    'layout(local_size_x = 256, local_size_y = 16, local_size_z = 1)'.

    Returns
    -------

    Tuple[int, int, int]
      The three numbers, in the order x, y, z; three zeros for a shader
      of another stage.
    """
    #  std::array<uint, 3> QShaderDescription::computeShaderLocalSize()
    #      const
    out = (ctypes.c_uint * 3)()
    self.uglySide.call(
        'ritual_cute_shader_description_compute_shader_local_size',
        ctypes.addressof(out))
    return out[0], out[1], out[2]

  def tessellationOutputVertexCount(self) -> int:
    """
    Calls Qt's 'uint QShaderDescription::tessellationOutputVertexCount()
    const': how many corners a tessellation control shader gives out for
    one patch, as its source says it by 'layout(vertices = 3) out'.
    """
    #  uint QShaderDescription::tessellationOutputVertexCount() const
    return self.uglySide.call(
        'ritual_cute_shader_description_tessellation_output_vertex_count',
    )

  def tessellationMode(self) -> TessellationMode:
    """
    Calls Qt's 'QShaderDescription::TessellationMode
    QShaderDescription::tessellationMode() const': what a tessellation
    shader divides: triangles, quads or lines.
    'TessellationMode.UnknownTessellationMode' where the shader says
    none.
    """
    #  QShaderDescription::TessellationMode
    #      QShaderDescription::tessellationMode() const
    return QShaderDescription.TessellationMode(self.uglySide.call(
        'ritual_cute_shader_description_tessellation_mode',
    ))

  def tessellationWindingOrder(self) -> TessellationWindingOrder:
    """
    Calls Qt's 'QShaderDescription::TessellationWindingOrder
    QShaderDescription::tessellationWindingOrder() const': whether the
    triangles a tessellation shader gives out run clockwise or against
    the clock.
    """
    #  QShaderDescription::TessellationWindingOrder
    #      QShaderDescription::tessellationWindingOrder() const
    return QShaderDescription.TessellationWindingOrder(self.uglySide.call(
        'ritual_cute_shader_description_tessellation_winding_order',
    ))

  def tessellationPartitioning(self) -> TessellationPartitioning:
    """
    Calls Qt's 'QShaderDescription::TessellationPartitioning
    QShaderDescription::tessellationPartitioning() const': how a
    tessellation shader spaces the pieces it divides an edge into.
    """
    #  QShaderDescription::TessellationPartitioning
    #      QShaderDescription::tessellationPartitioning() const
    return QShaderDescription.TessellationPartitioning(self.uglySide.call(
        'ritual_cute_shader_description_tessellation_partitioning',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderDescription:
    """
    Gives a new QShaderDescription made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QShaderDescription(self)

  def __deepcopy__(self, memo: dict) -> QShaderDescription:
    """As '__copy__': C++ copies a QShaderDescription whole."""
    return QShaderDescription(self)

  @overload(THIS)
  def __eq__(self, rhs: QShaderDescription) -> bool:
    """
    Calls Qt's 'bool operator==(const QShaderDescription &lhs, const
    QShaderDescription &rhs)': whether every list and every number of the two
    is equal.
    """
    #  bool operator==(const QShaderDescription &lhs, const
    #      QShaderDescription &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_description_equal',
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
  def __ne__(self, rhs: QShaderDescription) -> bool:
    """
    Calls Qt's 'bool operator!=(const QShaderDescription &lhs, const
    QShaderDescription &rhs)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QShaderDescription &lhs, const
    #      QShaderDescription &rhs)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_description_equal',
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
    'QShaderDescription::QShaderDescription()', which is called at the
    first use: an empty description, which is not valid.
    """
    #  QShaderDescription::QShaderDescription()
    self._noteCreation(QShaderDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_description_new',
    ))

  @overload(THIS)
  def __init__(self, other: QShaderDescription) -> None:
    """
    Calls Qt's 'QShaderDescription::QShaderDescription(const
    QShaderDescription &other)' at once, as C++ does: it reads what it is
    handed as it is now.

    Parameters
    ----------

    other : QShaderDescription
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QShaderDescription::QShaderDescription(const QShaderDescription
    #      &other)
    self._noteCreation(QShaderDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_description_copy',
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

  def detach(self) -> None:
    """Calls Qt's 'void QShaderDescription::detach()': the description
    gets what it holds for itself, where it shares it with a copy."""
    #  void QShaderDescription::detach()
    self.uglySide.call('ritual_cute_shader_description_detach')

  def toJson(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QShaderDescription::toJson() const': the
    whole description as the text of a JSON document.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QShaderDescription::toJson() const
    address = self.uglySide.call('ritual_cute_shader_description_to_json')
    return QByteArray._cuteOwning(address)

  @overload(QDataStream, int)
  def serialize(self, stream: QDataStream, version: int) -> None:
    """
    Calls Qt's 'void QShaderDescription::serialize(QDataStream *stream,
    int version) const': writes the description into the stream, in Qt's
    own bytes, which 'deserialize' reads back with the same 'version'.

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object: Qt writes into it.

    version : int
      Passed on as it is: the number of the form of the bytes, that of
      Qt's '.qsb' files. Qt 6.12 writes the form 9; a smaller number
      leaves out what forms before it did not hold.
    """
    #  void QShaderDescription::serialize(QDataStream *stream, int version)
    #      const
    self.uglySide.call(
        'ritual_cute_shader_description_serialize',
        self._addressOf(stream), version)
