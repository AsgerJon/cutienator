//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DParticleDataCurrent::~QQuick3DParticleDataCurrent()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DParticleDataCurrentD1Ev(
    QQuick3DParticleDataCurrent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QQuick3DParticleDataCurrent::QQuick3DParticleDataCurrent()
extern "C" Q_DECL_EXPORT
QQuick3DParticleDataCurrent *ritual_ZN27QQuick3DParticleDataCurrentC1Ev() {
  return new QQuick3DParticleDataCurrent();
}

//  QQuick3DParticleDataCurrent::QQuick3DParticleDataCurrent(const
//      QQuick3DParticleDataCurrent &other)
extern "C" Q_DECL_EXPORT
QQuick3DParticleDataCurrent *ritual_ZN27QQuick3DParticleDataCurrentC1ERKS_(
    const QQuick3DParticleDataCurrent *other) {
  return new QQuick3DParticleDataCurrent(*other);
}

//  reads the data member QVector3D QQuick3DParticleDataCurrent::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_27QQuick3DParticleDataCurrent8position(
    QQuick3DParticleDataCurrent *self) {
  return &self->position;
}

//  writes the data member QVector3D QQuick3DParticleDataCurrent::position
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuick3DParticleDataCurrent8position(
    QQuick3DParticleDataCurrent *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member QVector3D QQuick3DParticleDataCurrent::velocity
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_27QQuick3DParticleDataCurrent8velocity(
    QQuick3DParticleDataCurrent *self) {
  return &self->velocity;
}

//  writes the data member QVector3D QQuick3DParticleDataCurrent::velocity
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuick3DParticleDataCurrent8velocity(
    QQuick3DParticleDataCurrent *self,
    const QVector3D *value) {
  self->velocity = *value;
}

//  reads the data member QVector3D QQuick3DParticleDataCurrent::rotation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_27QQuick3DParticleDataCurrent8rotation(
    QQuick3DParticleDataCurrent *self) {
  return &self->rotation;
}

//  writes the data member QVector3D QQuick3DParticleDataCurrent::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuick3DParticleDataCurrent8rotation(
    QQuick3DParticleDataCurrent *self,
    const QVector3D *value) {
  self->rotation = *value;
}

//  reads the data member QVector3D QQuick3DParticleDataCurrent::scale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_27QQuick3DParticleDataCurrent5scale(
    QQuick3DParticleDataCurrent *self) {
  return &self->scale;
}

//  writes the data member QVector3D QQuick3DParticleDataCurrent::scale
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuick3DParticleDataCurrent5scale(
    QQuick3DParticleDataCurrent *self,
    const QVector3D *value) {
  self->scale = *value;
}

//  reads the data member Color4ub QQuick3DParticleDataCurrent::color
extern "C" Q_DECL_EXPORT
Color4ub *ritual_get_27QQuick3DParticleDataCurrent5color(
    QQuick3DParticleDataCurrent *self) {
  return &self->color;
}

//  writes the data member Color4ub QQuick3DParticleDataCurrent::color
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuick3DParticleDataCurrent5color(
    QQuick3DParticleDataCurrent *self,
    const Color4ub *value) {
  self->color = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleDataCurrent, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleDataCurrent() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleDataCurrent>());
}
