"""
QSSGProgramGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercodegenerator_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGProgramGenerator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QSSGShaderGeneratorStage, QSSGShaderGeneratorStageFlags
from . import QSSGRhiShaderPipeline

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from . import QSSGShaderCache, QSSGShaderFeatures, QSSGShaderLibraryManager
  from . import QSSGShaderResourceMergeContext, QSSGStageGeneratorBase
  from . import QSSGUserShaderAugmentation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QSSGShaderCache = WAIT['QSSGShaderCache']
  QSSGShaderFeatures = WAIT['QSSGShaderFeatures']
  QSSGShaderLibraryManager = WAIT['QSSGShaderLibraryManager']
  QSSGShaderResourceMergeContext = WAIT['QSSGShaderResourceMergeContext']
  QSSGUserShaderAugmentation = WAIT['QSSGUserShaderAugmentation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGProgramGenerator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGProgramGenerator: a plain Python object standing
  in front of one C++ QSSGProgramGenerator.

  What exists
  -----------

  Every function of Qt's QSSGProgramGenerator that has a ritual and that
  Python can call so far, 8 names in all: 'defaultFlags', 'linkStages',
  'beginProgram', 'getEnabledStages', 'internalGetStage', 'getStage',
  'registerShaderMetaDataFromSource', 'compileGeneratedRhiShader'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGProgramGenerator that Python can read are attributes, 3 in all: 'm_vs',
  'm_fs', 'm_enabledStages'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGProgramGenerator is created at the first use, not by
    'QSSGProgramGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGProgramGenerator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def defaultFlags() -> QSSGShaderGeneratorStageFlags:
    """
    Calls Qt's 'QSSGShaderGeneratorStageFlags
    QSSGProgramGenerator::defaultFlags()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgprogramgenerator.html#defaultFlags

    Returns
    -------

    QSSGShaderGeneratorStageFlags
      The value standing for the combination Qt gave back.
    """
    #  QSSGShaderGeneratorStageFlags QSSGProgramGenerator::defaultFlags()
    return QSSGShaderGeneratorStageFlags(Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN20QSSGProgramGenerator12defaultFlagsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGProgramGenerator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGProgramGenerator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_vs = Field()
  m_fs = Field()
  m_enabledStages = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vs.GET
  def _getM_vs(self) -> QSSGVertexShaderGenerator:
    """
    Reads Qt's data member 'QSSGVertexShaderGenerator
    QSSGProgramGenerator::m_vs' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGProgramGenerator.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSSGVertexShaderGenerator
    #      QSSGProgramGenerator::m_vs
    address = self.uglySide.call('ritual_get_20QSSGProgramGenerator4m_vs')
    from . import QSSGVertexShaderGenerator
    return QSSGVertexShaderGenerator._cuteInside(address, self)

  @m_fs.GET
  def _getM_fs(self) -> QSSGFragmentShaderGenerator:
    """
    Reads Qt's data member 'QSSGFragmentShaderGenerator
    QSSGProgramGenerator::m_fs' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGProgramGenerator.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSSGFragmentShaderGenerator
    #      QSSGProgramGenerator::m_fs
    address = self.uglySide.call('ritual_get_20QSSGProgramGenerator4m_fs')
    from . import QSSGFragmentShaderGenerator
    return QSSGFragmentShaderGenerator._cuteInside(address, self)

  @m_enabledStages.GET
  def _getM_enabledStages(self) -> QSSGShaderGeneratorStageFlags:
    """
    Reads Qt's data member 'QSSGShaderGeneratorStageFlags
    QSSGProgramGenerator::m_enabledStages'.
    """
    #  reads the data member QSSGShaderGeneratorStageFlags
    #      QSSGProgramGenerator::m_enabledStages
    return QSSGShaderGeneratorStageFlags(self.uglySide.call(
        'ritual_get_20QSSGProgramGenerator15m_enabledStages',
    ))

  def getEnabledStages(self) -> QSSGShaderGeneratorStageFlags:
    """
    Calls Qt's 'QSSGShaderGeneratorStageFlags
    QSSGProgramGenerator::getEnabledStages() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgprogramgenerator.html#getEnabledStages

    Returns
    -------

    QSSGShaderGeneratorStageFlags
      The value standing for the combination Qt gave back.
    """
    #  QSSGShaderGeneratorStageFlags QSSGProgramGenerator::getEnabledStages()
    #      const
    return QSSGShaderGeneratorStageFlags(self.uglySide.call(
        'ritual_ZNK20QSSGProgramGenerator16getEnabledStagesEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vs.SET
  def _setM_vs(self, value: QSSGVertexShaderGenerator) -> None:
    """
    Writes Qt's data member 'QSSGVertexShaderGenerator
    QSSGProgramGenerator::m_vs'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGVertexShaderGenerator
    if not isinstance(value, QSSGVertexShaderGenerator):
      raise TypeException('m_vs', value, QSSGVertexShaderGenerator)
    #  writes the data member QSSGVertexShaderGenerator
    #      QSSGProgramGenerator::m_vs
    self.uglySide.call(
        'ritual_set_20QSSGProgramGenerator4m_vs', self._valueOf(value),
    )

  @m_fs.SET
  def _setM_fs(self, value: QSSGFragmentShaderGenerator) -> None:
    """
    Writes Qt's data member 'QSSGFragmentShaderGenerator
    QSSGProgramGenerator::m_fs'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGFragmentShaderGenerator
    if not isinstance(value, QSSGFragmentShaderGenerator):
      raise TypeException('m_fs', value, QSSGFragmentShaderGenerator)
    #  writes the data member QSSGFragmentShaderGenerator
    #      QSSGProgramGenerator::m_fs
    self.uglySide.call(
        'ritual_set_20QSSGProgramGenerator4m_fs', self._valueOf(value),
    )

  @m_enabledStages.SET
  def _setM_enabledStages(
      self,
      value: QSSGShaderGeneratorStageFlags,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderGeneratorStageFlags
    QSSGProgramGenerator::m_enabledStages'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGShaderGeneratorStageFlags):
      raise TypeException(
          'm_enabledStages', value, QSSGShaderGeneratorStageFlags)
    #  writes the data member QSSGShaderGeneratorStageFlags
    #      QSSGProgramGenerator::m_enabledStages
    self.uglySide.call(
        'ritual_set_20QSSGProgramGenerator15m_enabledStages', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGProgramGenerator::QSSGProgramGenerator()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgprogramgenerator.html#QSSGProgramGenerator
    """
    #  QSSGProgramGenerator::QSSGProgramGenerator()
    self._noteCreation(QSSGProgramGenerator, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGProgramGeneratorC1Ev',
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

  def linkStages(self) -> None:
    """
    Calls Qt's 'void QSSGProgramGenerator::linkStages()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgprogramgenerator.html#linkStages
    """
    #  void QSSGProgramGenerator::linkStages()
    self.uglySide.call('ritual_ZN20QSSGProgramGenerator10linkStagesEv')

  @overload(QSSGShaderGeneratorStageFlags)
  def beginProgram(
      self,
      inEnabledStages: QSSGShaderGeneratorStageFlags,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGProgramGenerator::beginProgram(QSSGShaderGeneratorStageFlags
    inEnabledStages)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgprogramgenerator.html#beginProgram

    Parameters
    ----------

    inEnabledStages : QSSGShaderGeneratorStageFlags
      Passed on as its number.
    """
    #  void QSSGProgramGenerator::beginProgram(QSSGShaderGeneratorStageFlags
    #      inEnabledStages)
    self.uglySide.call(
        'ritual_ZN20QSSGProgramGenerator12beginProgramE6QFlagsI24QSSGShader'
        'GeneratorStageE',
        inEnabledStages.value,
    )

  @overload(QSSGShaderGeneratorStage)
  def internalGetStage(
      self,
      inStage: QSSGShaderGeneratorStage,
  ) -> Optional[QSSGStageGeneratorBase]:
    """
    Calls Qt's 'QSSGStageGeneratorBase
    &QSSGProgramGenerator::internalGetStage(QSSGShaderGeneratorStage
    inStage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgprogramgenerator.html#internalGetStage

    Parameters
    ----------

    inStage : QSSGShaderGeneratorStage
      Passed on as its number.

    Returns
    -------

    Optional[QSSGStageGeneratorBase]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGStageGeneratorBase
    #      &QSSGProgramGenerator::internalGetStage(QSSGShaderGeneratorStage
    #      inStage)
    address = self.uglySide.call(
        'ritual_ZN20QSSGProgramGenerator16internalGetStageE24QSSGShaderGene'
        'ratorStage',
        inStage.value,
    )
    from . import QSSGStageGeneratorBase
    return QSSGStageGeneratorBase._cuteAt(address)

  @overload(QSSGShaderGeneratorStage)
  def getStage(
      self,
      inStage: QSSGShaderGeneratorStage,
  ) -> Optional[QSSGStageGeneratorBase]:
    """
    Calls Qt's 'QSSGStageGeneratorBase
    *QSSGProgramGenerator::getStage(QSSGShaderGeneratorStage inStage)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgprogramgenerator.html#getStage

    Parameters
    ----------

    inStage : QSSGShaderGeneratorStage
      Passed on as its number.

    Returns
    -------

    Optional[QSSGStageGeneratorBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGStageGeneratorBase
    #      *QSSGProgramGenerator::getStage(QSSGShaderGeneratorStage inStage)
    address = self.uglySide.call(
        'ritual_ZN20QSSGProgramGenerator8getStageE24QSSGShaderGeneratorStag'
        'e',
        inStage.value,
    )
    from . import QSSGStageGeneratorBase
    return QSSGStageGeneratorBase._cuteAt(address)

  @overload(
      QSSGShaderResourceMergeContext, QByteArray, QSSGShaderGeneratorStage,
  )
  @overload(NoneType, QByteArray, QSSGShaderGeneratorStage)
  def registerShaderMetaDataFromSource(
      self,
      mergeContext: Optional[QSSGShaderResourceMergeContext],
      contents: QByteArray,
      stage: QSSGShaderGeneratorStage,
  ) -> None:
    """
    Calls Qt's 'void QSSGProgramGenerator::registerShaderMetaDataFromSource(
    QSSGShaderResourceMergeContext *mergeContext, const QByteArray &contents,
    QSSGShaderGeneratorStage stage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgprogramgenerator.html

    Parameters
    ----------

    mergeContext : Optional[QSSGShaderResourceMergeContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    contents : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    stage : QSSGShaderGeneratorStage
      Passed on as its number.
    """
    #  void QSSGProgramGenerator::registerShaderMetaDataFromSource(
    #      QSSGShaderResourceMergeContext *mergeContext, const QByteArray
    #      &contents, QSSGShaderGeneratorStage stage)
    self.uglySide.call(
        'ritual_ZN20QSSGProgramGenerator32registerShaderMetaDataFromSourceE'
        'P30QSSGShaderResourceMergeContextRK10QByteArray24QSSGShaderGenerat'
        'orStage',
        self._addressOf(mergeContext), self._valueOf(contents), stage.value,
    )

  @overload(
      QByteArray, QSSGShaderFeatures, QSSGShaderLibraryManager,
      QSSGShaderCache, QSSGRhiShaderPipeline.StageFlags,
      QSSGUserShaderAugmentation, int, bool,
  )
  def compileGeneratedRhiShader(
      self,
      inMaterialInfoString: QByteArray,
      inFeatureSet: QSSGShaderFeatures,
      shaderLibraryManager: QSSGShaderLibraryManager,
      theCache: QSSGShaderCache,
      stageFlags: QSSGRhiShaderPipeline.StageFlags,
      shaderAugmentation: QSSGUserShaderAugmentation,
      viewCount: int,
      perTargetCompilation: bool,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGProgramGenerator::compileGeneratedRhiShader(const QByteArray
    &inMaterialInfoString, const QSSGShaderFeatures &inFeatureSet,
    QSSGShaderLibraryManager &shaderLibraryManager, QSSGShaderCache
    &theCache, QSSGRhiShaderPipeline::StageFlags stageFlags, const
    QSSGUserShaderAugmentation &shaderAugmentation, int viewCount, bool
    perTargetCompilation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgprogramgenerator.html

    Parameters
    ----------

    inMaterialInfoString : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inFeatureSet : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    shaderLibraryManager : QSSGShaderLibraryManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    theCache : QSSGShaderCache
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    stageFlags : QSSGRhiShaderPipeline.StageFlags
      Passed on as its number.

    shaderAugmentation : QSSGUserShaderAugmentation
      Passed on as a value: Qt reads the C++ QSSGUserShaderAugmentation,
      which stays Python's own.

    viewCount : int
      Passed on as it is.

    perTargetCompilation : bool
      Passed on as it is.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGProgramGenerator::compileGeneratedRhiShader(const QByteArray
    #      &inMaterialInfoString, const QSSGShaderFeatures &inFeatureSet,
    #      QSSGShaderLibraryManager &shaderLibraryManager, QSSGShaderCache
    #      &theCache, QSSGRhiShaderPipeline::StageFlags stageFlags, const
    #      QSSGUserShaderAugmentation &shaderAugmentation, int viewCount,
    #      bool perTargetCompilation)
    address = self.uglySide.call(
        'ritual_ZN20QSSGProgramGenerator25compileGeneratedRhiShaderERK10QBy'
        'teArrayRK18QSSGShaderFeaturesR24QSSGShaderLibraryManagerR15QSSGSha'
        'derCache6QFlagsIN21QSSGRhiShaderPipeline9StageFlagEERK26QSSGUserSh'
        'aderAugmentationib',
        self._valueOf(inMaterialInfoString), self._valueOf(inFeatureSet),
        self._addressOf(shaderLibraryManager), self._addressOf(theCache),
        stageFlags.value, self._valueOf(shaderAugmentation), viewCount,
        perTargetCompilation,
    )
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGProgramGenerator__ssp_QSSGRhiShaderPipeline')
