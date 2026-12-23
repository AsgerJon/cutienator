"""
QShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QShader in 'rhi/qshader.h', a
#  folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import BytesLike, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QByteArray, QList, QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Tuple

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
  'description', 'setDescription', 'swap', 'detach',
  'availableShaders', 'shader', 'setShader', 'removeShader', '__eq__'
  and '__ne__'; what Qt's tool 'qsb' notes about one form for the
  backends of Direct3D, Metal and OpenGL: 'nativeResourceBindingMap',
  'setResourceBindingMap', 'removeResourceBindingMap',
  'separateToCombinedImageSamplerMappingList',
  'setSeparateToCombinedImageSamplerMappingList',
  'removeSeparateToCombinedImageSamplerMappingList', 'nativeShaderInfo',
  'setNativeShaderInfo' and 'removeNativeShaderInfo'; the enumerating
  classes 'Stage', 'Source', 'Variant' and 'SerializedFormatVersion';
  and the two structs Qt writes inside the class,
  'SeparateToCombinedImageSamplerMapping' and 'NativeShaderInfo', each a
  class in here with Qt's data members as attributes. Every function
  Qt's QShader has is here. It can be made from Python, in 2 ways; see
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
  - The backends of Direct3D, Metal and OpenGL do not number what a
    shader reads as its source does. 'nativeResourceBindingMap(key)'
    says, for the form a key names, where each binding of the source
    went: a dict of Python, at each binding a tuple of two numbers.
    Qt's map there is a 'QMap<int, std::pair<int, int>>', and a
    std::pair has no cute class, so the map is a dict and each pair a
    tuple; 'setResourceBindingMap' takes such a dict.
  - 'separateToCombinedImageSamplerMappingList(key)' gives a
    'QList[QShader.SeparateToCombinedImageSamplerMapping]', and
    'nativeShaderInfo(key)' a 'QShader.NativeShaderInfo'. Each is a
    copy: nothing changes in the QShader until one is handed to the
    function that sets it.
  - Each of the three is empty where the QShader holds none for the
    key, and each function that removes one does nothing there.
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

  #  The structs Qt writes inside QShader, each a class in here as in
  #  C++; the list of the first comes after it.

  class SeparateToCombinedImageSamplerMapping(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShader::SeparateToCombinedImageSamplerMapping:
    for one form of a shader in a language that has no separate textures
    and samplers, as OpenGL's, the name of one sampler of that form, and
    the bindings of the texture and of the sampler it stands for in the
    shader's source. 'QShader.separateToCombinedImageSamplerMappingList'
    gives a list of them.

    A struct of C++ with data members alone, which a program makes,
    'QShader.SeparateToCombinedImageSamplerMapping()', and whose
    attributes it then sets. C++ hands one around as a copy, so every C++
    object behind a cute one is Python's own: it is removed, by the ritual
    named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 3 in all, named here
    with what each holds in one just made: 'combinedSamplerName' (a
    QByteArray: empty), 'textureBinding' (0), 'samplerBinding' (0); see
    the section 'NAMESPACE'. It can be made from Python, in 2 ways; see
    '__init__'. 'QList[QShader.SeparateToCombinedImageSamplerMapping]' is
    the list of them.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once.
      Anything but what the member holds is refused with 'TypeException',
      and never reaches C++: a 'bytes' and a 'str' are no QByteArray.
    - 'combinedSamplerName' gives what stands for the member itself, not
      a copy: a change made through it changes this object. Writing it
      hands Qt a copy.
    - Qt writes no '==' for the struct: two cute objects are equal where
      they are one object, as Python has it.
    - What a QShader gives is a copy: changing it changes nothing in the
      QShader until a list holding it is handed to
      'QShader.setSeparateToCombinedImageSamplerMappingList'.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QShader::SeparateToCombinedImageSamplerMapping'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_shader_sampler_mapping_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QShader::SeparateToCombinedImageSamplerMapping, each read and
    #  written by rituals of its own.
    combinedSamplerName = Field()
    textureBinding = Field()
    samplerBinding = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @combinedSamplerName.GET
    def _getCombinedSamplerName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QShader::SeparateToCombinedImageSamplerMapping::combinedSamplerName'
      in place: what it gives stands for the member itself, and a change
      made through it changes this object. It keeps this object alive
      while it is held.
      """
      #  reads the data member QByteArray QShader::
      #      SeparateToCombinedImageSamplerMapping::combinedSamplerName
      address = self.uglySide.call(
          'ritual_cute_shader_sampler_mapping_combined_sampler_name')
      return QByteArray._cuteInside(address, self)

    @textureBinding.GET
    def _getTextureBinding(self) -> int:
      """
      Reads Qt's data member 'int
      QShader::SeparateToCombinedImageSamplerMapping::textureBinding'.
      """
      #  reads the data member int
      #      QShader::SeparateToCombinedImageSamplerMapping::textureBinding
      return self.uglySide.call(
          'ritual_cute_shader_sampler_mapping_texture_binding')

    @samplerBinding.GET
    def _getSamplerBinding(self) -> int:
      """
      Reads Qt's data member 'int
      QShader::SeparateToCombinedImageSamplerMapping::samplerBinding'.
      """
      #  reads the data member int
      #      QShader::SeparateToCombinedImageSamplerMapping::samplerBinding
      return self.uglySide.call(
          'ritual_cute_shader_sampler_mapping_sampler_binding')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @combinedSamplerName.SET
    def _setCombinedSamplerName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QShader::SeparateToCombinedImageSamplerMapping::combinedSamplerName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      value = BytesLike.fit(QByteArray, value)
      if not isinstance(value, QByteArray):
        raise TypeException('combinedSamplerName', value, QByteArray)
      #  writes the data member QByteArray QShader::
      #      SeparateToCombinedImageSamplerMapping::combinedSamplerName
      self.uglySide.call(
          'ritual_cute_shader_sampler_mapping_set_combined_sampler_name',
          self._valueOf(value),
      )

    @textureBinding.SET
    def _setTextureBinding(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShader::SeparateToCombinedImageSamplerMapping::textureBinding'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('textureBinding', value, int)
      #  writes the data member int
      #      QShader::SeparateToCombinedImageSamplerMapping::textureBinding
      self.uglySide.call(
          'ritual_cute_shader_sampler_mapping_set_texture_binding', value,
      )

    @samplerBinding.SET
    def _setSamplerBinding(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QShader::SeparateToCombinedImageSamplerMapping::samplerBinding'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('samplerBinding', value, int)
      #  writes the data member int
      #      QShader::SeparateToCombinedImageSamplerMapping::samplerBinding
      self.uglySide.call(
          'ritual_cute_shader_sampler_mapping_set_sampler_binding', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SeparateToCombinedImageSamplerMapping:
      """
      Gives a new SeparateToCombinedImageSamplerMapping made by C++'s copy
      constructor: a C++ object of its own, which Python owns, holding
      what this one holds.
      """
      return QShader.SeparateToCombinedImageSamplerMapping(self)

    def __deepcopy__(
        self,
        memo: dict,
    ) -> SeparateToCombinedImageSamplerMapping:
      """As '__copy__': C++ copies the struct whole."""
      return QShader.SeparateToCombinedImageSamplerMapping(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShader::SeparateToCombinedImageSamplerMapping::
      SeparateToCombinedImageSamplerMapping()', which is called at the
      first use: every data member as the docstring of the class says it.
      """
      #  QShader::SeparateToCombinedImageSamplerMapping::
      #      SeparateToCombinedImageSamplerMapping()
      self._noteCreation(
          QShader.SeparateToCombinedImageSamplerMapping,
          lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_sampler_mapping_new',
          ))

    @overload(THIS)
    def __init__(self, other: SeparateToCombinedImageSamplerMapping) -> None:
      """
      Calls Qt's 'QShader::SeparateToCombinedImageSamplerMapping::
      SeparateToCombinedImageSamplerMapping(const
      QShader::SeparateToCombinedImageSamplerMapping &other)' at once, as
      C++ does: Qt reads what it is handed as it is now.

      Parameters
      ----------

      other : SeparateToCombinedImageSamplerMapping
        Passed on as a value: Qt reads the C++ object, which stays
        Python's own.
      """
      #  QShader::SeparateToCombinedImageSamplerMapping::
      #      SeparateToCombinedImageSamplerMapping(const
      #      QShader::SeparateToCombinedImageSamplerMapping &other)
      self._noteCreation(
          QShader.SeparateToCombinedImageSamplerMapping,
          lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_sampler_mapping_copy',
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

  #  Qt's 'QList<QShader::SeparateToCombinedImageSamplerMapping>': the
  #  list of QShader::SeparateToCombinedImageSamplerMapping, which
  #  'QList[SeparateToCombinedImageSamplerMapping]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QShader::SeparateToCombinedImageSamplerMapping.
  QList.createSpecialization(
      SeparateToCombinedImageSamplerMapping, 'value',
      make='ritual_cute_shader_sampler_mapping_list_make',
      add='ritual_cute_shader_sampler_mapping_list_add',
      size='ritual_cute_shader_sampler_mapping_list_size',
      at='ritual_cute_shader_sampler_mapping_list_at',
      drop='ritual_cute_shader_sampler_mapping_list_drop',
  )

  class NativeShaderInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShader::NativeShaderInfo: what the translation
    of one form of a shader added to it that its source does not have, as
    the buffers a tessellation shader needs in Metal's language.
    'QShader.nativeShaderInfo' gives the one of a form.

    A struct of C++ with data members alone, which a program makes,
    'QShader.NativeShaderInfo()', and whose attributes it then sets. C++
    hands one around as a copy, so every C++ object behind a cute one is
    Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 2 in all, named here
    with what each holds in one just made: 'flags' (0),
    'extraBufferBindings' (a 'QMap[int, int]': empty); see the section
    'NAMESPACE'. It can be made from Python, in 2 ways; see '__init__'.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once.
      Anything but what the member holds is refused with 'TypeException',
      and never reaches C++.
    - 'extraBufferBindings' gives what stands for the member itself, not
      a copy: 'insert' on it changes this NativeShaderInfo. Writing it
      hands Qt a copy; a dict of Python is taken there. Its keys are
      numbers Qt's backends know and Qt's public API has no names for;
      at each is the binding of the buffer that was added.
    - Qt writes no '==' for the struct: two cute objects are equal where
      they are one object, as Python has it.
    - What a QShader gives is a copy: changing it changes nothing in the
      QShader until it is handed to 'QShader.setNativeShaderInfo'.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QShader::NativeShaderInfo'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_shader_native_info_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShader::NativeShaderInfo, each read and
    #  written by rituals of its own.
    flags = Field()
    extraBufferBindings = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @flags.GET
    def _getFlags(self) -> int:
      """
      Reads Qt's data member 'int QShader::NativeShaderInfo::flags'.
      """
      #  reads the data member int QShader::NativeShaderInfo::flags
      return self.uglySide.call('ritual_cute_shader_native_info_flags')

    @extraBufferBindings.GET
    def _getExtraBufferBindings(self) -> QMap[int, int]:
      """
      Reads Qt's data member 'QMap<int, int>
      QShader::NativeShaderInfo::extraBufferBindings' in place: what it
      gives stands for the member itself, and a change made through it
      changes this NativeShaderInfo. It keeps this object alive while it
      is held.
      """
      #  reads the data member QMap<int, int>
      #      QShader::NativeShaderInfo::extraBufferBindings
      address = self.uglySide.call(
          'ritual_cute_shader_native_info_extra_buffer_bindings')
      return QMap[int, int]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @flags.SET
    def _setFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'int QShader::NativeShaderInfo::flags'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('flags', value, int)
      #  writes the data member int QShader::NativeShaderInfo::flags
      self.uglySide.call(
          'ritual_cute_shader_native_info_set_flags', value,
      )

    @extraBufferBindings.SET
    def _setExtraBufferBindings(self, value: QMap[int, int]) -> None:
      """
      Writes Qt's data member 'QMap<int, int>
      QShader::NativeShaderInfo::extraBufferBindings'. A dict of Python
      is made a map of Qt first. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if isinstance(value, dict):
        value = QMap[int, int](value)
      if not isinstance(value, QMap[int, int]):
        raise TypeException('extraBufferBindings', value, QMap[int, int])
      #  writes the data member QMap<int, int>
      #      QShader::NativeShaderInfo::extraBufferBindings
      self.uglySide.call(
          'ritual_cute_shader_native_info_set_extra_buffer_bindings',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NativeShaderInfo:
      """
      Gives a new NativeShaderInfo made by C++'s copy constructor: a C++
      object of its own, which Python owns, holding what this one holds.
      """
      return QShader.NativeShaderInfo(self)

    def __deepcopy__(self, memo: dict) -> NativeShaderInfo:
      """As '__copy__': C++ copies a NativeShaderInfo whole."""
      return QShader.NativeShaderInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShader::NativeShaderInfo::NativeShaderInfo()', which is called at
      the first use: every data member as the docstring of the class says
      it.
      """
      #  QShader::NativeShaderInfo::NativeShaderInfo()
      self._noteCreation(
          QShader.NativeShaderInfo, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_native_info_new',
          ))

    @overload(THIS)
    def __init__(self, other: NativeShaderInfo) -> None:
      """
      Calls Qt's 'QShader::NativeShaderInfo::NativeShaderInfo(const
      QShader::NativeShaderInfo &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

      Parameters
      ----------

      other : NativeShaderInfo
        Passed on as a value: Qt reads the C++ object, which stays
        Python's own.
      """
      #  QShader::NativeShaderInfo::NativeShaderInfo(const
      #      QShader::NativeShaderInfo &other)
      self._noteCreation(
          QShader.NativeShaderInfo, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_shader_native_info_copy',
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
    self.uglySide.call(
        'ritual_cute_shader_set_stage', self._namedNumber('stage', stage))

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

  @overload(THIS)
  def swap(self, other: QShader) -> None:
    """
    Calls Qt's 'void QShader::swap(QShader &other)': the two exchange
    what they hold.

    Parameters
    ----------

    other : QShader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QShader::swap(QShader &other)
    self.uglySide.call('ritual_cute_shader_swap', self._valueOf(other))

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
        'ritual_cute_shader_serialized',
        self._namedNumber('version', version))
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

  @overload(QShaderKey)
  def nativeResourceBindingMap(
      self,
      key: QShaderKey,
  ) -> Dict[int, Tuple[int, int]]:
    """
    Calls Qt's 'NativeResourceBindingMap
    QShader::nativeResourceBindingMap(const QShaderKey &key) const': for
    the form 'key' names, at which binding of the backend each binding
    of the shader's source is. Qt's 'NativeResourceBindingMap' is a
    'QMap<int, std::pair<int, int>>', and a std::pair has no cute class,
    so a ritual written by hand gives the map as one list of numbers, of
    which Python makes a dict.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ object, which stays
      Python's own.

    Returns
    -------

    Dict[int, Tuple[int, int]]
      A dict of Python, Python's own: at each binding of the source a
      tuple of two numbers, the binding of the backend and, for a
      sampler that is a texture and a sampler there, the binding of that
      sampler; -1 says there is none. Empty where the QShader holds no
      map for 'key'.
    """
    #  QShader::NativeResourceBindingMap
    #      QShader::nativeResourceBindingMap(const QShaderKey &key) const
    address = self.uglySide.call(
        'ritual_cute_shader_native_resource_binding_map',
        self._valueOf(key))
    flat = list(QList[int]._cuteOwning(address))
    return {
        flat[place]: (flat[place + 1], flat[place + 2])
        for place in range(0, len(flat), 3)
    }

  @overload(QShaderKey, dict)
  def setResourceBindingMap(
      self,
      key: QShaderKey,
      map: Dict[int, Tuple[int, int]],
  ) -> None:
    """
    Calls Qt's 'void QShader::setResourceBindingMap(const QShaderKey
    &key, const NativeResourceBindingMap &map)': 'map' becomes the map
    of the form 'key' names, in the place of the one the QShader held
    for that key, if any. Written by hand as 'nativeResourceBindingMap'
    is: the dict goes to a ritual as one list of numbers.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: the QShader keeps a copy of the C++ object,
      which stays Python's own.

    map : Dict[int, Tuple[int, int]]
      A dict of Python, as 'nativeResourceBindingMap' gives one: at each
      binding of the source a tuple or list of two numbers. Qt keeps a
      map of its own made of it.

    Raises
    ------

    TypeError
      A key is no int, or a value is no tuple or list of two int; a bool
      is no int here. Nothing reaches C++ then, and the QShader stays as
      it was.

    OverflowError
      A number does not fit in an 'int' of C++. Nothing reaches C++
      then either.
    """
    flat = []
    for binding, pair in map.items():
      if not isinstance(pair, (tuple, list)) or len(pair) != 2:
        infoSpec = """Qt's 'QShader::setResourceBindingMap' takes a pair
        of numbers at each binding, a tuple or list of two: %r, at %r,
        is none."""
        raise TypeError(' '.join((infoSpec % (pair, binding)).split()))
      for number in (binding, *pair):
        if isinstance(number, bool) or not isinstance(number, int):
          infoSpec = """Qt's 'QShader::setResourceBindingMap' takes
          bindings as whole numbers, an int, not a '%s', at %r."""
          info = infoSpec % (type(number).__name__, binding)
          raise TypeError(' '.join(info.split()))
        flat.append(number)
    #  Held by a name until the ritual has run: a list made in the call
    #  would go, and take its C++ list with it, before Qt reads it.
    numbers = QList[int](flat)
    #  void QShader::setResourceBindingMap(const QShaderKey &key, const
    #      NativeResourceBindingMap &map)
    self.uglySide.call(
        'ritual_cute_shader_set_resource_binding_map',
        self._valueOf(key), self._valueOf(numbers))

  @overload(QShaderKey)
  def removeResourceBindingMap(self, key: QShaderKey) -> None:
    """
    Calls Qt's 'void QShader::removeResourceBindingMap(const QShaderKey
    &key)': the QShader no longer holds a map for the form 'key' names.
    Nothing happens where it held none.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ object, which stays
      Python's own.
    """
    #  void QShader::removeResourceBindingMap(const QShaderKey &key)
    self.uglySide.call(
        'ritual_cute_shader_remove_resource_binding_map',
        self._valueOf(key))

  @overload(QShaderKey)
  def separateToCombinedImageSamplerMappingList(
      self,
      key: QShaderKey,
  ) -> QList[SeparateToCombinedImageSamplerMapping]:
    """
    Calls Qt's 'SeparateToCombinedImageSamplerMappingList
    QShader::separateToCombinedImageSamplerMappingList(const QShaderKey
    &key) const': for the form 'key' names, in a language that has no
    separate textures and samplers, which texture and which sampler of
    the shader's source each sampler of that form stands for.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ object, which stays
      Python's own.

    Returns
    -------

    QList[SeparateToCombinedImageSamplerMapping]
      A new cute list around the copy Qt gave back. Python owns it. It
      is empty where the QShader holds no such list for 'key'.
    """
    #  QShader::SeparateToCombinedImageSamplerMappingList
    #      QShader::separateToCombinedImageSamplerMappingList(const
    #      QShaderKey &key) const
    address = self.uglySide.call(
        'ritual_cute_shader_separate_to_combined_list',
        self._valueOf(key))
    return QList[QShader.SeparateToCombinedImageSamplerMapping]._cuteOwning(
        address)

  @overload(QShaderKey, QList[SeparateToCombinedImageSamplerMapping])
  def setSeparateToCombinedImageSamplerMappingList(
      self,
      key: QShaderKey,
      list: QList[SeparateToCombinedImageSamplerMapping],
  ) -> None:
    """
    Calls Qt's 'void
    QShader::setSeparateToCombinedImageSamplerMappingList(const
    QShaderKey &key, const SeparateToCombinedImageSamplerMappingList
    &list)': 'list' becomes the list of the form 'key' names, in the
    place of the one the QShader held for that key, if any.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: the QShader keeps a copy of the C++ object,
      which stays Python's own.

    list : QList[SeparateToCombinedImageSamplerMapping]
      Passed on as a list of Qt: the QShader keeps a copy of the C++
      list, which stays Python's own. A list or tuple of Python is made
      into one first, and refused when an element does not fit.
    """
    #  void QShader::setSeparateToCombinedImageSamplerMappingList(const
    #      QShaderKey &key, const
    #      SeparateToCombinedImageSamplerMappingList &list)
    self.uglySide.call(
        'ritual_cute_shader_set_separate_to_combined_list',
        self._valueOf(key), self._valueOf(list))

  @overload(QShaderKey)
  def removeSeparateToCombinedImageSamplerMappingList(
      self,
      key: QShaderKey,
  ) -> None:
    """
    Calls Qt's 'void
    QShader::removeSeparateToCombinedImageSamplerMappingList(const
    QShaderKey &key)': the QShader no longer holds such a list for the
    form 'key' names. Nothing happens where it held none.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ object, which stays
      Python's own.
    """
    #  void QShader::removeSeparateToCombinedImageSamplerMappingList(const
    #      QShaderKey &key)
    self.uglySide.call(
        'ritual_cute_shader_remove_separate_to_combined_list',
        self._valueOf(key))

  @overload(QShaderKey)
  def nativeShaderInfo(self, key: QShaderKey) -> NativeShaderInfo:
    """
    Calls Qt's 'NativeShaderInfo QShader::nativeShaderInfo(const
    QShaderKey &key) const': what the translation of the form 'key'
    names added to it that the shader's source does not have.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ object, which stays
      Python's own.

    Returns
    -------

    NativeShaderInfo
      A new cute NativeShaderInfo around the copy Qt gave back, which
      Python owns. It is as one just made where the QShader holds none
      for 'key'.
    """
    #  QShader::NativeShaderInfo QShader::nativeShaderInfo(const QShaderKey
    #      &key) const
    address = self.uglySide.call(
        'ritual_cute_shader_native_shader_info', self._valueOf(key))
    return QShader.NativeShaderInfo._cuteOwning(address)

  @overload(QShaderKey, NativeShaderInfo)
  def setNativeShaderInfo(
      self,
      key: QShaderKey,
      info: NativeShaderInfo,
  ) -> None:
    """
    Calls Qt's 'void QShader::setNativeShaderInfo(const QShaderKey &key,
    const NativeShaderInfo &info)': 'info' becomes the one of the form
    'key' names, in the place of the one the QShader held for that key,
    if any.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: the QShader keeps a copy of the C++ object,
      which stays Python's own.

    info : NativeShaderInfo
      Passed on as a value: the QShader keeps a copy of the C++ object,
      which stays Python's own.
    """
    #  void QShader::setNativeShaderInfo(const QShaderKey &key, const
    #      NativeShaderInfo &info)
    self.uglySide.call(
        'ritual_cute_shader_set_native_shader_info',
        self._valueOf(key), self._valueOf(info))

  @overload(QShaderKey)
  def removeNativeShaderInfo(self, key: QShaderKey) -> None:
    """
    Calls Qt's 'void QShader::removeNativeShaderInfo(const QShaderKey
    &key)': the QShader no longer holds a NativeShaderInfo for the form
    'key' names. Nothing happens where it held none.

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ object, which stays
      Python's own.
    """
    #  void QShader::removeNativeShaderInfo(const QShaderKey &key)
    self.uglySide.call(
        'ritual_cute_shader_remove_native_shader_info',
        self._valueOf(key))
