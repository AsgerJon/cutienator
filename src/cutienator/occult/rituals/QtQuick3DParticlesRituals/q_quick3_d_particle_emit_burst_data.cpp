//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DParticleEmitBurstData::~QQuick3DParticleEmitBurstData()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DParticleEmitBurstDataD1Ev(
    QQuick3DParticleEmitBurstData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  QQuick3DParticleEmitBurstData::QQuick3DParticleEmitBurstData()
extern "C" Q_DECL_EXPORT
QQuick3DParticleEmitBurstData *ritual_ZN29QQuick3DParticleEmitBurstDataC1Ev() {
  return new QQuick3DParticleEmitBurstData();
}

//  QQuick3DParticleEmitBurstData::QQuick3DParticleEmitBurstData(const
//      QQuick3DParticleEmitBurstData &other)
extern "C" Q_DECL_EXPORT
QQuick3DParticleEmitBurstData *ritual_ZN29QQuick3DParticleEmitBurstDataC1ERKS_(
    const QQuick3DParticleEmitBurstData *other) {
  return new QQuick3DParticleEmitBurstData(*other);
}

//  reads the data member int QQuick3DParticleEmitBurstData::amount
extern "C" Q_DECL_EXPORT
int ritual_get_29QQuick3DParticleEmitBurstData6amount(
    QQuick3DParticleEmitBurstData *self) {
  return self->amount;
}

//  writes the data member int QQuick3DParticleEmitBurstData::amount
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleEmitBurstData6amount(
    QQuick3DParticleEmitBurstData *self,
    int value) {
  self->amount = value;
}

//  reads the data member int QQuick3DParticleEmitBurstData::time
extern "C" Q_DECL_EXPORT
int ritual_get_29QQuick3DParticleEmitBurstData4time(
    QQuick3DParticleEmitBurstData *self) {
  return self->time;
}

//  writes the data member int QQuick3DParticleEmitBurstData::time
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleEmitBurstData4time(
    QQuick3DParticleEmitBurstData *self,
    int value) {
  self->time = value;
}

//  reads the data member int QQuick3DParticleEmitBurstData::duration
extern "C" Q_DECL_EXPORT
int ritual_get_29QQuick3DParticleEmitBurstData8duration(
    QQuick3DParticleEmitBurstData *self) {
  return self->duration;
}

//  writes the data member int QQuick3DParticleEmitBurstData::duration
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleEmitBurstData8duration(
    QQuick3DParticleEmitBurstData *self,
    int value) {
  self->duration = value;
}

//  reads the data member QVector3D QQuick3DParticleEmitBurstData::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_29QQuick3DParticleEmitBurstData8position(
    QQuick3DParticleEmitBurstData *self) {
  return &self->position;
}

//  writes the data member QVector3D QQuick3DParticleEmitBurstData::position
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DParticleEmitBurstData8position(
    QQuick3DParticleEmitBurstData *self,
    const QVector3D *value) {
  self->position = *value;
}

//  QList<QQuick3DParticleEmitBurstData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DParticleEmitBurstData> *ritual_list_make_QQuick3DParticleEmitBurstData() {
  return new QList<QQuick3DParticleEmitBurstData>();
}

//  void QList<QQuick3DParticleEmitBurstData>::append(const
//      QQuick3DParticleEmitBurstData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DParticleEmitBurstData(
    QList<QQuick3DParticleEmitBurstData> *self,
    const QQuick3DParticleEmitBurstData *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DParticleEmitBurstData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DParticleEmitBurstData(
    const QList<QQuick3DParticleEmitBurstData> *self) {
  return self->size();
}

//  const QQuick3DParticleEmitBurstData
//      &QList<QQuick3DParticleEmitBurstData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuick3DParticleEmitBurstData *ritual_list_at_QQuick3DParticleEmitBurstData(
    const QList<QQuick3DParticleEmitBurstData> *self,
    long long index) {
  return new QQuick3DParticleEmitBurstData(self->at(index));
}

//  QList<QQuick3DParticleEmitBurstData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DParticleEmitBurstData(
    QList<QQuick3DParticleEmitBurstData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleEmitBurstData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleEmitBurstData() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleEmitBurstData>());
}

//  the QMetaType of QList<QQuick3DParticleEmitBurstData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DParticleEmitBurstData() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DParticleEmitBurstData>>());
}

//  the QMetaSequence of QList<QQuick3DParticleEmitBurstData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DParticleEmitBurstData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DParticleEmitBurstData>>());
}
