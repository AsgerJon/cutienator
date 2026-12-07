//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qcanuniqueiddescription_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/private/qcanuniqueiddescription_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/qcanuniqueiddescription.h>

//  bool QCanUniqueIdDescriptionPrivate::isShared() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QCanUniqueIdDescriptionPrivate8isSharedEv(
    const QCanUniqueIdDescriptionPrivate *self) {
  return self->isShared();
}

//  QCanUniqueIdDescriptionPrivate *QCanUniqueIdDescriptionPrivate::get(const
//      QCanUniqueIdDescription &desc)
extern "C" Q_DECL_EXPORT
QCanUniqueIdDescriptionPrivate *ritual_ZN30QCanUniqueIdDescriptionPrivate3getERK23QCanUniqueIdDescription(
    const QCanUniqueIdDescription *desc) {
  return QCanUniqueIdDescriptionPrivate::get(*desc);
}

//  QCanUniqueIdDescriptionPrivate::~QCanUniqueIdDescriptionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QCanUniqueIdDescriptionPrivateD1Ev(
    QCanUniqueIdDescriptionPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCanUniqueIdDescriptionPrivate::QCanUniqueIdDescriptionPrivate()
extern "C" Q_DECL_EXPORT
QCanUniqueIdDescriptionPrivate *ritual_ZN30QCanUniqueIdDescriptionPrivateC1Ev() {
  return new QCanUniqueIdDescriptionPrivate();
}

//  QCanUniqueIdDescriptionPrivate::QCanUniqueIdDescriptionPrivate(const
//      QCanUniqueIdDescriptionPrivate &other)
extern "C" Q_DECL_EXPORT
QCanUniqueIdDescriptionPrivate *ritual_ZN30QCanUniqueIdDescriptionPrivateC1ERKS_(
    const QCanUniqueIdDescriptionPrivate *other) {
  return new QCanUniqueIdDescriptionPrivate(*other);
}

//  reads the data member QtCanBus::DataSource
//      QCanUniqueIdDescriptionPrivate::source
extern "C" Q_DECL_EXPORT
QtCanBus::DataSource ritual_get_30QCanUniqueIdDescriptionPrivate6source(
    QCanUniqueIdDescriptionPrivate *self) {
  return self->source;
}

//  writes the data member QtCanBus::DataSource
//      QCanUniqueIdDescriptionPrivate::source
extern "C" Q_DECL_EXPORT
void ritual_set_30QCanUniqueIdDescriptionPrivate6source(
    QCanUniqueIdDescriptionPrivate *self,
    QtCanBus::DataSource value) {
  self->source = value;
}

//  reads the data member QSysInfo::Endian
//      QCanUniqueIdDescriptionPrivate::endian
extern "C" Q_DECL_EXPORT
QSysInfo::Endian ritual_get_30QCanUniqueIdDescriptionPrivate6endian(
    QCanUniqueIdDescriptionPrivate *self) {
  return self->endian;
}

//  writes the data member QSysInfo::Endian
//      QCanUniqueIdDescriptionPrivate::endian
extern "C" Q_DECL_EXPORT
void ritual_set_30QCanUniqueIdDescriptionPrivate6endian(
    QCanUniqueIdDescriptionPrivate *self,
    QSysInfo::Endian value) {
  self->endian = value;
}

//  reads the data member quint16 QCanUniqueIdDescriptionPrivate::startBit
extern "C" Q_DECL_EXPORT
quint16 ritual_get_30QCanUniqueIdDescriptionPrivate8startBit(
    QCanUniqueIdDescriptionPrivate *self) {
  return self->startBit;
}

//  writes the data member quint16 QCanUniqueIdDescriptionPrivate::startBit
extern "C" Q_DECL_EXPORT
void ritual_set_30QCanUniqueIdDescriptionPrivate8startBit(
    QCanUniqueIdDescriptionPrivate *self,
    quint16 value) {
  self->startBit = value;
}

//  reads the data member quint8 QCanUniqueIdDescriptionPrivate::bitLength
extern "C" Q_DECL_EXPORT
quint8 ritual_get_30QCanUniqueIdDescriptionPrivate9bitLength(
    QCanUniqueIdDescriptionPrivate *self) {
  return self->bitLength;
}

//  writes the data member quint8 QCanUniqueIdDescriptionPrivate::bitLength
extern "C" Q_DECL_EXPORT
void ritual_set_30QCanUniqueIdDescriptionPrivate9bitLength(
    QCanUniqueIdDescriptionPrivate *self,
    quint8 value) {
  self->bitLength = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanUniqueIdDescriptionPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanUniqueIdDescriptionPrivate() {
  return new QMetaType(QMetaType::fromType<QCanUniqueIdDescriptionPrivate>());
}
