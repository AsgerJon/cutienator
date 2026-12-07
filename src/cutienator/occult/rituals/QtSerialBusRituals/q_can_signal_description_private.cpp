//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qcansignaldescription_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/private/qcansignaldescription_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtSerialBus/qcansignaldescription.h>

//  bool QCanSignalDescriptionPrivate::muxValueInRange(const QVariant &value,
//      const QCanSignalDescription::MultiplexValues &ranges) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QCanSignalDescriptionPrivate15muxValueInRangeERK8QVariantRK5QListIN21QCanSignalDescription19MultiplexValueRangeEE(
    const QCanSignalDescriptionPrivate *self,
    const QVariant *value,
    const QCanSignalDescription::MultiplexValues *ranges) {
  return self->muxValueInRange(*value, *ranges);
}

//  bool QCanSignalDescriptionPrivate::isShared() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QCanSignalDescriptionPrivate8isSharedEv(
    const QCanSignalDescriptionPrivate *self) {
  return self->isShared();
}

//  QCanSignalDescriptionPrivate *QCanSignalDescriptionPrivate::get(const
//      QCanSignalDescription &desc)
extern "C" Q_DECL_EXPORT
QCanSignalDescriptionPrivate *ritual_ZN28QCanSignalDescriptionPrivate3getERK21QCanSignalDescription(
    const QCanSignalDescription *desc) {
  return QCanSignalDescriptionPrivate::get(*desc);
}

//  QCanSignalDescriptionPrivate::~QCanSignalDescriptionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QCanSignalDescriptionPrivateD1Ev(
    QCanSignalDescriptionPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QCanSignalDescriptionPrivate::QCanSignalDescriptionPrivate()
extern "C" Q_DECL_EXPORT
QCanSignalDescriptionPrivate *ritual_ZN28QCanSignalDescriptionPrivateC1Ev() {
  return new QCanSignalDescriptionPrivate();
}

//  QCanSignalDescriptionPrivate::QCanSignalDescriptionPrivate(const
//      QCanSignalDescriptionPrivate &other)
extern "C" Q_DECL_EXPORT
QCanSignalDescriptionPrivate *ritual_ZN28QCanSignalDescriptionPrivateC1ERKS_(
    const QCanSignalDescriptionPrivate *other) {
  return new QCanSignalDescriptionPrivate(*other);
}

//  reads the data member QString QCanSignalDescriptionPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QCanSignalDescriptionPrivate4name(
    QCanSignalDescriptionPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QCanSignalDescriptionPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate4name(
    QCanSignalDescriptionPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QCanSignalDescriptionPrivate::unit
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QCanSignalDescriptionPrivate4unit(
    QCanSignalDescriptionPrivate *self) {
  return new QString(self->unit);
}

//  writes the data member QString QCanSignalDescriptionPrivate::unit
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate4unit(
    QCanSignalDescriptionPrivate *self,
    const QString *value) {
  self->unit = *value;
}

//  reads the data member QString QCanSignalDescriptionPrivate::receiver
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QCanSignalDescriptionPrivate8receiver(
    QCanSignalDescriptionPrivate *self) {
  return new QString(self->receiver);
}

//  writes the data member QString QCanSignalDescriptionPrivate::receiver
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate8receiver(
    QCanSignalDescriptionPrivate *self,
    const QString *value) {
  self->receiver = *value;
}

//  reads the data member QString QCanSignalDescriptionPrivate::comment
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QCanSignalDescriptionPrivate7comment(
    QCanSignalDescriptionPrivate *self) {
  return new QString(self->comment);
}

//  writes the data member QString QCanSignalDescriptionPrivate::comment
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate7comment(
    QCanSignalDescriptionPrivate *self,
    const QString *value) {
  self->comment = *value;
}

//  reads the data member QtCanBus::DataSource
//      QCanSignalDescriptionPrivate::source
extern "C" Q_DECL_EXPORT
QtCanBus::DataSource ritual_get_28QCanSignalDescriptionPrivate6source(
    QCanSignalDescriptionPrivate *self) {
  return self->source;
}

//  writes the data member QtCanBus::DataSource
//      QCanSignalDescriptionPrivate::source
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate6source(
    QCanSignalDescriptionPrivate *self,
    QtCanBus::DataSource value) {
  self->source = value;
}

//  reads the data member QSysInfo::Endian
//      QCanSignalDescriptionPrivate::endian
extern "C" Q_DECL_EXPORT
QSysInfo::Endian ritual_get_28QCanSignalDescriptionPrivate6endian(
    QCanSignalDescriptionPrivate *self) {
  return self->endian;
}

//  writes the data member QSysInfo::Endian
//      QCanSignalDescriptionPrivate::endian
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate6endian(
    QCanSignalDescriptionPrivate *self,
    QSysInfo::Endian value) {
  self->endian = value;
}

//  reads the data member QtCanBus::DataFormat
//      QCanSignalDescriptionPrivate::format
extern "C" Q_DECL_EXPORT
QtCanBus::DataFormat ritual_get_28QCanSignalDescriptionPrivate6format(
    QCanSignalDescriptionPrivate *self) {
  return self->format;
}

//  writes the data member QtCanBus::DataFormat
//      QCanSignalDescriptionPrivate::format
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate6format(
    QCanSignalDescriptionPrivate *self,
    QtCanBus::DataFormat value) {
  self->format = value;
}

//  reads the data member quint16 QCanSignalDescriptionPrivate::startBit
extern "C" Q_DECL_EXPORT
quint16 ritual_get_28QCanSignalDescriptionPrivate8startBit(
    QCanSignalDescriptionPrivate *self) {
  return self->startBit;
}

//  writes the data member quint16 QCanSignalDescriptionPrivate::startBit
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate8startBit(
    QCanSignalDescriptionPrivate *self,
    quint16 value) {
  self->startBit = value;
}

//  reads the data member quint16 QCanSignalDescriptionPrivate::dataLength
extern "C" Q_DECL_EXPORT
quint16 ritual_get_28QCanSignalDescriptionPrivate10dataLength(
    QCanSignalDescriptionPrivate *self) {
  return self->dataLength;
}

//  writes the data member quint16 QCanSignalDescriptionPrivate::dataLength
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate10dataLength(
    QCanSignalDescriptionPrivate *self,
    quint16 value) {
  self->dataLength = value;
}

//  reads the data member double QCanSignalDescriptionPrivate::factor
extern "C" Q_DECL_EXPORT
double ritual_get_28QCanSignalDescriptionPrivate6factor(
    QCanSignalDescriptionPrivate *self) {
  return self->factor;
}

//  writes the data member double QCanSignalDescriptionPrivate::factor
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate6factor(
    QCanSignalDescriptionPrivate *self,
    double value) {
  self->factor = value;
}

//  reads the data member double QCanSignalDescriptionPrivate::offset
extern "C" Q_DECL_EXPORT
double ritual_get_28QCanSignalDescriptionPrivate6offset(
    QCanSignalDescriptionPrivate *self) {
  return self->offset;
}

//  writes the data member double QCanSignalDescriptionPrivate::offset
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate6offset(
    QCanSignalDescriptionPrivate *self,
    double value) {
  self->offset = value;
}

//  reads the data member double QCanSignalDescriptionPrivate::scaling
extern "C" Q_DECL_EXPORT
double ritual_get_28QCanSignalDescriptionPrivate7scaling(
    QCanSignalDescriptionPrivate *self) {
  return self->scaling;
}

//  writes the data member double QCanSignalDescriptionPrivate::scaling
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate7scaling(
    QCanSignalDescriptionPrivate *self,
    double value) {
  self->scaling = value;
}

//  reads the data member double QCanSignalDescriptionPrivate::minimum
extern "C" Q_DECL_EXPORT
double ritual_get_28QCanSignalDescriptionPrivate7minimum(
    QCanSignalDescriptionPrivate *self) {
  return self->minimum;
}

//  writes the data member double QCanSignalDescriptionPrivate::minimum
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate7minimum(
    QCanSignalDescriptionPrivate *self,
    double value) {
  self->minimum = value;
}

//  reads the data member double QCanSignalDescriptionPrivate::maximum
extern "C" Q_DECL_EXPORT
double ritual_get_28QCanSignalDescriptionPrivate7maximum(
    QCanSignalDescriptionPrivate *self) {
  return self->maximum;
}

//  writes the data member double QCanSignalDescriptionPrivate::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate7maximum(
    QCanSignalDescriptionPrivate *self,
    double value) {
  self->maximum = value;
}

//  reads the data member QtCanBus::MultiplexState
//      QCanSignalDescriptionPrivate::muxState
extern "C" Q_DECL_EXPORT
QtCanBus::MultiplexState ritual_get_28QCanSignalDescriptionPrivate8muxState(
    QCanSignalDescriptionPrivate *self) {
  return self->muxState;
}

//  writes the data member QtCanBus::MultiplexState
//      QCanSignalDescriptionPrivate::muxState
extern "C" Q_DECL_EXPORT
void ritual_set_28QCanSignalDescriptionPrivate8muxState(
    QCanSignalDescriptionPrivate *self,
    QtCanBus::MultiplexState value) {
  self->muxState = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanSignalDescriptionPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanSignalDescriptionPrivate() {
  return new QMetaType(QMetaType::fromType<QCanSignalDescriptionPrivate>());
}
