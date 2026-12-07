//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderdata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderdata_p.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <QtGui/QMatrix3x3>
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

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 444, as _ZN19QSSGRenderModelDataC1ERKSt10shared_ptrI24QSSGGlobalRenderNodeDataE
inline QSSGRenderModelData::QSSGRenderModelData(const QSSGGlobalRenderNodeDataPtr &globalNodeData)
    : m_gnd(globalNodeData)
    , m_version(globalNodeData->version())
{

}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 496, as _ZNK19QSSGRenderModelData22getModelViewProjectionE23QSSGRenderStorageHandleIL10HandleType1EE
inline QSSGRenderModelData::ModelViewProjections QSSGRenderModelData::getModelViewProjection(QSSGRenderNodeHandle h) const
{
    const bool hasId = h.hasId();
    const bool validVersion = hasId && (h.version() == m_version);
    const auto index = h.index();

    if (!validVersion || !(modelViewProjections.size() > index))
        return {};

    return modelViewProjections[index];
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 491, as _ZNK19QSSGRenderModelData22getModelViewProjectionERK15QSSGRenderModel
inline QSSGRenderModelData::ModelViewProjections QSSGRenderModelData::getModelViewProjection(const QSSGRenderModel &model) const
{
    return getModelViewProjection(model.h);
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 451, as _ZNK19QSSGRenderModelData15getNormalMatrixE23QSSGRenderStorageHandleIL10HandleType1EE14QGenericMatrixILi3ELi3EfE
inline QMatrix3x3 QSSGRenderModelData::getNormalMatrix(QSSGRenderNodeHandle h, QMatrix3x3 defaultValue) const
{
    const bool hasId = h.hasId();
    const bool validVersion = hasId && (h.version() == m_gnd->version());
    const auto index = h.index();
    if (!validVersion || !(m_gnd->normalMatrices.size() > index))
        return defaultValue;

    return m_gnd->normalMatrices[index];
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 462, as _ZNK19QSSGRenderModelData15getNormalMatrixERK15QSSGRenderModel
inline QMatrix3x3 QSSGRenderModelData::getNormalMatrix(const QSSGRenderModel &model) const
{
    return getNormalMatrix(model.h, QMatrix3x3{ Qt::Uninitialized });
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 467, as _ZNK19QSSGRenderModelData7getMeshERK15QSSGRenderModel
inline QSSGRenderMesh *QSSGRenderModelData::getMesh(const QSSGRenderModel &model) const
{
    const bool hasId = model.h.hasId();
    const bool validVersion = hasId && (model.h.version() == m_gnd->version());
    const auto index = model.h.index();

    if (!validVersion || !(m_gnd->meshes.size() > index))
        return nullptr;

    return m_gnd->meshes[index];
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 479, as _ZNK19QSSGRenderModelData12getMaterialsERK15QSSGRenderModel
inline QSSGRenderModelData::MaterialList QSSGRenderModelData::getMaterials(const QSSGRenderModel &model) const
{
    const bool hasId = model.h.hasId();
    const bool validVersion = hasId && (model.h.version() == m_gnd->version());
    const auto index = model.h.index();

    if (!validVersion || !(m_gnd->materials.size() > index))
        return {};

    return m_gnd->materials[index];
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 655, as _ZN19QSSGRenderModelData22getThreadPoolThresholdEv
inline quint32 QSSGRenderModelData::getThreadPoolThreshold()
{
    // The threshold is the minimum number of models in a layer to consider using the thread pool for per-model calculations.
    const int ret = qEnvironmentVariableIntValue("QSSG_MODEL_DATA_THREAD_POOL_THRESHOLD");
    return (ret > 0) ? quint32(ret) : 32u;
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 508, as _ZN19QSSGRenderModelData15prepareMeshDataERK12QSSGDataViewIP15QSSGRenderModelEP12QSSGRenderer
inline void QSSGRenderModelData::prepareMeshData(const QSSGModelsView &models, QSSGRenderer *renderer)
{
    const auto &bufferManager = renderer->contextInterface()->bufferManager();

    const bool globalPickingEnabled = QSSGRendererPrivate::isGlobalPickingEnabled(*renderer);

    for (auto *model : models) {
        // It's up to the BufferManager to employ the appropriate caching mechanisms, so
        // loadMesh() is expected to be fast if already loaded. Note that preparing
        // the same QSSGRenderModel in different QQuickWindows (possible when a
        // scene is shared between View3Ds where the View3Ds belong to different
        // windows) leads to a different QSSGRenderMesh since the BufferManager is,
        // very correctly, per window, and so per scenegraph render thread.

        // Ensure we have a mesh
        if (auto *theMesh = bufferManager->loadMesh(*model)) {
            m_gnd->meshes[model->h.index()] = theMesh;
            // Completely transparent models cannot be pickable.  But models with completely
            // transparent materials still are.  This allows the artist to control pickability
            // in a somewhat fine-grained style.
            const float modelGlobalOpacity = m_gnd->getGlobalOpacity(*model);
            const bool canModelBePickable = (modelGlobalOpacity > QSSGRendererPrivate::minimumRenderOpacity)
                    && (globalPickingEnabled
                        || model->getGlobalState(QSSGRenderModel::GlobalState::Pickable));
            if (canModelBePickable) {
                // Check if there is BVH data, if not generate it
                if (!theMesh->bvh) {
                    const QSSGMesh::Mesh mesh = bufferManager->loadLightmapMesh(*model);

                    if (mesh.isValid())
                        theMesh->bvh = bufferManager->loadMeshBVH(mesh);
                    else if (model->geometry)
                        theMesh->bvh = bufferManager->loadMeshBVH(model->geometry);
                    else if (!model->meshPath.isNull())
                        theMesh->bvh = bufferManager->loadMeshBVH(model->meshPath);

                    if (theMesh->bvh) {
                        const auto &roots = theMesh->bvh->roots();
                        for (qsizetype i = 0, end = qsizetype(roots.size()); i < end; ++i)
                            theMesh->subsets[i].bvhRoot = roots[i];
                    }
                }
            }
        } else {
            m_gnd->meshes[model->h.index()] = nullptr;
        }
    }

    // Now is the time to kick off the vertex/index buffer updates for all the
    // new meshes (and their submeshes). This here is the last possible place
    // to kick this off because the rest of the rendering pipeline will only
    // see the individual sub-objects as "renderable objects".
    bufferManager->commitBufferResourceUpdates();
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 563, as _ZN19QSSGRenderModelData16prepareMaterialsERK12QSSGDataViewIP15QSSGRenderModelE
inline void QSSGRenderModelData::prepareMaterials(const QSSGModelsView &models)
{
    for (auto *model : models)
        m_gnd->materials[model->h.index()] = model->materials;
}

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderdata.cpp, line 569, as _ZN19QSSGRenderModelData15updateModelDataER12QSSGDataViewIP15QSSGRenderModelEP12QSSGRendererRK15QVarLengthArrayI20QSSGRenderCameraDataLx2EE
#if defined(Q_OS_LINUX)
inline void QSSGRenderModelData::updateModelData(QSSGModelsView &models, QSSGRenderer *renderer, const QSSGRenderCameraDataList &renderCameraData)
{
    const bool versionChanged = m_version != m_gnd->version();
    if (versionChanged)
        m_version = m_gnd->version();

    const QMatrix4x4 defaultModelViewProjection;

    // Resize per-layer MVP store to the GND storage size so import-scene shared nodes
    // never alias each other's slots (GND indices are stable and unique across all layers).
    modelViewProjections.resize(m_gnd->storageSize(), { defaultModelViewProjection, defaultModelViewProjection });

#if QT_CONFIG(thread)
    QThreadPool *threadPool = (static_cast<size_t>(models.size()) >= m_threadPoolThreshold)
                              ? m_gnd->threadPool() : nullptr;
#endif

#if QT_CONFIG(thread) && !defined(Q_OS_WASM)
    bool matrixesDone = false;
    bool mvpsDone = false;
#endif

    // - Normal matrices (stored in GND, shared across layers)
    const auto doNormalMatrices = [&]() {
        for (const QSSGRenderModel *model : std::as_const(models)) {
            auto &normalMatrix = m_gnd->normalMatrices[model->h.index()];
            const QMatrix4x4 &globalTransform = m_gnd->globalTransforms[model->h.index()];
            QSSGRenderNode::calculateNormalMatrix(globalTransform, normalMatrix);
        }
#if QT_CONFIG(thread) && !defined(Q_OS_WASM)
        if (threadPool) {
            std::lock_guard<std::mutex> guard(m_mutex);
            matrixesDone = true;
            m_cv.notify_all();
        }
#endif
    };

    // - MVPs (per-layer, indexed by GND node index)
    const auto doMVPs = [&]() {
        for (const QSSGRenderModel *model : std::as_const(models)) {
            int mvpCount = 0;
            const QMatrix4x4 &globalTransform = m_gnd->globalTransforms[model->h.index()];
            auto &mvp = modelViewProjections[model->h.index()];
            for (const QSSGRenderCameraData &cameraData : renderCameraData)
                QSSGRenderNode::calculateMVP(globalTransform, cameraData.viewProjection, mvp[mvpCount++]);
        }
#if QT_CONFIG(thread) && !defined(Q_OS_WASM)
        if (threadPool) {
            std::lock_guard<std::mutex> guard(m_mutex);
            mvpsDone = true;
            m_cv.notify_all();
        }
#endif
    };

#if QT_CONFIG(thread)
#define qssgTryThreadedStart(func) \
    if (!threadPool) { \
        func(); \
    } else if (!threadPool->tryStart(func)) { \
        qWarning("Unable to start thread for %s!", #func); \
        func(); \
    }
#else
#define qssgTryThreadedStart(func) \
    func();
#endif // QT_CONFIG(thread)

    qssgTryThreadedStart(doNormalMatrices);
    qssgTryThreadedStart(doMVPs);

    // While we are waiting for the threads to finish, we can also prepare and update
    // the materials and meshes.
    prepareMaterials(models);
    prepareMeshData(models, renderer);

    // Wait for the threads to finish
#if QT_CONFIG(thread) && !defined(Q_OS_WASM)
    if (threadPool) {
        std::unique_lock<std::mutex> guard(m_mutex);
        m_cv.wait(guard, [&]() { return matrixesDone && mvpsDone; });
    }
#endif
}
#endif  // defined(Q_OS_LINUX)
//  -----------------------------------------------------------------------

//  QSSGRenderModelData::QSSGRenderModelData(const
//      QSSGGlobalRenderNodeDataPtr &globalNodeData)
extern "C" Q_DECL_EXPORT
QSSGRenderModelData *ritual_ZN19QSSGRenderModelDataC1ERKSt10shared_ptrI24QSSGGlobalRenderNodeDataE(
    const QSSGGlobalRenderNodeDataPtr *globalNodeData) {
  return new QSSGRenderModelData(*globalNodeData);
}

//  ModelViewProjections
//      QSSGRenderModelData::getModelViewProjection(QSSGRenderNodeHandle h)
//      const
extern "C" Q_DECL_EXPORT
QSSGRenderModelData::ModelViewProjections *ritual_ZNK19QSSGRenderModelData22getModelViewProjectionE23QSSGRenderStorageHandleIL10HandleType1EE(
    const QSSGRenderModelData *self,
    const QSSGRenderNodeHandle *h) {
  return new QSSGRenderModelData::ModelViewProjections(
      self->getModelViewProjection(
          *h));
}

//  ModelViewProjections QSSGRenderModelData::getModelViewProjection(const
//      QSSGRenderModel &model) const
extern "C" Q_DECL_EXPORT
QSSGRenderModelData::ModelViewProjections *ritual_ZNK19QSSGRenderModelData22getModelViewProjectionERK15QSSGRenderModel(
    const QSSGRenderModelData *self,
    const QSSGRenderModel *model) {
  return new QSSGRenderModelData::ModelViewProjections(
      self->getModelViewProjection(
          *model));
}

//  QMatrix3x3 QSSGRenderModelData::getNormalMatrix(QSSGRenderNodeHandle h,
//      QMatrix3x3 defaultValue) const
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_ZNK19QSSGRenderModelData15getNormalMatrixE23QSSGRenderStorageHandleIL10HandleType1EE14QGenericMatrixILi3ELi3EfE(
    const QSSGRenderModelData *self,
    const QSSGRenderNodeHandle *h,
    const QMatrix3x3 *defaultValue) {
  return new QMatrix3x3(self->getNormalMatrix(*h, *defaultValue));
}

//  QMatrix3x3 QSSGRenderModelData::getNormalMatrix(const QSSGRenderModel
//      &model) const
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_ZNK19QSSGRenderModelData15getNormalMatrixERK15QSSGRenderModel(
    const QSSGRenderModelData *self,
    const QSSGRenderModel *model) {
  return new QMatrix3x3(self->getNormalMatrix(*model));
}

//  QSSGRenderMesh *QSSGRenderModelData::getMesh(const QSSGRenderModel
//      &model) const
extern "C" Q_DECL_EXPORT
QSSGRenderMesh *ritual_ZNK19QSSGRenderModelData7getMeshERK15QSSGRenderModel(
    const QSSGRenderModelData *self,
    const QSSGRenderModel *model) {
  return self->getMesh(*model);
}

//  MaterialList QSSGRenderModelData::getMaterials(const QSSGRenderModel
//      &model) const
extern "C" Q_DECL_EXPORT
QList<QSSGRenderGraphObject *> *ritual_ZNK19QSSGRenderModelData12getMaterialsERK15QSSGRenderModel(
    const QSSGRenderModelData *self,
    const QSSGRenderModel *model) {
  return new QList<QSSGRenderGraphObject *>(self->getMaterials(*model));
}

//  const QSSGGlobalRenderNodeDataPtr &QSSGRenderModelData::globalNodeData()
//      const
extern "C" Q_DECL_EXPORT
const QSSGGlobalRenderNodeDataPtr *ritual_ZNK19QSSGRenderModelData14globalNodeDataEv(
    const QSSGRenderModelData *self) {
  return &(self->globalNodeData());
}

//  quint32 QSSGRenderModelData::getThreadPoolThreshold()
extern "C" Q_DECL_EXPORT
quint32 ritual_ZN19QSSGRenderModelData22getThreadPoolThresholdEv() {
  return QSSGRenderModelData::getThreadPoolThreshold();
}

//  void QSSGRenderModelData::prepareMeshData(const QSSGModelsView &models,
//      QSSGRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderModelData15prepareMeshDataERK12QSSGDataViewIP15QSSGRenderModelEP12QSSGRenderer(
    QSSGRenderModelData *self,
    const QSSGModelsView *models,
    QSSGRenderer *renderer) {
  self->prepareMeshData(*models, renderer);
}

//  void QSSGRenderModelData::prepareMaterials(const QSSGModelsView &models)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderModelData16prepareMaterialsERK12QSSGDataViewIP15QSSGRenderModelE(
    QSSGRenderModelData *self,
    const QSSGModelsView *models) {
  self->prepareMaterials(*models);
}

//  a QSSGRenderModelData::ModelViewProjections a ritual of
//      QSSGRenderModelData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderModelData__QSSGRenderModelData_ModelViewProjections(
    QSSGRenderModelData::ModelViewProjections *self) {
  delete self;
}

//  a QMatrix3x3 a ritual of QSSGRenderModelData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderModelData__QMatrix3x3(QMatrix3x3 *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member quint32 QSSGRenderModelData::m_version
extern "C" Q_DECL_EXPORT
quint32 ritual_get_19QSSGRenderModelData9m_version(
    QSSGRenderModelData *self) {
  return self->m_version;
}

//  writes the data member quint32 QSSGRenderModelData::m_version
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderModelData9m_version(
    QSSGRenderModelData *self,
    quint32 value) {
  self->m_version = value;
}

//  reads the data member const quint32
//      QSSGRenderModelData::m_threadPoolThreshold
extern "C" Q_DECL_EXPORT
quint32 ritual_get_19QSSGRenderModelData21m_threadPoolThreshold(
    QSSGRenderModelData *self) {
  return self->m_threadPoolThreshold;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(Q_OS_LINUX)
//  void QSSGRenderModelData::updateModelData(QSSGModelsView &models,
//      QSSGRenderer *renderer, const QSSGRenderCameraDataList
//      &renderCameraData)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderModelData15updateModelDataER12QSSGDataViewIP15QSSGRenderModelEP12QSSGRendererRK15QVarLengthArrayI20QSSGRenderCameraDataLx2EE(
    QSSGRenderModelData *self,
    QSSGModelsView *models,
    QSSGRenderer *renderer,
    const QSSGRenderCameraDataList *renderCameraData) {
  self->updateModelData(*models, renderer, *renderCameraData);
}
#endif  // defined(Q_OS_LINUX)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSSGGlobalRenderNodeDataPtr
//      QSSGRenderModelData::m_gnd
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGGlobalRenderNodeData> *ritual_get_19QSSGRenderModelData5m_gnd(
    QSSGRenderModelData *self) {
  return new std::shared_ptr<QSSGGlobalRenderNodeData>(self->m_gnd);
}

//  writes the data member QSSGGlobalRenderNodeDataPtr
//      QSSGRenderModelData::m_gnd
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderModelData5m_gnd(
    QSSGRenderModelData *self,
    const std::shared_ptr<QSSGGlobalRenderNodeData> *value) {
  self->m_gnd = value ? *value : std::shared_ptr<QSSGGlobalRenderNodeData>();
}

//  a std::shared_ptr<QSSGGlobalRenderNodeData> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGGlobalRenderNodeData *ritual_get_QSSGRenderModelData__ssp_QSSGGlobalRenderNodeData(
    std::shared_ptr<QSSGGlobalRenderNodeData> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGGlobalRenderNodeData> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGGlobalRenderNodeData> *ritual_share_QSSGRenderModelData__ssp_QSSGGlobalRenderNodeData(
    QSSGGlobalRenderNodeData *self) {
  return new std::shared_ptr<QSSGGlobalRenderNodeData>(self);
}

//  a std::shared_ptr<QSSGGlobalRenderNodeData> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderModelData__ssp_QSSGGlobalRenderNodeData(
    std::shared_ptr<QSSGGlobalRenderNodeData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderModelData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderModelData() {
  return new QMetaType(QMetaType::fromType<QSSGRenderModelData>());
}
