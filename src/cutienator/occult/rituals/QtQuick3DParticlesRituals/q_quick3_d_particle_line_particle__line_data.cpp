//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>

//  QQuick3DParticleLineParticle::LineData::LineData()
extern "C" Q_DECL_EXPORT
QQuick3DParticleLineParticle::LineData *ritual_ZN28QQuick3DParticleLineParticle8LineDataC1Ev() {
  return new QQuick3DParticleLineParticle::LineData();
}

//  reads the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_28QQuick3DParticleLineParticle8LineData8position(
    QQuick3DParticleLineParticle::LineData *self) {
  return &self->position;
}

//  writes the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::position
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData8position(
    QQuick3DParticleLineParticle::LineData *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::normal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_28QQuick3DParticleLineParticle8LineData6normal(
    QQuick3DParticleLineParticle::LineData *self) {
  return &self->normal;
}

//  writes the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::normal
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData6normal(
    QQuick3DParticleLineParticle::LineData *self,
    const QVector3D *value) {
  self->normal = *value;
}

//  reads the data member QVector4D
//      QQuick3DParticleLineParticle::LineData::color
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_28QQuick3DParticleLineParticle8LineData5color(
    QQuick3DParticleLineParticle::LineData *self) {
  return &self->color;
}

//  writes the data member QVector4D
//      QQuick3DParticleLineParticle::LineData::color
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData5color(
    QQuick3DParticleLineParticle::LineData *self,
    const QVector4D *value) {
  self->color = *value;
}

//  reads the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::tangent
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_28QQuick3DParticleLineParticle8LineData7tangent(
    QQuick3DParticleLineParticle::LineData *self) {
  return &self->tangent;
}

//  writes the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::tangent
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData7tangent(
    QQuick3DParticleLineParticle::LineData *self,
    const QVector3D *value) {
  self->tangent = *value;
}

//  reads the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::binormal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_28QQuick3DParticleLineParticle8LineData8binormal(
    QQuick3DParticleLineParticle::LineData *self) {
  return &self->binormal;
}

//  writes the data member QVector3D
//      QQuick3DParticleLineParticle::LineData::binormal
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData8binormal(
    QQuick3DParticleLineParticle::LineData *self,
    const QVector3D *value) {
  self->binormal = *value;
}

//  reads the data member float QQuick3DParticleLineParticle::LineData::size
extern "C" Q_DECL_EXPORT
float ritual_get_28QQuick3DParticleLineParticle8LineData4size(
    QQuick3DParticleLineParticle::LineData *self) {
  return self->size;
}

//  writes the data member float QQuick3DParticleLineParticle::LineData::size
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData4size(
    QQuick3DParticleLineParticle::LineData *self,
    float value) {
  self->size = value;
}

//  reads the data member float
//      QQuick3DParticleLineParticle::LineData::length
extern "C" Q_DECL_EXPORT
float ritual_get_28QQuick3DParticleLineParticle8LineData6length(
    QQuick3DParticleLineParticle::LineData *self) {
  return self->length;
}

//  writes the data member float
//      QQuick3DParticleLineParticle::LineData::length
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle8LineData6length(
    QQuick3DParticleLineParticle::LineData *self,
    float value) {
  self->length = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QQuick3DParticleLineParticle::LineData::~LineData()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DParticleLineParticle8LineDataD1Ev(
    QQuick3DParticleLineParticle::LineData *self) {
  delete self;
}

//  QList<QQuick3DParticleLineParticle::LineData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DParticleLineParticle::LineData> *ritual_list_make_QQuick3DParticleLineParticle__LineData() {
  return new QList<QQuick3DParticleLineParticle::LineData>();
}

//  void QList<QQuick3DParticleLineParticle::LineData>::append(const
//      QQuick3DParticleLineParticle::LineData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DParticleLineParticle__LineData(
    QList<QQuick3DParticleLineParticle::LineData> *self,
    const QQuick3DParticleLineParticle::LineData *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DParticleLineParticle::LineData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DParticleLineParticle__LineData(
    const QList<QQuick3DParticleLineParticle::LineData> *self) {
  return self->size();
}

//  const QQuick3DParticleLineParticle::LineData
//      &QList<QQuick3DParticleLineParticle::LineData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuick3DParticleLineParticle::LineData *ritual_list_at_QQuick3DParticleLineParticle__LineData(
    const QList<QQuick3DParticleLineParticle::LineData> *self,
    long long index) {
  return new QQuick3DParticleLineParticle::LineData(self->at(index));
}

//  QList<QQuick3DParticleLineParticle::LineData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DParticleLineParticle__LineData(
    QList<QQuick3DParticleLineParticle::LineData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleLineParticle::LineData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleLineParticle_LineData() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleLineParticle::LineData>());
}

//  the QMetaType of QList<QQuick3DParticleLineParticle::LineData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DParticleLineParticle__LineData() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DParticleLineParticle::LineData>>());
}

//  the QMetaSequence of QList<QQuick3DParticleLineParticle::LineData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DParticleLineParticle__LineData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DParticleLineParticle::LineData>>());
}
