//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicsworld_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/private/qphysicsworld_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/private/qphysicsworld_p.h>
#include <QtQuick3DPhysics/private/qabstractphysicsnode_p.h>
#include <QtQuick3DPhysics/private/qdebugdrawhelper_p.h>
#include <QtQuick3DPhysics/private/qboxshape_p.h>
#include <QtQuick3DPhysics/private/qsphereshape_p.h>
#include <QtQuick3DPhysics/private/qconvexmeshshape_p.h>
#include <QtQuick3DPhysics/private/qtrianglemeshshape_p.h>
#include <QtQuick3DPhysics/private/qcharactercontroller_p.h>
#include <QtQuick3DPhysics/private/qcapsuleshape_p.h>
#include <QtQuick3DPhysics/private/qplaneshape_p.h>
#include <QtQuick3DPhysics/private/qheightfieldshape_p.h>
#include <QtQuick/private/qquickframeanimation_p.h>
#include <QtQuick3D/private/qquick3dobject_p.h>
#include <QtQuick3D/private/qquick3dnode_p.h>
#include <QtQuick3D/private/qquick3dmodel_p.h>
#include <QtQuick3D/private/qquick3dprincipledmaterial_p.h>
#include <QtQuick3DUtils/private/qssgutils_p.h>
#include <QtGui/qquaternion.h>
#include <QtCore/QtEnvironmentVariables>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 266, as _ZNK13QPhysicsWorld16DebugModelHolder11halfExtentsEv
inline const QVector3D &QPhysicsWorld::DebugModelHolder::halfExtents() const
{
    return data;
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 270, as _ZN13QPhysicsWorld16DebugModelHolder14setHalfExtentsERK9QVector3D
inline void QPhysicsWorld::DebugModelHolder::setHalfExtents(const QVector3D &halfExtents)
{
    data = halfExtents;
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 274, as _ZNK13QPhysicsWorld16DebugModelHolder6radiusEv
inline float QPhysicsWorld::DebugModelHolder::radius() const
{
    return data.x();
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 278, as _ZN13QPhysicsWorld16DebugModelHolder9setRadiusEf
inline void QPhysicsWorld::DebugModelHolder::setRadius(float radius)
{
    data.setX(radius);
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 282, as _ZNK13QPhysicsWorld16DebugModelHolder11heightScaleEv
inline float QPhysicsWorld::DebugModelHolder::heightScale() const
{
    return data.x();
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 286, as _ZN13QPhysicsWorld16DebugModelHolder14setHeightScaleEf
inline void QPhysicsWorld::DebugModelHolder::setHeightScale(float heightScale)
{
    data.setX(heightScale);
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 290, as _ZNK13QPhysicsWorld16DebugModelHolder10halfHeightEv
inline float QPhysicsWorld::DebugModelHolder::halfHeight() const
{
    return data.y();
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 294, as _ZN13QPhysicsWorld16DebugModelHolder13setHalfHeightEf
inline void QPhysicsWorld::DebugModelHolder::setHalfHeight(float halfHeight)
{
    data.setY(halfHeight);
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 298, as _ZNK13QPhysicsWorld16DebugModelHolder8rowScaleEv
inline float QPhysicsWorld::DebugModelHolder::rowScale() const
{
    return data.y();
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 302, as _ZN13QPhysicsWorld16DebugModelHolder11setRowScaleEf
inline void QPhysicsWorld::DebugModelHolder::setRowScale(float rowScale)
{
    data.setY(rowScale);
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 306, as _ZNK13QPhysicsWorld16DebugModelHolder11columnScaleEv
inline float QPhysicsWorld::DebugModelHolder::columnScale() const
{
    return data.z();
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 310, as _ZN13QPhysicsWorld16DebugModelHolder14setColumnScaleEf
inline void QPhysicsWorld::DebugModelHolder::setColumnScale(float columnScale)
{
    data.setZ(columnScale);
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 314, as _ZN13QPhysicsWorld16DebugModelHolder13getConvexMeshEv
inline physx::PxConvexMesh *QPhysicsWorld::DebugModelHolder::getConvexMesh()
{
    return static_cast<physx::PxConvexMesh *>(ptr);
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 318, as _ZN13QPhysicsWorld16DebugModelHolder13setConvexMeshEPN5physx12PxConvexMeshE
inline void QPhysicsWorld::DebugModelHolder::setConvexMesh(physx::PxConvexMesh *mesh)
{
    ptr = static_cast<void *>(mesh);
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 322, as _ZN13QPhysicsWorld16DebugModelHolder15getTriangleMeshEv
inline physx::PxTriangleMesh *QPhysicsWorld::DebugModelHolder::getTriangleMesh()
{
    return static_cast<physx::PxTriangleMesh *>(ptr);
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 326, as _ZN13QPhysicsWorld16DebugModelHolder15setTriangleMeshEPN5physx14PxTriangleMeshE
inline void QPhysicsWorld::DebugModelHolder::setTriangleMesh(physx::PxTriangleMesh *mesh)
{
    ptr = static_cast<void *>(mesh);
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 330, as _ZN13QPhysicsWorld16DebugModelHolder14getHeightFieldEv
inline physx::PxHeightField *QPhysicsWorld::DebugModelHolder::getHeightField()
{
    return static_cast<physx::PxHeightField *>(ptr);
}

//  from ../qtquick3dphysics/src/quick3dphysics/qphysicsworld.cpp, line 334, as _ZN13QPhysicsWorld16DebugModelHolder14setHeightFieldEPN5physx13PxHeightFieldE
inline void QPhysicsWorld::DebugModelHolder::setHeightField(physx::PxHeightField *hf)
{
    ptr = static_cast<physx::PxHeightField *>(hf);
}
//  -----------------------------------------------------------------------

//  const QVector3D &QPhysicsWorld::DebugModelHolder::halfExtents() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK13QPhysicsWorld16DebugModelHolder11halfExtentsEv(
    const QPhysicsWorld::DebugModelHolder *self) {
  return new QVector3D(self->halfExtents());
}

//  void QPhysicsWorld::DebugModelHolder::setHalfExtents(const QVector3D
//      &halfExtents)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16DebugModelHolder14setHalfExtentsERK9QVector3D(
    QPhysicsWorld::DebugModelHolder *self,
    const QVector3D *halfExtents) {
  self->setHalfExtents(*halfExtents);
}

//  float QPhysicsWorld::DebugModelHolder::radius() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QPhysicsWorld16DebugModelHolder6radiusEv(
    const QPhysicsWorld::DebugModelHolder *self) {
  return self->radius();
}

//  void QPhysicsWorld::DebugModelHolder::setRadius(float radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16DebugModelHolder9setRadiusEf(
    QPhysicsWorld::DebugModelHolder *self,
    float radius) {
  self->setRadius(radius);
}

//  float QPhysicsWorld::DebugModelHolder::heightScale() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QPhysicsWorld16DebugModelHolder11heightScaleEv(
    const QPhysicsWorld::DebugModelHolder *self) {
  return self->heightScale();
}

//  void QPhysicsWorld::DebugModelHolder::setHeightScale(float heightScale)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16DebugModelHolder14setHeightScaleEf(
    QPhysicsWorld::DebugModelHolder *self,
    float heightScale) {
  self->setHeightScale(heightScale);
}

//  float QPhysicsWorld::DebugModelHolder::halfHeight() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QPhysicsWorld16DebugModelHolder10halfHeightEv(
    const QPhysicsWorld::DebugModelHolder *self) {
  return self->halfHeight();
}

//  void QPhysicsWorld::DebugModelHolder::setHalfHeight(float halfHeight)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16DebugModelHolder13setHalfHeightEf(
    QPhysicsWorld::DebugModelHolder *self,
    float halfHeight) {
  self->setHalfHeight(halfHeight);
}

//  float QPhysicsWorld::DebugModelHolder::rowScale() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QPhysicsWorld16DebugModelHolder8rowScaleEv(
    const QPhysicsWorld::DebugModelHolder *self) {
  return self->rowScale();
}

//  void QPhysicsWorld::DebugModelHolder::setRowScale(float rowScale)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16DebugModelHolder11setRowScaleEf(
    QPhysicsWorld::DebugModelHolder *self,
    float rowScale) {
  self->setRowScale(rowScale);
}

//  float QPhysicsWorld::DebugModelHolder::columnScale() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QPhysicsWorld16DebugModelHolder11columnScaleEv(
    const QPhysicsWorld::DebugModelHolder *self) {
  return self->columnScale();
}

//  void QPhysicsWorld::DebugModelHolder::setColumnScale(float columnScale)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16DebugModelHolder14setColumnScaleEf(
    QPhysicsWorld::DebugModelHolder *self,
    float columnScale) {
  self->setColumnScale(columnScale);
}

//  physx::PxConvexMesh *QPhysicsWorld::DebugModelHolder::getConvexMesh()
extern "C" Q_DECL_EXPORT
physx::PxConvexMesh *ritual_ZN13QPhysicsWorld16DebugModelHolder13getConvexMeshEv(
    QPhysicsWorld::DebugModelHolder *self) {
  return self->getConvexMesh();
}

//  void QPhysicsWorld::DebugModelHolder::setConvexMesh(physx::PxConvexMesh
//      *mesh)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16DebugModelHolder13setConvexMeshEPN5physx12PxConvexMeshE(
    QPhysicsWorld::DebugModelHolder *self,
    physx::PxConvexMesh *mesh) {
  self->setConvexMesh(mesh);
}

//  physx::PxTriangleMesh *QPhysicsWorld::DebugModelHolder::getTriangleMesh()
extern "C" Q_DECL_EXPORT
physx::PxTriangleMesh *ritual_ZN13QPhysicsWorld16DebugModelHolder15getTriangleMeshEv(
    QPhysicsWorld::DebugModelHolder *self) {
  return self->getTriangleMesh();
}

//  void
//      QPhysicsWorld::DebugModelHolder::setTriangleMesh(physx::PxTriangleMes
//      h *mesh)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16DebugModelHolder15setTriangleMeshEPN5physx14PxTriangleMeshE(
    QPhysicsWorld::DebugModelHolder *self,
    physx::PxTriangleMesh *mesh) {
  self->setTriangleMesh(mesh);
}

//  physx::PxHeightField *QPhysicsWorld::DebugModelHolder::getHeightField()
extern "C" Q_DECL_EXPORT
physx::PxHeightField *ritual_ZN13QPhysicsWorld16DebugModelHolder14getHeightFieldEv(
    QPhysicsWorld::DebugModelHolder *self) {
  return self->getHeightField();
}

//  void QPhysicsWorld::DebugModelHolder::setHeightField(physx::PxHeightField
//      *hf)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16DebugModelHolder14setHeightFieldEPN5physx13PxHeightFieldE(
    QPhysicsWorld::DebugModelHolder *self,
    physx::PxHeightField *hf) {
  self->setHeightField(hf);
}

//  QPhysicsWorld::DebugModelHolder::DebugModelHolder()
extern "C" Q_DECL_EXPORT
QPhysicsWorld::DebugModelHolder *ritual_ZN13QPhysicsWorld16DebugModelHolderC1Ev() {
  return new QPhysicsWorld::DebugModelHolder();
}

//  reads the data member QQuick3DModel *
//      QPhysicsWorld::DebugModelHolder::model
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_13QPhysicsWorld16DebugModelHolder5model(
    QPhysicsWorld::DebugModelHolder *self) {
  return self->model;
}

//  writes the data member QQuick3DModel *
//      QPhysicsWorld::DebugModelHolder::model
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld16DebugModelHolder5model(
    QPhysicsWorld::DebugModelHolder *self,
    QQuick3DModel *value) {
  self->model = value;
}

//  reads the data member QQuick3DGeometry *
//      QPhysicsWorld::DebugModelHolder::geometry
extern "C" Q_DECL_EXPORT
QQuick3DGeometry *ritual_get_13QPhysicsWorld16DebugModelHolder8geometry(
    QPhysicsWorld::DebugModelHolder *self) {
  return self->geometry;
}

//  writes the data member QQuick3DGeometry *
//      QPhysicsWorld::DebugModelHolder::geometry
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld16DebugModelHolder8geometry(
    QPhysicsWorld::DebugModelHolder *self,
    QQuick3DGeometry *value) {
  self->geometry = value;
}

//  reads the data member QVector3D QPhysicsWorld::DebugModelHolder::data
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QPhysicsWorld16DebugModelHolder4data(
    QPhysicsWorld::DebugModelHolder *self) {
  return &self->data;
}

//  writes the data member QVector3D QPhysicsWorld::DebugModelHolder::data
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld16DebugModelHolder4data(
    QPhysicsWorld::DebugModelHolder *self,
    const QVector3D *value) {
  self->data = *value;
}

//  reads the data member void * QPhysicsWorld::DebugModelHolder::ptr
extern "C" Q_DECL_EXPORT
void *ritual_get_13QPhysicsWorld16DebugModelHolder3ptr(
    QPhysicsWorld::DebugModelHolder *self) {
  return self->ptr;
}

//  writes the data member void * QPhysicsWorld::DebugModelHolder::ptr
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld16DebugModelHolder3ptr(
    QPhysicsWorld::DebugModelHolder *self,
    void *value) {
  self->ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QPhysicsWorld::DebugModelHolder::~DebugModelHolder()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16DebugModelHolderD1Ev(
    QPhysicsWorld::DebugModelHolder *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPhysicsWorld::DebugModelHolder, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPhysicsWorld_DebugModelHolder() {
  return new QMetaType(QMetaType::fromType<QPhysicsWorld::DebugModelHolder>());
}
