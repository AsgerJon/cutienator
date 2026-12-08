//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlemodelblendparticle
//  _p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticlemodelblendparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DParticleModelBlendParticle::PerEmitterData::PerEmitterData()
extern "C" Q_DECL_EXPORT
QQuick3DParticleModelBlendParticle::PerEmitterData *ritual_ZN34QQuick3DParticleModelBlendParticle14PerEmitterDataC1Ev() {
  return new QQuick3DParticleModelBlendParticle::PerEmitterData();
}

//  reads the data member int
//      QQuick3DParticleModelBlendParticle::PerEmitterData::particleCount
extern "C" Q_DECL_EXPORT
int ritual_get_34QQuick3DParticleModelBlendParticle14PerEmitterData13particleCount(
    QQuick3DParticleModelBlendParticle::PerEmitterData *self) {
  return self->particleCount;
}

//  writes the data member int
//      QQuick3DParticleModelBlendParticle::PerEmitterData::particleCount
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuick3DParticleModelBlendParticle14PerEmitterData13particleCount(
    QQuick3DParticleModelBlendParticle::PerEmitterData *self,
    int value) {
  self->particleCount = value;
}

//  reads the data member int
//      QQuick3DParticleModelBlendParticle::PerEmitterData::emitterIndex
extern "C" Q_DECL_EXPORT
int ritual_get_34QQuick3DParticleModelBlendParticle14PerEmitterData12emitterIndex(
    QQuick3DParticleModelBlendParticle::PerEmitterData *self) {
  return self->emitterIndex;
}

//  writes the data member int
//      QQuick3DParticleModelBlendParticle::PerEmitterData::emitterIndex
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuick3DParticleModelBlendParticle14PerEmitterData12emitterIndex(
    QQuick3DParticleModelBlendParticle::PerEmitterData *self,
    int value) {
  self->emitterIndex = value;
}

//  reads the data member const QQuick3DParticleEmitter *
//      QQuick3DParticleModelBlendParticle::PerEmitterData::emitter
extern "C" Q_DECL_EXPORT
const QQuick3DParticleEmitter *ritual_get_34QQuick3DParticleModelBlendParticle14PerEmitterData7emitter(
    QQuick3DParticleModelBlendParticle::PerEmitterData *self) {
  return self->emitter;
}

//  writes the data member const QQuick3DParticleEmitter *
//      QQuick3DParticleModelBlendParticle::PerEmitterData::emitter
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuick3DParticleModelBlendParticle14PerEmitterData7emitter(
    QQuick3DParticleModelBlendParticle::PerEmitterData *self,
    const QQuick3DParticleEmitter *value) {
  self->emitter = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuick3DParticleModelBlendParticle::PerEmitterData::~PerEmitterData()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QQuick3DParticleModelBlendParticle14PerEmitterDataD1Ev(
    QQuick3DParticleModelBlendParticle::PerEmitterData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleModelBlendParticle::PerEmitterData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleModelBlendParticle_PerEmitterData() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleModelBlendParticle::PerEmitterData>());
}
