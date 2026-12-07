//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlesystem_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticlesystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DParticleSystem::TrailEmits::~TrailEmits()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DParticleSystem10TrailEmitsD1Ev(
    QQuick3DParticleSystem::TrailEmits *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DParticleSystem::TrailEmits::TrailEmits()
extern "C" Q_DECL_EXPORT
QQuick3DParticleSystem::TrailEmits *ritual_ZN22QQuick3DParticleSystem10TrailEmitsC1Ev() {
  return new QQuick3DParticleSystem::TrailEmits();
}

//  QQuick3DParticleSystem::TrailEmits::TrailEmits(const
//      QQuick3DParticleSystem::TrailEmits &other)
extern "C" Q_DECL_EXPORT
QQuick3DParticleSystem::TrailEmits *ritual_ZN22QQuick3DParticleSystem10TrailEmitsC1ERKS0_(
    const QQuick3DParticleSystem::TrailEmits *other) {
  return new QQuick3DParticleSystem::TrailEmits(*other);
}

//  reads the data member QQuick3DParticleTrailEmitter *
//      QQuick3DParticleSystem::TrailEmits::emitter
extern "C" Q_DECL_EXPORT
QQuick3DParticleTrailEmitter *ritual_get_22QQuick3DParticleSystem10TrailEmits7emitter(
    QQuick3DParticleSystem::TrailEmits *self) {
  return self->emitter;
}

//  writes the data member QQuick3DParticleTrailEmitter *
//      QQuick3DParticleSystem::TrailEmits::emitter
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuick3DParticleSystem10TrailEmits7emitter(
    QQuick3DParticleSystem::TrailEmits *self,
    QQuick3DParticleTrailEmitter *value) {
  self->emitter = value;
}

//  reads the data member int QQuick3DParticleSystem::TrailEmits::amount
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuick3DParticleSystem10TrailEmits6amount(
    QQuick3DParticleSystem::TrailEmits *self) {
  return self->amount;
}

//  writes the data member int QQuick3DParticleSystem::TrailEmits::amount
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuick3DParticleSystem10TrailEmits6amount(
    QQuick3DParticleSystem::TrailEmits *self,
    int value) {
  self->amount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QQuick3DParticleSystem::TrailEmits>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DParticleSystem::TrailEmits> *ritual_list_make_QQuick3DParticleSystem__TrailEmits() {
  return new QList<QQuick3DParticleSystem::TrailEmits>();
}

//  void QList<QQuick3DParticleSystem::TrailEmits>::append(const
//      QQuick3DParticleSystem::TrailEmits &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DParticleSystem__TrailEmits(
    QList<QQuick3DParticleSystem::TrailEmits> *self,
    const QQuick3DParticleSystem::TrailEmits *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DParticleSystem::TrailEmits>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DParticleSystem__TrailEmits(
    const QList<QQuick3DParticleSystem::TrailEmits> *self) {
  return self->size();
}

//  const QQuick3DParticleSystem::TrailEmits
//      &QList<QQuick3DParticleSystem::TrailEmits>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuick3DParticleSystem::TrailEmits *ritual_list_at_QQuick3DParticleSystem__TrailEmits(
    const QList<QQuick3DParticleSystem::TrailEmits> *self,
    long long index) {
  return new QQuick3DParticleSystem::TrailEmits(self->at(index));
}

//  QList<QQuick3DParticleSystem::TrailEmits>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DParticleSystem__TrailEmits(
    QList<QQuick3DParticleSystem::TrailEmits> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleSystem::TrailEmits, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleSystem_TrailEmits() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleSystem::TrailEmits>());
}

//  the QMetaType of QList<QQuick3DParticleSystem::TrailEmits>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DParticleSystem__TrailEmits() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DParticleSystem::TrailEmits>>());
}

//  the QMetaSequence of QList<QQuick3DParticleSystem::TrailEmits>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DParticleSystem__TrailEmits() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DParticleSystem::TrailEmits>>());
}
