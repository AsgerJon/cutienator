//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticleemitter_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticleemitter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DParticleEmitter::BurstEmitData::BurstEmitData()
extern "C" Q_DECL_EXPORT
QQuick3DParticleEmitter::BurstEmitData *ritual_ZN23QQuick3DParticleEmitter13BurstEmitDataC1Ev() {
  return new QQuick3DParticleEmitter::BurstEmitData();
}

//  reads the data member int
//      QQuick3DParticleEmitter::BurstEmitData::startTime
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuick3DParticleEmitter13BurstEmitData9startTime(
    QQuick3DParticleEmitter::BurstEmitData *self) {
  return self->startTime;
}

//  writes the data member int
//      QQuick3DParticleEmitter::BurstEmitData::startTime
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DParticleEmitter13BurstEmitData9startTime(
    QQuick3DParticleEmitter::BurstEmitData *self,
    int value) {
  self->startTime = value;
}

//  reads the data member int QQuick3DParticleEmitter::BurstEmitData::endTime
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuick3DParticleEmitter13BurstEmitData7endTime(
    QQuick3DParticleEmitter::BurstEmitData *self) {
  return self->endTime;
}

//  writes the data member int
//      QQuick3DParticleEmitter::BurstEmitData::endTime
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DParticleEmitter13BurstEmitData7endTime(
    QQuick3DParticleEmitter::BurstEmitData *self,
    int value) {
  self->endTime = value;
}

//  reads the data member int
//      QQuick3DParticleEmitter::BurstEmitData::emitAmount
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuick3DParticleEmitter13BurstEmitData10emitAmount(
    QQuick3DParticleEmitter::BurstEmitData *self) {
  return self->emitAmount;
}

//  writes the data member int
//      QQuick3DParticleEmitter::BurstEmitData::emitAmount
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DParticleEmitter13BurstEmitData10emitAmount(
    QQuick3DParticleEmitter::BurstEmitData *self,
    int value) {
  self->emitAmount = value;
}

//  reads the data member int
//      QQuick3DParticleEmitter::BurstEmitData::emitCounter
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuick3DParticleEmitter13BurstEmitData11emitCounter(
    QQuick3DParticleEmitter::BurstEmitData *self) {
  return self->emitCounter;
}

//  writes the data member int
//      QQuick3DParticleEmitter::BurstEmitData::emitCounter
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DParticleEmitter13BurstEmitData11emitCounter(
    QQuick3DParticleEmitter::BurstEmitData *self,
    int value) {
  self->emitCounter = value;
}

//  reads the data member int
//      QQuick3DParticleEmitter::BurstEmitData::prevBurstTime
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuick3DParticleEmitter13BurstEmitData13prevBurstTime(
    QQuick3DParticleEmitter::BurstEmitData *self) {
  return self->prevBurstTime;
}

//  writes the data member int
//      QQuick3DParticleEmitter::BurstEmitData::prevBurstTime
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DParticleEmitter13BurstEmitData13prevBurstTime(
    QQuick3DParticleEmitter::BurstEmitData *self,
    int value) {
  self->prevBurstTime = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQuick3DParticleEmitter::BurstEmitData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DParticleEmitter::BurstEmitData> *ritual_list_make_QQuick3DParticleEmitter__BurstEmitData() {
  return new QList<QQuick3DParticleEmitter::BurstEmitData>();
}

//  void QList<QQuick3DParticleEmitter::BurstEmitData>::append(const
//      QQuick3DParticleEmitter::BurstEmitData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DParticleEmitter__BurstEmitData(
    QList<QQuick3DParticleEmitter::BurstEmitData> *self,
    const QQuick3DParticleEmitter::BurstEmitData *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DParticleEmitter::BurstEmitData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DParticleEmitter__BurstEmitData(
    const QList<QQuick3DParticleEmitter::BurstEmitData> *self) {
  return self->size();
}

//  const QQuick3DParticleEmitter::BurstEmitData
//      &QList<QQuick3DParticleEmitter::BurstEmitData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuick3DParticleEmitter::BurstEmitData *ritual_list_at_QQuick3DParticleEmitter__BurstEmitData(
    const QList<QQuick3DParticleEmitter::BurstEmitData> *self,
    long long index) {
  return new QQuick3DParticleEmitter::BurstEmitData(self->at(index));
}

//  QList<QQuick3DParticleEmitter::BurstEmitData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DParticleEmitter__BurstEmitData(
    QList<QQuick3DParticleEmitter::BurstEmitData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuick3DParticleEmitter::BurstEmitData::~BurstEmitData()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuick3DParticleEmitter13BurstEmitDataD1Ev(
    QQuick3DParticleEmitter::BurstEmitData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleEmitter::BurstEmitData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleEmitter_BurstEmitData() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleEmitter::BurstEmitData>());
}

//  the QMetaType of QList<QQuick3DParticleEmitter::BurstEmitData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DParticleEmitter__BurstEmitData() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DParticleEmitter::BurstEmitData>>());
}

//  the QMetaSequence of QList<QQuick3DParticleEmitter::BurstEmitData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DParticleEmitter__BurstEmitData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DParticleEmitter::BurstEmitData>>());
}
