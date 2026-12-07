//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGTriangleParticle::~QSSGTriangleParticle()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGTriangleParticleD1Ev(QSSGTriangleParticle *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGTriangleParticle::QSSGTriangleParticle()
extern "C" Q_DECL_EXPORT
QSSGTriangleParticle *ritual_ZN20QSSGTriangleParticleC1Ev() {
  return new QSSGTriangleParticle();
}

//  QSSGTriangleParticle::QSSGTriangleParticle(const QSSGTriangleParticle
//      &other)
extern "C" Q_DECL_EXPORT
QSSGTriangleParticle *ritual_ZN20QSSGTriangleParticleC1ERKS_(
    const QSSGTriangleParticle *other) {
  return new QSSGTriangleParticle(*other);
}

//  reads the data member QVector3D QSSGTriangleParticle::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGTriangleParticle8position(
    QSSGTriangleParticle *self) {
  return &self->position;
}

//  writes the data member QVector3D QSSGTriangleParticle::position
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGTriangleParticle8position(
    QSSGTriangleParticle *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member float QSSGTriangleParticle::size
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGTriangleParticle4size(QSSGTriangleParticle *self) {
  return self->size;
}

//  writes the data member float QSSGTriangleParticle::size
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGTriangleParticle4size(
    QSSGTriangleParticle *self,
    float value) {
  self->size = value;
}

//  reads the data member QVector3D QSSGTriangleParticle::rotation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGTriangleParticle8rotation(
    QSSGTriangleParticle *self) {
  return &self->rotation;
}

//  writes the data member QVector3D QSSGTriangleParticle::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGTriangleParticle8rotation(
    QSSGTriangleParticle *self,
    const QVector3D *value) {
  self->rotation = *value;
}

//  reads the data member float QSSGTriangleParticle::age
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGTriangleParticle3age(QSSGTriangleParticle *self) {
  return self->age;
}

//  writes the data member float QSSGTriangleParticle::age
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGTriangleParticle3age(
    QSSGTriangleParticle *self,
    float value) {
  self->age = value;
}

//  reads the data member QVector4D QSSGTriangleParticle::color
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_20QSSGTriangleParticle5color(
    QSSGTriangleParticle *self) {
  return &self->color;
}

//  writes the data member QVector4D QSSGTriangleParticle::color
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGTriangleParticle5color(
    QSSGTriangleParticle *self,
    const QVector4D *value) {
  self->color = *value;
}

//  reads the data member QVector3D QSSGTriangleParticle::center
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGTriangleParticle6center(
    QSSGTriangleParticle *self) {
  return &self->center;
}

//  writes the data member QVector3D QSSGTriangleParticle::center
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGTriangleParticle6center(
    QSSGTriangleParticle *self,
    const QVector3D *value) {
  self->center = *value;
}

//  reads the data member float QSSGTriangleParticle::fill
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGTriangleParticle4fill(QSSGTriangleParticle *self) {
  return self->fill;
}

//  writes the data member float QSSGTriangleParticle::fill
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGTriangleParticle4fill(
    QSSGTriangleParticle *self,
    float value) {
  self->fill = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGTriangleParticle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGTriangleParticle() {
  return new QMetaType(QMetaType::fromType<QSSGTriangleParticle>());
}
