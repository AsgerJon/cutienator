//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DParticleData::~QQuick3DParticleData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DParticleDataD1Ev(QQuick3DParticleData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  QQuick3DParticleData::QQuick3DParticleData()
extern "C" Q_DECL_EXPORT
QQuick3DParticleData *ritual_ZN20QQuick3DParticleDataC1Ev() {
  return new QQuick3DParticleData();
}

//  QQuick3DParticleData::QQuick3DParticleData(const QQuick3DParticleData
//      &other)
extern "C" Q_DECL_EXPORT
QQuick3DParticleData *ritual_ZN20QQuick3DParticleDataC1ERKS_(
    const QQuick3DParticleData *other) {
  return new QQuick3DParticleData(*other);
}

//  reads the data member QVector3D QQuick3DParticleData::startPosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QQuick3DParticleData13startPosition(
    QQuick3DParticleData *self) {
  return &self->startPosition;
}

//  writes the data member QVector3D QQuick3DParticleData::startPosition
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData13startPosition(
    QQuick3DParticleData *self,
    const QVector3D *value) {
  self->startPosition = *value;
}

//  reads the data member QVector3D QQuick3DParticleData::startVelocity
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QQuick3DParticleData13startVelocity(
    QQuick3DParticleData *self) {
  return &self->startVelocity;
}

//  writes the data member QVector3D QQuick3DParticleData::startVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData13startVelocity(
    QQuick3DParticleData *self,
    const QVector3D *value) {
  self->startVelocity = *value;
}

//  reads the data member QVector3D QQuick3DParticleData::surfaceNormal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QQuick3DParticleData13surfaceNormal(
    QQuick3DParticleData *self) {
  return &self->surfaceNormal;
}

//  writes the data member QVector3D QQuick3DParticleData::surfaceNormal
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData13surfaceNormal(
    QQuick3DParticleData *self,
    const QVector3D *value) {
  self->surfaceNormal = *value;
}

//  reads the data member Vector3b QQuick3DParticleData::startRotation
extern "C" Q_DECL_EXPORT
Vector3b *ritual_get_20QQuick3DParticleData13startRotation(
    QQuick3DParticleData *self) {
  return &self->startRotation;
}

//  writes the data member Vector3b QQuick3DParticleData::startRotation
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData13startRotation(
    QQuick3DParticleData *self,
    const Vector3b *value) {
  self->startRotation = *value;
}

//  reads the data member Vector3b
//      QQuick3DParticleData::startRotationVelocity
extern "C" Q_DECL_EXPORT
Vector3b *ritual_get_20QQuick3DParticleData21startRotationVelocity(
    QQuick3DParticleData *self) {
  return &self->startRotationVelocity;
}

//  writes the data member Vector3b
//      QQuick3DParticleData::startRotationVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData21startRotationVelocity(
    QQuick3DParticleData *self,
    const Vector3b *value) {
  self->startRotationVelocity = *value;
}

//  reads the data member Color4ub QQuick3DParticleData::startColor
extern "C" Q_DECL_EXPORT
Color4ub *ritual_get_20QQuick3DParticleData10startColor(
    QQuick3DParticleData *self) {
  return &self->startColor;
}

//  writes the data member Color4ub QQuick3DParticleData::startColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData10startColor(
    QQuick3DParticleData *self,
    const Color4ub *value) {
  self->startColor = *value;
}

//  reads the data member float QQuick3DParticleData::startTime
extern "C" Q_DECL_EXPORT
float ritual_get_20QQuick3DParticleData9startTime(
    QQuick3DParticleData *self) {
  return self->startTime;
}

//  writes the data member float QQuick3DParticleData::startTime
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData9startTime(
    QQuick3DParticleData *self,
    float value) {
  self->startTime = value;
}

//  reads the data member float QQuick3DParticleData::lifetime
extern "C" Q_DECL_EXPORT
float ritual_get_20QQuick3DParticleData8lifetime(
    QQuick3DParticleData *self) {
  return self->lifetime;
}

//  writes the data member float QQuick3DParticleData::lifetime
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData8lifetime(
    QQuick3DParticleData *self,
    float value) {
  self->lifetime = value;
}

//  reads the data member float QQuick3DParticleData::startSize
extern "C" Q_DECL_EXPORT
float ritual_get_20QQuick3DParticleData9startSize(
    QQuick3DParticleData *self) {
  return self->startSize;
}

//  writes the data member float QQuick3DParticleData::startSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData9startSize(
    QQuick3DParticleData *self,
    float value) {
  self->startSize = value;
}

//  reads the data member float QQuick3DParticleData::endSize
extern "C" Q_DECL_EXPORT
float ritual_get_20QQuick3DParticleData7endSize(QQuick3DParticleData *self) {
  return self->endSize;
}

//  writes the data member float QQuick3DParticleData::endSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData7endSize(
    QQuick3DParticleData *self,
    float value) {
  self->endSize = value;
}

//  reads the data member float QQuick3DParticleData::animationTime
extern "C" Q_DECL_EXPORT
float ritual_get_20QQuick3DParticleData13animationTime(
    QQuick3DParticleData *self) {
  return self->animationTime;
}

//  writes the data member float QQuick3DParticleData::animationTime
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData13animationTime(
    QQuick3DParticleData *self,
    float value) {
  self->animationTime = value;
}

//  reads the data member int QQuick3DParticleData::index
extern "C" Q_DECL_EXPORT
int ritual_get_20QQuick3DParticleData5index(QQuick3DParticleData *self) {
  return self->index;
}

//  writes the data member int QQuick3DParticleData::index
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData5index(
    QQuick3DParticleData *self,
    int value) {
  self->index = value;
}

//  reads the data member bool QQuick3DParticleData::reversed
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQuick3DParticleData8reversed(QQuick3DParticleData *self) {
  return self->reversed;
}

//  writes the data member bool QQuick3DParticleData::reversed
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DParticleData8reversed(
    QQuick3DParticleData *self,
    bool value) {
  self->reversed = value;
}

//  QList<QQuick3DParticleData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DParticleData> *ritual_list_make_QQuick3DParticleData() {
  return new QList<QQuick3DParticleData>();
}

//  void QList<QQuick3DParticleData>::append(const QQuick3DParticleData
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DParticleData(
    QList<QQuick3DParticleData> *self,
    const QQuick3DParticleData *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DParticleData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DParticleData(
    const QList<QQuick3DParticleData> *self) {
  return self->size();
}

//  const QQuick3DParticleData &QList<QQuick3DParticleData>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuick3DParticleData *ritual_list_at_QQuick3DParticleData(
    const QList<QQuick3DParticleData> *self,
    long long index) {
  return new QQuick3DParticleData(self->at(index));
}

//  QList<QQuick3DParticleData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DParticleData(
    QList<QQuick3DParticleData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleData() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleData>());
}

//  the QMetaType of QList<QQuick3DParticleData>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DParticleData() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DParticleData>>());
}

//  the QMetaSequence of QList<QQuick3DParticleData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DParticleData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DParticleData>>());
}
