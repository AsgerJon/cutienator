//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>

//  bool QSSGRenderLayer::isDirty(DirtyFlag dirtyFlag) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderLayer7isDirtyENS_9DirtyFlagE(
    const QSSGRenderLayer *self,
    QSSGRenderLayer::DirtyFlag dirtyFlag) {
  return self->isDirty(dirtyFlag);
}

//  void QSSGRenderLayer::markDirty(DirtyFlag dirtyFlag)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLayer9markDirtyENS_9DirtyFlagE(
    QSSGRenderLayer *self,
    QSSGRenderLayer::DirtyFlag dirtyFlag) {
  self->markDirty(dirtyFlag);
}

//  void QSSGRenderLayer::clearDirty(DirtyFlag dirtyFlag)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLayer10clearDirtyENS_9DirtyFlagE(
    QSSGRenderLayer *self,
    QSSGRenderLayer::DirtyFlag dirtyFlag) {
  self->clearDirty(dirtyFlag);
}

//  void QSSGRenderLayer::ref(QSSGRenderRoot *inRootNode)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLayer3refEP14QSSGRenderRoot(
    QSSGRenderLayer *self,
    QSSGRenderRoot *inRootNode) {
  self->ref(inRootNode);
}

//  bool QSSGRenderLayer::ssaoEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderLayer11ssaoEnabledEv(
    const QSSGRenderLayer *self) {
  return self->ssaoEnabled();
}

//  QSSGRenderLayer::QSSGRenderLayer()
extern "C" Q_DECL_EXPORT
QSSGRenderLayer *ritual_ZN15QSSGRenderLayerC1Ev() {
  return new QSSGRenderLayer();
}

//  QSSGRenderLayer::~QSSGRenderLayer()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLayerD1Ev(QSSGRenderLayer *self) {
  delete self;
}

//  void QSSGRenderLayer::setProbeOrientation(const QVector3D &angles)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLayer19setProbeOrientationERK9QVector3D(
    QSSGRenderLayer *self,
    const QVector3D *angles) {
  self->setProbeOrientation(*angles);
}

//  void QSSGRenderLayer::addEffect(QSSGRenderEffect &inEffect)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLayer9addEffectER16QSSGRenderEffect(
    QSSGRenderLayer *self,
    QSSGRenderEffect *inEffect) {
  self->addEffect(*inEffect);
}

//  bool QSSGRenderLayer::hasEffect(QSSGRenderEffect *inEffect) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderLayer9hasEffectEP16QSSGRenderEffect(
    const QSSGRenderLayer *self,
    QSSGRenderEffect *inEffect) {
  return self->hasEffect(inEffect);
}

//  void QSSGRenderLayer::setImportScene(QSSGRenderNode &rootNode)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLayer14setImportSceneER14QSSGRenderNode(
    QSSGRenderLayer *self,
    QSSGRenderNode *rootNode) {
  self->setImportScene(*rootNode);
}

//  void QSSGRenderLayer::removeImportScene(QSSGRenderNode &importedNode)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRenderLayer17removeImportSceneER14QSSGRenderNode(
    QSSGRenderLayer *self,
    QSSGRenderNode *importedNode) {
  self->removeImportScene(*importedNode);
}

//  bool QSSGRenderLayer::isMsaaEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderLayer13isMsaaEnabledEv(
    const QSSGRenderLayer *self) {
  return self->isMsaaEnabled();
}

//  bool QSSGRenderLayer::isSsaaEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderLayer13isSsaaEnabledEv(
    const QSSGRenderLayer *self) {
  return self->isSsaaEnabled();
}

//  bool QSSGRenderLayer::isProgressiveAAEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderLayer22isProgressiveAAEnabledEv(
    const QSSGRenderLayer *self) {
  return self->isProgressiveAAEnabled();
}

//  bool QSSGRenderLayer::isTemporalAAEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderLayer19isTemporalAAEnabledEv(
    const QSSGRenderLayer *self) {
  return self->isTemporalAAEnabled();
}

//  float
//      QSSGRenderLayer::ssaaMultiplierForQuality(QSSGRenderLayer::AAQuality
//      quality)
extern "C" Q_DECL_EXPORT
float ritual_ZN15QSSGRenderLayer24ssaaMultiplierForQualityENS_9AAQualityE(
    QSSGRenderLayer::AAQuality quality) {
  return QSSGRenderLayer::ssaaMultiplierForQuality(quality);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QSSGRenderRoot * QSSGRenderLayer::rootNode
extern "C" Q_DECL_EXPORT
QSSGRenderRoot *ritual_get_15QSSGRenderLayer8rootNode(
    QSSGRenderLayer *self) {
  return self->rootNode;
}

//  writes the data member QSSGRenderRoot * QSSGRenderLayer::rootNode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer8rootNode(
    QSSGRenderLayer *self,
    QSSGRenderRoot *value) {
  self->rootNode = value;
}

//  reads the data member QSSGRenderEffect * QSSGRenderLayer::firstEffect
extern "C" Q_DECL_EXPORT
QSSGRenderEffect *ritual_get_15QSSGRenderLayer11firstEffect(
    QSSGRenderLayer *self) {
  return self->firstEffect;
}

//  writes the data member QSSGRenderEffect * QSSGRenderLayer::firstEffect
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer11firstEffect(
    QSSGRenderLayer *self,
    QSSGRenderEffect *value) {
  self->firstEffect = value;
}

//  reads the data member QSSGLayerRenderData * QSSGRenderLayer::renderData
extern "C" Q_DECL_EXPORT
QSSGLayerRenderData *ritual_get_15QSSGRenderLayer10renderData(
    QSSGRenderLayer *self) {
  return self->renderData;
}

//  writes the data member QSSGLayerRenderData * QSSGRenderLayer::renderData
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10renderData(
    QSSGRenderLayer *self,
    QSSGLayerRenderData *value) {
  self->renderData = value;
}

//  reads the data member QSSGRenderLayer::AAMode
//      QSSGRenderLayer::antialiasingMode
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::AAMode ritual_get_15QSSGRenderLayer16antialiasingMode(
    QSSGRenderLayer *self) {
  return self->antialiasingMode;
}

//  writes the data member QSSGRenderLayer::AAMode
//      QSSGRenderLayer::antialiasingMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer16antialiasingMode(
    QSSGRenderLayer *self,
    QSSGRenderLayer::AAMode value) {
  self->antialiasingMode = value;
}

//  reads the data member QSSGRenderLayer::AAQuality
//      QSSGRenderLayer::antialiasingQuality
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::AAQuality ritual_get_15QSSGRenderLayer19antialiasingQuality(
    QSSGRenderLayer *self) {
  return self->antialiasingQuality;
}

//  writes the data member QSSGRenderLayer::AAQuality
//      QSSGRenderLayer::antialiasingQuality
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer19antialiasingQuality(
    QSSGRenderLayer *self,
    QSSGRenderLayer::AAQuality value) {
  self->antialiasingQuality = value;
}

//  reads the data member QVector4D QSSGRenderLayer::currentAndLastJitter
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_15QSSGRenderLayer20currentAndLastJitter(
    QSSGRenderLayer *self) {
  return &self->currentAndLastJitter;
}

//  writes the data member QVector4D QSSGRenderLayer::currentAndLastJitter
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer20currentAndLastJitter(
    QSSGRenderLayer *self,
    const QVector4D *value) {
  self->currentAndLastJitter = *value;
}

//  reads the data member QSSGRenderLayer::Background
//      QSSGRenderLayer::background
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::Background ritual_get_15QSSGRenderLayer10background(
    QSSGRenderLayer *self) {
  return self->background;
}

//  writes the data member QSSGRenderLayer::Background
//      QSSGRenderLayer::background
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10background(
    QSSGRenderLayer *self,
    QSSGRenderLayer::Background value) {
  self->background = value;
}

//  reads the data member QVector3D QSSGRenderLayer::clearColor
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_15QSSGRenderLayer10clearColor(QSSGRenderLayer *self) {
  return &self->clearColor;
}

//  writes the data member QVector3D QSSGRenderLayer::clearColor
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10clearColor(
    QSSGRenderLayer *self,
    const QVector3D *value) {
  self->clearColor = *value;
}

//  reads the data member FlagT QSSGRenderLayer::m_layerDirtyFlags
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::FlagT ritual_get_15QSSGRenderLayer17m_layerDirtyFlags(
    QSSGRenderLayer *self) {
  return self->m_layerDirtyFlags;
}

//  writes the data member FlagT QSSGRenderLayer::m_layerDirtyFlags
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer17m_layerDirtyFlags(
    QSSGRenderLayer *self,
    QSSGRenderLayer::FlagT value) {
  self->m_layerDirtyFlags = value;
}

//  reads the data member quint8 QSSGRenderLayer::viewCount
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QSSGRenderLayer9viewCount(QSSGRenderLayer *self) {
  return self->viewCount;
}

//  writes the data member quint8 QSSGRenderLayer::viewCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer9viewCount(
    QSSGRenderLayer *self,
    quint8 value) {
  self->viewCount = value;
}

//  reads the data member float QSSGRenderLayer::aoStrength
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer10aoStrength(QSSGRenderLayer *self) {
  return self->aoStrength;
}

//  writes the data member float QSSGRenderLayer::aoStrength
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10aoStrength(
    QSSGRenderLayer *self,
    float value) {
  self->aoStrength = value;
}

//  reads the data member float QSSGRenderLayer::aoDistance
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer10aoDistance(QSSGRenderLayer *self) {
  return self->aoDistance;
}

//  writes the data member float QSSGRenderLayer::aoDistance
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10aoDistance(
    QSSGRenderLayer *self,
    float value) {
  self->aoDistance = value;
}

//  reads the data member float QSSGRenderLayer::aoSoftness
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer10aoSoftness(QSSGRenderLayer *self) {
  return self->aoSoftness;
}

//  writes the data member float QSSGRenderLayer::aoSoftness
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10aoSoftness(
    QSSGRenderLayer *self,
    float value) {
  self->aoSoftness = value;
}

//  reads the data member float QSSGRenderLayer::aoBias
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer6aoBias(QSSGRenderLayer *self) {
  return self->aoBias;
}

//  writes the data member float QSSGRenderLayer::aoBias
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer6aoBias(
    QSSGRenderLayer *self,
    float value) {
  self->aoBias = value;
}

//  reads the data member qint32 QSSGRenderLayer::aoSamplerate
extern "C" Q_DECL_EXPORT
qint32 ritual_get_15QSSGRenderLayer12aoSamplerate(QSSGRenderLayer *self) {
  return self->aoSamplerate;
}

//  writes the data member qint32 QSSGRenderLayer::aoSamplerate
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer12aoSamplerate(
    QSSGRenderLayer *self,
    qint32 value) {
  self->aoSamplerate = value;
}

//  reads the data member bool QSSGRenderLayer::aoDither
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer8aoDither(QSSGRenderLayer *self) {
  return self->aoDither;
}

//  writes the data member bool QSSGRenderLayer::aoDither
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer8aoDither(
    QSSGRenderLayer *self,
    bool value) {
  self->aoDither = value;
}

//  reads the data member bool QSSGRenderLayer::aoEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer9aoEnabled(QSSGRenderLayer *self) {
  return self->aoEnabled;
}

//  writes the data member bool QSSGRenderLayer::aoEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer9aoEnabled(
    QSSGRenderLayer *self,
    bool value) {
  self->aoEnabled = value;
}

//  reads the data member QSSGRenderImage * QSSGRenderLayer::lightProbe
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_15QSSGRenderLayer10lightProbe(
    QSSGRenderLayer *self) {
  return self->lightProbe;
}

//  writes the data member QSSGRenderImage * QSSGRenderLayer::lightProbe
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10lightProbe(
    QSSGRenderLayer *self,
    QSSGRenderImage *value) {
  self->lightProbe = value;
}

//  reads the data member QSSGRenderSkyMaterial *
//      QSSGRenderLayer::skyMaterial
extern "C" Q_DECL_EXPORT
QSSGRenderSkyMaterial *ritual_get_15QSSGRenderLayer11skyMaterial(
    QSSGRenderLayer *self) {
  return self->skyMaterial;
}

//  writes the data member QSSGRenderSkyMaterial *
//      QSSGRenderLayer::skyMaterial
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer11skyMaterial(
    QSSGRenderLayer *self,
    QSSGRenderSkyMaterial *value) {
  self->skyMaterial = value;
}

//  reads the data member QSSGRenderImage * QSSGRenderLayer::skyBoxCubeMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_15QSSGRenderLayer13skyBoxCubeMap(
    QSSGRenderLayer *self) {
  return self->skyBoxCubeMap;
}

//  writes the data member QSSGRenderImage * QSSGRenderLayer::skyBoxCubeMap
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer13skyBoxCubeMap(
    QSSGRenderLayer *self,
    QSSGRenderImage *value) {
  self->skyBoxCubeMap = value;
}

//  reads the data member TAAMode QSSGRenderLayer::temporalAAMode
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::TAAMode ritual_get_15QSSGRenderLayer14temporalAAMode(
    QSSGRenderLayer *self) {
  return self->temporalAAMode;
}

//  writes the data member TAAMode QSSGRenderLayer::temporalAAMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer14temporalAAMode(
    QSSGRenderLayer *self,
    QSSGRenderLayer::TAAMode value) {
  self->temporalAAMode = value;
}

//  reads the data member float QSSGRenderLayer::temporalAAStrength
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer18temporalAAStrength(
    QSSGRenderLayer *self) {
  return self->temporalAAStrength;
}

//  writes the data member float QSSGRenderLayer::temporalAAStrength
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer18temporalAAStrength(
    QSSGRenderLayer *self,
    float value) {
  self->temporalAAStrength = value;
}

//  reads the data member float QSSGRenderLayer::ssaaMultiplier
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer14ssaaMultiplier(QSSGRenderLayer *self) {
  return self->ssaaMultiplier;
}

//  writes the data member float QSSGRenderLayer::ssaaMultiplier
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer14ssaaMultiplier(
    QSSGRenderLayer *self,
    float value) {
  self->ssaaMultiplier = value;
}

//  reads the data member bool QSSGRenderLayer::specularAAEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer17specularAAEnabled(QSSGRenderLayer *self) {
  return self->specularAAEnabled;
}

//  writes the data member bool QSSGRenderLayer::specularAAEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer17specularAAEnabled(
    QSSGRenderLayer *self,
    bool value) {
  self->specularAAEnabled = value;
}

//  reads the data member OITMethod QSSGRenderLayer::oitMethod
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::OITMethod ritual_get_15QSSGRenderLayer9oitMethod(
    QSSGRenderLayer *self) {
  return self->oitMethod;
}

//  writes the data member OITMethod QSSGRenderLayer::oitMethod
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer9oitMethod(
    QSSGRenderLayer *self,
    QSSGRenderLayer::OITMethod value) {
  self->oitMethod = value;
}

//  reads the data member bool QSSGRenderLayer::oitMethodDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer14oitMethodDirty(QSSGRenderLayer *self) {
  return self->oitMethodDirty;
}

//  writes the data member bool QSSGRenderLayer::oitMethodDirty
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer14oitMethodDirty(
    QSSGRenderLayer *self,
    bool value) {
  self->oitMethodDirty = value;
}

//  reads the data member int QSSGRenderLayer::oitNodeCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QSSGRenderLayer12oitNodeCount(QSSGRenderLayer *self) {
  return self->oitNodeCount;
}

//  writes the data member int QSSGRenderLayer::oitNodeCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer12oitNodeCount(
    QSSGRenderLayer *self,
    int value) {
  self->oitNodeCount = value;
}

//  reads the data member bool QSSGRenderLayer::temporalAAIsActive
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer18temporalAAIsActive(
    QSSGRenderLayer *self) {
  return self->temporalAAIsActive;
}

//  writes the data member bool QSSGRenderLayer::temporalAAIsActive
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer18temporalAAIsActive(
    QSSGRenderLayer *self,
    bool value) {
  self->temporalAAIsActive = value;
}

//  reads the data member bool QSSGRenderLayer::progressiveAAIsActive
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer21progressiveAAIsActive(
    QSSGRenderLayer *self) {
  return self->progressiveAAIsActive;
}

//  writes the data member bool QSSGRenderLayer::progressiveAAIsActive
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer21progressiveAAIsActive(
    QSSGRenderLayer *self,
    bool value) {
  self->progressiveAAIsActive = value;
}

//  reads the data member uint QSSGRenderLayer::tempAAPassIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSSGRenderLayer15tempAAPassIndex(QSSGRenderLayer *self) {
  return self->tempAAPassIndex;
}

//  writes the data member uint QSSGRenderLayer::tempAAPassIndex
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer15tempAAPassIndex(
    QSSGRenderLayer *self,
    uint value) {
  self->tempAAPassIndex = value;
}

//  reads the data member uint QSSGRenderLayer::progAAPassIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSSGRenderLayer15progAAPassIndex(QSSGRenderLayer *self) {
  return self->progAAPassIndex;
}

//  writes the data member uint QSSGRenderLayer::progAAPassIndex
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer15progAAPassIndex(
    QSSGRenderLayer *self,
    uint value) {
  self->progAAPassIndex = value;
}

//  reads the data member RenderOverridesT QSSGRenderLayer::renderOverrides
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::RenderOverridesT ritual_get_15QSSGRenderLayer15renderOverrides(
    QSSGRenderLayer *self) {
  return self->renderOverrides;
}

//  writes the data member RenderOverridesT QSSGRenderLayer::renderOverrides
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer15renderOverrides(
    QSSGRenderLayer *self,
    QSSGRenderLayer::RenderOverridesT value) {
  self->renderOverrides = value;
}

//  reads the data member TonemapMode QSSGRenderLayer::tonemapMode
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::TonemapMode ritual_get_15QSSGRenderLayer11tonemapMode(
    QSSGRenderLayer *self) {
  return self->tonemapMode;
}

//  writes the data member TonemapMode QSSGRenderLayer::tonemapMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer11tonemapMode(
    QSSGRenderLayer *self,
    QSSGRenderLayer::TonemapMode value) {
  self->tonemapMode = value;
}

//  reads the data member LayerFlags QSSGRenderLayer::layerFlags
extern "C" Q_DECL_EXPORT
int ritual_get_15QSSGRenderLayer10layerFlags(QSSGRenderLayer *self) {
  return static_cast<int>(self->layerFlags.toInt());
}

//  writes the data member LayerFlags QSSGRenderLayer::layerFlags
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer10layerFlags(
    QSSGRenderLayer *self,
    int value) {
  self->layerFlags = QFlags<QSSGRenderLayer::LayerFlag>::fromInt(value);
}

//  reads the data member QRhiShaderResourceBindings *
//      QSSGRenderLayer::skyBoxSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_15QSSGRenderLayer9skyBoxSrb(
    QSSGRenderLayer *self) {
  return self->skyBoxSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSSGRenderLayer::skyBoxSrb
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer9skyBoxSrb(
    QSSGRenderLayer *self,
    QRhiShaderResourceBindings *value) {
  self->skyBoxSrb = value;
}

//  reads the data member bool QSSGRenderLayer::skyBoxIsRgbe8
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer13skyBoxIsRgbe8(QSSGRenderLayer *self) {
  return self->skyBoxIsRgbe8;
}

//  writes the data member bool QSSGRenderLayer::skyBoxIsRgbe8
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer13skyBoxIsRgbe8(
    QSSGRenderLayer *self,
    bool value) {
  self->skyBoxIsRgbe8 = value;
}

//  reads the data member bool QSSGRenderLayer::skyBoxIsSrgb
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer12skyBoxIsSrgb(QSSGRenderLayer *self) {
  return self->skyBoxIsSrgb;
}

//  writes the data member bool QSSGRenderLayer::skyBoxIsSrgb
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer12skyBoxIsSrgb(
    QSSGRenderLayer *self,
    bool value) {
  self->skyBoxIsSrgb = value;
}

//  reads the data member float QSSGRenderLayer::skyboxBlurAmount
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer16skyboxBlurAmount(QSSGRenderLayer *self) {
  return self->skyboxBlurAmount;
}

//  writes the data member float QSSGRenderLayer::skyboxBlurAmount
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer16skyboxBlurAmount(
    QSSGRenderLayer *self,
    float value) {
  self->skyboxBlurAmount = value;
}

//  reads the data member bool QSSGRenderLayer::gridEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer11gridEnabled(QSSGRenderLayer *self) {
  return self->gridEnabled;
}

//  writes the data member bool QSSGRenderLayer::gridEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer11gridEnabled(
    QSSGRenderLayer *self,
    bool value) {
  self->gridEnabled = value;
}

//  reads the data member float QSSGRenderLayer::gridScale
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderLayer9gridScale(QSSGRenderLayer *self) {
  return self->gridScale;
}

//  writes the data member float QSSGRenderLayer::gridScale
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer9gridScale(
    QSSGRenderLayer *self,
    float value) {
  self->gridScale = value;
}

//  reads the data member quint32 QSSGRenderLayer::gridFlags
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QSSGRenderLayer9gridFlags(QSSGRenderLayer *self) {
  return self->gridFlags;
}

//  writes the data member quint32 QSSGRenderLayer::gridFlags
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer9gridFlags(
    QSSGRenderLayer *self,
    quint32 value) {
  self->gridFlags = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSSGRenderLayer::gridSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_15QSSGRenderLayer7gridSrb(
    QSSGRenderLayer *self) {
  return self->gridSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSSGRenderLayer::gridSrb
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer7gridSrb(
    QSSGRenderLayer *self,
    QRhiShaderResourceBindings *value) {
  self->gridSrb = value;
}

//  reads the data member QRect QSSGRenderLayer::scissorRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_15QSSGRenderLayer11scissorRect(QSSGRenderLayer *self) {
  return &self->scissorRect;
}

//  writes the data member QRect QSSGRenderLayer::scissorRect
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer11scissorRect(
    QSSGRenderLayer *self,
    const QRect *value) {
  self->scissorRect = *value;
}

//  reads the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderLayer::resourceLoaders
extern "C" Q_DECL_EXPORT
QList<QSSGRenderGraphObject *> *ritual_get_15QSSGRenderLayer15resourceLoaders(
    QSSGRenderLayer *self) {
  return &self->resourceLoaders;
}

//  writes the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderLayer::resourceLoaders
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer15resourceLoaders(
    QSSGRenderLayer *self,
    const QList<QSSGRenderGraphObject *> *value) {
  self->resourceLoaders = *value;
}

//  reads the data member MaterialDebugMode QSSGRenderLayer::debugMode
extern "C" Q_DECL_EXPORT
QSSGRenderLayer::MaterialDebugMode ritual_get_15QSSGRenderLayer9debugMode(
    QSSGRenderLayer *self) {
  return self->debugMode;
}

//  writes the data member MaterialDebugMode QSSGRenderLayer::debugMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer9debugMode(
    QSSGRenderLayer *self,
    QSSGRenderLayer::MaterialDebugMode value) {
  self->debugMode = value;
}

//  reads the data member bool QSSGRenderLayer::wireframeMode
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer13wireframeMode(QSSGRenderLayer *self) {
  return self->wireframeMode;
}

//  writes the data member bool QSSGRenderLayer::wireframeMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer13wireframeMode(
    QSSGRenderLayer *self,
    bool value) {
  self->wireframeMode = value;
}

//  reads the data member bool
//      QSSGRenderLayer::drawDirectionalLightShadowBoxes
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer31drawDirectionalLightShadowBoxes(
    QSSGRenderLayer *self) {
  return self->drawDirectionalLightShadowBoxes;
}

//  writes the data member bool
//      QSSGRenderLayer::drawDirectionalLightShadowBoxes
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer31drawDirectionalLightShadowBoxes(
    QSSGRenderLayer *self,
    bool value) {
  self->drawDirectionalLightShadowBoxes = value;
}

//  reads the data member bool QSSGRenderLayer::drawPointLightShadowBoxes
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer25drawPointLightShadowBoxes(
    QSSGRenderLayer *self) {
  return self->drawPointLightShadowBoxes;
}

//  writes the data member bool QSSGRenderLayer::drawPointLightShadowBoxes
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer25drawPointLightShadowBoxes(
    QSSGRenderLayer *self,
    bool value) {
  self->drawPointLightShadowBoxes = value;
}

//  reads the data member bool QSSGRenderLayer::drawShadowCastingBounds
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer23drawShadowCastingBounds(
    QSSGRenderLayer *self) {
  return self->drawShadowCastingBounds;
}

//  writes the data member bool QSSGRenderLayer::drawShadowCastingBounds
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer23drawShadowCastingBounds(
    QSSGRenderLayer *self,
    bool value) {
  self->drawShadowCastingBounds = value;
}

//  reads the data member bool QSSGRenderLayer::drawShadowReceivingBounds
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer25drawShadowReceivingBounds(
    QSSGRenderLayer *self) {
  return self->drawShadowReceivingBounds;
}

//  writes the data member bool QSSGRenderLayer::drawShadowReceivingBounds
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer25drawShadowReceivingBounds(
    QSSGRenderLayer *self,
    bool value) {
  self->drawShadowReceivingBounds = value;
}

//  reads the data member bool QSSGRenderLayer::drawCascades
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer12drawCascades(QSSGRenderLayer *self) {
  return self->drawCascades;
}

//  writes the data member bool QSSGRenderLayer::drawCascades
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer12drawCascades(
    QSSGRenderLayer *self,
    bool value) {
  self->drawCascades = value;
}

//  reads the data member bool QSSGRenderLayer::drawSceneCascadeIntersection
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer28drawSceneCascadeIntersection(
    QSSGRenderLayer *self) {
  return self->drawSceneCascadeIntersection;
}

//  writes the data member bool QSSGRenderLayer::drawSceneCascadeIntersection
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer28drawSceneCascadeIntersection(
    QSSGRenderLayer *self,
    bool value) {
  self->drawSceneCascadeIntersection = value;
}

//  reads the data member bool QSSGRenderLayer::disableShadowCameraUpdate
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer25disableShadowCameraUpdate(
    QSSGRenderLayer *self) {
  return self->disableShadowCameraUpdate;
}

//  writes the data member bool QSSGRenderLayer::disableShadowCameraUpdate
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer25disableShadowCameraUpdate(
    QSSGRenderLayer *self,
    bool value) {
  self->disableShadowCameraUpdate = value;
}

//  reads the data member bool QSSGRenderLayer::drawCulledObjects
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderLayer17drawCulledObjects(QSSGRenderLayer *self) {
  return self->drawCulledObjects;
}

//  writes the data member bool QSSGRenderLayer::drawCulledObjects
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer17drawCulledObjects(
    QSSGRenderLayer *self,
    bool value) {
  self->drawCulledObjects = value;
}

//  reads the data member QString QSSGRenderLayer::lightmapSource
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QSSGRenderLayer14lightmapSource(
    QSSGRenderLayer *self) {
  return new QString(self->lightmapSource);
}

//  writes the data member QString QSSGRenderLayer::lightmapSource
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer14lightmapSource(
    QSSGRenderLayer *self,
    const QString *value) {
  self->lightmapSource = *value;
}

//  reads the data member QSSGRenderNode * QSSGRenderLayer::importSceneNode
extern "C" Q_DECL_EXPORT
QSSGRenderNode *ritual_get_15QSSGRenderLayer15importSceneNode(
    QSSGRenderLayer *self) {
  return self->importSceneNode;
}

//  writes the data member QSSGRenderNode * QSSGRenderLayer::importSceneNode
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderLayer15importSceneNode(
    QSSGRenderLayer *self,
    QSSGRenderNode *value) {
  self->importSceneNode = value;
}

//  QList<QSSGRenderLayer *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderLayer *> *ritual_list_make_QSSGRenderLayer_ptr() {
  return new QList<QSSGRenderLayer *>();
}

//  void QList<QSSGRenderLayer *>::append(const QSSGRenderLayer * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderLayer_ptr(
    QList<QSSGRenderLayer *> *self,
    QSSGRenderLayer *element) {
  self->append(element);
}

//  qsizetype QList<QSSGRenderLayer *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderLayer_ptr(
    const QList<QSSGRenderLayer *> *self) {
  return self->size();
}

//  const QSSGRenderLayer * &QList<QSSGRenderLayer *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRenderLayer *ritual_list_at_QSSGRenderLayer_ptr(
    const QList<QSSGRenderLayer *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSSGRenderLayer *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderLayer_ptr(QList<QSSGRenderLayer *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QSSGRenderLayer *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QSSGRenderLayer *> *ritual_qset_make_QSSGRenderLayer_ptr() {
  return new QSet<QSSGRenderLayer *>();
}

//  void QSet<QSSGRenderLayer *>::insert(const QSSGRenderLayer * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QSSGRenderLayer_ptr(
    QSet<QSSGRenderLayer *> *self,
    QSSGRenderLayer *element) {
  self->insert(element);
}

//  qsizetype QSet<QSSGRenderLayer *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QSSGRenderLayer_ptr(
    const QSet<QSSGRenderLayer *> *self) {
  return self->size();
}

//  const QSSGRenderLayer * &QSet<QSSGRenderLayer
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QSSGRenderLayer *ritual_qset_at_QSSGRenderLayer_ptr(
    const QSet<QSSGRenderLayer *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QSSGRenderLayer *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QSSGRenderLayer_ptr(QSet<QSSGRenderLayer *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>

//  QHash<QSSGRenderLayer *, uint32_t>: QHash<QSSGRenderLayer *, uint32_t>()
extern "C" Q_DECL_EXPORT
QHash<QSSGRenderLayer *, uint32_t> *ritual_map_make_QHash_QSSGRenderLayer_ptr_quint32() {
  return new QHash<QSSGRenderLayer *, uint32_t>();
}

//  QHash<QSSGRenderLayer *, uint32_t>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QSSGRenderLayer_ptr_quint32(
    QHash<QSSGRenderLayer *, uint32_t> *self,
    QSSGRenderLayer *key,
    uint32_t value) {
  self->insert(key, value);
}

//  QHash<QSSGRenderLayer *, uint32_t>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QSSGRenderLayer_ptr_quint32(
    const QHash<QSSGRenderLayer *, uint32_t> *self) {
  return self->size();
}

//  QHash<QSSGRenderLayer *, uint32_t>: the key at a place
extern "C" Q_DECL_EXPORT
QSSGRenderLayer *ritual_map_key_QHash_QSSGRenderLayer_ptr_quint32(
    const QHash<QSSGRenderLayer *, uint32_t> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QSSGRenderLayer *, uint32_t>: the value at a place
extern "C" Q_DECL_EXPORT
uint32_t ritual_map_value_QHash_QSSGRenderLayer_ptr_quint32(
    const QHash<QSSGRenderLayer *, uint32_t> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QSSGRenderLayer *, uint32_t>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QSSGRenderLayer_ptr_quint32(
    const QHash<QSSGRenderLayer *, uint32_t> *self,
    QSSGRenderLayer *key) {
  return self->contains(key);
}

//  QHash<QSSGRenderLayer *, uint32_t>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
uint32_t ritual_map_get_QHash_QSSGRenderLayer_ptr_quint32(
    const QHash<QSSGRenderLayer *, uint32_t> *self,
    QSSGRenderLayer *key) {
  return self->value(key);
}

//  QHash<QSSGRenderLayer *, uint32_t>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QSSGRenderLayer_ptr_quint32(
    QHash<QSSGRenderLayer *, uint32_t> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderLayer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderLayer() {
  return new QMetaType(QMetaType::fromType<QSSGRenderLayer>());
}

//  the QMetaType of QSet<QSSGRenderLayer *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QSSGRenderLayer_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QSSGRenderLayer *>>());
}

//  the QMetaSequence of QSet<QSSGRenderLayer *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QSSGRenderLayer_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QSSGRenderLayer *>>());
}

//  the QMetaType of QList<QSSGRenderLayer *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderLayer_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderLayer *>>());
}

//  the QMetaSequence of QList<QSSGRenderLayer *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderLayer_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderLayer *>>());
}

//  the QMetaType of QHash<QSSGRenderLayer *, uint32_t>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QSSGRenderLayer_ptr_quint32() {
  return new QMetaType(QMetaType::fromType<QHash<QSSGRenderLayer *, uint32_t>>());
}

//  the QMetaAssociation of QHash<QSSGRenderLayer *, uint32_t>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QSSGRenderLayer_ptr_quint32() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QSSGRenderLayer *, uint32_t>>());
}
