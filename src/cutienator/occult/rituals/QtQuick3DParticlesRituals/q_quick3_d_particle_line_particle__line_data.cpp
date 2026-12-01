//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>

//  QQuick3DParticleLineParticle::LineData::LineData()
extern "C" Q_DECL_EXPORT
QQuick3DParticleLineParticle::LineData *ritual_ZN28QQuick3DParticleLineParticle8LineDataC1Ev() {
  return new QQuick3DParticleLineParticle::LineData();
}

//  reads the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_28QQuick3DParticleLineParticle8LineData8position(
    QQuick3DParticleLineParticle::LineData *self) {
  return &self->position;
}

//  writes the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::position
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData8position(
    QQuick3DParticleLineParticle::LineData *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::normal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_28QQuick3DParticleLineParticle8LineData6normal(
    QQuick3DParticleLineParticle::LineData *self) {
  return &self->normal;
}

//  writes the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::normal
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData6normal(
    QQuick3DParticleLineParticle::LineData *self,
    const QVector3D *value) {
  self->normal = *value;
}

//  reads the data member QVector4D
//      QQuick3DParticleLineParticle::LineData::color
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_28QQuick3DParticleLineParticle8LineData5color(
    QQuick3DParticleLineParticle::LineData *self) {
  return &self->color;
}

//  writes the data member QVector4D
//      QQuick3DParticleLineParticle::LineData::color
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData5color(
    QQuick3DParticleLineParticle::LineData *self,
    const QVector4D *value) {
  self->color = *value;
}

//  reads the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::tangent
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_28QQuick3DParticleLineParticle8LineData7tangent(
    QQuick3DParticleLineParticle::LineData *self) {
  return &self->tangent;
}

//  writes the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::tangent
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData7tangent(
    QQuick3DParticleLineParticle::LineData *self,
    const QVector3D *value) {
  self->tangent = *value;
}

//  reads the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::binormal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_28QQuick3DParticleLineParticle8LineData8binormal(
    QQuick3DParticleLineParticle::LineData *self) {
  return &self->binormal;
}

//  writes the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::binormal
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData8binormal(
    QQuick3DParticleLineParticle::LineData *self,
    const QVector3D *value) {
  self->binormal = *value;
}

//  reads the data member float QQuick3DParticleLineParticle::LineData::size
extern "C" Q_DECL_EXPORT
float ritual_get_28QQuick3DParticleLineParticle8LineData4size(
    QQuick3DParticleLineParticle::LineData *self) {
  return self->size;
}

//  writes the data member float QQuick3DParticleLineParticle::LineData::size
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData4size(
    QQuick3DParticleLineParticle::LineData *self,
    float value) {
  self->size = value;
}

//  reads the data member float
//      QQuick3DParticleLineParticle::LineData::length
extern "C" Q_DECL_EXPORT
float ritual_get_28QQuick3DParticleLineParticle8LineData6length(
    QQuick3DParticleLineParticle::LineData *self) {
  return self->length;
}

//  writes the data member float
//      QQuick3DParticleLineParticle::LineData::length
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData6length(
    QQuick3DParticleLineParticle::LineData *self,
    float value) {
  self->length = value;
}
