//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterial_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderskymaterial_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qbytearray.h>
#include <QtGui/QMatrix4x4>
#include <QtCore/QVarLengthArray>
#include <QtCore/QByteArray>

//  QSSGRenderSkyMaterial::QSSGRenderSkyMaterial()
extern "C" Q_DECL_EXPORT
QSSGRenderSkyMaterial *ritual_ZN21QSSGRenderSkyMaterialC1Ev() {
  return new QSSGRenderSkyMaterial();
}

//  QSSGRenderSkyMaterial::~QSSGRenderSkyMaterial()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRenderSkyMaterialD1Ev(QSSGRenderSkyMaterial *self) {
  delete self;
}

//  QSSGRhiShaderPipelinePtr QSSGRenderSkyMaterial::ensurePipeline(const
//      QSSGRenderContextInterface &sgContext)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipelinePtr *ritual_ZN21QSSGRenderSkyMaterial14ensurePipelineERK26QSSGRenderContextInterface(
    QSSGRenderSkyMaterial *self,
    const QSSGRenderContextInterface *sgContext) {
  return new QSSGRhiShaderPipelinePtr(self->ensurePipeline(*sgContext));
}

//  QSSGRhiShaderPipelinePtr
//      QSSGRenderSkyMaterial::ensureBackgroundPipeline(const
//      QSSGRenderContextInterface &sgContext, const QSSGShaderFeatures
//      &tonemapFeatures, quint32 tonemapKey, int viewCount)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipelinePtr *ritual_ZN21QSSGRenderSkyMaterial24ensureBackgroundPipelineERK26QSSGRenderContextInterfaceRK18QSSGShaderFeaturesji(
    QSSGRenderSkyMaterial *self,
    const QSSGRenderContextInterface *sgContext,
    const QSSGShaderFeatures *tonemapFeatures,
    quint32 tonemapKey,
    int viewCount) {
  return new QSSGRhiShaderPipelinePtr(
      self->ensureBackgroundPipeline(
          *sgContext,
          *tonemapFeatures,
          tonemapKey,
          viewCount));
}

//  quint32 QSSGRenderSkyMaterial::updateUniforms(const
//      QSSGRenderContextInterface &sgContext, const QMatrix4x4 &mvp, const
//      QVarLengthArray<QMatrix4x4, 6> views)
extern "C" Q_DECL_EXPORT
quint32 ritual_ZN21QSSGRenderSkyMaterial14updateUniformsERK26QSSGRenderContextInterfaceRK10QMatrix4x415QVarLengthArrayIS3_Lx6EE(
    QSSGRenderSkyMaterial *self,
    const QSSGRenderContextInterface *sgContext,
    const QMatrix4x4 *mvp,
    const QVarLengthArray<QMatrix4x4, 6> *views) {
  return self->updateUniforms(*sgContext, *mvp, *views);
}

//  void QSSGRenderSkyMaterial::updateBackgroundUniforms(const
//      QSSGRenderContextInterface &sgContext, const
//      QVarLengthArray<QMatrix4x4, 2> &inverseProjections, const
//      QVarLengthArray<QMatrix4x4, 2> &viewRotations, float adjustY, float
//      exposure)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRenderSkyMaterial24updateBackgroundUniformsERK26QSSGRenderContextInterfaceRK15QVarLengthArrayI10QMatrix4x4Lx2EES7_ff(
    QSSGRenderSkyMaterial *self,
    const QSSGRenderContextInterface *sgContext,
    const QVarLengthArray<QMatrix4x4, 2> *inverseProjections,
    const QVarLengthArray<QMatrix4x4, 2> *viewRotations,
    float adjustY,
    float exposure) {
  self->updateBackgroundUniforms(
      *sgContext,
      *inverseProjections,
      *viewRotations,
      adjustY,
      exposure);
}

//  QSSGRhiShaderPipelinePtr QSSGRenderSkyMaterial::buildPipeline(const
//      QSSGRenderContextInterface &sgContext, QByteArray vertexShader, const
//      QSSGShaderCustomMaterialAdapter::StringPairList
//      &vertexViewDependentUniforms, const
//      QSSGShaderCustomMaterialAdapter::StringPairList &vertexUniforms,
//      const QByteArray &fragmentMainSnippet, const
//      QSSGShaderCustomMaterialAdapter::StringPairList &fragmentUniforms,
//      const QSSGShaderFeatures &features, int viewCount, const QByteArray
//      &cacheKeyTag)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipelinePtr *ritual_ZN21QSSGRenderSkyMaterial13buildPipelineERK26QSSGRenderContextInterface10QByteArrayRK15QVarLengthArrayISt4pairIS3_S3_ELx16EES9_RKS3_S9_RK18QSSGShaderFeaturesiSB_(
    QSSGRenderSkyMaterial *self,
    const QSSGRenderContextInterface *sgContext,
    const QByteArray *vertexShader,
    const QSSGShaderCustomMaterialAdapter::StringPairList *vertexViewDependentUniforms,
    const QSSGShaderCustomMaterialAdapter::StringPairList *vertexUniforms,
    const QByteArray *fragmentMainSnippet,
    const QSSGShaderCustomMaterialAdapter::StringPairList *fragmentUniforms,
    const QSSGShaderFeatures *features,
    int viewCount,
    const QByteArray *cacheKeyTag) {
  return new QSSGRhiShaderPipelinePtr(
      self->buildPipeline(
          *sgContext,
          *vertexShader,
          *vertexViewDependentUniforms,
          *vertexUniforms,
          *fragmentMainSnippet,
          *fragmentUniforms,
          *features,
          viewCount,
          *cacheKeyTag));
}

//  a QSSGRhiShaderPipelinePtr a ritual of QSSGRenderSkyMaterial gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderSkyMaterial__QSSGRhiShaderPipelinePtr(
    QSSGRhiShaderPipelinePtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#include <QtCore/qlist.h>

//  reads the data member int QSSGRenderSkyMaterial::radianceMapSize
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRenderSkyMaterial15radianceMapSize(
    QSSGRenderSkyMaterial *self) {
  return self->radianceMapSize;
}

//  writes the data member int QSSGRenderSkyMaterial::radianceMapSize
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial15radianceMapSize(
    QSSGRenderSkyMaterial *self,
    int value) {
  self->radianceMapSize = value;
}

//  reads the data member int QSSGRenderSkyMaterial::iblSampleCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRenderSkyMaterial14iblSampleCount(
    QSSGRenderSkyMaterial *self) {
  return self->iblSampleCount;
}

//  writes the data member int QSSGRenderSkyMaterial::iblSampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial14iblSampleCount(
    QSSGRenderSkyMaterial *self,
    int value) {
  self->iblSampleCount = value;
}

//  reads the data member int QSSGRenderSkyMaterial::iblSamplesPerFrame
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRenderSkyMaterial18iblSamplesPerFrame(
    QSSGRenderSkyMaterial *self) {
  return self->iblSamplesPerFrame;
}

//  writes the data member int QSSGRenderSkyMaterial::iblSamplesPerFrame
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial18iblSamplesPerFrame(
    QSSGRenderSkyMaterial *self,
    int value) {
  self->iblSamplesPerFrame = value;
}

//  reads the data member int QSSGRenderSkyMaterial::iblRenderFrames
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRenderSkyMaterial15iblRenderFrames(
    QSSGRenderSkyMaterial *self) {
  return self->iblRenderFrames;
}

//  writes the data member int QSSGRenderSkyMaterial::iblRenderFrames
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial15iblRenderFrames(
    QSSGRenderSkyMaterial *self,
    int value) {
  self->iblRenderFrames = value;
}

//  reads the data member SkyboxMode QSSGRenderSkyMaterial::skyboxMode
extern "C" Q_DECL_EXPORT
QSSGRenderSkyMaterial::SkyboxMode ritual_get_21QSSGRenderSkyMaterial10skyboxMode(
    QSSGRenderSkyMaterial *self) {
  return self->skyboxMode;
}

//  writes the data member SkyboxMode QSSGRenderSkyMaterial::skyboxMode
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial10skyboxMode(
    QSSGRenderSkyMaterial *self,
    QSSGRenderSkyMaterial::SkyboxMode value) {
  self->skyboxMode = value;
}

//  reads the data member bool QSSGRenderSkyMaterial::wantsMoreFrames
extern "C" Q_DECL_EXPORT
bool ritual_get_21QSSGRenderSkyMaterial15wantsMoreFrames(
    QSSGRenderSkyMaterial *self) {
  return self->wantsMoreFrames;
}

//  writes the data member bool QSSGRenderSkyMaterial::wantsMoreFrames
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial15wantsMoreFrames(
    QSSGRenderSkyMaterial *self,
    bool value) {
  self->wantsMoreFrames = value;
}

//  reads the data member bool QSSGRenderSkyMaterial::enableIBL
extern "C" Q_DECL_EXPORT
bool ritual_get_21QSSGRenderSkyMaterial9enableIBL(
    QSSGRenderSkyMaterial *self) {
  return self->enableIBL;
}

//  writes the data member bool QSSGRenderSkyMaterial::enableIBL
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial9enableIBL(
    QSSGRenderSkyMaterial *self,
    bool value) {
  self->enableIBL = value;
}

//  reads the data member QList<QSSGBaseTypeProperty>
//      QSSGRenderSkyMaterial::propertyUniforms
extern "C" Q_DECL_EXPORT
QList<QSSGBaseTypeProperty> *ritual_get_21QSSGRenderSkyMaterial16propertyUniforms(
    QSSGRenderSkyMaterial *self) {
  return &self->propertyUniforms;
}

//  writes the data member QList<QSSGBaseTypeProperty>
//      QSSGRenderSkyMaterial::propertyUniforms
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial16propertyUniforms(
    QSSGRenderSkyMaterial *self,
    const QList<QSSGBaseTypeProperty> *value) {
  self->propertyUniforms = *value;
}

//  reads the data member QByteArray
//      QSSGRenderSkyMaterial::fragmentShaderSource
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_21QSSGRenderSkyMaterial20fragmentShaderSource(
    QSSGRenderSkyMaterial *self) {
  return &self->fragmentShaderSource;
}

//  writes the data member QByteArray
//      QSSGRenderSkyMaterial::fragmentShaderSource
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial20fragmentShaderSource(
    QSSGRenderSkyMaterial *self,
    const QByteArray *value) {
  self->fragmentShaderSource = *value;
}

//  reads the data member QByteArray QSSGRenderSkyMaterial::shaderPathKey
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_21QSSGRenderSkyMaterial13shaderPathKey(
    QSSGRenderSkyMaterial *self) {
  return &self->shaderPathKey;
}

//  writes the data member QByteArray QSSGRenderSkyMaterial::shaderPathKey
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial13shaderPathKey(
    QSSGRenderSkyMaterial *self,
    const QByteArray *value) {
  self->shaderPathKey = *value;
}

//  reads the data member bool QSSGRenderSkyMaterial::isDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_21QSSGRenderSkyMaterial7isDirty(
    QSSGRenderSkyMaterial *self) {
  return self->isDirty;
}

//  writes the data member bool QSSGRenderSkyMaterial::isDirty
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial7isDirty(
    QSSGRenderSkyMaterial *self,
    bool value) {
  self->isDirty = value;
}

//  reads the data member bool QSSGRenderSkyMaterial::isFragmentShaderDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_21QSSGRenderSkyMaterial21isFragmentShaderDirty(
    QSSGRenderSkyMaterial *self) {
  return self->isFragmentShaderDirty;
}

//  writes the data member bool QSSGRenderSkyMaterial::isFragmentShaderDirty
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial21isFragmentShaderDirty(
    QSSGRenderSkyMaterial *self,
    bool value) {
  self->isFragmentShaderDirty = value;
}

//  reads the data member bool QSSGRenderSkyMaterial::isBackgroundShaderDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_21QSSGRenderSkyMaterial23isBackgroundShaderDirty(
    QSSGRenderSkyMaterial *self) {
  return self->isBackgroundShaderDirty;
}

//  writes the data member bool
//      QSSGRenderSkyMaterial::isBackgroundShaderDirty
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial23isBackgroundShaderDirty(
    QSSGRenderSkyMaterial *self,
    bool value) {
  self->isBackgroundShaderDirty = value;
}

//  reads the data member QSSGRhiShaderResourceBindingList
//      QSSGRenderSkyMaterial::bindings
extern "C" Q_DECL_EXPORT
QSSGRhiShaderResourceBindingList *ritual_get_21QSSGRenderSkyMaterial8bindings(
    QSSGRenderSkyMaterial *self) {
  return &self->bindings;
}

//  writes the data member QSSGRhiShaderResourceBindingList
//      QSSGRenderSkyMaterial::bindings
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial8bindings(
    QSSGRenderSkyMaterial *self,
    const QSSGRhiShaderResourceBindingList *value) {
  self->bindings = *value;
}

//  reads the data member QSSGRhiShaderResourceBindingList
//      QSSGRenderSkyMaterial::backgroundBindings
extern "C" Q_DECL_EXPORT
QSSGRhiShaderResourceBindingList *ritual_get_21QSSGRenderSkyMaterial18backgroundBindings(
    QSSGRenderSkyMaterial *self) {
  return &self->backgroundBindings;
}

//  writes the data member QSSGRhiShaderResourceBindingList
//      QSSGRenderSkyMaterial::backgroundBindings
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial18backgroundBindings(
    QSSGRenderSkyMaterial *self,
    const QSSGRhiShaderResourceBindingList *value) {
  self->backgroundBindings = *value;
}

//  reads the data member quint32
//      QSSGRenderSkyMaterial::m_backgroundTonemapKey
extern "C" Q_DECL_EXPORT
quint32 ritual_get_21QSSGRenderSkyMaterial22m_backgroundTonemapKey(
    QSSGRenderSkyMaterial *self) {
  return self->m_backgroundTonemapKey;
}

//  writes the data member quint32
//      QSSGRenderSkyMaterial::m_backgroundTonemapKey
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial22m_backgroundTonemapKey(
    QSSGRenderSkyMaterial *self,
    quint32 value) {
  self->m_backgroundTonemapKey = value;
}

//  reads the data member int QSSGRenderSkyMaterial::m_backgroundViewCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRenderSkyMaterial21m_backgroundViewCount(
    QSSGRenderSkyMaterial *self) {
  return self->m_backgroundViewCount;
}

//  writes the data member int QSSGRenderSkyMaterial::m_backgroundViewCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial21m_backgroundViewCount(
    QSSGRenderSkyMaterial *self,
    int value) {
  self->m_backgroundViewCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSSGRhiShaderPipelinePtr
//      QSSGRenderSkyMaterial::iblPassPipeline
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiShaderPipeline> *ritual_get_21QSSGRenderSkyMaterial15iblPassPipeline(
    QSSGRenderSkyMaterial *self) {
  return new std::shared_ptr<QSSGRhiShaderPipeline>(self->iblPassPipeline);
}

//  writes the data member QSSGRhiShaderPipelinePtr
//      QSSGRenderSkyMaterial::iblPassPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial15iblPassPipeline(
    QSSGRenderSkyMaterial *self,
    const std::shared_ptr<QSSGRhiShaderPipeline> *value) {
  self->iblPassPipeline = value ? *value : std::shared_ptr<QSSGRhiShaderPipeline>();
}

//  reads the data member QSSGRhiShaderPipelinePtr
//      QSSGRenderSkyMaterial::backgroundPipeline
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiShaderPipeline> *ritual_get_21QSSGRenderSkyMaterial18backgroundPipeline(
    QSSGRenderSkyMaterial *self) {
  return new std::shared_ptr<QSSGRhiShaderPipeline>(self->backgroundPipeline);
}

//  writes the data member QSSGRhiShaderPipelinePtr
//      QSSGRenderSkyMaterial::backgroundPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderSkyMaterial18backgroundPipeline(
    QSSGRenderSkyMaterial *self,
    const std::shared_ptr<QSSGRhiShaderPipeline> *value) {
  self->backgroundPipeline = value ? *value : std::shared_ptr<QSSGRhiShaderPipeline>();
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline *ritual_get_QSSGRenderSkyMaterial__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiShaderPipeline> *ritual_share_QSSGRenderSkyMaterial__ssp_QSSGRhiShaderPipeline(
    QSSGRhiShaderPipeline *self) {
  return new std::shared_ptr<QSSGRhiShaderPipeline>(self);
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderSkyMaterial__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderSkyMaterial, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderSkyMaterial() {
  return new QMetaType(QMetaType::fromType<QSSGRenderSkyMaterial>());
}
