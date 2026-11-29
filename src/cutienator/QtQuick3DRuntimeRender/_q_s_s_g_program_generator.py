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

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QSSGRhiShaderPipeline

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSSGProgramGenerator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGProgramGenerator: a plain Python object standing
  in front of one C++ QSSGProgramGenerator.

  What exists
  -----------

  Every function of Qt's QSSGProgramGenerator that has a ritual and that
  Python can call so far, 1 name in all: 'linkStages'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGProgramGenerator that Python can read are attributes, 2 in all: 'm_vs',
  'm_fs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderGeneratorStageFlags
    QSSGProgramGenerator::defaultFlags()': gives the enum
    'QSSGShaderGeneratorStage', whose class cannot be named here.
  - Qt's 'void
    QSSGProgramGenerator::beginProgram(QSSGShaderGeneratorStageFlags
    inEnabledStages)': names the enum 'QSSGShaderGeneratorStage', whose class
    cannot be named here.
  - Qt's 'QSSGShaderGeneratorStageFlags
    QSSGProgramGenerator::getEnabledStages() const': gives the enum
    'QSSGShaderGeneratorStage', whose class cannot be named here.
  - Qt's 'QSSGStageGeneratorBase
    &QSSGProgramGenerator::internalGetStage(QSSGShaderGeneratorStage
    inStage)': names the enum 'QSSGShaderGeneratorStage', whose class cannot
    be named here.
  - Qt's 'QSSGStageGeneratorBase
    *QSSGProgramGenerator::getStage(QSSGShaderGeneratorStage inStage)': names
    the enum 'QSSGShaderGeneratorStage', whose class cannot be named here.
  - Qt's 'void QSSGProgramGenerator::registerShaderMetaDataFromSource(
    QSSGShaderResourceMergeContext *mergeContext, const QByteArray &contents,
    QSSGShaderGeneratorStage stage)': names the enum
    'QSSGShaderGeneratorStage', whose class cannot be named here.
  - Qt's 'QSSGRhiShaderPipelinePtr
    QSSGProgramGenerator::compileGeneratedRhiShader(const QByteArray
    &inMaterialInfoString, const QSSGShaderFeatures &inFeatureSet,
    QSSGShaderLibraryManager &shaderLibraryManager, QSSGShaderCache
    &theCache, QSSGRhiShaderPipeline::StageFlags stageFlags, const
    QSSGUserShaderAugmentation &shaderAugmentation, int viewCount, bool
    perTargetCompilation)': gives a type Python has no way to take yet.
  - Qt's 'reads the data member QSSGShaderGeneratorStageFlags
    QSSGProgramGenerator::m_enabledStages': gives the enum
    'QSSGShaderGeneratorStage', whose class cannot be named here.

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
  - Each name of Qt's QSSGProgramGenerator that has no cute function yet,
    'beginProgram', 'compileGeneratedRhiShader', 'defaultFlags',
    'getEnabledStages', 'getStage', 'internalGetStage',
    'registerShaderMetaDataFromSource', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    self._noteCreation(QSSGProgramGenerator, lambda: Rituals.call(
        'ritual_ZN20QSSGProgramGeneratorC1Ev',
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

  @staticmethod
  def beginProgram(*__, **_) -> Never:
    """
    Qt's 'void
    QSSGProgramGenerator::beginProgram(QSSGShaderGeneratorStageFlags
    inEnabledStages)': names the enum 'QSSGShaderGeneratorStage', whose class
    cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGProgramGenerator.beginProgram' has no cute function yet. Qt's "
        "'void "
        "QSSGProgramGenerator::beginProgram(QSSGShaderGeneratorStageFlags "
        "inEnabledStages)': names the enum 'QSSGShaderGeneratorStage', "
        "whose class cannot be named here.")

  @staticmethod
  def compileGeneratedRhiShader(*__, **_) -> Never:
    """
    Qt's 'QSSGRhiShaderPipelinePtr
    QSSGProgramGenerator::compileGeneratedRhiShader(const QByteArray
    &inMaterialInfoString, const QSSGShaderFeatures &inFeatureSet,
    QSSGShaderLibraryManager &shaderLibraryManager, QSSGShaderCache
    &theCache, QSSGRhiShaderPipeline::StageFlags stageFlags, const
    QSSGUserShaderAugmentation &shaderAugmentation, int viewCount, bool
    perTargetCompilation)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGProgramGenerator.compileGeneratedRhiShader' has no cute "
        "function yet. Qt's 'QSSGRhiShaderPipelinePtr "
        "QSSGProgramGenerator::compileGeneratedRhiShader(const QByteArray "
        "&inMaterialInfoString, const QSSGShaderFeatures &inFeatureSet, "
        "QSSGShaderLibraryManager &shaderLibraryManager, QSSGShaderCache "
        "&theCache, QSSGRhiShaderPipeline::StageFlags stageFlags, const "
        "QSSGUserShaderAugmentation &shaderAugmentation, int viewCount, "
        "bool perTargetCompilation)': gives a type Python has no way to "
        "take yet.")

  @staticmethod
  def defaultFlags(*__, **_) -> Never:
    """
    Qt's 'QSSGShaderGeneratorStageFlags
    QSSGProgramGenerator::defaultFlags()': gives the enum
    'QSSGShaderGeneratorStage', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGProgramGenerator.defaultFlags' has no cute function yet. Qt's "
        "'QSSGShaderGeneratorStageFlags "
        "QSSGProgramGenerator::defaultFlags()': gives the enum "
        "'QSSGShaderGeneratorStage', whose class cannot be named here.")

  @staticmethod
  def getEnabledStages(*__, **_) -> Never:
    """
    Qt's 'QSSGShaderGeneratorStageFlags
    QSSGProgramGenerator::getEnabledStages() const': gives the enum
    'QSSGShaderGeneratorStage', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGProgramGenerator.getEnabledStages' has no cute function yet. "
        "Qt's 'QSSGShaderGeneratorStageFlags "
        "QSSGProgramGenerator::getEnabledStages() const': gives the enum "
        "'QSSGShaderGeneratorStage', whose class cannot be named here.")

  @staticmethod
  def getStage(*__, **_) -> Never:
    """
    Qt's 'QSSGStageGeneratorBase
    *QSSGProgramGenerator::getStage(QSSGShaderGeneratorStage inStage)': names
    the enum 'QSSGShaderGeneratorStage', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGProgramGenerator.getStage' has no cute function yet. Qt's "
        "'QSSGStageGeneratorBase "
        "*QSSGProgramGenerator::getStage(QSSGShaderGeneratorStage "
        "inStage)': names the enum 'QSSGShaderGeneratorStage', whose class "
        "cannot be named here.")

  @staticmethod
  def internalGetStage(*__, **_) -> Never:
    """
    Qt's 'QSSGStageGeneratorBase
    &QSSGProgramGenerator::internalGetStage(QSSGShaderGeneratorStage
    inStage)': names the enum 'QSSGShaderGeneratorStage', whose class cannot
    be named here.
    """
    raise NotImplementedError(
        "'QSSGProgramGenerator.internalGetStage' has no cute function yet. "
        "Qt's 'QSSGStageGeneratorBase "
        "&QSSGProgramGenerator::internalGetStage(QSSGShaderGeneratorStage "
        "inStage)': names the enum 'QSSGShaderGeneratorStage', whose class "
        "cannot be named here.")

  @staticmethod
  def registerShaderMetaDataFromSource(*__, **_) -> Never:
    """
    Qt's 'void QSSGProgramGenerator::registerShaderMetaDataFromSource(
    QSSGShaderResourceMergeContext *mergeContext, const QByteArray &contents,
    QSSGShaderGeneratorStage stage)': names the enum
    'QSSGShaderGeneratorStage', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGProgramGenerator.registerShaderMetaDataFromSource' has no "
        "cute function yet. Qt's 'void "
        "QSSGProgramGenerator::registerShaderMetaDataFromSource(QSSGShaderRe"
        "sourceMergeContext *mergeContext, const QByteArray &contents, "
        "QSSGShaderGeneratorStage stage)': names the enum "
        "'QSSGShaderGeneratorStage', whose class cannot be named here.")
