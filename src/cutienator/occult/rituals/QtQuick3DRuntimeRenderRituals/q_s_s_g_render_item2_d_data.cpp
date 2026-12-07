//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderdata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderitem2d_p.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderdata_p.h>
#if QT_CONFIG(thread)
#include <QtCore/qthreadpool.h>
#endif
#include <QtCore/qtenvironmentvariables.h>
#include <QtQuick/private/qsgcontext_p.h>
#include <QtQuick/private/qsgrenderer_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 695, as _ZN20QSSGRenderItem2DDataC1ERKSt10shared_ptrI24QSSGGlobalRenderNodeDataE
inline QSSGRenderItem2DData::QSSGRenderItem2DData(const QSSGGlobalRenderNodeDataPtr &globalNodeData)
{
    m_gnd = globalNodeData;
    m_version = globalNodeData->version();
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 701, as _ZN20QSSGRenderItem2DDataD1Ev
inline QSSGRenderItem2DData::~QSSGRenderItem2DData()
{
    releaseAll();
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 678, as _ZNK20QSSGRenderItem2DData22getModelViewProjectionE23QSSGRenderStorageHandleIL10HandleType1EE
inline QSSGRenderItem2DData::ModelViewProjections QSSGRenderItem2DData::getModelViewProjection(QSSGRenderNodeHandle h) const
{
    const bool hasId = h.hasId();
    const bool validVersion = hasId && (h.version() == m_version);
    const auto index = h.index();

    if (!validVersion || !(modelViewProjections.size() > index))
        return {};

    return modelViewProjections[index];
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 690, as _ZNK20QSSGRenderItem2DData22getModelViewProjectionERK16QSSGRenderItem2D
inline QSSGRenderItem2DData::ModelViewProjections QSSGRenderItem2DData::getModelViewProjection(const QSSGRenderItem2D &item) const
{
    return getModelViewProjection(item.h);
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 672, as _ZNK20QSSGRenderItem2DData17getItem2DRendererERK16QSSGRenderItem2D
inline QSSGRenderItem2DData::Item2DRenderer QSSGRenderItem2DData::getItem2DRenderer(const QSSGRenderItem2D &item) const
{
    const auto foundIt = item2DRenderers.find(&item);
    return (foundIt != item2DRenderers.cend()) ? foundIt->second : Item2DRenderer{};
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 771, as _ZN20QSSGRenderItem2DData17releaseRenderDataERK16QSSGRenderItem2D
inline void QSSGRenderItem2DData::releaseRenderData(const QSSGRenderItem2D &item)
{
    const auto foundIt = item2DRenderers.find(&item);
    if (foundIt != item2DRenderers.cend()) {
        delete foundIt->second;
        item2DRenderers.erase(foundIt);

        // Removing an item should trigger a reindex of the remaining items
        ++m_version;
    }
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 783, as _ZN20QSSGRenderItem2DData10releaseAllEv
inline void QSSGRenderItem2DData::releaseAll()
{
    for (auto &it : item2DRenderers)
        delete it.second;
    item2DRenderers.clear();
    item2DRenderContext = nullptr;
    modelViewProjections.clear();
    m_version = 0;
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 706, as _ZN20QSSGRenderItem2DData16updateItem2DDataER12QSSGDataViewIP16QSSGRenderItem2DEP12QSSGRendererRK15QVarLengthArrayI20QSSGRenderCameraDataLx2EE
inline void QSSGRenderItem2DData::updateItem2DData(QSSGItem2DsView &items, QSSGRenderer *renderer, const QSSGRenderCameraDataList &renderCameraData)
{
    const auto itemCount = size_t(items.size());

    if (itemCount == 0)
        return;

    const bool versionChanged = m_version != m_gnd->version();
    if (versionChanged)
        m_version = m_gnd->version();

    const QMatrix4x4 defaultModelViewProjection;

    const auto &rhiCtx = renderer->contextInterface()->rhiContext();

    // Resize to GND storage size so import-scene shared nodes use their stable GND indices.
    modelViewProjections.resize(m_gnd->storageSize(), { defaultModelViewProjection, defaultModelViewProjection });

    const auto &clipSpaceCorrMatrix = rhiCtx->rhi()->clipSpaceCorrMatrix();

    // - MVPs (indexed by GND node index)
    const auto doMVPs = [&]() {
        for (const QSSGRenderItem2D *item : std::as_const(items)) {
            int mvpCount = 0;
            const QMatrix4x4 &globalTransform = m_gnd->globalTransforms[item->h.index()];
            auto &mvps = modelViewProjections[item->h.index()];
            for (const QSSGRenderCameraData &cameraData : renderCameraData) {
                const QMatrix4x4 &mvp = cameraData.viewProjection * globalTransform;
                mvps[mvpCount++] = clipSpaceCorrMatrix * mvp * flipMatrix;
            }
        }
    };

    doMVPs();

    // Check that we have a renderer and that it hasn't changed (would indicate a context change)
    // and we need to update all the data.
    QSGRenderContext *sgRc = QSSGRendererPrivate::getSgRenderContext(*renderer);
    const bool contextChanged = (item2DRenderContext && item2DRenderContext != sgRc);
    item2DRenderContext = sgRc;

    for (const QSSGRenderItem2D *theItem2D : std::as_const(items)) {
        auto item2DRenderer = getItem2DRenderer(*theItem2D);
        if (contextChanged) {
            delete item2DRenderer;
            // NOTE: Should already be "cleared" as the QObject is deleted
            // but we do it here for clarity.
            item2DRenderer.clear();
        }

        if (!item2DRenderer) {
            item2DRenderer = sgRc->createRenderer(QSGRendererInterface::RenderMode3D);
            QObject::connect(item2DRenderer, SIGNAL(sceneGraphChanged()), theItem2D->m_frontEndObject, SLOT(update()));
        }

        if (item2DRenderer->rootNode() != theItem2D->m_rootNode) {
            item2DRenderer->setRootNode(theItem2D->m_rootNode);
            theItem2D->m_rootNode->markDirty(QSGNode::DirtyForceUpdate); // Force matrix, clip and opacity update.
            item2DRenderer->nodeChanged(theItem2D->m_rootNode, QSGNode::DirtyForceUpdate); // Force render list update.
        }

        item2DRenderers[theItem2D] = item2DRenderer;
    }
}
//  -----------------------------------------------------------------------

//  QSSGRenderItem2DData::QSSGRenderItem2DData(const
//      QSSGGlobalRenderNodeDataPtr &globalNodeData)
extern "C" Q_DECL_EXPORT
QSSGRenderItem2DData *ritual_ZN20QSSGRenderItem2DDataC1ERKSt10shared_ptrI24QSSGGlobalRenderNodeDataE(
    const QSSGGlobalRenderNodeDataPtr *globalNodeData) {
  return new QSSGRenderItem2DData(*globalNodeData);
}

//  QSSGRenderItem2DData::~QSSGRenderItem2DData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGRenderItem2DDataD1Ev(QSSGRenderItem2DData *self) {
  delete self;
}

//  ModelViewProjections
//      QSSGRenderItem2DData::getModelViewProjection(QSSGRenderNodeHandle h)
//      const
extern "C" Q_DECL_EXPORT
QSSGRenderItem2DData::ModelViewProjections *ritual_ZNK20QSSGRenderItem2DData22getModelViewProjectionE23QSSGRenderStorageHandleIL10HandleType1EE(
    const QSSGRenderItem2DData *self,
    const QSSGRenderNodeHandle *h) {
  return new QSSGRenderItem2DData::ModelViewProjections(
      self->getModelViewProjection(
          *h));
}

//  ModelViewProjections QSSGRenderItem2DData::getModelViewProjection(const
//      QSSGRenderItem2D &item) const
extern "C" Q_DECL_EXPORT
QSSGRenderItem2DData::ModelViewProjections *ritual_ZNK20QSSGRenderItem2DData22getModelViewProjectionERK16QSSGRenderItem2D(
    const QSSGRenderItem2DData *self,
    const QSSGRenderItem2D *item) {
  return new QSSGRenderItem2DData::ModelViewProjections(
      self->getModelViewProjection(
          *item));
}

//  Item2DRenderer QSSGRenderItem2DData::getItem2DRenderer(const
//      QSSGRenderItem2D &item) const
extern "C" Q_DECL_EXPORT
QSSGRenderItem2DData::Item2DRenderer *ritual_ZNK20QSSGRenderItem2DData17getItem2DRendererERK16QSSGRenderItem2D(
    const QSSGRenderItem2DData *self,
    const QSSGRenderItem2D *item) {
  return new QSSGRenderItem2DData::Item2DRenderer(
      self->getItem2DRenderer(
          *item));
}

//  const QSSGGlobalRenderNodeDataPtr &QSSGRenderItem2DData::globalNodeData()
//      const
extern "C" Q_DECL_EXPORT
const QSSGGlobalRenderNodeDataPtr *ritual_ZNK20QSSGRenderItem2DData14globalNodeDataEv(
    const QSSGRenderItem2DData *self) {
  return &(self->globalNodeData());
}

//  void QSSGRenderItem2DData::releaseRenderData(const QSSGRenderItem2D
//      &item)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGRenderItem2DData17releaseRenderDataERK16QSSGRenderItem2D(
    QSSGRenderItem2DData *self,
    const QSSGRenderItem2D *item) {
  self->releaseRenderData(*item);
}

//  void QSSGRenderItem2DData::releaseAll()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGRenderItem2DData10releaseAllEv(
    QSSGRenderItem2DData *self) {
  self->releaseAll();
}

//  a QSSGRenderItem2DData::ModelViewProjections a ritual of
//      QSSGRenderItem2DData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderItem2DData__QSSGRenderItem2DData_ModelViewProjections(
    QSSGRenderItem2DData::ModelViewProjections *self) {
  delete self;
}

//  a QSSGRenderItem2DData::Item2DRenderer a ritual of QSSGRenderItem2DData
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderItem2DData__QSSGRenderItem2DData_Item2DRenderer(
    QSSGRenderItem2DData::Item2DRenderer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>

//  reads the data member const QMatrix4x4 QSSGRenderItem2DData::flipMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_20QSSGRenderItem2DData10flipMatrix(
    QSSGRenderItem2DData *self) {
  return new QMatrix4x4(self->flipMatrix);
}

//  reads the data member quint32 QSSGRenderItem2DData::m_version
extern "C" Q_DECL_EXPORT
quint32 ritual_get_20QSSGRenderItem2DData9m_version(
    QSSGRenderItem2DData *self) {
  return self->m_version;
}

//  writes the data member quint32 QSSGRenderItem2DData::m_version
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderItem2DData9m_version(
    QSSGRenderItem2DData *self,
    quint32 value) {
  self->m_version = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSSGRenderItem2DData::updateItem2DData(QSSGItem2DsView &items,
//      QSSGRenderer *renderer, const QSSGRenderCameraDataList
//      &renderCameraData)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGRenderItem2DData16updateItem2DDataER12QSSGDataViewIP16QSSGRenderItem2DEP12QSSGRendererRK15QVarLengthArrayI20QSSGRenderCameraDataLx2EE(
    QSSGRenderItem2DData *self,
    QSSGItem2DsView *items,
    QSSGRenderer *renderer,
    const QSSGRenderCameraDataList *renderCameraData) {
  self->updateItem2DData(*items, renderer, *renderCameraData);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick/QtQuick>
#include <QtQuick/private/qsgcontext_p.h>

//  reads the data member QSSGGlobalRenderNodeDataPtr
//      QSSGRenderItem2DData::m_gnd
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGGlobalRenderNodeData> *ritual_get_20QSSGRenderItem2DData5m_gnd(
    QSSGRenderItem2DData *self) {
  return new std::shared_ptr<QSSGGlobalRenderNodeData>(self->m_gnd);
}

//  writes the data member QSSGGlobalRenderNodeDataPtr
//      QSSGRenderItem2DData::m_gnd
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderItem2DData5m_gnd(
    QSSGRenderItem2DData *self,
    const std::shared_ptr<QSSGGlobalRenderNodeData> *value) {
  self->m_gnd = value ? *value : std::shared_ptr<QSSGGlobalRenderNodeData>();
}

//  reads the data member QPointer<QSGRenderContext>
//      QSSGRenderItem2DData::item2DRenderContext
extern "C" Q_DECL_EXPORT
QSGRenderContext *ritual_get_20QSSGRenderItem2DData19item2DRenderContext(
    QSSGRenderItem2DData *self) {
  return (self->item2DRenderContext).data();
}

//  writes the data member QPointer<QSGRenderContext>
//      QSSGRenderItem2DData::item2DRenderContext
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderItem2DData19item2DRenderContext(
    QSSGRenderItem2DData *self,
    QSGRenderContext *value) {
  self->item2DRenderContext = QPointer<QSGRenderContext>(value);
}

//  a std::shared_ptr<QSSGGlobalRenderNodeData> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGGlobalRenderNodeData *ritual_get_QSSGRenderItem2DData__ssp_QSSGGlobalRenderNodeData(
    std::shared_ptr<QSSGGlobalRenderNodeData> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGGlobalRenderNodeData> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGGlobalRenderNodeData> *ritual_share_QSSGRenderItem2DData__ssp_QSSGGlobalRenderNodeData(
    QSSGGlobalRenderNodeData *self) {
  return new std::shared_ptr<QSSGGlobalRenderNodeData>(self);
}

//  a std::shared_ptr<QSSGGlobalRenderNodeData> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderItem2DData__ssp_QSSGGlobalRenderNodeData(
    std::shared_ptr<QSSGGlobalRenderNodeData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderItem2DData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderItem2DData() {
  return new QMetaType(QMetaType::fromType<QSSGRenderItem2DData>());
}
