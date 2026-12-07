//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendergeometry_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendergeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qstring.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderGeometry::QSSGRenderGeometry()
extern "C" Q_DECL_EXPORT
QSSGRenderGeometry *ritual_ZN18QSSGRenderGeometryC1Ev() {
  return new QSSGRenderGeometry();
}

//  QSSGRenderGeometry::~QSSGRenderGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometryD1Ev(QSSGRenderGeometry *self) {
  delete self;
}

//  const QByteArray &QSSGRenderGeometry::vertexBuffer() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK18QSSGRenderGeometry12vertexBufferEv(
    const QSSGRenderGeometry *self) {
  return new QByteArray(self->vertexBuffer());
}

//  QByteArray &QSSGRenderGeometry::vertexBuffer()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN18QSSGRenderGeometry12vertexBufferEv(
    QSSGRenderGeometry *self) {
  return &(self->vertexBuffer());
}

//  const QByteArray &QSSGRenderGeometry::indexBuffer() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK18QSSGRenderGeometry11indexBufferEv(
    const QSSGRenderGeometry *self) {
  return new QByteArray(self->indexBuffer());
}

//  QByteArray &QSSGRenderGeometry::indexBuffer()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN18QSSGRenderGeometry11indexBufferEv(
    QSSGRenderGeometry *self) {
  return &(self->indexBuffer());
}

//  int QSSGRenderGeometry::attributeCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSSGRenderGeometry14attributeCountEv(
    const QSSGRenderGeometry *self) {
  return self->attributeCount();
}

//  Attribute QSSGRenderGeometry::attribute(int idx) const
extern "C" Q_DECL_EXPORT
QSSGRenderGeometry::Attribute *ritual_ZNK18QSSGRenderGeometry9attributeEi(
    const QSSGRenderGeometry *self,
    int idx) {
  return new QSSGRenderGeometry::Attribute(self->attribute(idx));
}

//  QSSGMesh::Mesh::DrawMode QSSGRenderGeometry::primitiveType() const
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh::DrawMode ritual_ZNK18QSSGRenderGeometry13primitiveTypeEv(
    const QSSGRenderGeometry *self) {
  return self->primitiveType();
}

//  QVector3D QSSGRenderGeometry::boundsMin() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK18QSSGRenderGeometry9boundsMinEv(
    const QSSGRenderGeometry *self) {
  return new QVector3D(self->boundsMin());
}

//  QVector3D QSSGRenderGeometry::boundsMax() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK18QSSGRenderGeometry9boundsMaxEv(
    const QSSGRenderGeometry *self) {
  return new QVector3D(self->boundsMax());
}

//  int QSSGRenderGeometry::stride() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSSGRenderGeometry6strideEv(const QSSGRenderGeometry *self) {
  return self->stride();
}

//  void QSSGRenderGeometry::setVertexData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry13setVertexDataERK10QByteArray(
    QSSGRenderGeometry *self,
    const QByteArray *data) {
  self->setVertexData(*data);
}

//  void QSSGRenderGeometry::setIndexData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry12setIndexDataERK10QByteArray(
    QSSGRenderGeometry *self,
    const QByteArray *data) {
  self->setIndexData(*data);
}

//  void QSSGRenderGeometry::setStride(int stride)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry9setStrideEi(
    QSSGRenderGeometry *self,
    int stride) {
  self->setStride(stride);
}

//  void QSSGRenderGeometry::setBounds(const QVector3D &min, const QVector3D
//      &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry9setBoundsERK9QVector3DS2_(
    QSSGRenderGeometry *self,
    const QVector3D *min,
    const QVector3D *max) {
  self->setBounds(*min, *max);
}

//  void QSSGRenderGeometry::setPrimitiveType(QSSGMesh::Mesh::DrawMode type)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry16setPrimitiveTypeE18QSSGRenderDrawMode(
    QSSGRenderGeometry *self,
    QSSGMesh::Mesh::DrawMode type) {
  self->setPrimitiveType(type);
}

//  void QSSGRenderGeometry::addAttribute(QSSGMesh::RuntimeMeshData::Attribut
//      e::Semantic semantic, int offset, QSSGMesh::Mesh::ComponentType
//      componentType)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry12addAttributeEN8QSSGMesh15RuntimeMeshData9Attribute8SemanticEi23QSSGRenderComponentType(
    QSSGRenderGeometry *self,
    QSSGMesh::RuntimeMeshData::Attribute::Semantic semantic,
    int offset,
    QSSGMesh::Mesh::ComponentType componentType) {
  self->addAttribute(semantic, offset, componentType);
}

//  void QSSGRenderGeometry::addAttribute(const Attribute &att)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry12addAttributeERKNS_9AttributeE(
    QSSGRenderGeometry *self,
    const QSSGRenderGeometry::Attribute *att) {
  self->addAttribute(*att);
}

//  void QSSGRenderGeometry::addSubset(quint32 offset, quint32 count, const
//      QVector3D &boundsMin, const QVector3D &boundsMax, const QString
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry9addSubsetEjjRK9QVector3DS2_RK7QString(
    QSSGRenderGeometry *self,
    quint32 offset,
    quint32 count,
    const QVector3D *boundsMin,
    const QVector3D *boundsMax,
    const QString *name) {
  self->addSubset(offset, count, *boundsMin, *boundsMax, *name);
}

//  void QSSGRenderGeometry::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry5clearEv(QSSGRenderGeometry *self) {
  self->clear();
}

//  void QSSGRenderGeometry::clearAttributes()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry15clearAttributesEv(
    QSSGRenderGeometry *self) {
  self->clearAttributes();
}

//  uint32_t QSSGRenderGeometry::generationId() const
extern "C" Q_DECL_EXPORT
uint32_t ritual_ZNK18QSSGRenderGeometry12generationIdEv(
    const QSSGRenderGeometry *self) {
  return self->generationId();
}

//  const QSSGMesh::RuntimeMeshData &QSSGRenderGeometry::meshData() const
extern "C" Q_DECL_EXPORT
QSSGMesh::RuntimeMeshData *ritual_ZNK18QSSGRenderGeometry8meshDataEv(
    const QSSGRenderGeometry *self) {
  return new QSSGMesh::RuntimeMeshData(self->meshData());
}

//  void QSSGRenderGeometry::clearVertexAndIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry19clearVertexAndIndexEv(
    QSSGRenderGeometry *self) {
  self->clearVertexAndIndex();
}

//  void QSSGRenderGeometry::clearTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry11clearTargetEv(QSSGRenderGeometry *self) {
  self->clearTarget();
}

//  void QSSGRenderGeometry::setTargetData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry13setTargetDataERK10QByteArray(
    QSSGRenderGeometry *self,
    const QByteArray *data) {
  self->setTargetData(*data);
}

//  void QSSGRenderGeometry::addTargetAttribute(quint32 targetId,
//      QSSGMesh::RuntimeMeshData::Attribute::Semantic semantic, int offset,
//      int stride)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry18addTargetAttributeEjN8QSSGMesh15RuntimeMeshData9Attribute8SemanticEii(
    QSSGRenderGeometry *self,
    quint32 targetId,
    QSSGMesh::RuntimeMeshData::Attribute::Semantic semantic,
    int offset,
    int stride) {
  self->addTargetAttribute(targetId, semantic, offset, stride);
}

//  void QSSGRenderGeometry::addTargetAttribute(const TargetAttribute &att)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry18addTargetAttributeERKNS_15TargetAttributeE(
    QSSGRenderGeometry *self,
    const QSSGRenderGeometry::TargetAttribute *att) {
  self->addTargetAttribute(*att);
}

//  void QSSGRenderGeometry::markDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderGeometry9markDirtyEv(QSSGRenderGeometry *self) {
  self->markDirty();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DUtils/private/qssgbounds3_p.h>

//  reads the data member QString QSSGRenderGeometry::debugObjectName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QSSGRenderGeometry15debugObjectName(
    QSSGRenderGeometry *self) {
  return new QString(self->debugObjectName);
}

//  writes the data member QString QSSGRenderGeometry::debugObjectName
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderGeometry15debugObjectName(
    QSSGRenderGeometry *self,
    const QString *value) {
  self->debugObjectName = *value;
}

//  reads the data member uint32_t QSSGRenderGeometry::m_generationId
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_18QSSGRenderGeometry14m_generationId(
    QSSGRenderGeometry *self) {
  return self->m_generationId;
}

//  writes the data member uint32_t QSSGRenderGeometry::m_generationId
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderGeometry14m_generationId(
    QSSGRenderGeometry *self,
    uint32_t value) {
  self->m_generationId = value;
}

//  reads the data member QSSGMesh::RuntimeMeshData
//      QSSGRenderGeometry::m_meshData
extern "C" Q_DECL_EXPORT
QSSGMesh::RuntimeMeshData *ritual_get_18QSSGRenderGeometry10m_meshData(
    QSSGRenderGeometry *self) {
  return &self->m_meshData;
}

//  writes the data member QSSGMesh::RuntimeMeshData
//      QSSGRenderGeometry::m_meshData
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderGeometry10m_meshData(
    QSSGRenderGeometry *self,
    const QSSGMesh::RuntimeMeshData *value) {
  self->m_meshData = *value;
}

//  reads the data member QSSGBounds3 QSSGRenderGeometry::m_bounds
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_18QSSGRenderGeometry8m_bounds(
    QSSGRenderGeometry *self) {
  return &self->m_bounds;
}

//  writes the data member QSSGBounds3 QSSGRenderGeometry::m_bounds
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderGeometry8m_bounds(
    QSSGRenderGeometry *self,
    const QSSGBounds3 *value) {
  self->m_bounds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderGeometry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderGeometry() {
  return new QMetaType(QMetaType::fromType<QSSGRenderGeometry>());
}
