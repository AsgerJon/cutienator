//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicsmeshutils_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/private/qphysicsmeshutils_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/QPair>
#include <QtGui/QVector3D>

//  QQuick3DPhysicsMesh::QQuick3DPhysicsMesh(const QString &qmlSource)
extern "C" Q_DECL_EXPORT
QQuick3DPhysicsMesh *ritual_ZN19QQuick3DPhysicsMeshC1ERK7QString(
    const QString *qmlSource) {
  return new QQuick3DPhysicsMesh(*qmlSource);
}

//  QQuick3DPhysicsMesh::QQuick3DPhysicsMesh(const QQuick3DGeometry
//      *geometrySource)
extern "C" Q_DECL_EXPORT
QQuick3DPhysicsMesh *ritual_ZN19QQuick3DPhysicsMeshC1EPK16QQuick3DGeometry(
    const QQuick3DGeometry *geometrySource) {
  return new QQuick3DPhysicsMesh(geometrySource);
}

//  QQuick3DPhysicsMesh::~QQuick3DPhysicsMesh()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DPhysicsMeshD1Ev(QQuick3DPhysicsMesh *self) {
  delete self;
}

//  void QQuick3DPhysicsMesh::ref()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DPhysicsMesh3refEv(QQuick3DPhysicsMesh *self) {
  self->ref();
}

//  int QQuick3DPhysicsMesh::deref()
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQuick3DPhysicsMesh5derefEv(QQuick3DPhysicsMesh *self) {
  return self->deref();
}

//  a QPair<QVector3D, QVector3D> a ritual of QQuick3DPhysicsMesh gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DPhysicsMesh__QPair_QVector3D_QVector3D(
    QPair<QVector3D, QVector3D> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/private/qssgmesh_p.h>

//  QQuick3DPhysicsMesh::QQuick3DPhysicsMesh(const QQuick3DPhysicsMesh
//      &other)
extern "C" Q_DECL_EXPORT
QQuick3DPhysicsMesh *ritual_ZN19QQuick3DPhysicsMeshC1ERKS_(
    const QQuick3DPhysicsMesh *other) {
  return new QQuick3DPhysicsMesh(*other);
}

//  reads the data member QString QQuick3DPhysicsMesh::m_meshPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQuick3DPhysicsMesh10m_meshPath(
    QQuick3DPhysicsMesh *self) {
  return new QString(self->m_meshPath);
}

//  writes the data member QString QQuick3DPhysicsMesh::m_meshPath
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DPhysicsMesh10m_meshPath(
    QQuick3DPhysicsMesh *self,
    const QString *value) {
  self->m_meshPath = *value;
}

//  reads the data member const QQuick3DGeometry *
//      QQuick3DPhysicsMesh::m_meshGeometry
extern "C" Q_DECL_EXPORT
const QQuick3DGeometry *ritual_get_19QQuick3DPhysicsMesh14m_meshGeometry(
    QQuick3DPhysicsMesh *self) {
  return self->m_meshGeometry;
}

//  writes the data member const QQuick3DGeometry *
//      QQuick3DPhysicsMesh::m_meshGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DPhysicsMesh14m_meshGeometry(
    QQuick3DPhysicsMesh *self,
    const QQuick3DGeometry *value) {
  self->m_meshGeometry = value;
}

//  reads the data member QSSGMesh::Mesh QQuick3DPhysicsMesh::m_ssgMesh
extern "C" Q_DECL_EXPORT
QSSGMesh::Mesh *ritual_get_19QQuick3DPhysicsMesh9m_ssgMesh(
    QQuick3DPhysicsMesh *self) {
  return &self->m_ssgMesh;
}

//  writes the data member QSSGMesh::Mesh QQuick3DPhysicsMesh::m_ssgMesh
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DPhysicsMesh9m_ssgMesh(
    QQuick3DPhysicsMesh *self,
    const QSSGMesh::Mesh *value) {
  self->m_ssgMesh = *value;
}

//  reads the data member int QQuick3DPhysicsMesh::m_posOffset
extern "C" Q_DECL_EXPORT
int ritual_get_19QQuick3DPhysicsMesh11m_posOffset(
    QQuick3DPhysicsMesh *self) {
  return self->m_posOffset;
}

//  writes the data member int QQuick3DPhysicsMesh::m_posOffset
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DPhysicsMesh11m_posOffset(
    QQuick3DPhysicsMesh *self,
    int value) {
  self->m_posOffset = value;
}

//  reads the data member physx::PxConvexMesh *
//      QQuick3DPhysicsMesh::m_convexMesh
extern "C" Q_DECL_EXPORT
physx::PxConvexMesh *ritual_get_19QQuick3DPhysicsMesh12m_convexMesh(
    QQuick3DPhysicsMesh *self) {
  return self->m_convexMesh;
}

//  writes the data member physx::PxConvexMesh *
//      QQuick3DPhysicsMesh::m_convexMesh
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DPhysicsMesh12m_convexMesh(
    QQuick3DPhysicsMesh *self,
    physx::PxConvexMesh *value) {
  self->m_convexMesh = value;
}

//  reads the data member physx::PxTriangleMesh *
//      QQuick3DPhysicsMesh::m_triangleMesh
extern "C" Q_DECL_EXPORT
physx::PxTriangleMesh *ritual_get_19QQuick3DPhysicsMesh14m_triangleMesh(
    QQuick3DPhysicsMesh *self) {
  return self->m_triangleMesh;
}

//  writes the data member physx::PxTriangleMesh *
//      QQuick3DPhysicsMesh::m_triangleMesh
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DPhysicsMesh14m_triangleMesh(
    QQuick3DPhysicsMesh *self,
    physx::PxTriangleMesh *value) {
  self->m_triangleMesh = value;
}

//  reads the data member int QQuick3DPhysicsMesh::refCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QQuick3DPhysicsMesh8refCount(QQuick3DPhysicsMesh *self) {
  return self->refCount;
}

//  writes the data member int QQuick3DPhysicsMesh::refCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DPhysicsMesh8refCount(
    QQuick3DPhysicsMesh *self,
    int value) {
  self->refCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DPhysicsMesh, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DPhysicsMesh() {
  return new QMetaType(QMetaType::fromType<QQuick3DPhysicsMesh>());
}
