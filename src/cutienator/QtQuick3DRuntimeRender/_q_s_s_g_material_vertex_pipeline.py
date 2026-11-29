"""
QSSGMaterialVertexPipeline binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgvertexpipelineimpl_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGMaterialVertexPipeline to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSSGShaderKeyVertexAttribute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from . import QSSGProgramGenerator, QSSGShaderDefaultMaterialKeyProperties
  from . import QSSGShaderMaterialAdapter, QSSGStageGeneratorBase
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QSSGProgramGenerator = WAIT['QSSGProgramGenerator']
  QSSGShaderDefaultMaterialKeyProperties = WAIT['QSSGShaderDefaultMaterialKeyProperties']
  QSSGShaderMaterialAdapter = WAIT['QSSGShaderMaterialAdapter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGMaterialVertexPipeline(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMaterialVertexPipeline: a plain Python object
  standing in front of one C++ QSSGMaterialVertexPipeline.

  C++ hands a QSSGMaterialVertexPipeline around as a copy, so every C++
  QSSGMaterialVertexPipeline behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGMaterialVertexPipeline that has a ritual and
  that Python can call so far, 23 names in all: 'setCode', 'hasCode',
  'programGenerator', 'vertex', 'fragment', 'generateObjectNormal',
  'generateDepth', 'addIncoming', 'addOutgoing', 'addUniform',
  'addUniformArray', 'addInclude', 'addFunction', 'addConstantBuffer',
  'addConstantBufferParam', 'addDefinition', '__lshift__', 'append',
  'assignOutput', 'endFragmentGeneration', 'activeStage',
  'addInterpolationParameter', 'addFlatParameter'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGMaterialVertexPipeline that Python can read are attributes, 14 in all:
  'm_programGenerator', 'm_tempString', 'm_generationFlags', 'm_hasSkinning',
  'm_needsSkinning', 'm_hasMorphing', 'm_addedFunctions', 'm_viewCount',
  'defaultMaterialShaderKeyProperties', 'materialAdapter',
  'useFloatJointIndices', 'hasCustomShadedMain', 'usesInstancing',
  'skipCustomFragmentSnippet'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGMaterialVertexPipeline::~QSSGMaterialVertexPipeline()': the
    destructor: Python removes its C++ QSSGMaterialVertexPipeline by it, and
    has no other use for it.
  - Qt's 'void QSSGMaterialVertexPipeline::generateUVCoords(quint32 inUVSet,
    const QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
  - Qt's 'void QSSGMaterialVertexPipeline::generateLightmapUVCoords(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
  - Qt's 'void QSSGMaterialVertexPipeline::generateEnvMapReflection(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
  - Qt's 'void QSSGMaterialVertexPipeline::generateViewVector(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
  - Qt's 'void QSSGMaterialVertexPipeline::generateWorldNormal(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
  - Qt's 'void QSSGMaterialVertexPipeline::generateWorldPosition(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
  - Qt's 'void QSSGMaterialVertexPipeline::generateShadowWorldPosition(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
  - Qt's 'void
    QSSGMaterialVertexPipeline::generateVarTangentAndBinormal(const
    QSSGShaderDefaultMaterialKey &inKey, bool &genTangent, bool
    &genBinormal)': names 'QSSGShaderDefaultMaterialKey', which has no cute
    class yet.
  - Qt's 'void QSSGMaterialVertexPipeline::generateVertexColor(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
  - Qt's 'QSSGShaderGeneratorStage QSSGMaterialVertexPipeline::stage()
    const': gives the enum 'QSSGShaderGeneratorStage', whose class cannot be
    named here.
  - Qt's 'void QSSGMaterialVertexPipeline::doGenerateWorldNormal(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
  - Qt's 'void QSSGMaterialVertexPipeline::doGenerateVarTangent(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
  - Qt's 'void QSSGMaterialVertexPipeline::doGenerateVarBinormal(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
  - Qt's 'bool QSSGMaterialVertexPipeline::hasAttributeInKey(
    QSSGShaderKeyVertexAttribute::VertexAttributeBits inAttr, const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.

  What has no ritual
  ------------------

  3 of the 43 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QSSGMaterialVertexPipeline is created at the first use, not by
    'QSSGMaterialVertexPipeline(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMaterialVertexPipeline back gives a copy the
    ritual made for Python, in a new cute QSSGMaterialVertexPipeline.
  - Each name of Qt's QSSGMaterialVertexPipeline that has no cute function
    yet, 'beginFragmentGeneration', 'beginVertexGeneration',
    'doGenerateVarBinormal', 'doGenerateVarTangent', 'doGenerateWorldNormal',
    'endVertexGeneration', 'generateEnvMapReflection',
    'generateLightmapUVCoords', 'generateShadowWorldPosition',
    'generateUVCoords', 'generateVarTangentAndBinormal',
    'generateVertexColor', 'generateViewVector', 'generateWorldNormal',
    'generateWorldPosition', 'hasAttributeInKey', 'stage', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGMaterialVertexPipeline, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class GenerationFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QSSGMaterialVertexPipeline::GenerationFlag' of Qt, with
    the 11 names Qt gives in it. Qt names the type of its combinations
    'QSSGMaterialVertexPipeline::GenerationFlags'. C++ keeps these names
    inside the enum, so the class that holds the enum does not have them.
    """

    UVCoords = 0x1
    EnvMapReflection = 0x2
    ViewVector = 0x4
    WorldNormal = 0x8
    ObjectNormal = 0x10
    WorldPosition = 0x20
    TangentBinormal = 0x40
    UVCoords1 = 0x80
    VertexColor = 0x100
    PerspDivDepth = 0x200
    PerspDivWorldPos = 0x400

  GenerationFlags = GenerationFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMaterialVertexPipeline'

  #  Qt's '~QSSGMaterialVertexPipeline()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGMaterialVertexPipeline behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QSSGMaterialVertexPipelineD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGMaterialVertexPipeline, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_programGenerator = Field()
  m_tempString = Field()
  m_generationFlags = Field()
  m_hasSkinning = Field()
  m_needsSkinning = Field()
  m_hasMorphing = Field()
  m_addedFunctions = Field()
  m_viewCount = Field()
  defaultMaterialShaderKeyProperties = Field()
  materialAdapter = Field()
  useFloatJointIndices = Field()
  hasCustomShadedMain = Field()
  usesInstancing = Field()
  skipCustomFragmentSnippet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_programGenerator.GET
  def _getM_programGenerator(self) -> Optional[QSSGProgramGenerator]:
    """
    Reads Qt's data member 'QSSGProgramGenerator *
    QSSGMaterialVertexPipeline::m_programGenerator'.
    """
    #  reads the data member QSSGProgramGenerator *
    #      QSSGMaterialVertexPipeline::m_programGenerator
    address = self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline18m_programGenerator',
    )
    from . import QSSGProgramGenerator
    return QSSGProgramGenerator._cuteAt(address)

  @m_tempString.GET
  def _getM_tempString(self) -> str:
    """
    Reads Qt's data member 'QString
    QSSGMaterialVertexPipeline::m_tempString'.
    """
    #  reads the data member QString QSSGMaterialVertexPipeline::m_tempString
    return self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline12m_tempString',
    )

  @m_generationFlags.GET
  def _getM_generationFlags(self) -> GenerationFlags:
    """
    Reads Qt's data member 'QSSGMaterialVertexPipeline::GenerationFlags
    QSSGMaterialVertexPipeline::m_generationFlags'.
    """
    #  reads the data member GenerationFlags
    #      QSSGMaterialVertexPipeline::m_generationFlags
    return QSSGMaterialVertexPipeline.GenerationFlags(self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline17m_generationFlags',
    ))

  @m_hasSkinning.GET
  def _getM_hasSkinning(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGMaterialVertexPipeline::m_hasSkinning'.
    """
    #  reads the data member bool QSSGMaterialVertexPipeline::m_hasSkinning
    return self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline13m_hasSkinning',
    )

  @m_needsSkinning.GET
  def _getM_needsSkinning(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGMaterialVertexPipeline::m_needsSkinning'.
    """
    #  reads the data member bool QSSGMaterialVertexPipeline::m_needsSkinning
    return self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline15m_needsSkinning',
    )

  @m_hasMorphing.GET
  def _getM_hasMorphing(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGMaterialVertexPipeline::m_hasMorphing'.
    """
    #  reads the data member bool QSSGMaterialVertexPipeline::m_hasMorphing
    return self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline13m_hasMorphing',
    )

  @m_addedFunctions.GET
  def _getM_addedFunctions(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QList<QByteArray>
    QSSGMaterialVertexPipeline::m_addedFunctions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGMaterialVertexPipeline. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QByteArray>
    #      QSSGMaterialVertexPipeline::m_addedFunctions
    address = self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline16m_addedFunctions',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  @m_viewCount.GET
  def _getM_viewCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGMaterialVertexPipeline::m_viewCount'.
    """
    #  reads the data member int QSSGMaterialVertexPipeline::m_viewCount
    return self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline11m_viewCount',
    )

  @defaultMaterialShaderKeyProperties.GET
  def _getDefaultMaterialShaderKeyProperties(
      self,
  ) -> QSSGShaderDefaultMaterialKeyProperties:
    """
    Reads Qt's data member 'const QSSGShaderDefaultMaterialKeyProperties &
    QSSGMaterialVertexPipeline::defaultMaterialShaderKeyProperties'.
    """
    #  reads the data member const QSSGShaderDefaultMaterialKeyProperties &
    #      QSSGMaterialVertexPipeline::defaultMaterialShaderKeyProperties
    address = self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline34defaultMaterialShaderKeyP'
        'roperties',
    )
    from . import QSSGShaderDefaultMaterialKeyProperties
    return QSSGShaderDefaultMaterialKeyProperties._cuteOwning(address)

  @materialAdapter.GET
  def _getMaterialAdapter(self) -> Optional[QSSGShaderMaterialAdapter]:
    """
    Reads Qt's data member 'QSSGShaderMaterialAdapter *
    QSSGMaterialVertexPipeline::materialAdapter'.
    """
    #  reads the data member QSSGShaderMaterialAdapter *
    #      QSSGMaterialVertexPipeline::materialAdapter
    address = self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline15materialAdapter',
    )
    from . import QSSGShaderMaterialAdapter
    return QSSGShaderMaterialAdapter._cuteAt(address)

  @useFloatJointIndices.GET
  def _getUseFloatJointIndices(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGMaterialVertexPipeline::useFloatJointIndices'.
    """
    #  reads the data member bool
    #      QSSGMaterialVertexPipeline::useFloatJointIndices
    return self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline20useFloatJointIndices',
    )

  @hasCustomShadedMain.GET
  def _getHasCustomShadedMain(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGMaterialVertexPipeline::hasCustomShadedMain'.
    """
    #  reads the data member bool
    #      QSSGMaterialVertexPipeline::hasCustomShadedMain
    return self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline19hasCustomShadedMain',
    )

  @usesInstancing.GET
  def _getUsesInstancing(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGMaterialVertexPipeline::usesInstancing'.
    """
    #  reads the data member bool QSSGMaterialVertexPipeline::usesInstancing
    return self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline14usesInstancing',
    )

  @skipCustomFragmentSnippet.GET
  def _getSkipCustomFragmentSnippet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGMaterialVertexPipeline::skipCustomFragmentSnippet'.
    """
    #  reads the data member bool
    #      QSSGMaterialVertexPipeline::skipCustomFragmentSnippet
    return self.uglySide.call(
        'ritual_get_26QSSGMaterialVertexPipeline25skipCustomFragmentSnippet',
    )

  def programGenerator(self) -> Optional[QSSGProgramGenerator]:
    """
    Calls Qt's 'QSSGProgramGenerator
    *QSSGMaterialVertexPipeline::programGenerator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#programGenerator

    Returns
    -------

    Optional[QSSGProgramGenerator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGProgramGenerator *QSSGMaterialVertexPipeline::programGenerator()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGMaterialVertexPipeline16programGeneratorEv',
    )
    from . import QSSGProgramGenerator
    return QSSGProgramGenerator._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_programGenerator.SET
  def _setM_programGenerator(self, value: QSSGProgramGenerator) -> None:
    """
    Writes Qt's data member 'QSSGProgramGenerator *
    QSSGMaterialVertexPipeline::m_programGenerator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGProgramGenerator
    if not isinstance(value, (QSSGProgramGenerator, NoneType)):
      raise TypeException(
          'm_programGenerator', value, QSSGProgramGenerator, NoneType)
    #  writes the data member QSSGProgramGenerator *
    #      QSSGMaterialVertexPipeline::m_programGenerator
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline18m_programGenerator',
        self._addressOf(value),
    )

  @m_tempString.SET
  def _setM_tempString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QSSGMaterialVertexPipeline::m_tempString'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_tempString', value, str)
    #  writes the data member QString
    #      QSSGMaterialVertexPipeline::m_tempString
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline12m_tempString', value,
    )

  @m_generationFlags.SET
  def _setM_generationFlags(self, value: GenerationFlags) -> None:
    """
    Writes Qt's data member 'QSSGMaterialVertexPipeline::GenerationFlags
    QSSGMaterialVertexPipeline::m_generationFlags'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGMaterialVertexPipeline.GenerationFlags):
      raise TypeException(
          'm_generationFlags', value, QSSGMaterialVertexPipeline.GenerationFlags)
    #  writes the data member GenerationFlags
    #      QSSGMaterialVertexPipeline::m_generationFlags
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline17m_generationFlags',
        value.value,
    )

  @m_hasSkinning.SET
  def _setM_hasSkinning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGMaterialVertexPipeline::m_hasSkinning'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasSkinning', value, bool)
    #  writes the data member bool QSSGMaterialVertexPipeline::m_hasSkinning
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline13m_hasSkinning', value,
    )

  @m_needsSkinning.SET
  def _setM_needsSkinning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGMaterialVertexPipeline::m_needsSkinning'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_needsSkinning', value, bool)
    #  writes the data member bool
    #      QSSGMaterialVertexPipeline::m_needsSkinning
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline15m_needsSkinning', value,
    )

  @m_hasMorphing.SET
  def _setM_hasMorphing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGMaterialVertexPipeline::m_hasMorphing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasMorphing', value, bool)
    #  writes the data member bool QSSGMaterialVertexPipeline::m_hasMorphing
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline13m_hasMorphing', value,
    )

  @m_addedFunctions.SET
  def _setM_addedFunctions(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QList<QByteArray>
    QSSGMaterialVertexPipeline::m_addedFunctions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('m_addedFunctions', value, QList[QByteArray])
    #  writes the data member QList<QByteArray>
    #      QSSGMaterialVertexPipeline::m_addedFunctions
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline16m_addedFunctions',
        self._valueOf(value),
    )

  @m_viewCount.SET
  def _setM_viewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGMaterialVertexPipeline::m_viewCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_viewCount', value, int)
    #  writes the data member int QSSGMaterialVertexPipeline::m_viewCount
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline11m_viewCount', value,
    )

  @materialAdapter.SET
  def _setMaterialAdapter(self, value: QSSGShaderMaterialAdapter) -> None:
    """
    Writes Qt's data member 'QSSGShaderMaterialAdapter *
    QSSGMaterialVertexPipeline::materialAdapter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGShaderMaterialAdapter
    if not isinstance(value, (QSSGShaderMaterialAdapter, NoneType)):
      raise TypeException(
          'materialAdapter', value, QSSGShaderMaterialAdapter, NoneType)
    #  writes the data member QSSGShaderMaterialAdapter *
    #      QSSGMaterialVertexPipeline::materialAdapter
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline15materialAdapter',
        self._addressOf(value),
    )

  @useFloatJointIndices.SET
  def _setUseFloatJointIndices(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGMaterialVertexPipeline::useFloatJointIndices'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useFloatJointIndices', value, bool)
    #  writes the data member bool
    #      QSSGMaterialVertexPipeline::useFloatJointIndices
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline20useFloatJointIndices',
        value,
    )

  @hasCustomShadedMain.SET
  def _setHasCustomShadedMain(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGMaterialVertexPipeline::hasCustomShadedMain'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasCustomShadedMain', value, bool)
    #  writes the data member bool
    #      QSSGMaterialVertexPipeline::hasCustomShadedMain
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline19hasCustomShadedMain',
        value,
    )

  @usesInstancing.SET
  def _setUsesInstancing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGMaterialVertexPipeline::usesInstancing'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('usesInstancing', value, bool)
    #  writes the data member bool QSSGMaterialVertexPipeline::usesInstancing
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline14usesInstancing', value,
    )

  @skipCustomFragmentSnippet.SET
  def _setSkipCustomFragmentSnippet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGMaterialVertexPipeline::skipCustomFragmentSnippet'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('skipCustomFragmentSnippet', value, bool)
    #  writes the data member bool
    #      QSSGMaterialVertexPipeline::skipCustomFragmentSnippet
    self.uglySide.call(
        'ritual_set_26QSSGMaterialVertexPipeline25skipCustomFragmentSnippet',
        value,
    )

  @overload(GenerationFlag)
  def setCode(self, inCode: GenerationFlag) -> bool:
    """
    Calls Qt's 'bool QSSGMaterialVertexPipeline::setCode(GenerationFlag
    inCode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#setCode

    Parameters
    ----------

    inCode : GenerationFlag
      Passed on as its number.
    """
    #  bool QSSGMaterialVertexPipeline::setCode(GenerationFlag inCode)
    return self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline7setCodeENS_14GenerationFlagE',
        inCode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGMaterialVertexPipeline:
    """
    Gives a new QSSGMaterialVertexPipeline made by Qt's copy constructor: a
    C++ QSSGMaterialVertexPipeline of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGMaterialVertexPipeline(self)

  def __deepcopy__(self, memo: dict) -> QSSGMaterialVertexPipeline:
    """As '__copy__': C++ copies a QSSGMaterialVertexPipeline whole."""
    return QSSGMaterialVertexPipeline(self)

  @overload(QByteArray)
  def __lshift__(self, data: QByteArray) -> Optional[QSSGStageGeneratorBase]:
    """
    Calls Qt's 'QSSGStageGeneratorBase
    &QSSGMaterialVertexPipeline::operator<<(const QByteArray &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#operator<<

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QSSGStageGeneratorBase]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGStageGeneratorBase &QSSGMaterialVertexPipeline::operator<<(const
    #      QByteArray &data)
    address = self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipelinelsERK10QByteArray',
        self._valueOf(data),
    )
    from . import QSSGStageGeneratorBase
    return QSSGStageGeneratorBase._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      QSSGProgramGenerator, QSSGShaderDefaultMaterialKeyProperties,
      QSSGShaderMaterialAdapter,
  )
  @overload(
      QSSGProgramGenerator, QSSGShaderDefaultMaterialKeyProperties, NoneType,
  )
  def __init__(
      self,
      inProgram: QSSGProgramGenerator,
      materialProperties: QSSGShaderDefaultMaterialKeyProperties,
      materialAdapter: Optional[QSSGShaderMaterialAdapter],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMaterialVertexPipeline::QSSGMaterialVertexPipeline(
    QSSGProgramGenerator &inProgram, const
    QSSGShaderDefaultMaterialKeyProperties &materialProperties,
    QSSGShaderMaterialAdapter *materialAdapter)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html

    Parameters
    ----------

    inProgram : QSSGProgramGenerator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    materialProperties : QSSGShaderDefaultMaterialKeyProperties
      Passed on as a value: Qt reads the C++
      QSSGShaderDefaultMaterialKeyProperties, which stays Python's own.

    materialAdapter : Optional[QSSGShaderMaterialAdapter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSSGMaterialVertexPipeline::QSSGMaterialVertexPipeline(
    #      QSSGProgramGenerator &inProgram, const
    #      QSSGShaderDefaultMaterialKeyProperties &materialProperties,
    #      QSSGShaderMaterialAdapter *materialAdapter)
    self._noteCreation(QSSGMaterialVertexPipeline, lambda: Rituals.call(
        'ritual_ZN26QSSGMaterialVertexPipelineC1ER20QSSGProgramGeneratorRK3'
        '8QSSGShaderDefaultMaterialKeyPropertiesP25QSSGShaderMaterialAdapte'
        'r',
        self._addressOf(inProgram), self._valueOf(materialProperties),
        self._addressOf(materialAdapter),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGMaterialVertexPipeline) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMaterialVertexPipeline::QSSGMaterialVertexPipeline(const
    QSSGMaterialVertexPipeline &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html

    Parameters
    ----------

    other : QSSGMaterialVertexPipeline
      Passed on as a value: Qt reads the C++ QSSGMaterialVertexPipeline,
      which stays Python's own.
    """
    #  QSSGMaterialVertexPipeline::QSSGMaterialVertexPipeline(const
    #      QSSGMaterialVertexPipeline &other)
    self._noteCreation(QSSGMaterialVertexPipeline, lambda: Rituals.call(
        'ritual_ZN26QSSGMaterialVertexPipelineC1ERKS_', self._valueOf(other),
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

  @overload(GenerationFlag)
  def hasCode(self, inCode: GenerationFlag) -> bool:
    """
    Calls Qt's 'bool QSSGMaterialVertexPipeline::hasCode(GenerationFlag
    inCode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#hasCode

    Parameters
    ----------

    inCode : GenerationFlag
      Passed on as its number.
    """
    #  bool QSSGMaterialVertexPipeline::hasCode(GenerationFlag inCode)
    return self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline7hasCodeENS_14GenerationFlagE',
        inCode.value,
    )

  def vertex(self) -> Optional[QSSGStageGeneratorBase]:
    """
    Calls Qt's 'QSSGStageGeneratorBase
    &QSSGMaterialVertexPipeline::vertex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#vertex

    Returns
    -------

    Optional[QSSGStageGeneratorBase]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGStageGeneratorBase &QSSGMaterialVertexPipeline::vertex()
    address = self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline6vertexEv',
    )
    from . import QSSGStageGeneratorBase
    return QSSGStageGeneratorBase._cuteAt(address)

  def fragment(self) -> Optional[QSSGStageGeneratorBase]:
    """
    Calls Qt's 'QSSGStageGeneratorBase
    &QSSGMaterialVertexPipeline::fragment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#fragment

    Returns
    -------

    Optional[QSSGStageGeneratorBase]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGStageGeneratorBase &QSSGMaterialVertexPipeline::fragment()
    address = self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline8fragmentEv',
    )
    from . import QSSGStageGeneratorBase
    return QSSGStageGeneratorBase._cuteAt(address)

  def generateObjectNormal(self) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::generateObjectNormal()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html
    """
    #  void QSSGMaterialVertexPipeline::generateObjectNormal()
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline20generateObjectNormalEv',
    )

  def generateDepth(self) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::generateDepth()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#generateDepth
    """
    #  void QSSGMaterialVertexPipeline::generateDepth()
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline13generateDepthEv',
    )

  @overload(QByteArray, QByteArray)
  def addIncoming(self, name: QByteArray, type: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::addIncoming(const QByteArray
    &name, const QByteArray &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#addIncoming

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGMaterialVertexPipeline::addIncoming(const QByteArray &name,
    #      const QByteArray &type)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline11addIncomingERK10QByteArrayS'
        '2_',
        self._valueOf(name), self._valueOf(type),
    )

  @overload(QByteArray, QByteArray)
  def addOutgoing(self, name: QByteArray, type: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::addOutgoing(const QByteArray
    &name, const QByteArray &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#addOutgoing

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGMaterialVertexPipeline::addOutgoing(const QByteArray &name,
    #      const QByteArray &type)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline11addOutgoingERK10QByteArrayS'
        '2_',
        self._valueOf(name), self._valueOf(type),
    )

  @overload(QByteArray, QByteArray)
  def addUniform(self, name: QByteArray, type: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::addUniform(const QByteArray
    &name, const QByteArray &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#addUniform

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGMaterialVertexPipeline::addUniform(const QByteArray &name,
    #      const QByteArray &type)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline10addUniformERK10QByteArrayS2'
        '_',
        self._valueOf(name), self._valueOf(type),
    )

  @overload(QByteArray, QByteArray, int)
  def addUniformArray(
      self,
      name: QByteArray,
      type: QByteArray,
      size: int,
  ) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::addUniformArray(const
    QByteArray &name, const QByteArray &type, quint32 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#addUniformArray

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    size : int
      Passed on as it is.
    """
    #  void QSSGMaterialVertexPipeline::addUniformArray(const QByteArray
    #      &name, const QByteArray &type, quint32 size)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline15addUniformArrayERK10QByteAr'
        'rayS2_j',
        self._valueOf(name), self._valueOf(type), size,
    )

  @overload(QByteArray)
  def addInclude(self, name: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::addInclude(const QByteArray
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#addInclude

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGMaterialVertexPipeline::addInclude(const QByteArray &name)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline10addIncludeERK10QByteArray',
        self._valueOf(name),
    )

  @overload(QByteArray)
  def addFunction(self, functionName: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::addFunction(const QByteArray
    &functionName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#addFunction

    Parameters
    ----------

    functionName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGMaterialVertexPipeline::addFunction(const QByteArray
    #      &functionName)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline11addFunctionERK10QByteArray',
        self._valueOf(functionName),
    )

  @overload(QByteArray, QByteArray)
  def addConstantBuffer(self, name: QByteArray, layout: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::addConstantBuffer(const
    QByteArray &name, const QByteArray &layout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#addConstantBuffer

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    layout : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGMaterialVertexPipeline::addConstantBuffer(const QByteArray
    #      &name, const QByteArray &layout)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline17addConstantBufferERK10QByte'
        'ArrayS2_',
        self._valueOf(name), self._valueOf(layout),
    )

  @overload(QByteArray, QByteArray, QByteArray)
  def addConstantBufferParam(
      self,
      cbName: QByteArray,
      paramName: QByteArray,
      type: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::addConstantBufferParam(const
    QByteArray &cbName, const QByteArray &paramName, const QByteArray
    &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html

    Parameters
    ----------

    cbName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    paramName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGMaterialVertexPipeline::addConstantBufferParam(const
    #      QByteArray &cbName, const QByteArray &paramName, const QByteArray
    #      &type)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline22addConstantBufferParamERK10'
        'QByteArrayS2_S2_',
        self._valueOf(cbName), self._valueOf(paramName), self._valueOf(type),
    )

  @overload(QByteArray)
  @overload(QByteArray, QByteArray)
  def addDefinition(
      self,
      name: QByteArray,
      value: Optional[QByteArray] = None,
  ) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::addDefinition(const
    QByteArray &name, const QByteArray &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#addDefinition

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    value : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.
    """
    #  void QSSGMaterialVertexPipeline::addDefinition(const QByteArray &name,
    #      const QByteArray &value)
    if value is None:
      from ..QtCore import QByteArray
      value = QByteArray()
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline13addDefinitionERK10QByteArra'
        'yS2_',
        self._valueOf(name), self._valueOf(value),
    )

  @overload(QByteArray)
  def append(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::append(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#append

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGMaterialVertexPipeline::append(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline6appendERK10QByteArray',
        self._valueOf(data),
    )

  @overload(QByteArray, QByteArray)
  def assignOutput(
      self,
      inVarName: QByteArray,
      inVarValueExpr: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::assignOutput(const
    QByteArray &inVarName, const QByteArray &inVarValueExpr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#assignOutput

    Parameters
    ----------

    inVarName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inVarValueExpr : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGMaterialVertexPipeline::assignOutput(const QByteArray
    #      &inVarName, const QByteArray &inVarValueExpr)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline12assignOutputERK10QByteArray'
        'S2_',
        self._valueOf(inVarName), self._valueOf(inVarValueExpr),
    )

  def endFragmentGeneration(self) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::endFragmentGeneration()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html
    """
    #  void QSSGMaterialVertexPipeline::endFragmentGeneration()
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline21endFragmentGenerationEv',
    )

  def activeStage(self) -> Optional[QSSGStageGeneratorBase]:
    """
    Calls Qt's 'QSSGStageGeneratorBase
    &QSSGMaterialVertexPipeline::activeStage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#activeStage

    Returns
    -------

    Optional[QSSGStageGeneratorBase]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGStageGeneratorBase &QSSGMaterialVertexPipeline::activeStage()
    address = self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline11activeStageEv',
    )
    from . import QSSGStageGeneratorBase
    return QSSGStageGeneratorBase._cuteAt(address)

  @overload(QByteArray, QByteArray)
  def addInterpolationParameter(
      self,
      inParamName: QByteArray,
      inParamType: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGMaterialVertexPipeline::addInterpolationParameter(const QByteArray
    &inParamName, const QByteArray &inParamType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html

    Parameters
    ----------

    inParamName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inParamType : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGMaterialVertexPipeline::addInterpolationParameter(const
    #      QByteArray &inParamName, const QByteArray &inParamType)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline25addInterpolationParameterER'
        'K10QByteArrayS2_',
        self._valueOf(inParamName), self._valueOf(inParamType),
    )

  @overload(QByteArray, QByteArray)
  def addFlatParameter(
      self,
      inParamName: QByteArray,
      inParamType: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QSSGMaterialVertexPipeline::addFlatParameter(const
    QByteArray &inParamName, const QByteArray &inParamType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmaterialvertexpipeline.html#addFlatParameter

    Parameters
    ----------

    inParamName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inParamType : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGMaterialVertexPipeline::addFlatParameter(const QByteArray
    #      &inParamName, const QByteArray &inParamType)
    self.uglySide.call(
        'ritual_ZN26QSSGMaterialVertexPipeline16addFlatParameterERK10QByteA'
        'rrayS2_',
        self._valueOf(inParamName), self._valueOf(inParamType),
    )

  @staticmethod
  def beginFragmentGeneration(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::beginFragmentGeneration(
    QSSGShaderLibraryManager &shaderLibraryManager,
    QSSGRenderLayer::OITMethod oitMethod)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'insertAmbientLightProcessorArgs'; did you mean
    'insertDirectionalLightProcessorArgs'?.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.beginFragmentGeneration' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::beginFragmentGeneration(QSSGShaderLibra"
        "ryManager &shaderLibraryManager, QSSGRenderLayer::OITMethod "
        "oitMethod)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'insertAmbientLightProcessorArgs'; did you mean "
        "'insertDirectionalLightProcessorArgs'?.")

  @staticmethod
  def beginVertexGeneration(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::beginVertexGeneration(const
    QSSGShaderDefaultMaterialKey &inKey, const QSSGShaderFeatures
    &inFeatureSet, QSSGShaderLibraryManager &shaderLibraryManager)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'insertVertexInstancedMainArgs'.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.beginVertexGeneration' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::beginVertexGeneration(const "
        "QSSGShaderDefaultMaterialKey &inKey, const QSSGShaderFeatures "
        "&inFeatureSet, QSSGShaderLibraryManager &shaderLibraryManager)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'insertVertexInstancedMainArgs'.")

  @staticmethod
  def doGenerateVarBinormal(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::doGenerateVarBinormal(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.doGenerateVarBinormal' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::doGenerateVarBinormal(const "
        "QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def doGenerateVarTangent(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::doGenerateVarTangent(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.doGenerateVarTangent' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::doGenerateVarTangent(const "
        "QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def doGenerateWorldNormal(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::doGenerateWorldNormal(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.doGenerateWorldNormal' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::doGenerateWorldNormal(const "
        "QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def endVertexGeneration(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::endVertexGeneration()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'customMainCallWithArguments'.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.endVertexGeneration' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::endVertexGeneration()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'customMainCallWithArguments'.")

  @staticmethod
  def generateEnvMapReflection(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::generateEnvMapReflection(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.generateEnvMapReflection' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::generateEnvMapReflection(const "
        "QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def generateLightmapUVCoords(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::generateLightmapUVCoords(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.generateLightmapUVCoords' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::generateLightmapUVCoords(const "
        "QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def generateShadowWorldPosition(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::generateShadowWorldPosition(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.generateShadowWorldPosition' has no "
        "cute function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::generateShadowWorldPosition(const "
        "QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def generateUVCoords(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::generateUVCoords(quint32 inUVSet,
    const QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.generateUVCoords' has no cute function "
        "yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::generateUVCoords(quint32 inUVSet, "
        "const QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def generateVarTangentAndBinormal(*__, **_) -> Never:
    """
    Qt's 'void
    QSSGMaterialVertexPipeline::generateVarTangentAndBinormal(const
    QSSGShaderDefaultMaterialKey &inKey, bool &genTangent, bool
    &genBinormal)': names 'QSSGShaderDefaultMaterialKey', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.generateVarTangentAndBinormal' has no "
        "cute function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::generateVarTangentAndBinormal(const "
        "QSSGShaderDefaultMaterialKey &inKey, bool &genTangent, bool "
        "&genBinormal)': names 'QSSGShaderDefaultMaterialKey', which has no "
        "cute class yet.")

  @staticmethod
  def generateVertexColor(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::generateVertexColor(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.generateVertexColor' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::generateVertexColor(const "
        "QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def generateViewVector(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::generateViewVector(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.generateViewVector' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::generateViewVector(const "
        "QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def generateWorldNormal(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::generateWorldNormal(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.generateWorldNormal' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::generateWorldNormal(const "
        "QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def generateWorldPosition(*__, **_) -> Never:
    """
    Qt's 'void QSSGMaterialVertexPipeline::generateWorldPosition(const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.generateWorldPosition' has no cute "
        "function yet. Qt's 'void "
        "QSSGMaterialVertexPipeline::generateWorldPosition(const "
        "QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def hasAttributeInKey(*__, **_) -> Never:
    """
    Qt's 'bool QSSGMaterialVertexPipeline::hasAttributeInKey(
    QSSGShaderKeyVertexAttribute::VertexAttributeBits inAttr, const
    QSSGShaderDefaultMaterialKey &inKey)': names
    'QSSGShaderDefaultMaterialKey', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.hasAttributeInKey' has no cute "
        "function yet. Qt's 'bool "
        "QSSGMaterialVertexPipeline::hasAttributeInKey(QSSGShaderKeyVertexAt"
        "tribute::VertexAttributeBits inAttr, const "
        "QSSGShaderDefaultMaterialKey &inKey)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def stage(*__, **_) -> Never:
    """
    Qt's 'QSSGShaderGeneratorStage QSSGMaterialVertexPipeline::stage()
    const': gives the enum 'QSSGShaderGeneratorStage', whose class cannot be
    named here.
    """
    raise NotImplementedError(
        "'QSSGMaterialVertexPipeline.stage' has no cute function yet. Qt's "
        "'QSSGShaderGeneratorStage QSSGMaterialVertexPipeline::stage() "
        "const': gives the enum 'QSSGShaderGeneratorStage', whose class "
        "cannot be named here.")
