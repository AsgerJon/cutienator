//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhieffectsystem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhieffectsystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiEffectSystem::QSSGRhiEffectSystem(const
//      std::shared_ptr<QSSGRenderContextInterface> &sgContext)
extern "C" Q_DECL_EXPORT
QSSGRhiEffectSystem *ritual_ZN19QSSGRhiEffectSystemC1ERKSt10shared_ptrI26QSSGRenderContextInterfaceE(
    const std::shared_ptr<QSSGRenderContextInterface> *sgContext) {
  return new QSSGRhiEffectSystem(*sgContext);
}

//  QSSGRhiEffectSystem::~QSSGRhiEffectSystem()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystemD1Ev(QSSGRhiEffectSystem *self) {
  delete self;
}

//  void QSSGRhiEffectSystem::setup(QSize outputSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystem5setupE5QSize(
    QSSGRhiEffectSystem *self,
    const QSize *outputSize) {
  self->setup(*outputSize);
}

//  QRhiTexture *QSSGRhiEffectSystem::process(const QSSGRenderLayer &layer,
//      QRhiTexture *inTexture, QRhiTexture *inDepthTexture, QRhiTexture
//      *inNormalTexture, QRhiTexture *inMotionVectorTexture)
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZN19QSSGRhiEffectSystem7processERK15QSSGRenderLayerP11QRhiTextureS4_S4_S4_(
    QSSGRhiEffectSystem *self,
    const QSSGRenderLayer *layer,
    QRhiTexture *inTexture,
    QRhiTexture *inDepthTexture,
    QRhiTexture *inNormalTexture,
    QRhiTexture *inMotionVectorTexture) {
  return self->process(
      *layer,
      inTexture,
      inDepthTexture,
      inNormalTexture,
      inMotionVectorTexture);
}

//  QSSGRenderTextureFormat::Format
//      QSSGRhiEffectSystem::overriddenOutputFormat(const QSSGRenderEffect
//      *inEffect)
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat::Format ritual_ZN19QSSGRhiEffectSystem22overriddenOutputFormatEPK16QSSGRenderEffect(
    const QSSGRenderEffect *inEffect) {
  return QSSGRhiEffectSystem::overriddenOutputFormat(inEffect);
}

//  QSSGRhiShaderPipelinePtr QSSGRhiEffectSystem::buildShaderForEffect(const
//      QSSGBindShader &inCmd, QSSGProgramGenerator &generator,
//      QSSGShaderLibraryManager &shaderLib, QSSGShaderCache &shaderCache,
//      bool isYUpInFramebuffer, int viewCount)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipelinePtr *ritual_ZN19QSSGRhiEffectSystem20buildShaderForEffectERK14QSSGBindShaderR20QSSGProgramGeneratorR24QSSGShaderLibraryManagerR15QSSGShaderCachebi(
    const QSSGBindShader *inCmd,
    QSSGProgramGenerator *generator,
    QSSGShaderLibraryManager *shaderLib,
    QSSGShaderCache *shaderCache,
    bool isYUpInFramebuffer,
    int viewCount) {
  return new QSSGRhiShaderPipelinePtr(
      QSSGRhiEffectSystem::buildShaderForEffect(
          *inCmd,
          *generator,
          *shaderLib,
          *shaderCache,
          isYUpInFramebuffer,
          viewCount));
}

//  void QSSGRhiEffectSystem::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystem16releaseResourcesEv(
    QSSGRhiEffectSystem *self) {
  self->releaseResources();
}

//  QSSGRhiEffectTexture *QSSGRhiEffectSystem::doRenderEffect(const
//      QSSGRenderEffect *inEffect, QSSGRhiEffectTexture *inTexture, quint8
//      viewCount)
extern "C" Q_DECL_EXPORT
QSSGRhiEffectTexture *ritual_ZN19QSSGRhiEffectSystem14doRenderEffectEPK16QSSGRenderEffectP20QSSGRhiEffectTextureh(
    QSSGRhiEffectSystem *self,
    const QSSGRenderEffect *inEffect,
    QSSGRhiEffectTexture *inTexture,
    quint8 viewCount) {
  return self->doRenderEffect(inEffect, inTexture, viewCount);
}

//  void QSSGRhiEffectSystem::allocateBufferCmd(const QSSGAllocateBuffer
//      *inCmd, QSSGRhiEffectTexture *inTexture, const QSSGRenderEffect
//      *inEffect, quint8 viewCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystem17allocateBufferCmdEPK18QSSGAllocateBufferP20QSSGRhiEffectTexturePK16QSSGRenderEffecth(
    QSSGRhiEffectSystem *self,
    const QSSGAllocateBuffer *inCmd,
    QSSGRhiEffectTexture *inTexture,
    const QSSGRenderEffect *inEffect,
    quint8 viewCount) {
  self->allocateBufferCmd(inCmd, inTexture, inEffect, viewCount);
}

//  void QSSGRhiEffectSystem::applyInstanceValueCmd(const
//      QSSGApplyInstanceValue *inCmd, const QSSGRenderEffect *inEffect)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystem21applyInstanceValueCmdEPK22QSSGApplyInstanceValuePK16QSSGRenderEffect(
    QSSGRhiEffectSystem *self,
    const QSSGApplyInstanceValue *inCmd,
    const QSSGRenderEffect *inEffect) {
  self->applyInstanceValueCmd(inCmd, inEffect);
}

//  void QSSGRhiEffectSystem::applyValueCmd(const QSSGApplyValue *inCmd,
//      const QSSGRenderEffect *inEffect)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystem13applyValueCmdEPK14QSSGApplyValuePK16QSSGRenderEffect(
    QSSGRhiEffectSystem *self,
    const QSSGApplyValue *inCmd,
    const QSSGRenderEffect *inEffect) {
  self->applyValueCmd(inCmd, inEffect);
}

//  void QSSGRhiEffectSystem::bindShaderCmd(const QSSGBindShader *inCmd,
//      const QSSGRenderEffect *inEffect, quint8 viewCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystem13bindShaderCmdEPK14QSSGBindShaderPK16QSSGRenderEffecth(
    QSSGRhiEffectSystem *self,
    const QSSGBindShader *inCmd,
    const QSSGRenderEffect *inEffect,
    quint8 viewCount) {
  self->bindShaderCmd(inCmd, inEffect, viewCount);
}

//  void QSSGRhiEffectSystem::renderCmd(const QSSGRenderEffect *inEffect,
//      QSSGRhiEffectTexture *inTexture, QSSGRhiEffectTexture *target, quint8
//      viewCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystem9renderCmdEPK16QSSGRenderEffectP20QSSGRhiEffectTextureS4_h(
    QSSGRhiEffectSystem *self,
    const QSSGRenderEffect *inEffect,
    QSSGRhiEffectTexture *inTexture,
    QSSGRhiEffectTexture *target,
    quint8 viewCount) {
  self->renderCmd(inEffect, inTexture, target, viewCount);
}

//  void QSSGRhiEffectSystem::addCommonEffectUniforms(const QSSGRenderEffect
//      *inEffect, const QSize &inputSize, const QSize &outputSize, quint8
//      viewCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystem23addCommonEffectUniformsEPK16QSSGRenderEffectRK5QSizeS5_h(
    QSSGRhiEffectSystem *self,
    const QSSGRenderEffect *inEffect,
    const QSize *inputSize,
    const QSize *outputSize,
    quint8 viewCount) {
  self->addCommonEffectUniforms(
      inEffect,
      *inputSize,
      *outputSize,
      viewCount);
}

//  void QSSGRhiEffectSystem::addTextureToShaderPipeline(const QByteArray
//      &name, QRhiTexture *texture, const QSSGRhiSamplerDescription
//      &samplerDesc)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystem26addTextureToShaderPipelineERK10QByteArrayP11QRhiTextureRK25QSSGRhiSamplerDescription(
    QSSGRhiEffectSystem *self,
    const QByteArray *name,
    QRhiTexture *texture,
    const QSSGRhiSamplerDescription *samplerDesc) {
  self->addTextureToShaderPipeline(*name, texture, *samplerDesc);
}

//  QSSGRhiEffectTexture *QSSGRhiEffectSystem::findTexture(const QByteArray
//      &bufferName)
extern "C" Q_DECL_EXPORT
QSSGRhiEffectTexture *ritual_ZN19QSSGRhiEffectSystem11findTextureERK10QByteArray(
    QSSGRhiEffectSystem *self,
    const QByteArray *bufferName) {
  return self->findTexture(*bufferName);
}

//  QSSGRhiEffectTexture *QSSGRhiEffectSystem::getTexture(const QByteArray
//      &bufferName, const QSize &size, QRhiTexture::Format format, bool
//      isFinalOutput, const QSSGRenderEffect *inEffect, quint8 viewCount)
extern "C" Q_DECL_EXPORT
QSSGRhiEffectTexture *ritual_ZN19QSSGRhiEffectSystem10getTextureERK10QByteArrayRK5QSizeN11QRhiTexture6FormatEbPK16QSSGRenderEffecth(
    QSSGRhiEffectSystem *self,
    const QByteArray *bufferName,
    const QSize *size,
    QRhiTexture::Format format,
    bool isFinalOutput,
    const QSSGRenderEffect *inEffect,
    quint8 viewCount) {
  return self->getTexture(
      *bufferName,
      *size,
      format,
      isFinalOutput,
      inEffect,
      viewCount);
}

//  void QSSGRhiEffectSystem::releaseTexture(QSSGRhiEffectTexture *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystem14releaseTextureEP20QSSGRhiEffectTexture(
    QSSGRhiEffectSystem *self,
    QSSGRhiEffectTexture *texture) {
  self->releaseTexture(texture);
}

//  void QSSGRhiEffectSystem::releaseTextures()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiEffectSystem15releaseTexturesEv(
    QSSGRhiEffectSystem *self) {
  self->releaseTextures();
}

//  a QSSGRhiShaderPipelinePtr a ritual of QSSGRhiEffectSystem gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRhiEffectSystem__QSSGRhiShaderPipelinePtr(
    QSSGRhiShaderPipelinePtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGRhiEffectSystem::QSSGRhiEffectSystem(const QSSGRhiEffectSystem
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRhiEffectSystem *ritual_ZN19QSSGRhiEffectSystemC1ERKS_(
    const QSSGRhiEffectSystem *other) {
  return new QSSGRhiEffectSystem(*other);
}

//  reads the data member QSize QSSGRhiEffectSystem::m_outSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_19QSSGRhiEffectSystem9m_outSize(
    QSSGRhiEffectSystem *self) {
  return &self->m_outSize;
}

//  writes the data member QSize QSSGRhiEffectSystem::m_outSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiEffectSystem9m_outSize(
    QSSGRhiEffectSystem *self,
    const QSize *value) {
  self->m_outSize = *value;
}

//  reads the data member QRhiTexture * QSSGRhiEffectSystem::m_depthTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_19QSSGRhiEffectSystem14m_depthTexture(
    QSSGRhiEffectSystem *self) {
  return self->m_depthTexture;
}

//  writes the data member QRhiTexture * QSSGRhiEffectSystem::m_depthTexture
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiEffectSystem14m_depthTexture(
    QSSGRhiEffectSystem *self,
    QRhiTexture *value) {
  self->m_depthTexture = value;
}

//  reads the data member QRhiTexture * QSSGRhiEffectSystem::m_normalTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_19QSSGRhiEffectSystem15m_normalTexture(
    QSSGRhiEffectSystem *self) {
  return self->m_normalTexture;
}

//  writes the data member QRhiTexture * QSSGRhiEffectSystem::m_normalTexture
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiEffectSystem15m_normalTexture(
    QSSGRhiEffectSystem *self,
    QRhiTexture *value) {
  self->m_normalTexture = value;
}

//  reads the data member QRhiTexture *
//      QSSGRhiEffectSystem::m_motionVectorTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_19QSSGRhiEffectSystem21m_motionVectorTexture(
    QSSGRhiEffectSystem *self) {
  return self->m_motionVectorTexture;
}

//  writes the data member QRhiTexture *
//      QSSGRhiEffectSystem::m_motionVectorTexture
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiEffectSystem21m_motionVectorTexture(
    QSSGRhiEffectSystem *self,
    QRhiTexture *value) {
  self->m_motionVectorTexture = value;
}

//  reads the data member QVector2D QSSGRhiEffectSystem::m_cameraClipRange
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_19QSSGRhiEffectSystem17m_cameraClipRange(
    QSSGRhiEffectSystem *self) {
  return &self->m_cameraClipRange;
}

//  writes the data member QVector2D QSSGRhiEffectSystem::m_cameraClipRange
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiEffectSystem17m_cameraClipRange(
    QSSGRhiEffectSystem *self,
    const QVector2D *value) {
  self->m_cameraClipRange = *value;
}

//  reads the data member int QSSGRhiEffectSystem::m_currentUbufIndex
extern "C" Q_DECL_EXPORT
int ritual_get_19QSSGRhiEffectSystem18m_currentUbufIndex(
    QSSGRhiEffectSystem *self) {
  return self->m_currentUbufIndex;
}

//  writes the data member int QSSGRhiEffectSystem::m_currentUbufIndex
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiEffectSystem18m_currentUbufIndex(
    QSSGRhiEffectSystem *self,
    int value) {
  self->m_currentUbufIndex = value;
}

//  reads the data member QSSGRhiShaderPipeline *
//      QSSGRhiEffectSystem::m_currentShaderPipeline
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline *ritual_get_19QSSGRhiEffectSystem23m_currentShaderPipeline(
    QSSGRhiEffectSystem *self) {
  return self->m_currentShaderPipeline;
}

//  writes the data member QSSGRhiShaderPipeline *
//      QSSGRhiEffectSystem::m_currentShaderPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiEffectSystem23m_currentShaderPipeline(
    QSSGRhiEffectSystem *self,
    QSSGRhiShaderPipeline *value) {
  self->m_currentShaderPipeline = value;
}

//  reads the data member char * QSSGRhiEffectSystem::m_currentUBufData
extern "C" Q_DECL_EXPORT
char *ritual_get_19QSSGRhiEffectSystem17m_currentUBufData(
    QSSGRhiEffectSystem *self) {
  return self->m_currentUBufData;
}

//  writes the data member char * QSSGRhiEffectSystem::m_currentUBufData
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiEffectSystem17m_currentUBufData(
    QSSGRhiEffectSystem *self,
    char *value) {
  self->m_currentUBufData = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#include <QtGui/QtGui>
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QByteArray, QSSGRhiTexture>
//      QSSGRhiEffectSystem::m_currentTextures
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QSSGRhiTexture> *ritual_get_19QSSGRhiEffectSystem17m_currentTextures(
    QSSGRhiEffectSystem *self) {
  return &self->m_currentTextures;
}

//  writes the data member QHash<QByteArray, QSSGRhiTexture>
//      QSSGRhiEffectSystem::m_currentTextures
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiEffectSystem17m_currentTextures(
    QSSGRhiEffectSystem *self,
    const QHash<QByteArray, QSSGRhiTexture> *value) {
  self->m_currentTextures = *value;
}

//  reads the data member QSet<QRhiTextureRenderTarget *>
//      QSSGRhiEffectSystem::m_pendingClears
extern "C" Q_DECL_EXPORT
QSet<QRhiTextureRenderTarget *> *ritual_get_19QSSGRhiEffectSystem15m_pendingClears(
    QSSGRhiEffectSystem *self) {
  return &self->m_pendingClears;
}

//  writes the data member QSet<QRhiTextureRenderTarget *>
//      QSSGRhiEffectSystem::m_pendingClears
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiEffectSystem15m_pendingClears(
    QSSGRhiEffectSystem *self,
    const QSet<QRhiTextureRenderTarget *> *value) {
  self->m_pendingClears = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>

//  reads the data member std::shared_ptr<QSSGRenderContextInterface>
//      QSSGRhiEffectSystem::m_sgContext
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderContextInterface> *ritual_get_19QSSGRhiEffectSystem11m_sgContext(
    QSSGRhiEffectSystem *self) {
  return new std::shared_ptr<QSSGRenderContextInterface>(self->m_sgContext);
}

//  writes the data member std::shared_ptr<QSSGRenderContextInterface>
//      QSSGRhiEffectSystem::m_sgContext
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiEffectSystem11m_sgContext(
    QSSGRhiEffectSystem *self,
    const std::shared_ptr<QSSGRenderContextInterface> *value) {
  self->m_sgContext = value ? *value : std::shared_ptr<QSSGRenderContextInterface>();
}

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRenderContextInterface *ritual_get_QSSGRhiEffectSystem__ssp_QSSGRenderContextInterface(
    std::shared_ptr<QSSGRenderContextInterface> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderContextInterface> *ritual_share_QSSGRhiEffectSystem__ssp_QSSGRenderContextInterface(
    QSSGRenderContextInterface *self) {
  return new std::shared_ptr<QSSGRenderContextInterface>(self);
}

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRhiEffectSystem__ssp_QSSGRenderContextInterface(
    std::shared_ptr<QSSGRenderContextInterface> *self) {
  delete self;
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline *ritual_get_QSSGRhiEffectSystem__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiShaderPipeline> *ritual_share_QSSGRhiEffectSystem__ssp_QSSGRhiShaderPipeline(
    QSSGRhiShaderPipeline *self) {
  return new std::shared_ptr<QSSGRhiShaderPipeline>(self);
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRhiEffectSystem__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiEffectSystem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiEffectSystem() {
  return new QMetaType(QMetaType::fromType<QSSGRhiEffectSystem>());
}
