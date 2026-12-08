//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGBufferManager::MeshData::~MeshData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGBufferManager8MeshDataD1Ev(
    QSSGBufferManager::MeshData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGBufferManager::MeshData::MeshData()
extern "C" Q_DECL_EXPORT
QSSGBufferManager::MeshData *ritual_ZN17QSSGBufferManager8MeshDataC1Ev() {
  return new QSSGBufferManager::MeshData();
}

//  QSSGBufferManager::MeshData::MeshData(const QSSGBufferManager::MeshData
//      &other)
extern "C" Q_DECL_EXPORT
QSSGBufferManager::MeshData *ritual_ZN17QSSGBufferManager8MeshDataC1ERKS0_(
    const QSSGBufferManager::MeshData *other) {
  return new QSSGBufferManager::MeshData(*other);
}

//  reads the data member QSSGRenderMesh * QSSGBufferManager::MeshData::mesh
extern "C" Q_DECL_EXPORT
QSSGRenderMesh *ritual_get_17QSSGBufferManager8MeshData4mesh(
    QSSGBufferManager::MeshData *self) {
  return self->mesh;
}

//  writes the data member QSSGRenderMesh * QSSGBufferManager::MeshData::mesh
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager8MeshData4mesh(
    QSSGBufferManager::MeshData *self,
    QSSGRenderMesh *value) {
  self->mesh = value;
}

//  reads the data member uint32_t QSSGBufferManager::MeshData::generationId
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_17QSSGBufferManager8MeshData12generationId(
    QSSGBufferManager::MeshData *self) {
  return self->generationId;
}

//  writes the data member uint32_t QSSGBufferManager::MeshData::generationId
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager8MeshData12generationId(
    QSSGBufferManager::MeshData *self,
    uint32_t value) {
  self->generationId = value;
}

//  reads the data member QSSGMeshProcessingOptions
//      QSSGBufferManager::MeshData::options
extern "C" Q_DECL_EXPORT
QSSGMeshProcessingOptions *ritual_get_17QSSGBufferManager8MeshData7options(
    QSSGBufferManager::MeshData *self) {
  return &self->options;
}

//  writes the data member QSSGMeshProcessingOptions
//      QSSGBufferManager::MeshData::options
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager8MeshData7options(
    QSSGBufferManager::MeshData *self,
    const QSSGMeshProcessingOptions *value) {
  self->options = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QSSGRenderLayer *, uint32_t>
//      QSSGBufferManager::MeshData::usageCounts
extern "C" Q_DECL_EXPORT
QHash<QSSGRenderLayer *, unsigned int> *ritual_get_17QSSGBufferManager8MeshData11usageCounts(
    QSSGBufferManager::MeshData *self) {
  return &self->usageCounts;
}

//  writes the data member QHash<QSSGRenderLayer *, uint32_t>
//      QSSGBufferManager::MeshData::usageCounts
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager8MeshData11usageCounts(
    QSSGBufferManager::MeshData *self,
    const QHash<QSSGRenderLayer *, unsigned int> *value) {
  self->usageCounts = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGBufferManager::MeshData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGBufferManager_MeshData() {
  return new QMetaType(QMetaType::fromType<QSSGBufferManager::MeshData>());
}
