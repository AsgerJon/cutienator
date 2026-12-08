//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtCore/QSize>
#include <QtCore/QVector>
#include <QtCore/QString>

//  QSSGRenderShadowMap::QSSGRenderShadowMap(const QSSGRenderContextInterface
//      &inContext)
extern "C" Q_DECL_EXPORT
QSSGRenderShadowMap *ritual_ZN19QSSGRenderShadowMapC1ERK26QSSGRenderContextInterface(
    const QSSGRenderContextInterface *inContext) {
  return new QSSGRenderShadowMap(*inContext);
}

//  QSSGRenderShadowMap::~QSSGRenderShadowMap()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderShadowMapD1Ev(QSSGRenderShadowMap *self) {
  delete self;
}

//  void QSSGRenderShadowMap::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderShadowMap22releaseCachedResourcesEv(
    QSSGRenderShadowMap *self) {
  self->releaseCachedResources();
}

//  void QSSGRenderShadowMap::addShadowMaps(const QSSGShaderLightList
//      &renderableLights)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderShadowMap13addShadowMapsERK15QVarLengthArrayI15QSSGShaderLightLx16EE(
    QSSGRenderShadowMap *self,
    const QSSGShaderLightList *renderableLights) {
  self->addShadowMaps(*renderableLights);
}

//  QSSGShadowMapEntry *QSSGRenderShadowMap::shadowMapEntry(int lightIdx)
extern "C" Q_DECL_EXPORT
QSSGShadowMapEntry *ritual_ZN19QSSGRenderShadowMap14shadowMapEntryEi(
    QSSGRenderShadowMap *self,
    int lightIdx) {
  return self->shadowMapEntry(lightIdx);
}

//  QRhiTextureRenderTarget *QSSGRenderShadowMap::layerRenderTarget(int
//      layerIndex)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_ZN19QSSGRenderShadowMap17layerRenderTargetEi(
    QSSGRenderShadowMap *self,
    int layerIndex) {
  return self->layerRenderTarget(layerIndex);
}

//  QRhiRenderPassDescriptor
//      *QSSGRenderShadowMap::layerRenderPassDescriptor(int layerIndex)
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_ZN19QSSGRenderShadowMap25layerRenderPassDescriptorEi(
    QSSGRenderShadowMap *self,
    int layerIndex) {
  return self->layerRenderPassDescriptor(layerIndex);
}

//  QRhiTexture *QSSGRenderShadowMap::shadowMapAtlasTexture() const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZNK19QSSGRenderShadowMap21shadowMapAtlasTextureEv(
    const QSSGRenderShadowMap *self) {
  return self->shadowMapAtlasTexture();
}

//  QRhiTexture *QSSGRenderShadowMap::shadowMapBlueNoiseTexture() const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZNK19QSSGRenderShadowMap25shadowMapBlueNoiseTextureEv(
    const QSSGRenderShadowMap *self) {
  return self->shadowMapBlueNoiseTexture();
}

//  qsizetype QSSGRenderShadowMap::shadowMapEntryCount()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN19QSSGRenderShadowMap19shadowMapEntryCountEv(
    QSSGRenderShadowMap *self) {
  return self->shadowMapEntryCount();
}

//  QRhiShaderResourceBindings *QSSGRenderShadowMap::shadowClearSrb() const
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_ZNK19QSSGRenderShadowMap14shadowClearSrbEv(
    const QSSGRenderShadowMap *self) {
  return self->shadowClearSrb();
}

//  QSSGShadowMapEntry *QSSGRenderShadowMap::addShadowMap(quint32 lightIdx,
//      QSize size, QVector<QSSGShadowMapEntry::AtlasEntry> atlasEntries,
//      quint32 csmNumSplits, QRhiTexture::Format format, bool isPointLight,
//      const QString &renderNodeObjName)
extern "C" Q_DECL_EXPORT
QSSGShadowMapEntry *ritual_ZN19QSSGRenderShadowMap12addShadowMapEj5QSize5QListIN18QSSGShadowMapEntry10AtlasEntryEEjN11QRhiTexture6FormatEbRK7QString(
    QSSGRenderShadowMap *self,
    quint32 lightIdx,
    const QSize *size,
    const QVector<QSSGShadowMapEntry::AtlasEntry> *atlasEntries,
    quint32 csmNumSplits,
    QRhiTexture::Format format,
    bool isPointLight,
    const QString *renderNodeObjName) {
  return self->addShadowMap(
      lightIdx,
      *size,
      *atlasEntries,
      csmNumSplits,
      format,
      isPointLight,
      *renderNodeObjName);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qlist.h>

//  reads the data member const QSSGRenderContextInterface &
//      QSSGRenderShadowMap::m_context
extern "C" Q_DECL_EXPORT
const QSSGRenderContextInterface *ritual_get_19QSSGRenderShadowMap9m_context(
    QSSGRenderShadowMap *self) {
  return &(self->m_context);
}

//  reads the data member QVector<QSSGShadowMapEntry>
//      QSSGRenderShadowMap::m_shadowMapList
extern "C" Q_DECL_EXPORT
QList<QSSGShadowMapEntry> *ritual_get_19QSSGRenderShadowMap15m_shadowMapList(
    QSSGRenderShadowMap *self) {
  return &self->m_shadowMapList;
}

//  writes the data member QVector<QSSGShadowMapEntry>
//      QSSGRenderShadowMap::m_shadowMapList
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderShadowMap15m_shadowMapList(
    QSSGRenderShadowMap *self,
    const QList<QSSGShadowMapEntry> *value) {
  self->m_shadowMapList = *value;
}

//  reads the data member QVector<QRhiRenderBuffer *>
//      QSSGRenderShadowMap::m_layerDepthStencilBuffers
extern "C" Q_DECL_EXPORT
QList<QRhiRenderBuffer *> *ritual_get_19QSSGRenderShadowMap26m_layerDepthStencilBuffers(
    QSSGRenderShadowMap *self) {
  return &self->m_layerDepthStencilBuffers;
}

//  writes the data member QVector<QRhiRenderBuffer *>
//      QSSGRenderShadowMap::m_layerDepthStencilBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderShadowMap26m_layerDepthStencilBuffers(
    QSSGRenderShadowMap *self,
    const QList<QRhiRenderBuffer *> *value) {
  self->m_layerDepthStencilBuffers = *value;
}

//  reads the data member QVector<QRhiTextureRenderTarget *>
//      QSSGRenderShadowMap::m_layerRenderTargets
extern "C" Q_DECL_EXPORT
QList<QRhiTextureRenderTarget *> *ritual_get_19QSSGRenderShadowMap20m_layerRenderTargets(
    QSSGRenderShadowMap *self) {
  return &self->m_layerRenderTargets;
}

//  writes the data member QVector<QRhiTextureRenderTarget *>
//      QSSGRenderShadowMap::m_layerRenderTargets
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderShadowMap20m_layerRenderTargets(
    QSSGRenderShadowMap *self,
    const QList<QRhiTextureRenderTarget *> *value) {
  self->m_layerRenderTargets = *value;
}

//  reads the data member QVector<QRhiRenderPassDescriptor *>
//      QSSGRenderShadowMap::m_layerRenderPassDescriptors
extern "C" Q_DECL_EXPORT
QList<QRhiRenderPassDescriptor *> *ritual_get_19QSSGRenderShadowMap28m_layerRenderPassDescriptors(
    QSSGRenderShadowMap *self) {
  return &self->m_layerRenderPassDescriptors;
}

//  writes the data member QVector<QRhiRenderPassDescriptor *>
//      QSSGRenderShadowMap::m_layerRenderPassDescriptors
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderShadowMap28m_layerRenderPassDescriptors(
    QSSGRenderShadowMap *self,
    const QList<QRhiRenderPassDescriptor *> *value) {
  self->m_layerRenderPassDescriptors = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderShadowMap, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderShadowMap() {
  return new QMetaType(QMetaType::fromType<QSSGRenderShadowMap>());
}
