"""
QShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qshader.h, Qt 6.12.0. Changes made here are lost,
#  save 'nativeResourceBindingMap',
#  'separateToCombinedImageSamplerMappingList', 'setResourceBindingMap',
#  'setSeparateToCombinedImageSamplerMappingList', written by hand on
#  2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Mapping, Never, Optional, Sequence, Tuple

  from ..QtCore import QByteArray, QDebug
  from . import QShaderCode, QShaderDescription, QShaderKey
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDebug = WAIT['QDebug']
  QShaderCode = WAIT['QShaderCode']
  QShaderDescription = WAIT['QShaderDescription']
  QShaderKey = WAIT['QShaderKey']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QShader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShader: a plain Python object standing in front of
  one C++ QShader.

  C++ hands a QShader around as a copy, so every C++ QShader behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QShader that has a ritual and that Python can call
  so far, 24 names in all: 'swap', 'detach', 'isValid', 'stage', 'setStage',
  'description', 'setDescription', 'availableShaders', 'shader', 'setShader',
  'removeShader', 'serialized', 'fromSerialized',
  'nativeResourceBindingMap', 'setResourceBindingMap',
  'removeResourceBindingMap', 'separateToCombinedImageSamplerMappingList',
  'setSeparateToCombinedImageSamplerMappingList',
  'removeSeparateToCombinedImageSamplerMappingList', 'nativeShaderInfo',
  'setNativeShaderInfo', 'removeNativeShaderInfo', '__eq__', '__rlshift__'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QShader that Python can read are attributes, 1 in all: 'd'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QShader &QShader::operator=(const QShader &other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QShader::QShader(QShader &&other)': takes a type Python has no way
    to hand over yet.
  - Qt's 'QShader &QShader::operator=(QShader &&other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QShader::~QShader()': the destructor: Python removes its C++
    QShader by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QShader is created at the first use, not by 'QShader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QShader back gives a copy the ritual made for Python,
    in a new cute QShader.
  - 'nativeResourceBindingMap' gives a dict of Python of tuples, each
    binding point with its two native ones, and 'setResourceBindingMap'
    takes any mapping of such: Qt's NativeResourceBindingMap is a QMap of
    std::pair, which no cute QMap holds.
  - 'separateToCombinedImageSamplerMappingList' gives a cute
    'QList[QShader.SeparateToCombinedImageSamplerMapping]', which is Qt's
    SeparateToCombinedImageSamplerMappingList.
  """

  #  The enums Qt writes inside QShader, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class SerializedFormatVersion(CuteNum, scoped=True):
    """
    The enum 'QShader::SerializedFormatVersion' of Qt, with the 3 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Latest = Kee[int](0)
    Qt_6_5 = Kee[int](1)
    Qt_6_4 = Kee[int](2)

  class Source(CuteNum):
    """The enum 'QShader::Source' of Qt, with the 8 names Qt gives in it."""

    SpirvShader = Kee[int](0)
    GlslShader = Kee[int](1)
    HlslShader = Kee[int](2)
    DxbcShader = Kee[int](3)
    MslShader = Kee[int](4)
    DxilShader = Kee[int](5)
    MetalLibShader = Kee[int](6)
    WgslShader = Kee[int](7)

  class Stage(CuteNum):
    """The enum 'QShader::Stage' of Qt, with the 6 names Qt gives in it."""

    VertexStage = Kee[int](0)
    TessellationControlStage = Kee[int](1)
    TessellationEvaluationStage = Kee[int](2)
    GeometryStage = Kee[int](3)
    FragmentStage = Kee[int](4)
    ComputeStage = Kee[int](5)

  class Variant(CuteNum):
    """The enum 'QShader::Variant' of Qt, with the 6 names Qt gives in it."""

    StandardShader = Kee[int](0)
    BatchableVertexShader = Kee[int](1)
    UInt16IndexedVertexAsComputeShader = Kee[int](2)
    UInt32IndexedVertexAsComputeShader = Kee[int](3)
    NonIndexedVertexAsComputeShader = Kee[int](4)
    HdrCapableFragmentShader = Kee[int](5)

  #  Qt's 'QList<QShader::Variant>': the list of QShader::Variant, which
  #  'QList[Variant]' gives. It is made here, so that there is one as soon as
  #  there can be a QShader::Variant.
  QList.createSpecialization(
      Variant, 'enum',
      make='ritual_list_make_QShader__Variant',
      add='ritual_list_add_QShader__Variant',
      size='ritual_list_size_QShader__Variant',
      at='ritual_list_at_QShader__Variant',
      drop='ritual_list_drop_QShader__Variant',
  )

  #  The classes Qt writes inside QShader, each a class in here as in C++.

  class NativeShaderInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShader::NativeShaderInfo: a plain Python object
    standing in front of one C++ QShader::NativeShaderInfo.

    C++ hands a QShader::NativeShaderInfo around as a copy, so every C++
    QShader::NativeShaderInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QShader::NativeShaderInfo yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QShader::NativeShaderInfo that Python can read are attributes, 1 in all:
    'flags'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QShader::NativeShaderInfo::~NativeShaderInfo()': the destructor:
      Python removes its C++ QShader::NativeShaderInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QShader::NativeShaderInfo is created at the first use, not by
      'QShader::NativeShaderInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QShader::NativeShaderInfo back gives a copy the
      ritual made for Python, in a new cute QShader::NativeShaderInfo.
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

    #  Qt's '~QShader::NativeShaderInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QShader::NativeShaderInfo behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN7QShader16NativeShaderInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QShader::NativeShaderInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    flags = Field()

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
      return self.uglySide.call(
          'ritual_get_7QShader16NativeShaderInfo5flags',
      )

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
          'ritual_set_7QShader16NativeShaderInfo5flags', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NativeShaderInfo:
      """
      Gives a new QShader::NativeShaderInfo made by Qt's copy constructor: a
      C++ QShader::NativeShaderInfo of its own, which Python owns, holding
      what this one holds.
      """
      return QShader.NativeShaderInfo(self)

    def __deepcopy__(self, memo: dict) -> NativeShaderInfo:
      """As '__copy__': C++ copies a QShader::NativeShaderInfo whole."""
      return QShader.NativeShaderInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShader::NativeShaderInfo::NativeShaderInfo()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshader-nativeshaderinfo.html#NativeShaderInfo
      """
      #  QShader::NativeShaderInfo::NativeShaderInfo()
      self._noteCreation(QShader.NativeShaderInfo, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN7QShader16NativeShaderInfoC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QShader.NativeShaderInfo) -> None:
      """
      Notes what was given, for Qt's
      'QShader::NativeShaderInfo::NativeShaderInfo(const
      QShader::NativeShaderInfo &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshader-nativeshaderinfo.html#NativeShaderInfo

      Parameters
      ----------

      other : QShader.NativeShaderInfo
        Passed on as a value: Qt reads the C++ QShader::NativeShaderInfo,
        which stays Python's own.
      """
      #  QShader::NativeShaderInfo::NativeShaderInfo(const
      #      QShader::NativeShaderInfo &other)
      self._noteCreation(QShader.NativeShaderInfo, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN7QShader16NativeShaderInfoC1ERKS0_',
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

  class SeparateToCombinedImageSamplerMapping(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QShader::SeparateToCombinedImageSamplerMapping: a
    plain Python object standing in front of one C++
    QShader::SeparateToCombinedImageSamplerMapping.

    C++ hands a QShader::SeparateToCombinedImageSamplerMapping around as a
    copy, so every C++ QShader::SeparateToCombinedImageSamplerMapping behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QShader::SeparateToCombinedImageSamplerMapping yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QShader::SeparateToCombinedImageSamplerMapping that Python can
    read are attributes, 3 in all: 'combinedSamplerName', 'textureBinding',
    'samplerBinding'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QShader::SeparateToCombinedImageSamplerMapping::
      ~SeparateToCombinedImageSamplerMapping()': the destructor: Python
      removes its C++ QShader::SeparateToCombinedImageSamplerMapping by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QShader::SeparateToCombinedImageSamplerMapping is created at
      the first use, not by
      'QShader::SeparateToCombinedImageSamplerMapping(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QShader::SeparateToCombinedImageSamplerMapping back
      gives a copy the ritual made for Python, in a new cute
      QShader::SeparateToCombinedImageSamplerMapping.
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

    #  Qt's '~QShader::SeparateToCombinedImageSamplerMapping()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QShader::SeparateToCombinedImageSamplerMapping behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN7QShader37SeparateToCombinedImageSamplerMappingD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QShader::SeparateToCombinedImageSamplerMapping, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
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
      QShader::SeparateToCombinedImageSamplerMapping::combinedSamplerName' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QShader::SeparateToCombinedImageSamplerMapping.
      It keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QShader::SeparateToCombinedImageSamplerMapping::
      #      combinedSamplerName
      address = self.uglySide.call(
          'ritual_get_7QShader37SeparateToCombinedImageSamplerMapping19comb'
          'inedSamplerName',
      )
      from ..QtCore import QByteArray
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
          'ritual_get_7QShader37SeparateToCombinedImageSamplerMapping14text'
          'ureBinding',
      )

    @samplerBinding.GET
    def _getSamplerBinding(self) -> int:
      """
      Reads Qt's data member 'int
      QShader::SeparateToCombinedImageSamplerMapping::samplerBinding'.
      """
      #  reads the data member int
      #      QShader::SeparateToCombinedImageSamplerMapping::samplerBinding
      return self.uglySide.call(
          'ritual_get_7QShader37SeparateToCombinedImageSamplerMapping14samp'
          'lerBinding',
      )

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
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('combinedSamplerName', value, QByteArray)
      #  writes the data member QByteArray
      #      QShader::SeparateToCombinedImageSamplerMapping::
      #      combinedSamplerName
      self.uglySide.call(
          'ritual_set_7QShader37SeparateToCombinedImageSamplerMapping19comb'
          'inedSamplerName',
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
          'ritual_set_7QShader37SeparateToCombinedImageSamplerMapping14text'
          'ureBinding',
          value,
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
          'ritual_set_7QShader37SeparateToCombinedImageSamplerMapping14samp'
          'lerBinding',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SeparateToCombinedImageSamplerMapping:
      """
      Gives a new QShader::SeparateToCombinedImageSamplerMapping made by Qt's
      copy constructor: a C++ QShader::SeparateToCombinedImageSamplerMapping
      of its own, which Python owns, holding what this one holds.
      """
      return QShader.SeparateToCombinedImageSamplerMapping(self)

    def __deepcopy__(self, memo: dict) -> SeparateToCombinedImageSamplerMapping:
      """As '__copy__': C++ copies a QShader::SeparateToCombinedImageSamplerMapping whole."""
      return QShader.SeparateToCombinedImageSamplerMapping(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QShader::SeparateToCombinedImageSamplerMapping::
      SeparateToCombinedImageSamplerMapping()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshader-separatetocombinedimagesamplermapping.html
      """
      #  QShader::SeparateToCombinedImageSamplerMapping::
      #      SeparateToCombinedImageSamplerMapping()
      self._noteCreation(
          QShader.SeparateToCombinedImageSamplerMapping,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN7QShader37SeparateToCombinedImageSamplerMappingC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QShader.SeparateToCombinedImageSamplerMapping,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QShader::SeparateToCombinedImageSamplerMapping::
      SeparateToCombinedImageSamplerMapping(const
      QShader::SeparateToCombinedImageSamplerMapping &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qshader-separatetocombinedimagesamplermapping.html

      Parameters
      ----------

      other : QShader.SeparateToCombinedImageSamplerMapping
        Passed on as a value: Qt reads the C++
        QShader::SeparateToCombinedImageSamplerMapping, which stays Python's
        own.
      """
      #  QShader::SeparateToCombinedImageSamplerMapping::
      #      SeparateToCombinedImageSamplerMapping(const
      #      QShader::SeparateToCombinedImageSamplerMapping &other)
      self._noteCreation(
          QShader.SeparateToCombinedImageSamplerMapping,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN7QShader37SeparateToCombinedImageSamplerMappingC1ER'
              'KS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArray)
  def fromSerialized(data: QByteArray) -> QShader:
    """
    Calls Qt's 'QShader QShader::fromSerialized(const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#fromSerialized

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QShader
      A new cute QShader around the copy Qt gave back. Python owns it.
    """
    #  QShader QShader::fromSerialized(const QByteArray &data)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN7QShader14fromSerializedERK10QByteArray',
        CuteMixin._valueOf(data),
    )
    return QShader._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShader'

  #  Qt's '~QShader()'. Naming it makes this a value class: Python owns every
  #  C++ QShader behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QShaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QShader, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QShaderPrivate]:
    """
    Reads Qt's data member 'QShaderPrivate * QShader::d'.
    """
    #  reads the data member QShaderPrivate * QShader::d
    address = self.uglySide.call('ritual_get_7QShader1d')
    from . import QShaderPrivate
    return QShaderPrivate._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QShader::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#isValid
    """
    #  bool QShader::isValid() const
    return self.uglySide.call('ritual_ZNK7QShader7isValidEv')

  def stage(self) -> Stage:
    """
    Calls Qt's 'Stage QShader::stage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#stage

    Returns
    -------

    Stage
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Stage(number)' gives.
    """
    #  Stage QShader::stage() const
    return QShader.Stage(self.uglySide.call('ritual_ZNK7QShader5stageEv'))

  def description(self) -> QShaderDescription:
    """
    Calls Qt's 'QShaderDescription QShader::description() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#description

    Returns
    -------

    QShaderDescription
      A new cute QShaderDescription around the copy Qt gave back. Python owns
      it.
    """
    #  QShaderDescription QShader::description() const
    address = self.uglySide.call('ritual_ZNK7QShader11descriptionEv')
    from . import QShaderDescription
    return QShaderDescription._cuteOwning(address)

  def availableShaders(self) -> QList[QShaderKey]:
    """
    Calls Qt's 'QList<QShaderKey> QShader::availableShaders() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#availableShaders

    Returns
    -------

    QList[QShaderKey]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QShaderKey> QShader::availableShaders() const
    address = self.uglySide.call('ritual_ZNK7QShader16availableShadersEv')
    from . import QShaderKey
    return QList[QShaderKey]._cuteOwning(address)

  @overload(QShaderKey)
  def shader(self, key: QShaderKey) -> QShaderCode:
    """
    Calls Qt's 'QShaderCode QShader::shader(const QShaderKey &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#shader

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.

    Returns
    -------

    QShaderCode
      A new cute QShaderCode around the copy Qt gave back. Python owns it.
    """
    #  QShaderCode QShader::shader(const QShaderKey &key) const
    address = self.uglySide.call(
        'ritual_ZNK7QShader6shaderERK10QShaderKey', self._valueOf(key),
    )
    from . import QShaderCode
    return QShaderCode._cuteOwning(address)

  @overload()
  @overload(SerializedFormatVersion)
  def serialized(
      self,
      version: SerializedFormatVersion = SerializedFormatVersion.Latest,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QShader::serialized(SerializedFormatVersion
    version) const'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#serialized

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
        'ritual_ZNK7QShader10serializedENS_23SerializedFormatVersionE',
        version.value,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QShaderKey)
  def nativeShaderInfo(self, key: QShaderKey) -> NativeShaderInfo:
    """
    Calls Qt's 'NativeShaderInfo QShader::nativeShaderInfo(const QShaderKey
    &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#nativeShaderInfo

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.

    Returns
    -------

    NativeShaderInfo
      A new cute QShader::NativeShaderInfo around the copy Qt gave back.
      Python owns it.
    """
    #  NativeShaderInfo QShader::nativeShaderInfo(const QShaderKey &key)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK7QShader16nativeShaderInfoERK10QShaderKey',
        self._valueOf(key),
    )
    return QShader.NativeShaderInfo._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QShaderPrivate) -> None:
    """
    Writes Qt's data member 'QShaderPrivate * QShader::d'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QShaderPrivate
    if not isinstance(value, (QShaderPrivate, NoneType)):
      raise TypeException('d', value, QShaderPrivate, NoneType)
    #  writes the data member QShaderPrivate * QShader::d
    self.uglySide.call('ritual_set_7QShader1d', self._addressOf(value))

  @overload(Stage)
  def setStage(self, stage: Stage) -> None:
    """
    Calls Qt's 'void QShader::setStage(Stage stage)'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#setStage

    Parameters
    ----------

    stage : Stage
      Passed on as its number.
    """
    #  void QShader::setStage(Stage stage)
    self.uglySide.call('ritual_ZN7QShader8setStageENS_5StageE', stage.value)

  @overload(QShaderDescription)
  def setDescription(self, desc: QShaderDescription) -> None:
    """
    Calls Qt's 'void QShader::setDescription(const QShaderDescription
    &desc)'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#setDescription

    Parameters
    ----------

    desc : QShaderDescription
      Passed on as a value: Qt reads the C++ QShaderDescription, which stays
      Python's own.
    """
    #  void QShader::setDescription(const QShaderDescription &desc)
    self.uglySide.call(
        'ritual_ZN7QShader14setDescriptionERK18QShaderDescription',
        self._valueOf(desc),
    )

  @overload(QShaderKey, QShaderCode)
  def setShader(self, key: QShaderKey, shader: QShaderCode) -> None:
    """
    Calls Qt's 'void QShader::setShader(const QShaderKey &key, const
    QShaderCode &shader)'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#setShader

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.

    shader : QShaderCode
      Passed on as a value: Qt reads the C++ QShaderCode, which stays
      Python's own.
    """
    #  void QShader::setShader(const QShaderKey &key, const QShaderCode
    #      &shader)
    self.uglySide.call(
        'ritual_ZN7QShader9setShaderERK10QShaderKeyRK11QShaderCode',
        self._valueOf(key), self._valueOf(shader),
    )

  @overload(QShaderKey, NativeShaderInfo)
  def setNativeShaderInfo(
      self,
      key: QShaderKey,
      info: NativeShaderInfo,
  ) -> None:
    """
    Calls Qt's 'void QShader::setNativeShaderInfo(const QShaderKey &key,
    const NativeShaderInfo &info)'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#setNativeShaderInfo

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.

    info : NativeShaderInfo
      Passed on as a value: Qt reads the C++ QShader::NativeShaderInfo, which
      stays Python's own.
    """
    #  void QShader::setNativeShaderInfo(const QShaderKey &key, const
    #      NativeShaderInfo &info)
    self.uglySide.call(
        'ritual_ZN7QShader19setNativeShaderInfoERK10QShaderKeyRKNS_16Native'
        'ShaderInfoE',
        self._valueOf(key), self._valueOf(info),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShader:
    """
    Gives a new QShader made by Qt's copy constructor: a C++ QShader of its
    own, which Python owns, holding what this one holds.
    """
    return QShader(self)

  def __deepcopy__(self, memo: dict) -> QShader:
    """As '__copy__': C++ copies a QShader whole."""
    return QShader(self)

  @overload(THIS)
  def __eq__(self, a1: QShader) -> bool:
    """
    Calls Qt's 'bool operator==(const QShader &a0, const QShader &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#operator==

    Parameters
    ----------

    a1 : QShader
      Passed on as a value: Qt reads the C++ QShader, which stays Python's
      own.
    """
    #  bool operator==(const QShader &a0, const QShader &a1)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK7QShaderS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, a0: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug a0, const QShader &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#operator<<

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
    #  QDebug operator<<(QDebug a0, const QShader &a1)
    address = Rituals.callFrom(
        'QtGui', 'ritual_Zls6QDebugRK7QShader',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QShader::QShader()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#QShader
    """
    #  QShader::QShader()
    self._noteCreation(QShader, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QShaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QShader) -> None:
    """
    Notes what was given, for Qt's 'QShader::QShader(const QShader &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#QShader

    Parameters
    ----------

    other : QShader
      Passed on as a value: Qt reads the C++ QShader, which stays Python's
      own.
    """
    #  QShader::QShader(const QShader &other)
    self._noteCreation(QShader, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QShaderC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QShader) -> None:
    """
    Calls Qt's 'void QShader::swap(QShader &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#swap

    Parameters
    ----------

    other : QShader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QShader::swap(QShader &other)
    self.uglySide.call('ritual_ZN7QShader4swapERS_', self._addressOf(other))

  def detach(self) -> None:
    """
    Calls Qt's 'void QShader::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#detach
    """
    #  void QShader::detach()
    self.uglySide.call('ritual_ZN7QShader6detachEv')

  @overload(QShaderKey)
  def removeShader(self, key: QShaderKey) -> None:
    """
    Calls Qt's 'void QShader::removeShader(const QShaderKey &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qshader.html#removeShader

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.
    """
    #  void QShader::removeShader(const QShaderKey &key)
    self.uglySide.call(
        'ritual_ZN7QShader12removeShaderERK10QShaderKey', self._valueOf(key),
    )

  @overload(QShaderKey)
  def removeResourceBindingMap(self, key: QShaderKey) -> None:
    """
    Calls Qt's 'void QShader::removeResourceBindingMap(const QShaderKey
    &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshader.html#removeResourceBindingMap

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.
    """
    #  void QShader::removeResourceBindingMap(const QShaderKey &key)
    self.uglySide.call(
        'ritual_ZN7QShader24removeResourceBindingMapERK10QShaderKey',
        self._valueOf(key),
    )

  @overload(QShaderKey)
  def removeSeparateToCombinedImageSamplerMappingList(
      self,
      key: QShaderKey,
  ) -> None:
    """
    Calls Qt's 'void
    QShader::removeSeparateToCombinedImageSamplerMappingList(const QShaderKey
    &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshader.html

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.
    """
    #  void QShader::removeSeparateToCombinedImageSamplerMappingList(const
    #      QShaderKey &key)
    self.uglySide.call(
        'ritual_ZN7QShader47removeSeparateToCombinedImageSamplerMappingList'
        'ERK10QShaderKey',
        self._valueOf(key),
    )

  @overload(QShaderKey)
  def removeNativeShaderInfo(self, key: QShaderKey) -> None:
    """
    Calls Qt's 'void QShader::removeNativeShaderInfo(const QShaderKey &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshader.html#removeNativeShaderInfo

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.
    """
    #  void QShader::removeNativeShaderInfo(const QShaderKey &key)
    self.uglySide.call(
        'ritual_ZN7QShader22removeNativeShaderInfoERK10QShaderKey',
        self._valueOf(key),
    )

  @overload(QShaderKey)
  def nativeResourceBindingMap(
      self,
      key: QShaderKey,
  ) -> Dict[int, Tuple[int, int]]:
    """
    Calls Qt's 'NativeResourceBindingMap QShader::nativeResourceBindingMap(
    const QShaderKey &key) const': for each binding point of the shader,
    the native binding point, or for a combined image sampler the native
    binding points of its texture and of its sampler, -1 where there is
    none. Written by hand: Qt's NativeResourceBindingMap is a QMap<int,
    std::pair<int, int>>, and no cute QMap holds a std::pair, so a ritual
    written by hand lays it out flat in a QList<int>, three numbers for
    each key, of which the dict is made here.

    Qt's own words:
    https://doc.qt.io/qt-6/qshader.html#nativeResourceBindingMap

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.

    Returns
    -------

    Dict[int, Tuple[int, int]]
      A dict of Python, each binding point, an int, with a tuple of its
      two native binding points, in Qt's order, the lowest first; empty
      where the shader has no map for the key. Changing it changes
      nothing in the shader.
    """
    from ..QtCore import QList
    #  NativeResourceBindingMap QShader::nativeResourceBindingMap(const
    #      QShaderKey &key) const
    address = self.uglySide.call(
        'ritual_cute_shader_native_resource_binding_map',
        self._valueOf(key),
    )
    flat = [*QList[int]._cuteOwning(address)]
    return {
        flat[at]: (flat[at + 1], flat[at + 2])
        for at in range(0, len(flat), 3)
    }

  @overload(QShaderKey)
  def separateToCombinedImageSamplerMappingList(
      self,
      key: QShaderKey,
  ) -> QList[SeparateToCombinedImageSamplerMapping]:
    """
    Calls Qt's 'SeparateToCombinedImageSamplerMappingList
    QShader::separateToCombinedImageSamplerMappingList(const QShaderKey &key)
    const'. Written by hand: the cute list
    'QList[QShader.SeparateToCombinedImageSamplerMapping]' is Qt's
    SeparateToCombinedImageSamplerMappingList, whose rituals are written by
    hand in the ritual file of QShader.

    Qt's own words:
    https://doc.qt.io/qt-6/qshader.html

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.

    Returns
    -------

    QList[QShader.SeparateToCombinedImageSamplerMapping]
      A new cute list around the copy Qt gave back. Python owns it, and
      each element read from it is a new copy.
    """
    #  The cute list, completed here with its rituals written by hand
    #  (ListExpert writes none for a class Qt writes inside another), as
    #  the end of this file does, so that it is complete also where the
    #  next class run has left that line out. Not in a helper of a name of
    #  its own: the class run would put that into the first class inside
    #  QShader.
    tag = 'SeparateToCombinedImageSamplerMapping'
    kind = QList.createSpecialization(
        QShader.SeparateToCombinedImageSamplerMapping, 'value',
        make='ritual_cute_list_make_%s' % tag,
        add='ritual_cute_list_add_%s' % tag,
        size='ritual_cute_list_size_%s' % tag,
        at='ritual_cute_list_at_%s' % tag,
        drop='ritual_drop_QShader__QShader_%sList' % tag,
    )
    #  SeparateToCombinedImageSamplerMappingList
    #      QShader::separateToCombinedImageSamplerMappingList(const
    #      QShaderKey &key) const
    address = self.uglySide.call(
        'ritual_ZNK7QShader41separateToCombinedImageSamplerMappingListERK10Q'
        'ShaderKey',
        self._valueOf(key),
    )
    return kind._cuteOwning(address)

  def setResourceBindingMap(
      self,
      key: QShaderKey,
      map: Mapping[int, Sequence[int]],
  ) -> None:
    """
    Calls Qt's 'void QShader::setResourceBindingMap(const QShaderKey &key,
    const NativeResourceBindingMap &map)':
    'shader.setResourceBindingMap(key, {0: (0, -1), 1: (2, 3)})'. Written
    by hand: Qt's NativeResourceBindingMap is a QMap<int, std::pair<int,
    int>>, and no cute QMap holds a std::pair, so the map goes to a ritual
    written by hand laid out flat in a QList<int>, three numbers for each
    key, of which it makes Qt's map.

    Qt's own words:
    https://doc.qt.io/qt-6/qshader.html#setResourceBindingMap

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.

    map : Mapping[int, Sequence[int]]
      The map: a dict, or any other mapping, of each binding point, an
      int, to a sequence of two int, as a tuple or a list: the native
      binding point, and the second one of a combined image sampler, -1
      where there is none.

    Raises
    ------

    TypeException
      'key' is no QShaderKey, or 'map' is no mapping.

    TypeError
      A key is no int, or a value is no sequence of two int (a bool is no
      int here).

    OverflowError
      A number does not fit in Qt's 'int'.

    Nothing reaches C++ when one of these is raised, and the shader keeps
    its map.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from collections.abc import Mapping as MappingType
    from collections.abc import Sequence as SequenceType
    from ..QtCore import QList
    from . import QShaderKey
    if not isinstance(key, QShaderKey):
      raise TypeException('key', key, QShaderKey)
    if not isinstance(map, MappingType):
      raise TypeException('map', map, dict)
    flat = []
    for binding, pair in map.items():
      if isinstance(pair, (str, bytes, bytearray)) or not isinstance(
          pair, SequenceType) or len(pair) != 2:
        infoSpec = """Qt's 'QShader::setResourceBindingMap' takes for each
        binding point a pair of two native binding points: %r, at %r, is
        none."""
        info = infoSpec % (pair, binding)
        raise TypeError(' '.join(info.split()))
      for number in (binding, *pair):
        if isinstance(number, bool) or not isinstance(number, int):
          infoSpec = """Qt's 'QShader::setResourceBindingMap' takes its
          binding points as int, not a '%s' (%r)."""
          info = infoSpec % (type(number).__name__, number)
          raise TypeError(' '.join(info.split()))
        if not -2 ** 31 <= number < 2 ** 31:
          infoSpec = """Qt's 'QShader::setResourceBindingMap' takes its
          binding points as Qt's 'int', which does not hold %d."""
          raise OverflowError(' '.join((infoSpec % number).split()))
        flat.append(number)
    #  Held by a name until the ritual has run: a list made in the call
    #  would go, and take its C++ list with it, before Qt reads it.
    flatList = QList[int](flat)
    #  void QShader::setResourceBindingMap(const QShaderKey &key, const
    #      NativeResourceBindingMap &map)
    self.uglySide.call(
        'ritual_cute_shader_set_resource_binding_map',
        self._valueOf(key), self._valueOf(flatList),
    )

  def setSeparateToCombinedImageSamplerMappingList(
      self,
      key: QShaderKey,
      list: QList[SeparateToCombinedImageSamplerMapping],
  ) -> None:
    """
    Calls Qt's 'void QShader::setSeparateToCombinedImageSamplerMappingList(
    const QShaderKey &key, const SeparateToCombinedImageSamplerMappingList
    &list)'. Written by hand: the cute list
    'QList[QShader.SeparateToCombinedImageSamplerMapping]' is Qt's
    SeparateToCombinedImageSamplerMappingList, whose rituals are written by
    hand in the ritual file of QShader.

    Qt's own words:
    https://doc.qt.io/qt-6/qshader.html

    Parameters
    ----------

    key : QShaderKey
      Passed on as a value: Qt reads the C++ QShaderKey, which stays Python's
      own.

    list : QList[QShader.SeparateToCombinedImageSamplerMapping]
      Passed on as a value: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python of
      QShader.SeparateToCombinedImageSamplerMapping is taken as well: the
      cute list is made of it.

    Raises
    ------

    TypeException
      'key' is no QShaderKey, or 'list' is no such list, nor a list or
      tuple whose every element is a
      QShader.SeparateToCombinedImageSamplerMapping. Nothing reaches C++
      then.
    """
    from . import QShaderKey
    if not isinstance(key, QShaderKey):
      raise TypeException('key', key, QShaderKey)
    #  The cute list, completed here as in
    #  'separateToCombinedImageSamplerMappingList', which says why.
    tag = 'SeparateToCombinedImageSamplerMapping'
    kind = QList.createSpecialization(
        QShader.SeparateToCombinedImageSamplerMapping, 'value',
        make='ritual_cute_list_make_%s' % tag,
        add='ritual_cute_list_add_%s' % tag,
        size='ritual_cute_list_size_%s' % tag,
        at='ritual_cute_list_at_%s' % tag,
        drop='ritual_drop_QShader__QShader_%sList' % tag,
    )
    mappings = list
    if not isinstance(mappings, kind):
      mappings = kind.__cast_as__(mappings)
    if mappings is NotImplemented:
      raise TypeException('list', list, kind)
    #  void QShader::setSeparateToCombinedImageSamplerMappingList(const
    #      QShaderKey &key, const SeparateToCombinedImageSamplerMappingList
    #      &list)
    self.uglySide.call(
        'ritual_ZN7QShader44setSeparateToCombinedImageSamplerMappingListERK1'
        '0QShaderKeyRK5QListINS_37SeparateToCombinedImageSamplerMappingEE',
        self._valueOf(key), self._valueOf(mappings),
    )


#  Qt's 'QHash<QShader::Stage, QString>', which 'QHash[QShader.Stage, str]'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
QHash.createSpecialization(
    QShader.Stage, str, 'text',
    keyCrossing='enum',
    make='ritual_map_make_QHash_QShader__Stage_QString',
    put='ritual_map_put_QHash_QShader__Stage_QString',
    size='ritual_map_size_QHash_QShader__Stage_QString',
    key='ritual_map_key_QHash_QShader__Stage_QString',
    value='ritual_map_value_QHash_QShader__Stage_QString',
    has='ritual_map_has_QHash_QShader__Stage_QString',
    get='ritual_map_get_QHash_QShader__Stage_QString',
    drop='ritual_map_drop_QHash_QShader__Stage_QString',
)

#  Qt's 'SeparateToCombinedImageSamplerMappingList', the list of
#  QShader::SeparateToCombinedImageSamplerMapping, which
#  'QList[QShader.SeparateToCombinedImageSamplerMapping]' gives. It is
#  completed here, by hand on 2026-12-07, so that there is one as soon as
#  there can be a QShader::SeparateToCombinedImageSamplerMapping. Its
#  rituals are written by hand in the ritual file of QShader.
QList.createSpecialization(
    QShader.SeparateToCombinedImageSamplerMapping, 'value',
    make='ritual_cute_list_make_SeparateToCombinedImageSamplerMapping',
    add='ritual_cute_list_add_SeparateToCombinedImageSamplerMapping',
    size='ritual_cute_list_size_SeparateToCombinedImageSamplerMapping',
    at='ritual_cute_list_at_SeparateToCombinedImageSamplerMapping',
    drop='ritual_drop_QShader__QShader_'
         'SeparateToCombinedImageSamplerMappingList',
)
