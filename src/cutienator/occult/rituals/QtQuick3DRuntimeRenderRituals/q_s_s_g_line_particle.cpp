//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGLineParticle::~QSSGLineParticle()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGLineParticleD1Ev(QSSGLineParticle *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGLineParticle::QSSGLineParticle()
extern "C" Q_DECL_EXPORT
QSSGLineParticle *ritual_ZN16QSSGLineParticleC1Ev() {
  return new QSSGLineParticle();
}

//  QSSGLineParticle::QSSGLineParticle(const QSSGLineParticle &other)
extern "C" Q_DECL_EXPORT
QSSGLineParticle *ritual_ZN16QSSGLineParticleC1ERKS_(
    const QSSGLineParticle *other) {
  return new QSSGLineParticle(*other);
}

//  reads the data member QVector3D QSSGLineParticle::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16QSSGLineParticle8position(QSSGLineParticle *self) {
  return &self->position;
}

//  writes the data member QVector3D QSSGLineParticle::position
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGLineParticle8position(
    QSSGLineParticle *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member float QSSGLineParticle::size
extern "C" Q_DECL_EXPORT
float ritual_get_16QSSGLineParticle4size(QSSGLineParticle *self) {
  return self->size;
}

//  writes the data member float QSSGLineParticle::size
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGLineParticle4size(
    QSSGLineParticle *self,
    float value) {
  self->size = value;
}

//  reads the data member QVector4D QSSGLineParticle::color
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_16QSSGLineParticle5color(QSSGLineParticle *self) {
  return &self->color;
}

//  writes the data member QVector4D QSSGLineParticle::color
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGLineParticle5color(
    QSSGLineParticle *self,
    const QVector4D *value) {
  self->color = *value;
}

//  reads the data member QVector3D QSSGLineParticle::binormal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16QSSGLineParticle8binormal(QSSGLineParticle *self) {
  return &self->binormal;
}

//  writes the data member QVector3D QSSGLineParticle::binormal
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGLineParticle8binormal(
    QSSGLineParticle *self,
    const QVector3D *value) {
  self->binormal = *value;
}

//  reads the data member float QSSGLineParticle::animationFrame
extern "C" Q_DECL_EXPORT
float ritual_get_16QSSGLineParticle14animationFrame(QSSGLineParticle *self) {
  return self->animationFrame;
}

//  writes the data member float QSSGLineParticle::animationFrame
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGLineParticle14animationFrame(
    QSSGLineParticle *self,
    float value) {
  self->animationFrame = value;
}

//  reads the data member float QSSGLineParticle::age
extern "C" Q_DECL_EXPORT
float ritual_get_16QSSGLineParticle3age(QSSGLineParticle *self) {
  return self->age;
}

//  writes the data member float QSSGLineParticle::age
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGLineParticle3age(QSSGLineParticle *self, float value) {
  self->age = value;
}

//  reads the data member float QSSGLineParticle::length
extern "C" Q_DECL_EXPORT
float ritual_get_16QSSGLineParticle6length(QSSGLineParticle *self) {
  return self->length;
}

//  writes the data member float QSSGLineParticle::length
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGLineParticle6length(
    QSSGLineParticle *self,
    float value) {
  self->length = value;
}

//  reads the data member QVector2D QSSGLineParticle::fill
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_16QSSGLineParticle4fill(QSSGLineParticle *self) {
  return &self->fill;
}

//  writes the data member QVector2D QSSGLineParticle::fill
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGLineParticle4fill(
    QSSGLineParticle *self,
    const QVector2D *value) {
  self->fill = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLineParticle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLineParticle() {
  return new QMetaType(QMetaType::fromType<QSSGLineParticle>());
}
