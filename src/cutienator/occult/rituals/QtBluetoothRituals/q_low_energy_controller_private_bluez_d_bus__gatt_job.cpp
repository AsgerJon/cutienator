//  Written by dev_tooling.RitualGenerator from the records of QtBluetooth/6.
//  12.0/QtBluetooth/private/qlowenergycontroller_bluezdbus_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtBluetooth/qtbluetoothglobal.h>
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/qlowenergycontroller_bluezdbus_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QLowEnergyControllerPrivateBluezDBus::GattJob::GattJob()
extern "C" Q_DECL_EXPORT
QLowEnergyControllerPrivateBluezDBus::GattJob *ritual_ZN36QLowEnergyControllerPrivateBluezDBus7GattJobC1Ev() {
  return new QLowEnergyControllerPrivateBluezDBus::GattJob();
}

//  reads the data member JobFlags
//      QLowEnergyControllerPrivateBluezDBus::GattJob::flags
extern "C" Q_DECL_EXPORT
int ritual_get_36QLowEnergyControllerPrivateBluezDBus7GattJob5flags(
    QLowEnergyControllerPrivateBluezDBus::GattJob *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member JobFlags
//      QLowEnergyControllerPrivateBluezDBus::GattJob::flags
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus7GattJob5flags(
    QLowEnergyControllerPrivateBluezDBus::GattJob *self,
    int value) {
  self->flags = QFlags<QLowEnergyControllerPrivateBluezDBus::GattJob::JobFlag>::fromInt(value);
}

//  reads the data member QLowEnergyHandle
//      QLowEnergyControllerPrivateBluezDBus::GattJob::handle
extern "C" Q_DECL_EXPORT
QLowEnergyHandle ritual_get_36QLowEnergyControllerPrivateBluezDBus7GattJob6handle(
    QLowEnergyControllerPrivateBluezDBus::GattJob *self) {
  return self->handle;
}

//  writes the data member QLowEnergyHandle
//      QLowEnergyControllerPrivateBluezDBus::GattJob::handle
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus7GattJob6handle(
    QLowEnergyControllerPrivateBluezDBus::GattJob *self,
    QLowEnergyHandle value) {
  self->handle = value;
}

//  reads the data member QByteArray
//      QLowEnergyControllerPrivateBluezDBus::GattJob::value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_36QLowEnergyControllerPrivateBluezDBus7GattJob5value(
    QLowEnergyControllerPrivateBluezDBus::GattJob *self) {
  return &self->value;
}

//  writes the data member QByteArray
//      QLowEnergyControllerPrivateBluezDBus::GattJob::value
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus7GattJob5value(
    QLowEnergyControllerPrivateBluezDBus::GattJob *self,
    const QByteArray *value) {
  self->value = *value;
}

//  reads the data member QLowEnergyService::WriteMode
//      QLowEnergyControllerPrivateBluezDBus::GattJob::writeMode
extern "C" Q_DECL_EXPORT
QLowEnergyService::WriteMode ritual_get_36QLowEnergyControllerPrivateBluezDBus7GattJob9writeMode(
    QLowEnergyControllerPrivateBluezDBus::GattJob *self) {
  return self->writeMode;
}

//  writes the data member QLowEnergyService::WriteMode
//      QLowEnergyControllerPrivateBluezDBus::GattJob::writeMode
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus7GattJob9writeMode(
    QLowEnergyControllerPrivateBluezDBus::GattJob *self,
    QLowEnergyService::WriteMode value) {
  self->writeMode = value;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  QList<QLowEnergyControllerPrivateBluezDBus::GattJob>::QList()
extern "C" Q_DECL_EXPORT
QList<QLowEnergyControllerPrivateBluezDBus::GattJob> *ritual_list_make_QLowEnergyControllerPrivateBluezDBus__GattJob() {
  return new QList<QLowEnergyControllerPrivateBluezDBus::GattJob>();
}

//  void QList<QLowEnergyControllerPrivateBluezDBus::GattJob>::append(const
//      QLowEnergyControllerPrivateBluezDBus::GattJob &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLowEnergyControllerPrivateBluezDBus__GattJob(
    QList<QLowEnergyControllerPrivateBluezDBus::GattJob> *self,
    const QLowEnergyControllerPrivateBluezDBus::GattJob *element) {
  self->append(*element);
}

//  qsizetype QList<QLowEnergyControllerPrivateBluezDBus::GattJob>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLowEnergyControllerPrivateBluezDBus__GattJob(
    const QList<QLowEnergyControllerPrivateBluezDBus::GattJob> *self) {
  return self->size();
}

//  const QLowEnergyControllerPrivateBluezDBus::GattJob
//      &QList<QLowEnergyControllerPrivateBluezDBus::GattJob>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QLowEnergyControllerPrivateBluezDBus::GattJob *ritual_list_at_QLowEnergyControllerPrivateBluezDBus__GattJob(
    const QList<QLowEnergyControllerPrivateBluezDBus::GattJob> *self,
    long long index) {
  return new QLowEnergyControllerPrivateBluezDBus::GattJob(self->at(index));
}

//  QList<QLowEnergyControllerPrivateBluezDBus::GattJob>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLowEnergyControllerPrivateBluezDBus__GattJob(
    QList<QLowEnergyControllerPrivateBluezDBus::GattJob> *self) {
  delete self;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  QLowEnergyControllerPrivateBluezDBus::GattJob::~GattJob()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QLowEnergyControllerPrivateBluezDBus7GattJobD1Ev(
    QLowEnergyControllerPrivateBluezDBus::GattJob *self) {
  delete self;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtBluetooth/private/qlowenergyserviceprivate_p.h>

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  reads the data member QSharedPointer<QLowEnergyServicePrivate>
//      QLowEnergyControllerPrivateBluezDBus::GattJob::service
extern "C" Q_DECL_EXPORT
QSharedPointer<QLowEnergyServicePrivate> *ritual_get_36QLowEnergyControllerPrivateBluezDBus7GattJob7service(
    QLowEnergyControllerPrivateBluezDBus::GattJob *self) {
  return new QSharedPointer<QLowEnergyServicePrivate>(self->service);
}

//  writes the data member QSharedPointer<QLowEnergyServicePrivate>
//      QLowEnergyControllerPrivateBluezDBus::GattJob::service
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus7GattJob7service(
    QLowEnergyControllerPrivateBluezDBus::GattJob *self,
    const QSharedPointer<QLowEnergyServicePrivate> *value) {
  self->service = value ? *value : QSharedPointer<QLowEnergyServicePrivate>();
}

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (get)
extern "C" Q_DECL_EXPORT
QLowEnergyServicePrivate *ritual_get_QLowEnergyControllerPrivateBluezDBus_GattJob__qsp_QLowEnergyServicePrivate(
    QSharedPointer<QLowEnergyServicePrivate> *self) {
  return self->get();
}

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QLowEnergyServicePrivate> *ritual_share_QLowEnergyControllerPrivateBluezDBus_GattJob__qsp_QLowEnergyServicePrivate(
    QLowEnergyServicePrivate *self) {
  return new QSharedPointer<QLowEnergyServicePrivate>(self);
}

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QLowEnergyControllerPrivateBluezDBus_GattJob__qsp_QLowEnergyServicePrivate(
    QSharedPointer<QLowEnergyServicePrivate> *self) {
  delete self;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  the QMetaType of QLowEnergyControllerPrivateBluezDBus::GattJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLowEnergyControllerPrivateBluezDBus_GattJob() {
  return new QMetaType(QMetaType::fromType<QLowEnergyControllerPrivateBluezDBus::GattJob>());
}

//  the QMetaType of QList<QLowEnergyControllerPrivateBluezDBus::GattJob>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLowEnergyControllerPrivateBluezDBus__GattJob() {
  return new QMetaType(QMetaType::fromType<QList<QLowEnergyControllerPrivateBluezDBus::GattJob>>());
}

//  the QMetaSequence of
//      QList<QLowEnergyControllerPrivateBluezDBus::GattJob>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLowEnergyControllerPrivateBluezDBus__GattJob() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLowEnergyControllerPrivateBluezDBus::GattJob>>());
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
