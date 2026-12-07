//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtGui/qmatrix4x4.h>
#include <QtCore/QVector>
#include <QtCore/QMap>

//  VertexBuffer QSSGMesh::Mesh::vertexBuffer() const
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::VertexBuffer *ritual_ZNK8QSSGMesh4Mesh12vertexBufferEv(
    const QSSGMesh::Mesh *self) {
  return new QSSGMesh::Mesh::VertexBuffer(self->vertexBuffer());
}

//  IndexBuffer QSSGMesh::Mesh::indexBuffer() const
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::IndexBuffer *ritual_ZNK8QSSGMesh4Mesh11indexBufferEv(
    const QSSGMesh::Mesh *self) {
  return new QSSGMesh::Mesh::IndexBuffer(self->indexBuffer());
}

//  TargetBuffer QSSGMesh::Mesh::targetBuffer() const
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::TargetBuffer *ritual_ZNK8QSSGMesh4Mesh12targetBufferEv(
    const QSSGMesh::Mesh *self) {
  return new QSSGMesh::Mesh::TargetBuffer(self->targetBuffer());
}

//  QVector<Subset> QSSGMesh::Mesh::subsets() const
extern "C" Q_DECL_EXPORT
QVector<QSSGMesh::Mesh::Subset> *ritual_ZNK8QSSGMesh4Mesh7subsetsEv(
    const QSSGMesh::Mesh *self) {
  return new QVector<QSSGMesh::Mesh::Subset>(self->subsets());
}

//  Mesh QSSGMesh::Mesh::loadMesh(QIODevice *device, quint32 id)
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh *ritual_ZN8QSSGMesh4Mesh8loadMeshEP9QIODevicej(
    QIODevice *device,
    quint32 id) {
  return new QSSGMesh::Mesh(QSSGMesh::Mesh::loadMesh(device, id));
}

//  QMap<quint32, Mesh> QSSGMesh::Mesh::loadAll(QIODevice *device)
extern "C" Q_DECL_EXPORT
QMap<quint32, QSSGMesh::Mesh> *ritual_ZN8QSSGMesh4Mesh7loadAllEP9QIODevice(
    QIODevice *device) {
  return new QMap<quint32, QSSGMesh::Mesh>(QSSGMesh::Mesh::loadAll(device));
}

//  Mesh QSSGMesh::Mesh::fromAssetData(const QVector<AssetVertexEntry>
//      &vbufEntries, const QByteArray &indexBufferData, ComponentType
//      indexComponentType, const QVector<AssetMeshSubset> &subsets, quint32
//      numTargets, quint32 numTargetComps)
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh *ritual_ZN8QSSGMesh4Mesh13fromAssetDataERK5QListINS_16AssetVertexEntryEERK10QByteArray23QSSGRenderComponentTypeRKS1_INS_15AssetMeshSubsetEEjj(
    const QVector<QSSGMesh::AssetVertexEntry> *vbufEntries,
    const QByteArray *indexBufferData,
    QSSGMesh::Mesh::ComponentType indexComponentType,
    const QVector<QSSGMesh::AssetMeshSubset> *subsets,
    quint32 numTargets,
    quint32 numTargetComps) {
  return new QSSGMesh::Mesh(
      QSSGMesh::Mesh::fromAssetData(
          *vbufEntries,
          *indexBufferData,
          indexComponentType,
          *subsets,
          numTargets,
          numTargetComps));
}

//  Mesh QSSGMesh::Mesh::fromRuntimeData(const RuntimeMeshData &data, QString
//      *error)
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh *ritual_ZN8QSSGMesh4Mesh15fromRuntimeDataERKNS_15RuntimeMeshDataEP7QString(
    const QSSGMesh::RuntimeMeshData *data,
    QString *error) {
  return new QSSGMesh::Mesh(QSSGMesh::Mesh::fromRuntimeData(*data, error));
}

//  bool QSSGMesh::Mesh::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSSGMesh4Mesh7isValidEv(const QSSGMesh::Mesh *self) {
  return self->isValid();
}

//  DrawMode QSSGMesh::Mesh::drawMode() const
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::DrawMode ritual_ZNK8QSSGMesh4Mesh8drawModeEv(
    const QSSGMesh::Mesh *self) {
  return self->drawMode();
}

//  Winding QSSGMesh::Mesh::winding() const
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::Winding ritual_ZNK8QSSGMesh4Mesh7windingEv(
    const QSSGMesh::Mesh *self) {
  return self->winding();
}

//  quint32 QSSGMesh::Mesh::save(QIODevice *device, quint32 id) const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK8QSSGMesh4Mesh4saveEP9QIODevicej(
    const QSSGMesh::Mesh *self,
    QIODevice *device,
    quint32 id) {
  return self->save(device, id);
}

//  bool QSSGMesh::Mesh::hasLightmapUVChannel() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSSGMesh4Mesh20hasLightmapUVChannelEv(
    const QSSGMesh::Mesh *self) {
  return self->hasLightmapUVChannel();
}

//  bool QSSGMesh::Mesh::createLightmapUVChannel(float texelsPerUnit, const
//      QMatrix4x4 &scale)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QSSGMesh4Mesh23createLightmapUVChannelEfRK10QMatrix4x4(
    QSSGMesh::Mesh *self,
    float texelsPerUnit,
    const QMatrix4x4 *scale) {
  return self->createLightmapUVChannel(texelsPerUnit, *scale);
}

//  QSSGMesh::Mesh::~Mesh()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSSGMesh4MeshD1Ev(QSSGMesh::Mesh *self) {
  delete self;
}

//  a QVector<QSSGMesh::Mesh::Subset> a ritual of QSSGMesh::Mesh gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGMesh_Mesh__QVector_QSSGMesh_Mesh_Subset(
    QVector<QSSGMesh::Mesh::Subset> *self) {
  delete self;
}

//  a QMap<quint32, QSSGMesh::Mesh> a ritual of QSSGMesh::Mesh gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGMesh_Mesh__QMap_quint32_QSSGMesh_Mesh(
    QMap<quint32, QSSGMesh::Mesh> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSSGMesh::Mesh::Mesh()
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh *ritual_ZN8QSSGMesh4MeshC1Ev() {
  return new QSSGMesh::Mesh();
}

//  QSSGMesh::Mesh::Mesh(const QSSGMesh::Mesh &other)
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh *ritual_ZN8QSSGMesh4MeshC1ERKS0_(
    const QSSGMesh::Mesh *other) {
  return new QSSGMesh::Mesh(*other);
}

//  reads the data member DrawMode QSSGMesh::Mesh::m_drawMode
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::DrawMode ritual_get_8QSSGMesh4Mesh10m_drawMode(
    QSSGMesh::Mesh *self) {
  return self->m_drawMode;
}

//  writes the data member DrawMode QSSGMesh::Mesh::m_drawMode
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh10m_drawMode(
    QSSGMesh::Mesh *self,
    QSSGMesh::Mesh::DrawMode value) {
  self->m_drawMode = value;
}

//  reads the data member Winding QSSGMesh::Mesh::m_winding
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::Winding ritual_get_8QSSGMesh4Mesh9m_winding(
    QSSGMesh::Mesh *self) {
  return self->m_winding;
}

//  writes the data member Winding QSSGMesh::Mesh::m_winding
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh9m_winding(
    QSSGMesh::Mesh *self,
    QSSGMesh::Mesh::Winding value) {
  self->m_winding = value;
}

//  reads the data member VertexBuffer QSSGMesh::Mesh::m_vertexBuffer
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::VertexBuffer *ritual_get_8QSSGMesh4Mesh14m_vertexBuffer(
    QSSGMesh::Mesh *self) {
  return &self->m_vertexBuffer;
}

//  writes the data member VertexBuffer QSSGMesh::Mesh::m_vertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh14m_vertexBuffer(
    QSSGMesh::Mesh *self,
    const QSSGMesh::Mesh::VertexBuffer *value) {
  self->m_vertexBuffer = *value;
}

//  reads the data member IndexBuffer QSSGMesh::Mesh::m_indexBuffer
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::IndexBuffer *ritual_get_8QSSGMesh4Mesh13m_indexBuffer(
    QSSGMesh::Mesh *self) {
  return &self->m_indexBuffer;
}

//  writes the data member IndexBuffer QSSGMesh::Mesh::m_indexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh13m_indexBuffer(
    QSSGMesh::Mesh *self,
    const QSSGMesh::Mesh::IndexBuffer *value) {
  self->m_indexBuffer = *value;
}

//  reads the data member TargetBuffer QSSGMesh::Mesh::m_targetBuffer
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::TargetBuffer *ritual_get_8QSSGMesh4Mesh14m_targetBuffer(
    QSSGMesh::Mesh *self) {
  return &self->m_targetBuffer;
}

//  writes the data member TargetBuffer QSSGMesh::Mesh::m_targetBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh14m_targetBuffer(
    QSSGMesh::Mesh *self,
    const QSSGMesh::Mesh::TargetBuffer *value) {
  self->m_targetBuffer = *value;
}

//  reads the data member QVector<Subset> QSSGMesh::Mesh::m_subsets
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::Mesh::Subset> *ritual_get_8QSSGMesh4Mesh9m_subsets(
    QSSGMesh::Mesh *self) {
  return &self->m_subsets;
}

//  writes the data member QVector<Subset> QSSGMesh::Mesh::m_subsets
extern "C" Q_DECL_EXPORT
void ritual_set_8QSSGMesh4Mesh9m_subsets(
    QSSGMesh::Mesh *self,
    const QList<QSSGMesh::Mesh::Subset> *value) {
  self->m_subsets = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QSSGMesh::Mesh>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGMesh::Mesh> *ritual_list_make_QSSGMesh__Mesh() {
  return new QList<QSSGMesh::Mesh>();
}

//  void QList<QSSGMesh::Mesh>::append(const QSSGMesh::Mesh &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGMesh__Mesh(
    QList<QSSGMesh::Mesh> *self,
    const QSSGMesh::Mesh *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGMesh::Mesh>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGMesh__Mesh(
    const QList<QSSGMesh::Mesh> *self) {
  return self->size();
}

//  const QSSGMesh::Mesh &QList<QSSGMesh::Mesh>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh *ritual_list_at_QSSGMesh__Mesh(
    const QList<QSSGMesh::Mesh> *self,
    long long index) {
  return new QSSGMesh::Mesh(self->at(index));
}

//  QList<QSSGMesh::Mesh>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGMesh__Mesh(QList<QSSGMesh::Mesh> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMesh::Mesh, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMesh_Mesh() {
  return new QMetaType(QMetaType::fromType<QSSGMesh::Mesh>());
}

//  the QMetaType of QList<QSSGMesh::Mesh>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGMesh__Mesh() {
  return new QMetaType(QMetaType::fromType<QList<QSSGMesh::Mesh>>());
}

//  the QMetaSequence of QList<QSSGMesh::Mesh>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGMesh__Mesh() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGMesh::Mesh>>());
}
