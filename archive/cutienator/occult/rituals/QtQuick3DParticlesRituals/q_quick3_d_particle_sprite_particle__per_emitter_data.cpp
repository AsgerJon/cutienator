//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlespriteparticle_p.h
//  , Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticlespriteparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DParticleSpriteParticle::PerEmitterData::~PerEmitterData()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteParticle14PerEmitterDataD1Ev(
    QQuick3DParticleSpriteParticle::PerEmitterData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DParticleSpriteParticle::PerEmitterData::PerEmitterData()
extern "C" Q_DECL_EXPORT
QQuick3DParticleSpriteParticle::PerEmitterData *ritual_ZN30QQuick3DParticleSpriteParticle14PerEmitterDataC1Ev() {
  return new QQuick3DParticleSpriteParticle::PerEmitterData();
}

//  QQuick3DParticleSpriteParticle::PerEmitterData::PerEmitterData(const
//      QQuick3DParticleSpriteParticle::PerEmitterData &other)
extern "C" Q_DECL_EXPORT
QQuick3DParticleSpriteParticle::PerEmitterData *ritual_ZN30QQuick3DParticleSpriteParticle14PerEmitterDataC1ERKS0_(
    const QQuick3DParticleSpriteParticle::PerEmitterData *other) {
  return new QQuick3DParticleSpriteParticle::PerEmitterData(*other);
}

//  reads the data member ParticleUpdateNode *
//      QQuick3DParticleSpriteParticle::PerEmitterData::particleUpdateNode
extern "C" Q_DECL_EXPORT
QQuick3DParticleSpriteParticle::ParticleUpdateNode *ritual_get_30QQuick3DParticleSpriteParticle14PerEmitterData18particleUpdateNode(
    QQuick3DParticleSpriteParticle::PerEmitterData *self) {
  return self->particleUpdateNode;
}

//  writes the data member ParticleUpdateNode *
//      QQuick3DParticleSpriteParticle::PerEmitterData::particleUpdateNode
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteParticle14PerEmitterData18particleUpdateNode(
    QQuick3DParticleSpriteParticle::PerEmitterData *self,
    QQuick3DParticleSpriteParticle::ParticleUpdateNode *value) {
  self->particleUpdateNode = value;
}

//  reads the data member int
//      QQuick3DParticleSpriteParticle::PerEmitterData::particleCount
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuick3DParticleSpriteParticle14PerEmitterData13particleCount(
    QQuick3DParticleSpriteParticle::PerEmitterData *self) {
  return self->particleCount;
}

//  writes the data member int
//      QQuick3DParticleSpriteParticle::PerEmitterData::particleCount
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteParticle14PerEmitterData13particleCount(
    QQuick3DParticleSpriteParticle::PerEmitterData *self,
    int value) {
  self->particleCount = value;
}

//  reads the data member int
//      QQuick3DParticleSpriteParticle::PerEmitterData::emitterIndex
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuick3DParticleSpriteParticle14PerEmitterData12emitterIndex(
    QQuick3DParticleSpriteParticle::PerEmitterData *self) {
  return self->emitterIndex;
}

//  writes the data member int
//      QQuick3DParticleSpriteParticle::PerEmitterData::emitterIndex
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteParticle14PerEmitterData12emitterIndex(
    QQuick3DParticleSpriteParticle::PerEmitterData *self,
    int value) {
  self->emitterIndex = value;
}

//  reads the data member const QQuick3DParticleEmitter *
//      QQuick3DParticleSpriteParticle::PerEmitterData::emitter
extern "C" Q_DECL_EXPORT
const QQuick3DParticleEmitter *ritual_get_30QQuick3DParticleSpriteParticle14PerEmitterData7emitter(
    QQuick3DParticleSpriteParticle::PerEmitterData *self) {
  return self->emitter;
}

//  writes the data member const QQuick3DParticleEmitter *
//      QQuick3DParticleSpriteParticle::PerEmitterData::emitter
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteParticle14PerEmitterData7emitter(
    QQuick3DParticleSpriteParticle::PerEmitterData *self,
    const QQuick3DParticleEmitter *value) {
  self->emitter = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleSpriteParticle::PerEmitterData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleSpriteParticle_PerEmitterData() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleSpriteParticle::PerEmitterData>());
}
