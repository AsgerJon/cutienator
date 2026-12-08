"""
QShaderDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qshaderdescription.h, Qt 6.12.0. Changes made here
#  are lost, save 'computeShaderLocalSize', written by hand on 2026-12-06
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QDataStream, QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QDebug = WAIT['QDebug']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QShaderDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShaderDescription: a plain Python object standing in
  front of one C++ QShaderDescription.

  C++ hands a QShaderDescription around as a copy, so every C++
  QShaderDescription behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QShaderDescription that has a ritual and that Python
  can call so far, 23 names in all: 'detach', 'isValid', 'serialize',
  'toJson', 'deserialize', 'inputVariables', 'outputVariables',
  'uniformBlocks', 'pushConstantBlocks', 'storageBlocks',
  'combinedImageSamplers', 'separateImages', 'separateSamplers',
  'storageImages', 'inputBuiltinVariables', 'outputBuiltinVariables',
  'tessellationOutputVertexCount', 'tessellationMode',
  'tessellationWindingOrder', 'tessellationPartitioning', '__rlshift__',
  '__eq__', 'computeShaderLocalSize'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QShaderDescription that Python
  can read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QShaderDescription &QShaderDescription::operator=(const
    QShaderDescription &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QShaderDescription::~QShaderDescription()': the destructor: Python
    removes its C++ QShaderDescription by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QShaderDescription is created at the first use, not by
    'QShaderDescription(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QShaderDescription back gives a copy the ritual made
    for Python, in a new cute QShaderDescription.
  - Qt's 'computeShaderLocalSize', which gives a std::array of three
    numbers, is written by hand: it gives a list of Python's own, as 'x, y,
    z = description.computeShaderLocalSize()'.
  """

  #  The enums Qt writes inside QShaderDescription, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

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

  class ImageFlag(CuteFlags):
    """
    The flags enum 'QShaderDescription::ImageFlag' of Qt, with the 2 names Qt
    gives in it. Qt names the type of its combinations
    'QShaderDescription::ImageFlags'.
    """

    ReadOnlyImage = 0x1
    WriteOnlyImage = 0x2

  ImageFlags = ImageFlag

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

  class TessellationMode(CuteNum):
    """
    The enum 'QShaderDescription::TessellationMode' of Qt, with the 4 names
    Qt gives in it.
    """

    UnknownTessellationMode = Kee[int](0)
    TrianglesTessellationMode = Kee[int](1)
    QuadTessellationMode = Kee[int](2)
    IsolineTessellationMode = Kee[int](3)

  class TessellationPartitioning(CuteNum):
    """
    The enum 'QShaderDescription::TessellationPartitioning' of Qt, with the 4
    names Qt gives in it.
    """

    UnknownTessellationPartitioning = Kee[int](0)
    EqualTessellationPartitioning = Kee[int](1)
    FractionalEvenTessellationPartitioning = Kee[int](2)
    FractionalOddTessellationPartitioning = Kee[int](3)

  class TessellationWindingOrder(CuteNum):
    """
    The enum 'QShaderDescription::TessellationWindingOrder' of Qt, with the 3
    names Qt gives in it.
    """

    UnknownTessellationWindingOrder = Kee[int](0)
    CwTessellationWindingOrder = Kee[int](1)
    CcwTessellationWindingOrder = Kee[int](2)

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

  #  The classes Qt writes inside QShaderDescription, each a class in here as
  #  in C++.

  class BlockVariable(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::BlockVariable: a plain Python
    object standing in front of one C++ QShaderDescription::BlockVariable.

    C++ hands a QShaderDescription::BlockVariable around as a copy, so every
    C++ QShaderDescription::BlockVariable behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QShaderDescription::BlockVariable yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QShaderDescription::BlockVariable that Python can read are attributes, 8
    in all: 'name', 'offset', 'size', 'arrayDims', 'arrayStride',
    'matrixStride', 'matrixIsRowMajor', 'structMembers'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QShaderDescription::BlockVariable::~BlockVariable()': the
      destructor: Python removes its C++ QShaderDescription::BlockVariable by
      it, and has no other use for it.
    - Qt's 'reads the data member VariableType
      QShaderDescription::BlockVariable::type': gives the enum
      'QShaderDescription::VariableType', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QShaderDescription::BlockVariable is created at the first use,
      not by 'QShaderDescription::BlockVariable(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QShaderDescription::BlockVariable back gives a copy
      the ritual made for Python, in a new cute
      QShaderDescription::BlockVariable.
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

    #  Qt's '~QShaderDescription::BlockVariable()'. Naming it makes this a
    #  value class: Python owns every C++ QShaderDescription::BlockVariable
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QShaderDescription13BlockVariableD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::BlockVariable, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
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
      QShaderDescription::BlockVariable. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::BlockVariable::name
      address = self.uglySide.call(
          'ritual_get_18QShaderDescription13BlockVariable4name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'int QShaderDescription::BlockVariable::offset'.
      """
      #  reads the data member int QShaderDescription::BlockVariable::offset
      return self.uglySide.call(
          'ritual_get_18QShaderDescription13BlockVariable6offset',
      )

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'int QShaderDescription::BlockVariable::size'.
      """
      #  reads the data member int QShaderDescription::BlockVariable::size
      return self.uglySide.call(
          'ritual_get_18QShaderDescription13BlockVariable4size',
      )

    @arrayDims.GET
    def _getArrayDims(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QShaderDescription::BlockVariable::arrayDims' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QShaderDescription::BlockVariable. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<int>
      #      QShaderDescription::BlockVariable::arrayDims
      address = self.uglySide.call(
          'ritual_get_18QShaderDescription13BlockVariable9arrayDims',
      )
      return QList[int]._cuteInside(address, self)

    @arrayStride.GET
    def _getArrayStride(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::BlockVariable::arrayStride'.
      """
      #  reads the data member int
      #      QShaderDescription::BlockVariable::arrayStride
      return self.uglySide.call(
          'ritual_get_18QShaderDescription13BlockVariable11arrayStride',
      )

    @matrixStride.GET
    def _getMatrixStride(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::BlockVariable::matrixStride'.
      """
      #  reads the data member int
      #      QShaderDescription::BlockVariable::matrixStride
      return self.uglySide.call(
          'ritual_get_18QShaderDescription13BlockVariable12matrixStride',
      )

    @matrixIsRowMajor.GET
    def _getMatrixIsRowMajor(self) -> bool:
      """
      Reads Qt's data member 'bool
      QShaderDescription::BlockVariable::matrixIsRowMajor'.
      """
      #  reads the data member bool
      #      QShaderDescription::BlockVariable::matrixIsRowMajor
      return self.uglySide.call(
          'ritual_get_18QShaderDescription13BlockVariable16matrixIsRowMajor',
      )

    @structMembers.GET
    def _getStructMembers(self) -> QList[QShaderDescription.BlockVariable]:
      """
      Reads Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::BlockVariable::structMembers' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QShaderDescription::BlockVariable. It keeps this object
      alive while it is held.
      """
      #  reads the data member QList<BlockVariable>
      #      QShaderDescription::BlockVariable::structMembers
      address = self.uglySide.call(
          'ritual_get_18QShaderDescription13BlockVariable13structMembers',
      )
      return QList[QShaderDescription.BlockVariable]._cuteInside(address, self)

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
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::BlockVariable::name
      self.uglySide.call(
          'ritual_set_18QShaderDescription13BlockVariable4name',
          self._valueOf(value),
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
          'ritual_set_18QShaderDescription13BlockVariable6offset', value,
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
          'ritual_set_18QShaderDescription13BlockVariable4size', value,
      )

    @arrayDims.SET
    def _setArrayDims(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QShaderDescription::BlockVariable::arrayDims'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('arrayDims', value, QList[int])
      #  writes the data member QList<int>
      #      QShaderDescription::BlockVariable::arrayDims
      self.uglySide.call(
          'ritual_set_18QShaderDescription13BlockVariable9arrayDims',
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
          'ritual_set_18QShaderDescription13BlockVariable11arrayStride',
          value,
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
          'ritual_set_18QShaderDescription13BlockVariable12matrixStride',
          value,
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
          'ritual_set_18QShaderDescription13BlockVariable16matrixIsRowMajor',
          value,
      )

    @structMembers.SET
    def _setStructMembers(
        self,
        value: QList[QShaderDescription.BlockVariable],
    ) -> None:
      """
      Writes Qt's data member 'QList<QShaderDescription::BlockVariable>
      QShaderDescription::BlockVariable::structMembers'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QShaderDescription.BlockVariable](value)
      if not isinstance(value, QList[QShaderDescription.BlockVariable]):
        raise TypeException(
            'structMembers', value, QList[QShaderDescription.BlockVariable])
      #  writes the data member QList<BlockVariable>
      #      QShaderDescription::BlockVariable::structMembers
      self.uglySide.call(
          'ritual_set_18QShaderDescription13BlockVariable13structMembers',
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
      Gives a new QShaderDescription::BlockVariable made by Qt's copy
      constructor: a C++ QShaderDescription::BlockVariable of its own, which
      Python owns, holding what this one holds.
      """
      return QShaderDescription.BlockVariable(self)

    def __deepcopy__(self, memo: dict) -> BlockVariable:
      """As '__copy__': C++ copies a QShaderDescription::BlockVariable whole."""
      return QShaderDescription.BlockVariable(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::BlockVariable::BlockVariable()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-blockvariable.html
      """
      #  QShaderDescription::BlockVariable::BlockVariable()
      self._noteCreation(
          QShaderDescription.BlockVariable, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN18QShaderDescription13BlockVariableC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QShaderDescription.BlockVariable) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::BlockVariable::BlockVariable(const
      QShaderDescription::BlockVariable &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-blockvariable.html

      Parameters
      ----------

      other : QShaderDescription.BlockVariable
        Passed on as a value: Qt reads the C++
        QShaderDescription::BlockVariable, which stays Python's own.
      """
      #  QShaderDescription::BlockVariable::BlockVariable(const
      #      QShaderDescription::BlockVariable &other)
      self._noteCreation(
          QShaderDescription.BlockVariable, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN18QShaderDescription13BlockVariableC1ERKS0_',
              self._valueOf(other),
          ))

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
      make='ritual_list_make_QShaderDescription__BlockVariable',
      add='ritual_list_add_QShaderDescription__BlockVariable',
      size='ritual_list_size_QShaderDescription__BlockVariable',
      at='ritual_list_at_QShaderDescription__BlockVariable',
      drop='ritual_list_drop_QShaderDescription__BlockVariable',
  )

  class BuiltinVariable(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::BuiltinVariable: a plain Python
    object standing in front of one C++ QShaderDescription::BuiltinVariable.

    C++ hands a QShaderDescription::BuiltinVariable around as a copy, so
    every C++ QShaderDescription::BuiltinVariable behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QShaderDescription::BuiltinVariable yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QShaderDescription::BuiltinVariable that Python can read are attributes,
    1 in all: 'arrayDims'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QShaderDescription::BuiltinVariable::~BuiltinVariable()': the
      destructor: Python removes its C++ QShaderDescription::BuiltinVariable
      by it, and has no other use for it.
    - Qt's 'reads the data member BuiltinType
      QShaderDescription::BuiltinVariable::type': gives the enum
      'QShaderDescription::BuiltinType', whose class cannot be named here.
    - Qt's 'reads the data member VariableType
      QShaderDescription::BuiltinVariable::varType': gives the enum
      'QShaderDescription::VariableType', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QShaderDescription::BuiltinVariable is created at the first
      use, not by 'QShaderDescription::BuiltinVariable(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QShaderDescription::BuiltinVariable back gives a
      copy the ritual made for Python, in a new cute
      QShaderDescription::BuiltinVariable.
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

    #  Qt's '~QShaderDescription::BuiltinVariable()'. Naming it makes this a
    #  value class: Python owns every C++ QShaderDescription::BuiltinVariable
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QShaderDescription15BuiltinVariableD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::BuiltinVariable, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    arrayDims = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @arrayDims.GET
    def _getArrayDims(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QShaderDescription::BuiltinVariable::arrayDims' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QShaderDescription::BuiltinVariable. It keeps this object alive while
      it is held.
      """
      #  reads the data member QList<int>
      #      QShaderDescription::BuiltinVariable::arrayDims
      address = self.uglySide.call(
          'ritual_get_18QShaderDescription15BuiltinVariable9arrayDims',
      )
      return QList[int]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @arrayDims.SET
    def _setArrayDims(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QShaderDescription::BuiltinVariable::arrayDims'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('arrayDims', value, QList[int])
      #  writes the data member QList<int>
      #      QShaderDescription::BuiltinVariable::arrayDims
      self.uglySide.call(
          'ritual_set_18QShaderDescription15BuiltinVariable9arrayDims',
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
      Gives a new QShaderDescription::BuiltinVariable made by Qt's copy
      constructor: a C++ QShaderDescription::BuiltinVariable of its own,
      which Python owns, holding what this one holds.
      """
      return QShaderDescription.BuiltinVariable(self)

    def __deepcopy__(self, memo: dict) -> BuiltinVariable:
      """As '__copy__': C++ copies a QShaderDescription::BuiltinVariable whole."""
      return QShaderDescription.BuiltinVariable(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::BuiltinVariable::BuiltinVariable()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-builtinvariable.html
      """
      #  QShaderDescription::BuiltinVariable::BuiltinVariable()
      self._noteCreation(
          QShaderDescription.BuiltinVariable, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN18QShaderDescription15BuiltinVariableC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QShaderDescription.BuiltinVariable) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::BuiltinVariable::BuiltinVariable(const
      QShaderDescription::BuiltinVariable &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-builtinvariable.html

      Parameters
      ----------

      other : QShaderDescription.BuiltinVariable
        Passed on as a value: Qt reads the C++
        QShaderDescription::BuiltinVariable, which stays Python's own.
      """
      #  QShaderDescription::BuiltinVariable::BuiltinVariable(const
      #      QShaderDescription::BuiltinVariable &other)
      self._noteCreation(
          QShaderDescription.BuiltinVariable, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN18QShaderDescription15BuiltinVariableC1ERKS0_',
              self._valueOf(other),
          ))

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
      make='ritual_list_make_QShaderDescription__BuiltinVariable',
      add='ritual_list_add_QShaderDescription__BuiltinVariable',
      size='ritual_list_size_QShaderDescription__BuiltinVariable',
      at='ritual_list_at_QShaderDescription__BuiltinVariable',
      drop='ritual_list_drop_QShaderDescription__BuiltinVariable',
  )

  class InOutVariable(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::InOutVariable: a plain Python
    object standing in front of one C++ QShaderDescription::InOutVariable.

    C++ hands a QShaderDescription::InOutVariable around as a copy, so every
    C++ QShaderDescription::InOutVariable behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QShaderDescription::InOutVariable yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QShaderDescription::InOutVariable that Python can read are attributes, 6
    in all: 'name', 'location', 'binding', 'descriptorSet', 'arrayDims',
    'perPatch'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QShaderDescription::InOutVariable::~InOutVariable()': the
      destructor: Python removes its C++ QShaderDescription::InOutVariable by
      it, and has no other use for it.
    - Qt's 'reads the data member VariableType
      QShaderDescription::InOutVariable::type': gives the enum
      'QShaderDescription::VariableType', whose class cannot be named here.
    - Qt's 'reads the data member ImageFormat
      QShaderDescription::InOutVariable::imageFormat': gives the enum
      'QShaderDescription::ImageFormat', whose class cannot be named here.
    - Qt's 'reads the data member ImageFlags
      QShaderDescription::InOutVariable::imageFlags': gives the enum
      'QShaderDescription::ImageFlag', whose class cannot be named here.
    - Qt's 'reads the data member QList<BlockVariable>
      QShaderDescription::InOutVariable::structMembers': a list of
      'QShaderDescription::BlockVariable': names
      'QShaderDescription::BlockVariable', which stands beside this class
      inside 'QShaderDescription' and cannot be named from here.

    What to expect
    --------------

    - The C++ QShaderDescription::InOutVariable is created at the first use,
      not by 'QShaderDescription::InOutVariable(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QShaderDescription::InOutVariable back gives a copy
      the ritual made for Python, in a new cute
      QShaderDescription::InOutVariable.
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

    #  Qt's '~QShaderDescription::InOutVariable()'. Naming it makes this a
    #  value class: Python owns every C++ QShaderDescription::InOutVariable
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QShaderDescription13InOutVariableD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::InOutVariable, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    location = Field()
    binding = Field()
    descriptorSet = Field()
    arrayDims = Field()
    perPatch = Field()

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
      QShaderDescription::InOutVariable. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::InOutVariable::name
      address = self.uglySide.call(
          'ritual_get_18QShaderDescription13InOutVariable4name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @location.GET
    def _getLocation(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::InOutVariable::location'.
      """
      #  reads the data member int
      #      QShaderDescription::InOutVariable::location
      return self.uglySide.call(
          'ritual_get_18QShaderDescription13InOutVariable8location',
      )

    @binding.GET
    def _getBinding(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::InOutVariable::binding'.
      """
      #  reads the data member int QShaderDescription::InOutVariable::binding
      return self.uglySide.call(
          'ritual_get_18QShaderDescription13InOutVariable7binding',
      )

    @descriptorSet.GET
    def _getDescriptorSet(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::InOutVariable::descriptorSet'.
      """
      #  reads the data member int
      #      QShaderDescription::InOutVariable::descriptorSet
      return self.uglySide.call(
          'ritual_get_18QShaderDescription13InOutVariable13descriptorSet',
      )

    @arrayDims.GET
    def _getArrayDims(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QShaderDescription::InOutVariable::arrayDims' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QShaderDescription::InOutVariable. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<int>
      #      QShaderDescription::InOutVariable::arrayDims
      address = self.uglySide.call(
          'ritual_get_18QShaderDescription13InOutVariable9arrayDims',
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
      return self.uglySide.call(
          'ritual_get_18QShaderDescription13InOutVariable8perPatch',
      )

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
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::InOutVariable::name
      self.uglySide.call(
          'ritual_set_18QShaderDescription13InOutVariable4name',
          self._valueOf(value),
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
          'ritual_set_18QShaderDescription13InOutVariable8location', value,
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
          'ritual_set_18QShaderDescription13InOutVariable7binding', value,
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
          'ritual_set_18QShaderDescription13InOutVariable13descriptorSet',
          value,
      )

    @arrayDims.SET
    def _setArrayDims(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QShaderDescription::InOutVariable::arrayDims'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('arrayDims', value, QList[int])
      #  writes the data member QList<int>
      #      QShaderDescription::InOutVariable::arrayDims
      self.uglySide.call(
          'ritual_set_18QShaderDescription13InOutVariable9arrayDims',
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
          'ritual_set_18QShaderDescription13InOutVariable8perPatch', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InOutVariable:
      """
      Gives a new QShaderDescription::InOutVariable made by Qt's copy
      constructor: a C++ QShaderDescription::InOutVariable of its own, which
      Python owns, holding what this one holds.
      """
      return QShaderDescription.InOutVariable(self)

    def __deepcopy__(self, memo: dict) -> InOutVariable:
      """As '__copy__': C++ copies a QShaderDescription::InOutVariable whole."""
      return QShaderDescription.InOutVariable(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::InOutVariable::InOutVariable()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-inoutvariable.html
      """
      #  QShaderDescription::InOutVariable::InOutVariable()
      self._noteCreation(
          QShaderDescription.InOutVariable, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN18QShaderDescription13InOutVariableC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QShaderDescription.InOutVariable) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::InOutVariable::InOutVariable(const
      QShaderDescription::InOutVariable &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-inoutvariable.html

      Parameters
      ----------

      other : QShaderDescription.InOutVariable
        Passed on as a value: Qt reads the C++
        QShaderDescription::InOutVariable, which stays Python's own.
      """
      #  QShaderDescription::InOutVariable::InOutVariable(const
      #      QShaderDescription::InOutVariable &other)
      self._noteCreation(
          QShaderDescription.InOutVariable, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN18QShaderDescription13InOutVariableC1ERKS0_',
              self._valueOf(other),
          ))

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
      make='ritual_list_make_QShaderDescription__InOutVariable',
      add='ritual_list_add_QShaderDescription__InOutVariable',
      size='ritual_list_size_QShaderDescription__InOutVariable',
      at='ritual_list_at_QShaderDescription__InOutVariable',
      drop='ritual_list_drop_QShaderDescription__InOutVariable',
  )

  class PushConstantBlock(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::PushConstantBlock: a plain
    Python object standing in front of one C++
    QShaderDescription::PushConstantBlock.

    C++ hands a QShaderDescription::PushConstantBlock around as a copy, so
    every C++ QShaderDescription::PushConstantBlock behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QShaderDescription::PushConstantBlock yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QShaderDescription::PushConstantBlock that Python can read are
    attributes, 2 in all: 'name', 'size'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QShaderDescription::PushConstantBlock::~PushConstantBlock()': the
      destructor: Python removes its C++
      QShaderDescription::PushConstantBlock by it, and has no other use for
      it.
    - Qt's 'reads the data member QList<BlockVariable>
      QShaderDescription::PushConstantBlock::members': a list of
      'QShaderDescription::BlockVariable': names
      'QShaderDescription::BlockVariable', which stands beside this class
      inside 'QShaderDescription' and cannot be named from here.

    What to expect
    --------------

    - The C++ QShaderDescription::PushConstantBlock is created at the first
      use, not by 'QShaderDescription::PushConstantBlock(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QShaderDescription::PushConstantBlock back gives a
      copy the ritual made for Python, in a new cute
      QShaderDescription::PushConstantBlock.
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

    #  Qt's '~QShaderDescription::PushConstantBlock()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QShaderDescription::PushConstantBlock behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN18QShaderDescription17PushConstantBlockD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::PushConstantBlock, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    name = Field()
    size = Field()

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
      QShaderDescription::PushConstantBlock. It keeps this object alive while
      it is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::PushConstantBlock::name
      address = self.uglySide.call(
          'ritual_get_18QShaderDescription17PushConstantBlock4name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::PushConstantBlock::size'.
      """
      #  reads the data member int
      #      QShaderDescription::PushConstantBlock::size
      return self.uglySide.call(
          'ritual_get_18QShaderDescription17PushConstantBlock4size',
      )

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
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::PushConstantBlock::name
      self.uglySide.call(
          'ritual_set_18QShaderDescription17PushConstantBlock4name',
          self._valueOf(value),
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
          'ritual_set_18QShaderDescription17PushConstantBlock4size', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PushConstantBlock:
      """
      Gives a new QShaderDescription::PushConstantBlock made by Qt's copy
      constructor: a C++ QShaderDescription::PushConstantBlock of its own,
      which Python owns, holding what this one holds.
      """
      return QShaderDescription.PushConstantBlock(self)

    def __deepcopy__(self, memo: dict) -> PushConstantBlock:
      """As '__copy__': C++ copies a QShaderDescription::PushConstantBlock whole."""
      return QShaderDescription.PushConstantBlock(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::PushConstantBlock::PushConstantBlock()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-pushconstantblock.html
      """
      #  QShaderDescription::PushConstantBlock::PushConstantBlock()
      self._noteCreation(
          QShaderDescription.PushConstantBlock, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN18QShaderDescription17PushConstantBlockC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QShaderDescription.PushConstantBlock) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::PushConstantBlock::PushConstantBlock(const
      QShaderDescription::PushConstantBlock &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-pushconstantblock.html

      Parameters
      ----------

      other : QShaderDescription.PushConstantBlock
        Passed on as a value: Qt reads the C++
        QShaderDescription::PushConstantBlock, which stays Python's own.
      """
      #  QShaderDescription::PushConstantBlock::PushConstantBlock(const
      #      QShaderDescription::PushConstantBlock &other)
      self._noteCreation(
          QShaderDescription.PushConstantBlock, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN18QShaderDescription17PushConstantBlockC1ERKS0_',
              self._valueOf(other),
          ))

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
      make='ritual_list_make_QShaderDescription__PushConstantBlock',
      add='ritual_list_add_QShaderDescription__PushConstantBlock',
      size='ritual_list_size_QShaderDescription__PushConstantBlock',
      at='ritual_list_at_QShaderDescription__PushConstantBlock',
      drop='ritual_list_drop_QShaderDescription__PushConstantBlock',
  )

  class StorageBlock(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::StorageBlock: a plain Python
    object standing in front of one C++ QShaderDescription::StorageBlock.

    C++ hands a QShaderDescription::StorageBlock around as a copy, so every
    C++ QShaderDescription::StorageBlock behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QShaderDescription::StorageBlock yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QShaderDescription::StorageBlock that Python can read are attributes, 6
    in all: 'blockName', 'instanceName', 'knownSize', 'binding',
    'descriptorSet', 'runtimeArrayStride'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QShaderDescription::StorageBlock::~StorageBlock()': the
      destructor: Python removes its C++ QShaderDescription::StorageBlock by
      it, and has no other use for it.
    - Qt's 'reads the data member QList<BlockVariable>
      QShaderDescription::StorageBlock::members': a list of
      'QShaderDescription::BlockVariable': names
      'QShaderDescription::BlockVariable', which stands beside this class
      inside 'QShaderDescription' and cannot be named from here.
    - Qt's 'reads the data member QualifierFlags
      QShaderDescription::StorageBlock::qualifierFlags': gives the enum
      'QShaderDescription::QualifierFlag', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QShaderDescription::StorageBlock is created at the first use,
      not by 'QShaderDescription::StorageBlock(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QShaderDescription::StorageBlock back gives a copy
      the ritual made for Python, in a new cute
      QShaderDescription::StorageBlock.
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

    #  Qt's '~QShaderDescription::StorageBlock()'. Naming it makes this a
    #  value class: Python owns every C++ QShaderDescription::StorageBlock
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QShaderDescription12StorageBlockD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::StorageBlock, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    blockName = Field()
    instanceName = Field()
    knownSize = Field()
    binding = Field()
    descriptorSet = Field()
    runtimeArrayStride = Field()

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
      QShaderDescription::StorageBlock. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::StorageBlock::blockName
      address = self.uglySide.call(
          'ritual_get_18QShaderDescription12StorageBlock9blockName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @instanceName.GET
    def _getInstanceName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QShaderDescription::StorageBlock::instanceName' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QShaderDescription::StorageBlock. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::StorageBlock::instanceName
      address = self.uglySide.call(
          'ritual_get_18QShaderDescription12StorageBlock12instanceName',
      )
      from ..QtCore import QByteArray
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
          'ritual_get_18QShaderDescription12StorageBlock9knownSize',
      )

    @binding.GET
    def _getBinding(self) -> int:
      """
      Reads Qt's data member 'int QShaderDescription::StorageBlock::binding'.
      """
      #  reads the data member int QShaderDescription::StorageBlock::binding
      return self.uglySide.call(
          'ritual_get_18QShaderDescription12StorageBlock7binding',
      )

    @descriptorSet.GET
    def _getDescriptorSet(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::StorageBlock::descriptorSet'.
      """
      #  reads the data member int
      #      QShaderDescription::StorageBlock::descriptorSet
      return self.uglySide.call(
          'ritual_get_18QShaderDescription12StorageBlock13descriptorSet',
      )

    @runtimeArrayStride.GET
    def _getRuntimeArrayStride(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::StorageBlock::runtimeArrayStride'.
      """
      #  reads the data member int
      #      QShaderDescription::StorageBlock::runtimeArrayStride
      return self.uglySide.call(
          'ritual_get_18QShaderDescription12StorageBlock18runtimeArrayStrid'
          'e',
      )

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
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('blockName', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::StorageBlock::blockName
      self.uglySide.call(
          'ritual_set_18QShaderDescription12StorageBlock9blockName',
          self._valueOf(value),
      )

    @instanceName.SET
    def _setInstanceName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QShaderDescription::StorageBlock::instanceName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('instanceName', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::StorageBlock::instanceName
      self.uglySide.call(
          'ritual_set_18QShaderDescription12StorageBlock12instanceName',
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
          'ritual_set_18QShaderDescription12StorageBlock9knownSize', value,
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
          'ritual_set_18QShaderDescription12StorageBlock7binding', value,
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
          'ritual_set_18QShaderDescription12StorageBlock13descriptorSet',
          value,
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
          'ritual_set_18QShaderDescription12StorageBlock18runtimeArrayStrid'
          'e',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StorageBlock:
      """
      Gives a new QShaderDescription::StorageBlock made by Qt's copy
      constructor: a C++ QShaderDescription::StorageBlock of its own, which
      Python owns, holding what this one holds.
      """
      return QShaderDescription.StorageBlock(self)

    def __deepcopy__(self, memo: dict) -> StorageBlock:
      """As '__copy__': C++ copies a QShaderDescription::StorageBlock whole."""
      return QShaderDescription.StorageBlock(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::StorageBlock::StorageBlock()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-storageblock.html
      """
      #  QShaderDescription::StorageBlock::StorageBlock()
      self._noteCreation(
          QShaderDescription.StorageBlock, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN18QShaderDescription12StorageBlockC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QShaderDescription.StorageBlock) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::StorageBlock::StorageBlock(const
      QShaderDescription::StorageBlock &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-storageblock.html

      Parameters
      ----------

      other : QShaderDescription.StorageBlock
        Passed on as a value: Qt reads the C++
        QShaderDescription::StorageBlock, which stays Python's own.
      """
      #  QShaderDescription::StorageBlock::StorageBlock(const
      #      QShaderDescription::StorageBlock &other)
      self._noteCreation(
          QShaderDescription.StorageBlock, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN18QShaderDescription12StorageBlockC1ERKS0_',
              self._valueOf(other),
          ))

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
      make='ritual_list_make_QShaderDescription__StorageBlock',
      add='ritual_list_add_QShaderDescription__StorageBlock',
      size='ritual_list_size_QShaderDescription__StorageBlock',
      at='ritual_list_at_QShaderDescription__StorageBlock',
      drop='ritual_list_drop_QShaderDescription__StorageBlock',
  )

  class UniformBlock(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShaderDescription::UniformBlock: a plain Python
    object standing in front of one C++ QShaderDescription::UniformBlock.

    C++ hands a QShaderDescription::UniformBlock around as a copy, so every
    C++ QShaderDescription::UniformBlock behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QShaderDescription::UniformBlock yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QShaderDescription::UniformBlock that Python can read are attributes, 5
    in all: 'blockName', 'structName', 'size', 'binding', 'descriptorSet';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QShaderDescription::UniformBlock::~UniformBlock()': the
      destructor: Python removes its C++ QShaderDescription::UniformBlock by
      it, and has no other use for it.
    - Qt's 'reads the data member QList<BlockVariable>
      QShaderDescription::UniformBlock::members': a list of
      'QShaderDescription::BlockVariable': names
      'QShaderDescription::BlockVariable', which stands beside this class
      inside 'QShaderDescription' and cannot be named from here.

    What to expect
    --------------

    - The C++ QShaderDescription::UniformBlock is created at the first use,
      not by 'QShaderDescription::UniformBlock(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QShaderDescription::UniformBlock back gives a copy
      the ritual made for Python, in a new cute
      QShaderDescription::UniformBlock.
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

    #  Qt's '~QShaderDescription::UniformBlock()'. Naming it makes this a
    #  value class: Python owns every C++ QShaderDescription::UniformBlock
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QShaderDescription12UniformBlockD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShaderDescription::UniformBlock, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    blockName = Field()
    structName = Field()
    size = Field()
    binding = Field()
    descriptorSet = Field()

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
      QShaderDescription::UniformBlock. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::UniformBlock::blockName
      address = self.uglySide.call(
          'ritual_get_18QShaderDescription12UniformBlock9blockName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @structName.GET
    def _getStructName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QShaderDescription::UniformBlock::structName' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QShaderDescription::UniformBlock. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QShaderDescription::UniformBlock::structName
      address = self.uglySide.call(
          'ritual_get_18QShaderDescription12UniformBlock10structName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'int QShaderDescription::UniformBlock::size'.
      """
      #  reads the data member int QShaderDescription::UniformBlock::size
      return self.uglySide.call(
          'ritual_get_18QShaderDescription12UniformBlock4size',
      )

    @binding.GET
    def _getBinding(self) -> int:
      """
      Reads Qt's data member 'int QShaderDescription::UniformBlock::binding'.
      """
      #  reads the data member int QShaderDescription::UniformBlock::binding
      return self.uglySide.call(
          'ritual_get_18QShaderDescription12UniformBlock7binding',
      )

    @descriptorSet.GET
    def _getDescriptorSet(self) -> int:
      """
      Reads Qt's data member 'int
      QShaderDescription::UniformBlock::descriptorSet'.
      """
      #  reads the data member int
      #      QShaderDescription::UniformBlock::descriptorSet
      return self.uglySide.call(
          'ritual_get_18QShaderDescription12UniformBlock13descriptorSet',
      )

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
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('blockName', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::UniformBlock::blockName
      self.uglySide.call(
          'ritual_set_18QShaderDescription12UniformBlock9blockName',
          self._valueOf(value),
      )

    @structName.SET
    def _setStructName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QShaderDescription::UniformBlock::structName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('structName', value, QByteArray)
      #  writes the data member QByteArray
      #      QShaderDescription::UniformBlock::structName
      self.uglySide.call(
          'ritual_set_18QShaderDescription12UniformBlock10structName',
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
          'ritual_set_18QShaderDescription12UniformBlock4size', value,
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
          'ritual_set_18QShaderDescription12UniformBlock7binding', value,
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
          'ritual_set_18QShaderDescription12UniformBlock13descriptorSet',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> UniformBlock:
      """
      Gives a new QShaderDescription::UniformBlock made by Qt's copy
      constructor: a C++ QShaderDescription::UniformBlock of its own, which
      Python owns, holding what this one holds.
      """
      return QShaderDescription.UniformBlock(self)

    def __deepcopy__(self, memo: dict) -> UniformBlock:
      """As '__copy__': C++ copies a QShaderDescription::UniformBlock whole."""
      return QShaderDescription.UniformBlock(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::UniformBlock::UniformBlock()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-uniformblock.html
      """
      #  QShaderDescription::UniformBlock::UniformBlock()
      self._noteCreation(
          QShaderDescription.UniformBlock, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN18QShaderDescription12UniformBlockC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QShaderDescription.UniformBlock) -> None:
      """
      Notes what was given, for Qt's
      'QShaderDescription::UniformBlock::UniformBlock(const
      QShaderDescription::UniformBlock &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshaderdescription-uniformblock.html

      Parameters
      ----------

      other : QShaderDescription.UniformBlock
        Passed on as a value: Qt reads the C++
        QShaderDescription::UniformBlock, which stays Python's own.
      """
      #  QShaderDescription::UniformBlock::UniformBlock(const
      #      QShaderDescription::UniformBlock &other)
      self._noteCreation(
          QShaderDescription.UniformBlock, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN18QShaderDescription12UniformBlockC1ERKS0_',
              self._valueOf(other),
          ))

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
      make='ritual_list_make_QShaderDescription__UniformBlock',
      add='ritual_list_add_QShaderDescription__UniformBlock',
      size='ritual_list_size_QShaderDescription__UniformBlock',
      at='ritual_list_at_QShaderDescription__UniformBlock',
      drop='ritual_list_drop_QShaderDescription__UniformBlock',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QDataStream, int)
  @overload(NoneType, int)
  def deserialize(
      stream: Optional[QDataStream],
      version: int,
  ) -> QShaderDescription:
    """
    Calls Qt's 'QShaderDescription
    QShaderDescription::deserialize(QDataStream *stream, int version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#deserialize

    Parameters
    ----------

    stream : Optional[QDataStream]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    version : int
      Passed on as it is.

    Returns
    -------

    QShaderDescription
      A new cute QShaderDescription around the copy Qt gave back. Python owns
      it.
    """
    #  QShaderDescription QShaderDescription::deserialize(QDataStream
    #      *stream, int version)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QShaderDescription11deserializeEP11QDataStreami',
        CuteMixin._addressOf(stream), version,
    )
    return QShaderDescription._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShaderDescription'

  #  Qt's '~QShaderDescription()'. Naming it makes this a value class: Python
  #  owns every C++ QShaderDescription behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QShaderDescriptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QShaderDescription, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QShaderDescriptionPrivate]:
    """
    Reads Qt's data member 'QShaderDescriptionPrivate *
    QShaderDescription::d'.
    """
    #  reads the data member QShaderDescriptionPrivate *
    #      QShaderDescription::d
    address = self.uglySide.call('ritual_get_18QShaderDescription1d')
    from . import QShaderDescriptionPrivate
    return QShaderDescriptionPrivate._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QShaderDescription::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderdescription.html#isValid
    """
    #  bool QShaderDescription::isValid() const
    return self.uglySide.call('ritual_ZNK18QShaderDescription7isValidEv')

  def toJson(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QShaderDescription::toJson() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderdescription.html#toJson

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QShaderDescription::toJson() const
    address = self.uglySide.call('ritual_ZNK18QShaderDescription6toJsonEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def inputVariables(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<InOutVariable> QShaderDescription::inputVariables()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#inputVariables

    Returns
    -------

    QList[InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<InOutVariable> QShaderDescription::inputVariables() const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription14inputVariablesEv',
    )
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def outputVariables(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<InOutVariable> QShaderDescription::outputVariables()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#outputVariables

    Returns
    -------

    QList[InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<InOutVariable> QShaderDescription::outputVariables() const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription15outputVariablesEv',
    )
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def uniformBlocks(self) -> QList[UniformBlock]:
    """
    Calls Qt's 'QList<UniformBlock> QShaderDescription::uniformBlocks()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#uniformBlocks

    Returns
    -------

    QList[UniformBlock]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<UniformBlock> QShaderDescription::uniformBlocks() const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription13uniformBlocksEv',
    )
    return QList[QShaderDescription.UniformBlock]._cuteOwning(address)

  def pushConstantBlocks(self) -> QList[PushConstantBlock]:
    """
    Calls Qt's 'QList<PushConstantBlock>
    QShaderDescription::pushConstantBlocks() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#pushConstantBlocks

    Returns
    -------

    QList[PushConstantBlock]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<PushConstantBlock> QShaderDescription::pushConstantBlocks()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription18pushConstantBlocksEv',
    )
    return QList[QShaderDescription.PushConstantBlock]._cuteOwning(address)

  def storageBlocks(self) -> QList[StorageBlock]:
    """
    Calls Qt's 'QList<StorageBlock> QShaderDescription::storageBlocks()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#storageBlocks

    Returns
    -------

    QList[StorageBlock]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<StorageBlock> QShaderDescription::storageBlocks() const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription13storageBlocksEv',
    )
    return QList[QShaderDescription.StorageBlock]._cuteOwning(address)

  def combinedImageSamplers(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<InOutVariable>
    QShaderDescription::combinedImageSamplers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#combinedImageSamplers

    Returns
    -------

    QList[InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<InOutVariable> QShaderDescription::combinedImageSamplers() const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription21combinedImageSamplersEv',
    )
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def separateImages(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<InOutVariable> QShaderDescription::separateImages()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#separateImages

    Returns
    -------

    QList[InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<InOutVariable> QShaderDescription::separateImages() const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription14separateImagesEv',
    )
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def separateSamplers(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<InOutVariable> QShaderDescription::separateSamplers()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#separateSamplers

    Returns
    -------

    QList[InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<InOutVariable> QShaderDescription::separateSamplers() const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription16separateSamplersEv',
    )
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def storageImages(self) -> QList[InOutVariable]:
    """
    Calls Qt's 'QList<InOutVariable> QShaderDescription::storageImages()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#storageImages

    Returns
    -------

    QList[InOutVariable]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<InOutVariable> QShaderDescription::storageImages() const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription13storageImagesEv',
    )
    return QList[QShaderDescription.InOutVariable]._cuteOwning(address)

  def inputBuiltinVariables(self) -> QList[BuiltinVariable]:
    """
    Calls Qt's 'QList<BuiltinVariable>
    QShaderDescription::inputBuiltinVariables() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#inputBuiltinVariables

    Returns
    -------

    QList[BuiltinVariable]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<BuiltinVariable> QShaderDescription::inputBuiltinVariables()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription21inputBuiltinVariablesEv',
    )
    return QList[QShaderDescription.BuiltinVariable]._cuteOwning(address)

  def outputBuiltinVariables(self) -> QList[BuiltinVariable]:
    """
    Calls Qt's 'QList<BuiltinVariable>
    QShaderDescription::outputBuiltinVariables() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#outputBuiltinVariables

    Returns
    -------

    QList[BuiltinVariable]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<BuiltinVariable> QShaderDescription::outputBuiltinVariables()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription22outputBuiltinVariablesEv',
    )
    return QList[QShaderDescription.BuiltinVariable]._cuteOwning(address)

  def tessellationOutputVertexCount(self) -> int:
    """
    Calls Qt's 'uint QShaderDescription::tessellationOutputVertexCount()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html
    """
    #  uint QShaderDescription::tessellationOutputVertexCount() const
    return self.uglySide.call(
        'ritual_ZNK18QShaderDescription29tessellationOutputVertexCountEv',
    )

  def tessellationMode(self) -> TessellationMode:
    """
    Calls Qt's 'TessellationMode QShaderDescription::tessellationMode()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#tessellationMode

    Returns
    -------

    TessellationMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'TessellationMode(number)'
      gives.
    """
    #  TessellationMode QShaderDescription::tessellationMode() const
    return QShaderDescription.TessellationMode(self.uglySide.call(
        'ritual_ZNK18QShaderDescription16tessellationModeEv',
    ))

  def tessellationWindingOrder(self) -> TessellationWindingOrder:
    """
    Calls Qt's 'TessellationWindingOrder
    QShaderDescription::tessellationWindingOrder() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#tessellationWindingOrder

    Returns
    -------

    TessellationWindingOrder
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'TessellationWindingOrder(number)' gives.
    """
    #  TessellationWindingOrder
    #      QShaderDescription::tessellationWindingOrder() const
    return QShaderDescription.TessellationWindingOrder(self.uglySide.call(
        'ritual_ZNK18QShaderDescription24tessellationWindingOrderEv',
    ))

  def tessellationPartitioning(self) -> TessellationPartitioning:
    """
    Calls Qt's 'TessellationPartitioning
    QShaderDescription::tessellationPartitioning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#tessellationPartitioning

    Returns
    -------

    TessellationPartitioning
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'TessellationPartitioning(number)' gives.
    """
    #  TessellationPartitioning
    #      QShaderDescription::tessellationPartitioning() const
    return QShaderDescription.TessellationPartitioning(self.uglySide.call(
        'ritual_ZNK18QShaderDescription24tessellationPartitioningEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QShaderDescriptionPrivate) -> None:
    """
    Writes Qt's data member 'QShaderDescriptionPrivate *
    QShaderDescription::d'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QShaderDescriptionPrivate
    if not isinstance(value, (QShaderDescriptionPrivate, NoneType)):
      raise TypeException('d', value, QShaderDescriptionPrivate, NoneType)
    #  writes the data member QShaderDescriptionPrivate *
    #      QShaderDescription::d
    self.uglySide.call(
        'ritual_set_18QShaderDescription1d', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderDescription:
    """
    Gives a new QShaderDescription made by Qt's copy constructor: a C++
    QShaderDescription of its own, which Python owns, holding what this one
    holds.
    """
    return QShaderDescription(self)

  def __deepcopy__(self, memo: dict) -> QShaderDescription:
    """As '__copy__': C++ copies a QShaderDescription whole."""
    return QShaderDescription(self)

  @overload(QDebug)
  def __rlshift__(self, a0: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug a0, const QShaderDescription &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderdescription.html#operator<<

    Parameters
    ----------

    a0 : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug a0, const QShaderDescription &a1)
    address = Rituals.callFrom(
        'QtGui', 'ritual_Zls6QDebugRK18QShaderDescription',
        CuteMixin._valueOf(a0), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, rhs: QShaderDescription) -> bool:
    """
    Calls Qt's 'bool operator==(const QShaderDescription &lhs, const
    QShaderDescription &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderdescription.html#operator==

    Parameters
    ----------

    rhs : QShaderDescription
      Passed on as a value: Qt reads the C++ QShaderDescription, which stays
      Python's own.
    """
    #  bool operator==(const QShaderDescription &lhs, const
    #      QShaderDescription &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK18QShaderDescriptionS1_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QShaderDescription::QShaderDescription()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#QShaderDescription
    """
    #  QShaderDescription::QShaderDescription()
    self._noteCreation(QShaderDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QShaderDescriptionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QShaderDescription) -> None:
    """
    Notes what was given, for Qt's
    'QShaderDescription::QShaderDescription(const QShaderDescription
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#QShaderDescription

    Parameters
    ----------

    other : QShaderDescription
      Passed on as a value: Qt reads the C++ QShaderDescription, which stays
      Python's own.
    """
    #  QShaderDescription::QShaderDescription(const QShaderDescription
    #      &other)
    self._noteCreation(QShaderDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QShaderDescriptionC1ERKS_',
        self._valueOf(other),
    ))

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
    """
    Calls Qt's 'void QShaderDescription::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderdescription.html#detach
    """
    #  void QShaderDescription::detach()
    self.uglySide.call('ritual_ZN18QShaderDescription6detachEv')

  @overload(QDataStream, int)
  @overload(NoneType, int)
  def serialize(self, stream: Optional[QDataStream], version: int) -> None:
    """
    Calls Qt's 'void QShaderDescription::serialize(QDataStream *stream, int
    version) const'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderdescription.html#serialize

    Parameters
    ----------

    stream : Optional[QDataStream]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    version : int
      Passed on as it is.
    """
    #  void QShaderDescription::serialize(QDataStream *stream, int version)
    #      const
    self.uglySide.call(
        'ritual_ZNK18QShaderDescription9serializeEP11QDataStreami',
        self._addressOf(stream), version,
    )

  def computeShaderLocalSize(self) -> list:
    """
    Gives the size of the local work group of a compute shader, as Qt's
    'std::array<uint, 3> QShaderDescription::computeShaderLocalSize()
    const': the three numbers Qt gives, x, y and z, as a list, as 'x, y, z
    = description.computeShaderLocalSize()'. Written by hand, on two
    rituals RitualGenerator writes: the one of the function, which gives
    the std::array as a new C++ one, and the one that removes it once its
    numbers are read.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescription.html#computeShaderLocalSize

    Returns
    -------

    list
      '[x, y, z]', three ints, a list of Python's own; all 0 for a shader
      that is no compute shader.
    """
    import ctypes
    #  std::array<uint, 3> QShaderDescription::computeShaderLocalSize()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QShaderDescription22computeShaderLocalSizeEv')
    try:
      #  A std::array<uint, 3> is three of C's 'unsigned int' one after
      #  another, with nothing before or between them.
      numbers = list((ctypes.c_uint * 3).from_address(address))
    finally:
      Rituals.callFrom(
          'QtGui', 'ritual_drop_QShaderDescription__std_array_uint_3',
          address)
    return numbers
