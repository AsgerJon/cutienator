//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiParticleData::~QSSGRhiParticleData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiParticleDataD1Ev(QSSGRhiParticleData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QSSGRhiParticleData::QSSGRhiParticleData()
extern "C" Q_DECL_EXPORT
QSSGRhiParticleData *ritual_ZN19QSSGRhiParticleDataC1Ev() {
  return new QSSGRhiParticleData();
}

//  QSSGRhiParticleData::QSSGRhiParticleData(const QSSGRhiParticleData
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRhiParticleData *ritual_ZN19QSSGRhiParticleDataC1ERKS_(
    const QSSGRhiParticleData *other) {
  return new QSSGRhiParticleData(*other);
}

//  reads the data member QRhiTexture * QSSGRhiParticleData::texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_19QSSGRhiParticleData7texture(
    QSSGRhiParticleData *self) {
  return self->texture;
}

//  writes the data member QRhiTexture * QSSGRhiParticleData::texture
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiParticleData7texture(
    QSSGRhiParticleData *self,
    QRhiTexture *value) {
  self->texture = value;
}

//  reads the data member QByteArray QSSGRhiParticleData::sortedData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QSSGRhiParticleData10sortedData(
    QSSGRhiParticleData *self) {
  return &self->sortedData;
}

//  writes the data member QByteArray QSSGRhiParticleData::sortedData
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiParticleData10sortedData(
    QSSGRhiParticleData *self,
    const QByteArray *value) {
  self->sortedData = *value;
}

//  reads the data member QByteArray QSSGRhiParticleData::convertData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QSSGRhiParticleData11convertData(
    QSSGRhiParticleData *self) {
  return &self->convertData;
}

//  writes the data member QByteArray QSSGRhiParticleData::convertData
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiParticleData11convertData(
    QSSGRhiParticleData *self,
    const QByteArray *value) {
  self->convertData = *value;
}

//  reads the data member QList<QSSGRhiSortData>
//      QSSGRhiParticleData::sortData
extern "C" Q_DECL_EXPORT
QList<QSSGRhiSortData> *ritual_get_19QSSGRhiParticleData8sortData(
    QSSGRhiParticleData *self) {
  return &self->sortData;
}

//  writes the data member QList<QSSGRhiSortData>
//      QSSGRhiParticleData::sortData
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiParticleData8sortData(
    QSSGRhiParticleData *self,
    const QList<QSSGRhiSortData> *value) {
  self->sortData = *value;
}

//  reads the data member int QSSGRhiParticleData::particleCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QSSGRhiParticleData13particleCount(
    QSSGRhiParticleData *self) {
  return self->particleCount;
}

//  writes the data member int QSSGRhiParticleData::particleCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiParticleData13particleCount(
    QSSGRhiParticleData *self,
    int value) {
  self->particleCount = value;
}

//  reads the data member int QSSGRhiParticleData::serial
extern "C" Q_DECL_EXPORT
int ritual_get_19QSSGRhiParticleData6serial(QSSGRhiParticleData *self) {
  return self->serial;
}

//  writes the data member int QSSGRhiParticleData::serial
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiParticleData6serial(
    QSSGRhiParticleData *self,
    int value) {
  self->serial = value;
}

//  reads the data member bool QSSGRhiParticleData::sorting
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSSGRhiParticleData7sorting(QSSGRhiParticleData *self) {
  return self->sorting;
}

//  writes the data member bool QSSGRhiParticleData::sorting
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiParticleData7sorting(
    QSSGRhiParticleData *self,
    bool value) {
  self->sorting = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiParticleData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiParticleData() {
  return new QMetaType(QMetaType::fromType<QSSGRhiParticleData>());
}
