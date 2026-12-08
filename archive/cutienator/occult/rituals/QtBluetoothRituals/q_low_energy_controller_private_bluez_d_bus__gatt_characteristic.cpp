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

//  QLowEnergyControllerPrivateBluezDBus::GattCharacteristic::GattCharacteris
//      tic()
extern "C" Q_DECL_EXPORT
QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *ritual_ZN36QLowEnergyControllerPrivateBluezDBus18GattCharacteristicC1Ev() {
  return new QLowEnergyControllerPrivateBluezDBus::GattCharacteristic();
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>::QList()
extern "C" Q_DECL_EXPORT
QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *ritual_list_make_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic() {
  return new QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>();
}

//  void QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>::app
//      end(const QLowEnergyControllerPrivateBluezDBus::GattCharacteristic
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic(
    QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *self,
    const QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *element) {
  self->append(*element);
}

//  qsizetype
//      QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>::size
//      () const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic(
    const QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *self) {
  return self->size();
}

//  const QLowEnergyControllerPrivateBluezDBus::GattCharacteristic &QList<QLo
//      wEnergyControllerPrivateBluezDBus::GattCharacteristic>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *ritual_list_at_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic(
    const QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *self,
    long long index) {
  return new QLowEnergyControllerPrivateBluezDBus::GattCharacteristic(self->at(index));
}

//  QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic(
    QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic> *self) {
  delete self;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  QLowEnergyControllerPrivateBluezDBus::GattCharacteristic::~GattCharacteri
//      stic()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QLowEnergyControllerPrivateBluezDBus18GattCharacteristicD1Ev(
    QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *self) {
  delete self;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  reads the data member
//      QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interfa
//      ce> QLowEnergyControllerPrivateBluezDBus::GattCharacteristic::charact
//      eristic
extern "C" Q_DECL_EXPORT
QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interface> *ritual_get_36QLowEnergyControllerPrivateBluezDBus18GattCharacteristic14characteristic(
    QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *self) {
  return new QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interface>(self->characteristic);
}

//  writes the data member
//      QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interfa
//      ce> QLowEnergyControllerPrivateBluezDBus::GattCharacteristic::charact
//      eristic
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus18GattCharacteristic14characteristic(
    QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *self,
    const QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interface> *value) {
  self->characteristic = value ? *value : QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interface>();
}

//  reads the data member
//      QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterf
//      ace>
//      QLowEnergyControllerPrivateBluezDBus::GattCharacteristic::charMonitor
extern "C" Q_DECL_EXPORT
QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface> *ritual_get_36QLowEnergyControllerPrivateBluezDBus18GattCharacteristic11charMonitor(
    QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *self) {
  return new QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface>(self->charMonitor);
}

//  writes the data member
//      QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterf
//      ace>
//      QLowEnergyControllerPrivateBluezDBus::GattCharacteristic::charMonitor
extern "C" Q_DECL_EXPORT
void ritual_set_36QLowEnergyControllerPrivateBluezDBus18GattCharacteristic11charMonitor(
    QLowEnergyControllerPrivateBluezDBus::GattCharacteristic *self,
    const QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface> *value) {
  self->charMonitor = value ? *value : QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface>();
}

//  a
//      QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interfa
//      ce> Python holds (get)
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgBluezGattCharacteristic1Interface *ritual_get_QLowEnergyControllerPrivateBluezDBus_GattCharacteristic__qsp_QtBluetoothPrivate_OrgBluezGattCharacteristic1Interface(
    QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interface> *self) {
  return self->get();
}

//  a
//      QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interfa
//      ce> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interface> *ritual_share_QLowEnergyControllerPrivateBluezDBus_GattCharacteristic__qsp_QtBluetoothPrivate_OrgBluezGattCharacteristic1Interface(
    QtBluetoothPrivate::OrgBluezGattCharacteristic1Interface *self) {
  return new QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interface>(self);
}

//  a
//      QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interfa
//      ce> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QLowEnergyControllerPrivateBluezDBus_GattCharacteristic__qsp_QtBluetoothPrivate_OrgBluezGattCharacteristic1Interface(
    QSharedPointer<QtBluetoothPrivate::OrgBluezGattCharacteristic1Interface> *self) {
  delete self;
}

//  a
//      QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterf
//      ace> Python holds (get)
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface *ritual_get_QLowEnergyControllerPrivateBluezDBus_GattCharacteristic__qsp_QtBluetoothPrivate_OrgFreedesktopDBusPropertiesInterface(
    QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface> *self) {
  return self->get();
}

//  a
//      QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterf
//      ace> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface> *ritual_share_QLowEnergyControllerPrivateBluezDBus_GattCharacteristic__qsp_QtBluetoothPrivate_OrgFreedesktopDBusPropertiesInterface(
    QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface *self) {
  return new QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface>(self);
}

//  a
//      QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterf
//      ace> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QLowEnergyControllerPrivateBluezDBus_GattCharacteristic__qsp_QtBluetoothPrivate_OrgFreedesktopDBusPropertiesInterface(
    QSharedPointer<QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface> *self) {
  delete self;
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))

//  the QMetaType of
//      QLowEnergyControllerPrivateBluezDBus::GattCharacteristic, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLowEnergyControllerPrivateBluezDBus_GattCharacteristic() {
  return new QMetaType(QMetaType::fromType<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>());
}

//  the QMetaType of
//      QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic() {
  return new QMetaType(QMetaType::fromType<QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>>());
}

//  the QMetaSequence of
//      QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLowEnergyControllerPrivateBluezDBus__GattCharacteristic() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLowEnergyControllerPrivateBluezDBus::GattCharacteristic>>());
}

#endif  // (QT_CONFIG(bluez)) && (QT_CONFIG(bluez_le))
