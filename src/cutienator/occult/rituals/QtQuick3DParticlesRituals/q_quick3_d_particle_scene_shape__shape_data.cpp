//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlesceneshape_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticlesceneshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qlist.h>

//  void QQuick3DParticleSceneShape::ShapeData::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuick3DParticleSceneShape9ShapeData5clearEv(
    QQuick3DParticleSceneShape::ShapeData *self) {
  self->clear();
}

//  QQuick3DParticleSceneShape::ShapeData::ShapeData()
extern "C" Q_DECL_EXPORT
QQuick3DParticleSceneShape::ShapeData *ritual_ZN26QQuick3DParticleSceneShape9ShapeDataC1Ev() {
  return new QQuick3DParticleSceneShape::ShapeData();
}

//  reads the data member QQuick3DModel *
//      QQuick3DParticleSceneShape::ShapeData::model
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_26QQuick3DParticleSceneShape9ShapeData5model(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return self->model;
}

//  writes the data member QQuick3DModel *
//      QQuick3DParticleSceneShape::ShapeData::model
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData5model(
    QQuick3DParticleSceneShape::ShapeData *self,
    QQuick3DModel *value) {
  self->model = value;
}

//  reads the data member QVector<QVector3D>
//      QQuick3DParticleSceneShape::ShapeData::vertexPositions
extern "C" Q_DECL_EXPORT
QList<QVector3D> *ritual_get_26QQuick3DParticleSceneShape9ShapeData15vertexPositions(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return &self->vertexPositions;
}

//  writes the data member QVector<QVector3D>
//      QQuick3DParticleSceneShape::ShapeData::vertexPositions
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData15vertexPositions(
    QQuick3DParticleSceneShape::ShapeData *self,
    const QList<QVector3D> *value) {
  self->vertexPositions = *value;
}

//  reads the data member float
//      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreasSum
extern "C" Q_DECL_EXPORT
float ritual_get_26QQuick3DParticleSceneShape9ShapeData21modelTriangleAreasSum(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return self->modelTriangleAreasSum;
}

//  writes the data member float
//      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreasSum
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData21modelTriangleAreasSum(
    QQuick3DParticleSceneShape::ShapeData *self,
    float value) {
  self->modelTriangleAreasSum = value;
}

//  reads the data member QVector<float>
//      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreas
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_26QQuick3DParticleSceneShape9ShapeData18modelTriangleAreas(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return &self->modelTriangleAreas;
}

//  writes the data member QVector<float>
//      QQuick3DParticleSceneShape::ShapeData::modelTriangleAreas
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData18modelTriangleAreas(
    QQuick3DParticleSceneShape::ShapeData *self,
    const QList<float> *value) {
  self->modelTriangleAreas = *value;
}

//  reads the data member QVector3D
//      QQuick3DParticleSceneShape::ShapeData::modelTriangleCenter
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_26QQuick3DParticleSceneShape9ShapeData19modelTriangleCenter(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return &self->modelTriangleCenter;
}

//  writes the data member QVector3D
//      QQuick3DParticleSceneShape::ShapeData::modelTriangleCenter
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData19modelTriangleCenter(
    QQuick3DParticleSceneShape::ShapeData *self,
    const QVector3D *value) {
  self->modelTriangleCenter = *value;
}

//  reads the data member bool QQuick3DParticleSceneShape::ShapeData::dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuick3DParticleSceneShape9ShapeData5dirty(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return self->dirty;
}

//  writes the data member bool QQuick3DParticleSceneShape::ShapeData::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData5dirty(
    QQuick3DParticleSceneShape::ShapeData *self,
    bool value) {
  self->dirty = value;
}

//  reads the data member bool
//      QQuick3DParticleSceneShape::ShapeData::hasVertices
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuick3DParticleSceneShape9ShapeData11hasVertices(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return self->hasVertices;
}

//  writes the data member bool
//      QQuick3DParticleSceneShape::ShapeData::hasVertices
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData11hasVertices(
    QQuick3DParticleSceneShape::ShapeData *self,
    bool value) {
  self->hasVertices = value;
}

//  reads the data member bool QQuick3DParticleSceneShape::ShapeData::visible
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuick3DParticleSceneShape9ShapeData7visible(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return self->visible;
}

//  writes the data member bool
//      QQuick3DParticleSceneShape::ShapeData::visible
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData7visible(
    QQuick3DParticleSceneShape::ShapeData *self,
    bool value) {
  self->visible = value;
}

//  reads the data member bool
//      QQuick3DParticleSceneShape::ShapeData::excluded
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuick3DParticleSceneShape9ShapeData8excluded(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return self->excluded;
}

//  writes the data member bool
//      QQuick3DParticleSceneShape::ShapeData::excluded
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData8excluded(
    QQuick3DParticleSceneShape::ShapeData *self,
    bool value) {
  self->excluded = value;
}

//  reads the data member bool
//      QQuick3DParticleSceneShape::ShapeData::excludedDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuick3DParticleSceneShape9ShapeData13excludedDirty(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return self->excludedDirty;
}

//  writes the data member bool
//      QQuick3DParticleSceneShape::ShapeData::excludedDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData13excludedDirty(
    QQuick3DParticleSceneShape::ShapeData *self,
    bool value) {
  self->excludedDirty = value;
}

//  reads the data member QMetaObject::Connection
//      QQuick3DParticleSceneShape::ShapeData::sceneTransformConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_26QQuick3DParticleSceneShape9ShapeData24sceneTransformConnection(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return &self->sceneTransformConnection;
}

//  writes the data member QMetaObject::Connection
//      QQuick3DParticleSceneShape::ShapeData::sceneTransformConnection
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData24sceneTransformConnection(
    QQuick3DParticleSceneShape::ShapeData *self,
    const QMetaObject::Connection *value) {
  self->sceneTransformConnection = *value;
}

//  reads the data member QMetaObject::Connection
//      QQuick3DParticleSceneShape::ShapeData::visibilityConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_26QQuick3DParticleSceneShape9ShapeData20visibilityConnection(
    QQuick3DParticleSceneShape::ShapeData *self) {
  return &self->visibilityConnection;
}

//  writes the data member QMetaObject::Connection
//      QQuick3DParticleSceneShape::ShapeData::visibilityConnection
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DParticleSceneShape9ShapeData20visibilityConnection(
    QQuick3DParticleSceneShape::ShapeData *self,
    const QMetaObject::Connection *value) {
  self->visibilityConnection = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuick3DParticleSceneShape::ShapeData::~ShapeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuick3DParticleSceneShape9ShapeDataD1Ev(
    QQuick3DParticleSceneShape::ShapeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleSceneShape::ShapeData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleSceneShape_ShapeData() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleSceneShape::ShapeData>());
}
