//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DParticleLineParticle::LineDataHeader::LineDataHeader()
extern "C" Q_DECL_EXPORT
QQuick3DParticleLineParticle::LineDataHeader *ritual_ZN28QQuick3DParticleLineParticle14LineDataHeaderC1Ev() {
  return new QQuick3DParticleLineParticle::LineDataHeader();
}

//  reads the data member int
//      QQuick3DParticleLineParticle::LineDataHeader::emitterIndex
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuick3DParticleLineParticle14LineDataHeader12emitterIndex(
    QQuick3DParticleLineParticle::LineDataHeader *self) {
  return self->emitterIndex;
}

//  writes the data member int
//      QQuick3DParticleLineParticle::LineDataHeader::emitterIndex
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle14LineDataHeader12emitterIndex(
    QQuick3DParticleLineParticle::LineDataHeader *self,
    int value) {
  self->emitterIndex = value;
}

//  reads the data member int
//      QQuick3DParticleLineParticle::LineDataHeader::pointCount
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuick3DParticleLineParticle14LineDataHeader10pointCount(
    QQuick3DParticleLineParticle::LineDataHeader *self) {
  return self->pointCount;
}

//  writes the data member int
//      QQuick3DParticleLineParticle::LineDataHeader::pointCount
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle14LineDataHeader10pointCount(
    QQuick3DParticleLineParticle::LineDataHeader *self,
    int value) {
  self->pointCount = value;
}

//  reads the data member int
//      QQuick3DParticleLineParticle::LineDataHeader::currentIndex
extern "C" Q_DECL_EXPORT
int ritual_get_28QQuick3DParticleLineParticle14LineDataHeader12currentIndex(
    QQuick3DParticleLineParticle::LineDataHeader *self) {
  return self->currentIndex;
}

//  writes the data member int
//      QQuick3DParticleLineParticle::LineDataHeader::currentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle14LineDataHeader12currentIndex(
    QQuick3DParticleLineParticle::LineDataHeader *self,
    int value) {
  self->currentIndex = value;
}

//  reads the data member float
//      QQuick3DParticleLineParticle::LineDataHeader::length
extern "C" Q_DECL_EXPORT
float ritual_get_28QQuick3DParticleLineParticle14LineDataHeader6length(
    QQuick3DParticleLineParticle::LineDataHeader *self) {
  return self->length;
}

//  writes the data member float
//      QQuick3DParticleLineParticle::LineDataHeader::length
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleLineParticle14LineDataHeader6length(
    QQuick3DParticleLineParticle::LineDataHeader *self,
    float value) {
  self->length = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QQuick3DParticleLineParticle::LineDataHeader::~LineDataHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DParticleLineParticle14LineDataHeaderD1Ev(
    QQuick3DParticleLineParticle::LineDataHeader *self) {
  delete self;
}

//  QList<QQuick3DParticleLineParticle::LineDataHeader>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DParticleLineParticle::LineDataHeader> *ritual_list_make_QQuick3DParticleLineParticle__LineDataHeader() {
  return new QList<QQuick3DParticleLineParticle::LineDataHeader>();
}

//  void QList<QQuick3DParticleLineParticle::LineDataHeader>::append(const
//      QQuick3DParticleLineParticle::LineDataHeader &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DParticleLineParticle__LineDataHeader(
    QList<QQuick3DParticleLineParticle::LineDataHeader> *self,
    const QQuick3DParticleLineParticle::LineDataHeader *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DParticleLineParticle::LineDataHeader>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DParticleLineParticle__LineDataHeader(
    const QList<QQuick3DParticleLineParticle::LineDataHeader> *self) {
  return self->size();
}

//  const QQuick3DParticleLineParticle::LineDataHeader
//      &QList<QQuick3DParticleLineParticle::LineDataHeader>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuick3DParticleLineParticle::LineDataHeader *ritual_list_at_QQuick3DParticleLineParticle__LineDataHeader(
    const QList<QQuick3DParticleLineParticle::LineDataHeader> *self,
    long long index) {
  return new QQuick3DParticleLineParticle::LineDataHeader(self->at(index));
}

//  QList<QQuick3DParticleLineParticle::LineDataHeader>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DParticleLineParticle__LineDataHeader(
    QList<QQuick3DParticleLineParticle::LineDataHeader> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleLineParticle::LineDataHeader, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleLineParticle_LineDataHeader() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleLineParticle::LineDataHeader>());
}

//  the QMetaType of QList<QQuick3DParticleLineParticle::LineDataHeader>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DParticleLineParticle__LineDataHeader() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DParticleLineParticle::LineDataHeader>>());
}

//  the QMetaSequence of QList<QQuick3DParticleLineParticle::LineDataHeader>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DParticleLineParticle__LineDataHeader() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DParticleLineParticle::LineDataHeader>>());
}
