//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  QSSGRenderer::QSSGRenderer()
extern "C" Q_DECL_EXPORT
QSSGRenderer *ritual_ZN12QSSGRendererC1Ev() {
  return new QSSGRenderer();
}

//  QSSGRenderer::~QSSGRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRendererD1Ev(QSSGRenderer *self) {
  delete self;
}

//  bool QSSGRenderer::prepareLayerForRender(QSSGRenderLayer &inLayer)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QSSGRenderer21prepareLayerForRenderER15QSSGRenderLayer(
    QSSGRenderer *self,
    QSSGRenderLayer *inLayer) {
  return self->prepareLayerForRender(*inLayer);
}

//  void QSSGRenderer::rhiPrepare(QSSGRenderLayer &inLayer)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer10rhiPrepareER15QSSGRenderLayer(
    QSSGRenderer *self,
    QSSGRenderLayer *inLayer) {
  self->rhiPrepare(*inLayer);
}

//  void QSSGRenderer::rhiRender(QSSGRenderLayer &inLayer)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer9rhiRenderER15QSSGRenderLayer(
    QSSGRenderer *self,
    QSSGRenderLayer *inLayer) {
  self->rhiRender(*inLayer);
}

//  void QSSGRenderer::beginFrame(QSSGRenderLayer &layer, bool
//      allowRecursion)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer10beginFrameER15QSSGRenderLayerb(
    QSSGRenderer *self,
    QSSGRenderLayer *layer,
    bool allowRecursion) {
  self->beginFrame(*layer, allowRecursion);
}

//  bool QSSGRenderer::endFrame(QSSGRenderLayer &layer, bool allowRecursion)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QSSGRenderer8endFrameER15QSSGRenderLayerb(
    QSSGRenderer *self,
    QSSGRenderLayer *layer,
    bool allowRecursion) {
  return self->endFrame(*layer, allowRecursion);
}

//  quint32 QSSGRenderer::frameCount() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK12QSSGRenderer10frameCountEv(const QSSGRenderer *self) {
  return self->frameCount();
}

//  void QSSGRenderer::setViewport(QRect inViewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer11setViewportE5QRect(
    QSSGRenderer *self,
    const QRect *inViewport) {
  self->setViewport(*inViewport);
}

//  QRect QSSGRenderer::viewport() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK12QSSGRenderer8viewportEv(const QSSGRenderer *self) {
  return new QRect(self->viewport());
}

//  void QSSGRenderer::setDpr(float dpr)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer6setDprEf(QSSGRenderer *self, float dpr) {
  self->setDpr(dpr);
}

//  float QSSGRenderer::dpr() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK12QSSGRenderer3dprEv(const QSSGRenderer *self) {
  return self->dpr();
}

//  void QSSGRenderer::setScissorRect(QRect inScissorRect)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer14setScissorRectE5QRect(
    QSSGRenderer *self,
    const QRect *inScissorRect) {
  self->setScissorRect(*inScissorRect);
}

//  QRect QSSGRenderer::scissorRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK12QSSGRenderer11scissorRectEv(const QSSGRenderer *self) {
  return new QRect(self->scissorRect());
}

//  quint32 QSSGRenderer::frameDepth() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK12QSSGRenderer10frameDepthEv(const QSSGRenderer *self) {
  return self->frameDepth();
}

//  const std::unique_ptr<QSSGRhiQuadRenderer>
//      &QSSGRenderer::rhiQuadRenderer() const
extern "C" Q_DECL_EXPORT
const std::unique_ptr<QSSGRhiQuadRenderer> *ritual_ZNK12QSSGRenderer15rhiQuadRendererEv(
    const QSSGRenderer *self) {
  return &(self->rhiQuadRenderer());
}

//  const std::unique_ptr<QSSGRhiCubeRenderer>
//      &QSSGRenderer::rhiCubeRenderer() const
extern "C" Q_DECL_EXPORT
const std::unique_ptr<QSSGRhiCubeRenderer> *ritual_ZNK12QSSGRenderer15rhiCubeRendererEv(
    const QSSGRenderer *self) {
  return &(self->rhiCubeRenderer());
}

//  QSSGRenderContextInterface *QSSGRenderer::contextInterface() const
extern "C" Q_DECL_EXPORT
QSSGRenderContextInterface *ritual_ZNK12QSSGRenderer16contextInterfaceEv(
    const QSSGRenderer *self) {
  return self->contextInterface();
}

//  void QSSGRenderer::beginSubLayerRender(QSSGLayerRenderData &inLayer)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer19beginSubLayerRenderER19QSSGLayerRenderData(
    QSSGRenderer *self,
    QSSGLayerRenderData *inLayer) {
  self->beginSubLayerRender(*inLayer);
}

//  void QSSGRenderer::endSubLayerRender(QSSGLayerRenderData &inLayer)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer17endSubLayerRenderER19QSSGLayerRenderData(
    QSSGRenderer *self,
    QSSGLayerRenderData *inLayer) {
  self->endSubLayerRender(*inLayer);
}

//  void QSSGRenderer::releaseItem2DData(const QSSGRenderItem2D &item2D)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer17releaseItem2DDataERK16QSSGRenderItem2D(
    QSSGRenderer *self,
    const QSSGRenderItem2D *item2D) {
  self->releaseItem2DData(*item2D);
}

//  void QSSGRenderer::cleanupResources(QList<QSSGRenderGraphObject *>
//      &resources)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer16cleanupResourcesER5QListIP21QSSGRenderGraphObjectE(
    QSSGRenderer *self,
    QList<QSSGRenderGraphObject *> *resources) {
  self->cleanupResources(*resources);
}

//  void QSSGRenderer::cleanupResources(QSet<QSSGRenderGraphObject *>
//      &resources)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer16cleanupResourcesER4QSetIP21QSSGRenderGraphObjectE(
    QSSGRenderer *self,
    QSet<QSSGRenderGraphObject *> *resources) {
  self->cleanupResources(*resources);
}

//  QSSGLayerRenderData
//      *QSSGRenderer::getOrCreateLayerRenderData(QSSGRenderLayer &layer)
extern "C" Q_DECL_EXPORT
QSSGLayerRenderData *ritual_ZN12QSSGRenderer26getOrCreateLayerRenderDataER15QSSGRenderLayer(
    QSSGRenderer *self,
    QSSGRenderLayer *layer) {
  return self->getOrCreateLayerRenderData(*layer);
}

//  void QSSGRenderer::beginLayerRender(QSSGLayerRenderData &inLayer)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer16beginLayerRenderER19QSSGLayerRenderData(
    QSSGRenderer *self,
    QSSGLayerRenderData *inLayer) {
  self->beginLayerRender(*inLayer);
}

//  void QSSGRenderer::endLayerRender()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer14endLayerRenderEv(QSSGRenderer *self) {
  self->endLayerRender();
}

//  void QSSGRenderer::addMaterialDirtyClear(QSSGRenderGraphObject *material)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer21addMaterialDirtyClearEP21QSSGRenderGraphObject(
    QSSGRenderer *self,
    QSSGRenderGraphObject *material) {
  self->addMaterialDirtyClear(material);
}

//  void QSSGRenderer::cleanupUnreferencedBuffers(QSSGRenderLayer *inLayer)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer26cleanupUnreferencedBuffersEP15QSSGRenderLayer(
    QSSGRenderer *self,
    QSSGRenderLayer *inLayer) {
  self->cleanupUnreferencedBuffers(inLayer);
}

//  void QSSGRenderer::resetResourceCounters(QSSGRenderLayer *inLayer)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer21resetResourceCountersEP15QSSGRenderLayer(
    QSSGRenderer *self,
    QSSGRenderLayer *inLayer) {
  self->resetResourceCounters(inLayer);
}

//  void QSSGRenderer::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer22releaseCachedResourcesEv(QSSGRenderer *self) {
  self->releaseCachedResources();
}

//  void QSSGRenderer::registerItem2DData(QSSGRenderItem2DData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer18registerItem2DDataER20QSSGRenderItem2DData(
    QSSGRenderer *self,
    QSSGRenderItem2DData *data) {
  self->registerItem2DData(*data);
}

//  void QSSGRenderer::unregisterItem2DData(QSSGRenderItem2DData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGRenderer20unregisterItem2DDataER20QSSGRenderItem2DData(
    QSSGRenderer *self,
    QSSGRenderItem2DData *data) {
  self->unregisterItem2DData(*data);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSSGRenderContextInterface *
//      QSSGRenderer::m_contextInterface
extern "C" Q_DECL_EXPORT
QSSGRenderContextInterface *ritual_get_12QSSGRenderer18m_contextInterface(
    QSSGRenderer *self) {
  return self->m_contextInterface;
}

//  writes the data member QSSGRenderContextInterface *
//      QSSGRenderer::m_contextInterface
extern "C" Q_DECL_EXPORT
void ritual_set_12QSSGRenderer18m_contextInterface(
    QSSGRenderer *self,
    QSSGRenderContextInterface *value) {
  self->m_contextInterface = value;
}

//  reads the data member bool QSSGRenderer::m_globalPickingEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_12QSSGRenderer22m_globalPickingEnabled(QSSGRenderer *self) {
  return self->m_globalPickingEnabled;
}

//  writes the data member bool QSSGRenderer::m_globalPickingEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_12QSSGRenderer22m_globalPickingEnabled(
    QSSGRenderer *self,
    bool value) {
  self->m_globalPickingEnabled = value;
}

//  reads the data member QSSGLayerRenderData * QSSGRenderer::m_currentLayer
extern "C" Q_DECL_EXPORT
QSSGLayerRenderData *ritual_get_12QSSGRenderer14m_currentLayer(
    QSSGRenderer *self) {
  return self->m_currentLayer;
}

//  writes the data member QSSGLayerRenderData * QSSGRenderer::m_currentLayer
extern "C" Q_DECL_EXPORT
void ritual_set_12QSSGRenderer14m_currentLayer(
    QSSGRenderer *self,
    QSSGLayerRenderData *value) {
  self->m_currentLayer = value;
}

//  reads the data member quint32 QSSGRenderer::m_activeFrameRef
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12QSSGRenderer16m_activeFrameRef(QSSGRenderer *self) {
  return self->m_activeFrameRef;
}

//  writes the data member quint32 QSSGRenderer::m_activeFrameRef
extern "C" Q_DECL_EXPORT
void ritual_set_12QSSGRenderer16m_activeFrameRef(
    QSSGRenderer *self,
    quint32 value) {
  self->m_activeFrameRef = value;
}

//  reads the data member quint32 QSSGRenderer::m_frameCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12QSSGRenderer12m_frameCount(QSSGRenderer *self) {
  return self->m_frameCount;
}

//  writes the data member quint32 QSSGRenderer::m_frameCount
extern "C" Q_DECL_EXPORT
void ritual_set_12QSSGRenderer12m_frameCount(
    QSSGRenderer *self,
    quint32 value) {
  self->m_frameCount = value;
}

//  reads the data member QRect QSSGRenderer::m_viewport
extern "C" Q_DECL_EXPORT
QRect *ritual_get_12QSSGRenderer10m_viewport(QSSGRenderer *self) {
  return &self->m_viewport;
}

//  writes the data member QRect QSSGRenderer::m_viewport
extern "C" Q_DECL_EXPORT
void ritual_set_12QSSGRenderer10m_viewport(
    QSSGRenderer *self,
    const QRect *value) {
  self->m_viewport = *value;
}

//  reads the data member float QSSGRenderer::m_dpr
extern "C" Q_DECL_EXPORT
float ritual_get_12QSSGRenderer5m_dpr(QSSGRenderer *self) {
  return self->m_dpr;
}

//  writes the data member float QSSGRenderer::m_dpr
extern "C" Q_DECL_EXPORT
void ritual_set_12QSSGRenderer5m_dpr(QSSGRenderer *self, float value) {
  self->m_dpr = value;
}

//  reads the data member QRect QSSGRenderer::m_scissorRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_12QSSGRenderer13m_scissorRect(QSSGRenderer *self) {
  return &self->m_scissorRect;
}

//  writes the data member QRect QSSGRenderer::m_scissorRect
extern "C" Q_DECL_EXPORT
void ritual_set_12QSSGRenderer13m_scissorRect(
    QSSGRenderer *self,
    const QRect *value) {
  self->m_scissorRect = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#include <QtCore/qlist.h>

//  reads the data member QSet<QSSGRenderGraphObject *>
//      QSSGRenderer::m_materialClearDirty
extern "C" Q_DECL_EXPORT
QSet<QSSGRenderGraphObject *> *ritual_get_12QSSGRenderer20m_materialClearDirty(
    QSSGRenderer *self) {
  return &self->m_materialClearDirty;
}

//  writes the data member QSet<QSSGRenderGraphObject *>
//      QSSGRenderer::m_materialClearDirty
extern "C" Q_DECL_EXPORT
void ritual_set_12QSSGRenderer20m_materialClearDirty(
    QSSGRenderer *self,
    const QSet<QSSGRenderGraphObject *> *value) {
  self->m_materialClearDirty = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick/QtQuick>
#include <QtQuick/private/qsgcontext_p.h>

//  reads the data member QPointer<QSGRenderContext>
//      QSSGRenderer::m_qsgRenderContext
extern "C" Q_DECL_EXPORT
QSGRenderContext *ritual_get_12QSSGRenderer18m_qsgRenderContext(
    QSSGRenderer *self) {
  return (self->m_qsgRenderContext).data();
}

//  writes the data member QPointer<QSGRenderContext>
//      QSSGRenderer::m_qsgRenderContext
extern "C" Q_DECL_EXPORT
void ritual_set_12QSSGRenderer18m_qsgRenderContext(
    QSSGRenderer *self,
    QSGRenderContext *value) {
  self->m_qsgRenderContext = QPointer<QSGRenderContext>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderer() {
  return new QMetaType(QMetaType::fromType<QSSGRenderer>());
}
