//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DParticleLineParticle::FadeOutLineData::FadeOutLineData()
extern "C" Q_DECL_EXPORT
QQuick3DParticleLineParticle::FadeOutLineData *ritual_ZN28QQuick3DParticleLineParticle15FadeOutLineDataC1Ev() {
  return new QQuick3DParticleLineParticle::FadeOutLineData();
}

//  reads the data member int
//      QQuick3DParticleLineParticle::FadeOutLineData::emitterIndex
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuick3DParticleLineParticle15FadeOutLineData12emitterIndex(
    QQuick3DParticleLineParticle::FadeOutLineData *self) {
  return self->emitterIndex;
}

//  writes the data member int
//      QQuick3DParticleLineParticle::FadeOutLineData::emitterIndex
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle15FadeOutLineData12emitterIndex(
    QQuick3DParticleLineParticle::FadeOutLineData *self,
    int value) {
  self->emitterIndex = value;
}

//  reads the data member float
//      QQuick3DParticleLineParticle::FadeOutLineData::beginTime
extern "C" Q_DECL_EXPORT
float ritual_get_28QQuick3DParticleLineParticle15FadeOutLineData9beginTime(
    QQuick3DParticleLineParticle::FadeOutLineData *self) {
  return self->beginTime;
}

//  writes the data member float
//      QQuick3DParticleLineParticle::FadeOutLineData::beginTime
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle15FadeOutLineData9beginTime(
    QQuick3DParticleLineParticle::FadeOutLineData *self,
    float value) {
  self->beginTime = value;
}

//  reads the data member float
//      QQuick3DParticleLineParticle::FadeOutLineData::endTime
extern "C" Q_DECL_EXPORT
float ritual_get_28QQuick3DParticleLineParticle15FadeOutLineData7endTime(
    QQuick3DParticleLineParticle::FadeOutLineData *self) {
  return self->endTime;
}

//  writes the data member float
//      QQuick3DParticleLineParticle::FadeOutLineData::endTime
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle15FadeOutLineData7endTime(
    QQuick3DParticleLineParticle::FadeOutLineData *self,
    float value) {
  self->endTime = value;
}

//  reads the data member float
//      QQuick3DParticleLineParticle::FadeOutLineData::timeFactor
extern "C" Q_DECL_EXPORT
float ritual_get_28QQuick3DParticleLineParticle15FadeOutLineData10timeFactor(
    QQuick3DParticleLineParticle::FadeOutLineData *self) {
  return self->timeFactor;
}

//  writes the data member float
//      QQuick3DParticleLineParticle::FadeOutLineData::timeFactor
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle15FadeOutLineData10timeFactor(
    QQuick3DParticleLineParticle::FadeOutLineData *self,
    float value) {
  self->timeFactor = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QQuick3DParticleLineParticle::FadeOutLineData::~FadeOutLineData()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DParticleLineParticle15FadeOutLineDataD1Ev(
    QQuick3DParticleLineParticle::FadeOutLineData *self) {
  delete self;
}

//  reads the data member LineDataHeader
//      QQuick3DParticleLineParticle::FadeOutLineData::header
extern "C" Q_DECL_EXPORT
QQuick3DParticleLineParticle::LineDataHeader *ritual_get_28QQuick3DParticleLineParticle15FadeOutLineData6header(
    QQuick3DParticleLineParticle::FadeOutLineData *self) {
  return &self->header;
}

//  writes the data member LineDataHeader
//      QQuick3DParticleLineParticle::FadeOutLineData::header
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle15FadeOutLineData6header(
    QQuick3DParticleLineParticle::FadeOutLineData *self,
    const QQuick3DParticleLineParticle::LineDataHeader *value) {
  self->header = *value;
}

//  reads the data member QVector<LineData>
//      QQuick3DParticleLineParticle::FadeOutLineData::lineData
extern "C" Q_DECL_EXPORT
QList<QQuick3DParticleLineParticle::LineData> *ritual_get_28QQuick3DParticleLineParticle15FadeOutLineData8lineData(
    QQuick3DParticleLineParticle::FadeOutLineData *self) {
  return &self->lineData;
}

//  writes the data member QVector<LineData>
//      QQuick3DParticleLineParticle::FadeOutLineData::lineData
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle15FadeOutLineData8lineData(
    QQuick3DParticleLineParticle::FadeOutLineData *self,
    const QList<QQuick3DParticleLineParticle::LineData> *value) {
  self->lineData = *value;
}

//  QList<QQuick3DParticleLineParticle::FadeOutLineData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DParticleLineParticle::FadeOutLineData> *ritual_list_make_QQuick3DParticleLineParticle__FadeOutLineData() {
  return new QList<QQuick3DParticleLineParticle::FadeOutLineData>();
}

//  void QList<QQuick3DParticleLineParticle::FadeOutLineData>::append(const
//      QQuick3DParticleLineParticle::FadeOutLineData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DParticleLineParticle__FadeOutLineData(
    QList<QQuick3DParticleLineParticle::FadeOutLineData> *self,
    const QQuick3DParticleLineParticle::FadeOutLineData *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DParticleLineParticle::FadeOutLineData>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DParticleLineParticle__FadeOutLineData(
    const QList<QQuick3DParticleLineParticle::FadeOutLineData> *self) {
  return self->size();
}

//  const QQuick3DParticleLineParticle::FadeOutLineData
//      &QList<QQuick3DParticleLineParticle::FadeOutLineData>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQuick3DParticleLineParticle::FadeOutLineData *ritual_list_at_QQuick3DParticleLineParticle__FadeOutLineData(
    const QList<QQuick3DParticleLineParticle::FadeOutLineData> *self,
    long long index) {
  return new QQuick3DParticleLineParticle::FadeOutLineData(self->at(index));
}

//  QList<QQuick3DParticleLineParticle::FadeOutLineData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DParticleLineParticle__FadeOutLineData(
    QList<QQuick3DParticleLineParticle::FadeOutLineData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleLineParticle::FadeOutLineData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleLineParticle_FadeOutLineData() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleLineParticle::FadeOutLineData>());
}

//  the QMetaType of QList<QQuick3DParticleLineParticle::FadeOutLineData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DParticleLineParticle__FadeOutLineData() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DParticleLineParticle::FadeOutLineData>>());
}

//  the QMetaSequence of
//      QList<QQuick3DParticleLineParticle::FadeOutLineData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DParticleLineParticle__FadeOutLineData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DParticleLineParticle::FadeOutLineData>>());
}
