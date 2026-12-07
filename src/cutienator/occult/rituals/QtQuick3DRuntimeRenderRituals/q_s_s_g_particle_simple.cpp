//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGParticleSimple::~QSSGParticleSimple()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGParticleSimpleD1Ev(QSSGParticleSimple *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGParticleSimple::QSSGParticleSimple()
extern "C" Q_DECL_EXPORT
QSSGParticleSimple *ritual_ZN18QSSGParticleSimpleC1Ev() {
  return new QSSGParticleSimple();
}

//  QSSGParticleSimple::QSSGParticleSimple(const QSSGParticleSimple &other)
extern "C" Q_DECL_EXPORT
QSSGParticleSimple *ritual_ZN18QSSGParticleSimpleC1ERKS_(
    const QSSGParticleSimple *other) {
  return new QSSGParticleSimple(*other);
}

//  reads the data member QVector3D QSSGParticleSimple::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_18QSSGParticleSimple8position(
    QSSGParticleSimple *self) {
  return &self->position;
}

//  writes the data member QVector3D QSSGParticleSimple::position
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleSimple8position(
    QSSGParticleSimple *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member float QSSGParticleSimple::size
extern "C" Q_DECL_EXPORT
float ritual_get_18QSSGParticleSimple4size(QSSGParticleSimple *self) {
  return self->size;
}

//  writes the data member float QSSGParticleSimple::size
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleSimple4size(
    QSSGParticleSimple *self,
    float value) {
  self->size = value;
}

//  reads the data member QVector3D QSSGParticleSimple::rotation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_18QSSGParticleSimple8rotation(
    QSSGParticleSimple *self) {
  return &self->rotation;
}

//  writes the data member QVector3D QSSGParticleSimple::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleSimple8rotation(
    QSSGParticleSimple *self,
    const QVector3D *value) {
  self->rotation = *value;
}

//  reads the data member float QSSGParticleSimple::age
extern "C" Q_DECL_EXPORT
float ritual_get_18QSSGParticleSimple3age(QSSGParticleSimple *self) {
  return self->age;
}

//  writes the data member float QSSGParticleSimple::age
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleSimple3age(
    QSSGParticleSimple *self,
    float value) {
  self->age = value;
}

//  reads the data member QVector4D QSSGParticleSimple::color
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_18QSSGParticleSimple5color(QSSGParticleSimple *self) {
  return &self->color;
}

//  writes the data member QVector4D QSSGParticleSimple::color
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGParticleSimple5color(
    QSSGParticleSimple *self,
    const QVector4D *value) {
  self->color = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGParticleSimple, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGParticleSimple() {
  return new QMetaType(QMetaType::fromType<QSSGParticleSimple>());
}
