//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercodegenera
//  tor_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadercodegenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QByteArray>
#include <QtCore/QFlags>

//  QSSGProgramGenerator::QSSGProgramGenerator()
extern "C" Q_DECL_EXPORT
QSSGProgramGenerator *ritual_ZN20QSSGProgramGeneratorC1Ev() {
  return new QSSGProgramGenerator();
}

//  QSSGShaderGeneratorStageFlags QSSGProgramGenerator::defaultFlags()
extern "C" Q_DECL_EXPORT
int ritual_ZN20QSSGProgramGenerator12defaultFlagsEv() {
  return static_cast<int>(QSSGProgramGenerator::defaultFlags().toInt());
}

//  void QSSGProgramGenerator::linkStages()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGProgramGenerator10linkStagesEv(
    QSSGProgramGenerator *self) {
  self->linkStages();
}

//  void QSSGProgramGenerator::beginProgram(QSSGShaderGeneratorStageFlags
//      inEnabledStages)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGProgramGenerator12beginProgramE6QFlagsI24QSSGShaderGeneratorStageE(
    QSSGProgramGenerator *self,
    int inEnabledStages) {
  self->beginProgram(
      QFlags<QSSGShaderGeneratorStage>::fromInt(inEnabledStages));
}

//  QSSGShaderGeneratorStageFlags QSSGProgramGenerator::getEnabledStages()
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QSSGProgramGenerator16getEnabledStagesEv(
    const QSSGProgramGenerator *self) {
  return static_cast<int>(self->getEnabledStages().toInt());
}

//  QSSGStageGeneratorBase
//      &QSSGProgramGenerator::internalGetStage(QSSGShaderGeneratorStage
//      inStage)
extern "C" Q_DECL_EXPORT
QSSGStageGeneratorBase *ritual_ZN20QSSGProgramGenerator16internalGetStageE24QSSGShaderGeneratorStage(
    QSSGProgramGenerator *self,
    QSSGShaderGeneratorStage inStage) {
  return &(self->internalGetStage(inStage));
}

//  QSSGStageGeneratorBase
//      *QSSGProgramGenerator::getStage(QSSGShaderGeneratorStage inStage)
extern "C" Q_DECL_EXPORT
QSSGStageGeneratorBase *ritual_ZN20QSSGProgramGenerator8getStageE24QSSGShaderGeneratorStage(
    QSSGProgramGenerator *self,
    QSSGShaderGeneratorStage inStage) {
  return self->getStage(inStage);
}

//  void QSSGProgramGenerator::registerShaderMetaDataFromSource(QSSGShaderRes
//      ourceMergeContext *mergeContext, const QByteArray &contents,
//      QSSGShaderGeneratorStage stage)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGProgramGenerator32registerShaderMetaDataFromSourceEP30QSSGShaderResourceMergeContextRK10QByteArray24QSSGShaderGeneratorStage(
    QSSGProgramGenerator *self,
    QSSGShaderResourceMergeContext *mergeContext,
    const QByteArray *contents,
    QSSGShaderGeneratorStage stage) {
  self->registerShaderMetaDataFromSource(mergeContext, *contents, stage);
}

//  QSSGRhiShaderPipelinePtr
//      QSSGProgramGenerator::compileGeneratedRhiShader(const QByteArray
//      &inMaterialInfoString, const QSSGShaderFeatures &inFeatureSet,
//      QSSGShaderLibraryManager &shaderLibraryManager, QSSGShaderCache
//      &theCache, QSSGRhiShaderPipeline::StageFlags stageFlags, const
//      QSSGUserShaderAugmentation &shaderAugmentation, int viewCount, bool
//      perTargetCompilation)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipelinePtr *ritual_ZN20QSSGProgramGenerator25compileGeneratedRhiShaderERK10QByteArrayRK18QSSGShaderFeaturesR24QSSGShaderLibraryManagerR15QSSGShaderCache6QFlagsIN21QSSGRhiShaderPipeline9StageFlagEERK26QSSGUserShaderAugmentationib(
    QSSGProgramGenerator *self,
    const QByteArray *inMaterialInfoString,
    const QSSGShaderFeatures *inFeatureSet,
    QSSGShaderLibraryManager *shaderLibraryManager,
    QSSGShaderCache *theCache,
    int stageFlags,
    const QSSGUserShaderAugmentation *shaderAugmentation,
    int viewCount,
    bool perTargetCompilation) {
  return new QSSGRhiShaderPipelinePtr(
      self->compileGeneratedRhiShader(
          *inMaterialInfoString,
          *inFeatureSet,
          *shaderLibraryManager,
          *theCache,
          QFlags<QSSGRhiShaderPipeline::StageFlag>::fromInt(stageFlags),
          *shaderAugmentation,
          viewCount,
          perTargetCompilation));
}

//  a QSSGRhiShaderPipelinePtr a ritual of QSSGProgramGenerator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGProgramGenerator__QSSGRhiShaderPipelinePtr(
    QSSGRhiShaderPipelinePtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSSGVertexShaderGenerator
//      QSSGProgramGenerator::m_vs
extern "C" Q_DECL_EXPORT
QSSGVertexShaderGenerator *ritual_get_20QSSGProgramGenerator4m_vs(
    QSSGProgramGenerator *self) {
  return &self->m_vs;
}

//  writes the data member QSSGVertexShaderGenerator
//      QSSGProgramGenerator::m_vs
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGProgramGenerator4m_vs(
    QSSGProgramGenerator *self,
    const QSSGVertexShaderGenerator *value) {
  self->m_vs = *value;
}

//  reads the data member QSSGFragmentShaderGenerator
//      QSSGProgramGenerator::m_fs
extern "C" Q_DECL_EXPORT
QSSGFragmentShaderGenerator *ritual_get_20QSSGProgramGenerator4m_fs(
    QSSGProgramGenerator *self) {
  return &self->m_fs;
}

//  writes the data member QSSGFragmentShaderGenerator
//      QSSGProgramGenerator::m_fs
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGProgramGenerator4m_fs(
    QSSGProgramGenerator *self,
    const QSSGFragmentShaderGenerator *value) {
  self->m_fs = *value;
}

//  reads the data member QSSGShaderGeneratorStageFlags
//      QSSGProgramGenerator::m_enabledStages
extern "C" Q_DECL_EXPORT
int ritual_get_20QSSGProgramGenerator15m_enabledStages(
    QSSGProgramGenerator *self) {
  return static_cast<int>(self->m_enabledStages.toInt());
}

//  writes the data member QSSGShaderGeneratorStageFlags
//      QSSGProgramGenerator::m_enabledStages
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGProgramGenerator15m_enabledStages(
    QSSGProgramGenerator *self,
    int value) {
  self->m_enabledStages = QFlags<QSSGShaderGeneratorStage>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline *ritual_get_QSSGProgramGenerator__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiShaderPipeline> *ritual_share_QSSGProgramGenerator__ssp_QSSGRhiShaderPipeline(
    QSSGRhiShaderPipeline *self) {
  return new std::shared_ptr<QSSGRhiShaderPipeline>(self);
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGProgramGenerator__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGProgramGenerator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGProgramGenerator() {
  return new QMetaType(QMetaType::fromType<QSSGProgramGenerator>());
}
