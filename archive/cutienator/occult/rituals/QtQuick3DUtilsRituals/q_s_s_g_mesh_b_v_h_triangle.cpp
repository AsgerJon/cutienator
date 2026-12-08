//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmeshbvh_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgmeshbvh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGMeshBVHTriangle::~QSSGMeshBVHTriangle()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGMeshBVHTriangleD1Ev(QSSGMeshBVHTriangle *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DUtils/private/qssgbounds3_p.h>
#include <QtGui/qvectornd.h>

//  QSSGMeshBVHTriangle::QSSGMeshBVHTriangle()
extern "C" Q_DECL_EXPORT
QSSGMeshBVHTriangle *ritual_ZN19QSSGMeshBVHTriangleC1Ev() {
  return new QSSGMeshBVHTriangle();
}

//  QSSGMeshBVHTriangle::QSSGMeshBVHTriangle(const QSSGMeshBVHTriangle
//      &other)
extern "C" Q_DECL_EXPORT
QSSGMeshBVHTriangle *ritual_ZN19QSSGMeshBVHTriangleC1ERKS_(
    const QSSGMeshBVHTriangle *other) {
  return new QSSGMeshBVHTriangle(*other);
}

//  reads the data member QSSGBounds3 QSSGMeshBVHTriangle::bounds
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_19QSSGMeshBVHTriangle6bounds(
    QSSGMeshBVHTriangle *self) {
  return &self->bounds;
}

//  writes the data member QSSGBounds3 QSSGMeshBVHTriangle::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGMeshBVHTriangle6bounds(
    QSSGMeshBVHTriangle *self,
    const QSSGBounds3 *value) {
  self->bounds = *value;
}

//  reads the data member QVector3D QSSGMeshBVHTriangle::vertex1
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QSSGMeshBVHTriangle7vertex1(
    QSSGMeshBVHTriangle *self) {
  return &self->vertex1;
}

//  writes the data member QVector3D QSSGMeshBVHTriangle::vertex1
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGMeshBVHTriangle7vertex1(
    QSSGMeshBVHTriangle *self,
    const QVector3D *value) {
  self->vertex1 = *value;
}

//  reads the data member QVector3D QSSGMeshBVHTriangle::vertex2
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QSSGMeshBVHTriangle7vertex2(
    QSSGMeshBVHTriangle *self) {
  return &self->vertex2;
}

//  writes the data member QVector3D QSSGMeshBVHTriangle::vertex2
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGMeshBVHTriangle7vertex2(
    QSSGMeshBVHTriangle *self,
    const QVector3D *value) {
  self->vertex2 = *value;
}

//  reads the data member QVector3D QSSGMeshBVHTriangle::vertex3
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QSSGMeshBVHTriangle7vertex3(
    QSSGMeshBVHTriangle *self) {
  return &self->vertex3;
}

//  writes the data member QVector3D QSSGMeshBVHTriangle::vertex3
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGMeshBVHTriangle7vertex3(
    QSSGMeshBVHTriangle *self,
    const QVector3D *value) {
  self->vertex3 = *value;
}

//  reads the data member QVector2D QSSGMeshBVHTriangle::uvCoord1
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_19QSSGMeshBVHTriangle8uvCoord1(
    QSSGMeshBVHTriangle *self) {
  return &self->uvCoord1;
}

//  writes the data member QVector2D QSSGMeshBVHTriangle::uvCoord1
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGMeshBVHTriangle8uvCoord1(
    QSSGMeshBVHTriangle *self,
    const QVector2D *value) {
  self->uvCoord1 = *value;
}

//  reads the data member QVector2D QSSGMeshBVHTriangle::uvCoord2
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_19QSSGMeshBVHTriangle8uvCoord2(
    QSSGMeshBVHTriangle *self) {
  return &self->uvCoord2;
}

//  writes the data member QVector2D QSSGMeshBVHTriangle::uvCoord2
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGMeshBVHTriangle8uvCoord2(
    QSSGMeshBVHTriangle *self,
    const QVector2D *value) {
  self->uvCoord2 = *value;
}

//  reads the data member QVector2D QSSGMeshBVHTriangle::uvCoord3
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_19QSSGMeshBVHTriangle8uvCoord3(
    QSSGMeshBVHTriangle *self) {
  return &self->uvCoord3;
}

//  writes the data member QVector2D QSSGMeshBVHTriangle::uvCoord3
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGMeshBVHTriangle8uvCoord3(
    QSSGMeshBVHTriangle *self,
    const QVector2D *value) {
  self->uvCoord3 = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGMeshBVHTriangle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGMeshBVHTriangle() {
  return new QMetaType(QMetaType::fromType<QSSGMeshBVHTriangle>());
}
