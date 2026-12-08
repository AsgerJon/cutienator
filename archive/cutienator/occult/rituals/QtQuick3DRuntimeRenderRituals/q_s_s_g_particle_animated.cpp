//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGParticleAnimated::~QSSGParticleAnimated()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGParticleAnimatedD1Ev(QSSGParticleAnimated *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGParticleAnimated::QSSGParticleAnimated()
extern "C" Q_DECL_EXPORT
QSSGParticleAnimated *ritual_ZN20QSSGParticleAnimatedC1Ev() {
  return new QSSGParticleAnimated();
}

//  QSSGParticleAnimated::QSSGParticleAnimated(const QSSGParticleAnimated
//      &other)
extern "C" Q_DECL_EXPORT
QSSGParticleAnimated *ritual_ZN20QSSGParticleAnimatedC1ERKS_(
    const QSSGParticleAnimated *other) {
  return new QSSGParticleAnimated(*other);
}

//  reads the data member QVector3D QSSGParticleAnimated::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGParticleAnimated8position(
    QSSGParticleAnimated *self) {
  return &self->position;
}

//  writes the data member QVector3D QSSGParticleAnimated::position
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGParticleAnimated8position(
    QSSGParticleAnimated *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member float QSSGParticleAnimated::size
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGParticleAnimated4size(QSSGParticleAnimated *self) {
  return self->size;
}

//  writes the data member float QSSGParticleAnimated::size
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGParticleAnimated4size(
    QSSGParticleAnimated *self,
    float value) {
  self->size = value;
}

//  reads the data member QVector3D QSSGParticleAnimated::rotation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGParticleAnimated8rotation(
    QSSGParticleAnimated *self) {
  return &self->rotation;
}

//  writes the data member QVector3D QSSGParticleAnimated::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGParticleAnimated8rotation(
    QSSGParticleAnimated *self,
    const QVector3D *value) {
  self->rotation = *value;
}

//  reads the data member float QSSGParticleAnimated::age
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGParticleAnimated3age(QSSGParticleAnimated *self) {
  return self->age;
}

//  writes the data member float QSSGParticleAnimated::age
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGParticleAnimated3age(
    QSSGParticleAnimated *self,
    float value) {
  self->age = value;
}

//  reads the data member QVector4D QSSGParticleAnimated::color
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_20QSSGParticleAnimated5color(
    QSSGParticleAnimated *self) {
  return &self->color;
}

//  writes the data member QVector4D QSSGParticleAnimated::color
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGParticleAnimated5color(
    QSSGParticleAnimated *self,
    const QVector4D *value) {
  self->color = *value;
}

//  reads the data member float QSSGParticleAnimated::animationFrame
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGParticleAnimated14animationFrame(
    QSSGParticleAnimated *self) {
  return self->animationFrame;
}

//  writes the data member float QSSGParticleAnimated::animationFrame
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGParticleAnimated14animationFrame(
    QSSGParticleAnimated *self,
    float value) {
  self->animationFrame = value;
}

//  reads the data member QVector3D QSSGParticleAnimated::unusedPadding
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGParticleAnimated13unusedPadding(
    QSSGParticleAnimated *self) {
  return &self->unusedPadding;
}

//  writes the data member QVector3D QSSGParticleAnimated::unusedPadding
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGParticleAnimated13unusedPadding(
    QSSGParticleAnimated *self,
    const QVector3D *value) {
  self->unusedPadding = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGParticleAnimated, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGParticleAnimated() {
  return new QMetaType(QMetaType::fromType<QSSGParticleAnimated>());
}
