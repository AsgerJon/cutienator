//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlerandomizer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticlerandomizer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrandom.h>

//  void QPRand::init(quint32 seed, int size)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPRand4initEji(QPRand *self, quint32 seed, int size) {
  self->init(seed, size);
}

//  void QPRand::setDeterministic(bool deterministic)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPRand16setDeterministicEb(QPRand *self, bool deterministic) {
  self->setDeterministic(deterministic);
}

//  float QPRand::get(int particleIndex, UserType user)
extern "C" Q_DECL_EXPORT
float ritual_ZN6QPRand3getEiNS_8UserTypeE(
    QPRand *self,
    int particleIndex,
    QPRand::UserType user) {
  return self->get(particleIndex, user);
}

//  float QPRand::get()
extern "C" Q_DECL_EXPORT
float ritual_ZN6QPRand3getEv(QPRand *self) {
  return self->get();
}

//  QRandomGenerator QPRand::generator() const
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_ZNK6QPRand9generatorEv(const QPRand *self) {
  return new QRandomGenerator(self->generator());
}

//  QPRand::~QPRand()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPRandD1Ev(QPRand *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QPRand::QPRand()
extern "C" Q_DECL_EXPORT
QPRand *ritual_ZN6QPRandC1Ev() {
  return new QPRand();
}

//  QPRand::QPRand(const QPRand &other)
extern "C" Q_DECL_EXPORT
QPRand *ritual_ZN6QPRandC1ERKS_(const QPRand *other) {
  return new QPRand(*other);
}

//  reads the data member QRandomGenerator QPRand::m_generator
extern "C" Q_DECL_EXPORT
QRandomGenerator *ritual_get_6QPRand11m_generator(QPRand *self) {
  return &self->m_generator;
}

//  writes the data member QRandomGenerator QPRand::m_generator
extern "C" Q_DECL_EXPORT
void ritual_set_6QPRand11m_generator(
    QPRand *self,
    const QRandomGenerator *value) {
  self->m_generator = *value;
}

//  reads the data member int QPRand::m_size
extern "C" Q_DECL_EXPORT
int ritual_get_6QPRand6m_size(QPRand *self) {
  return self->m_size;
}

//  writes the data member int QPRand::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_6QPRand6m_size(QPRand *self, int value) {
  self->m_size = value;
}

//  reads the data member int QPRand::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_6QPRand7m_index(QPRand *self) {
  return self->m_index;
}

//  writes the data member int QPRand::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_6QPRand7m_index(QPRand *self, int value) {
  self->m_index = value;
}

//  reads the data member bool QPRand::m_deterministic
extern "C" Q_DECL_EXPORT
bool ritual_get_6QPRand15m_deterministic(QPRand *self) {
  return self->m_deterministic;
}

//  writes the data member bool QPRand::m_deterministic
extern "C" Q_DECL_EXPORT
void ritual_set_6QPRand15m_deterministic(QPRand *self, bool value) {
  self->m_deterministic = value;
}

//  reads the data member QList<float> QPRand::m_randomList
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_6QPRand12m_randomList(QPRand *self) {
  return &self->m_randomList;
}

//  writes the data member QList<float> QPRand::m_randomList
extern "C" Q_DECL_EXPORT
void ritual_set_6QPRand12m_randomList(
    QPRand *self,
    const QList<float> *value) {
  self->m_randomList = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPRand, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPRand() {
  return new QMetaType(QMetaType::fromType<QPRand>());
}
