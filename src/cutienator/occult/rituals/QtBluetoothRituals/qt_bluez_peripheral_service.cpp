//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/bluezperipheralobjects_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtBluetooth/qtbluetoothglobal.h>
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#if QT_CONFIG(bluez)
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/6.12.0/QtBluetooth/private/bluezperipheralobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/bluezperipheralobjects_p.h>
#include <QtBluetooth/private/propertiesadaptor_p.h>
#include <QtBluetooth/private/gattservice1adaptor_p.h>
#include <QtBluetooth/private/gattcharacteristic1adaptor_p.h>
#include <QtBluetooth/private/gattdescriptor1adaptor_p.h>
#include <QtCore/QLoggingCategory>
#include <QtDBus/QDBusConnection>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qtconnectivity/src/bluetooth/bluez/bluezperipheralobjects.cpp, line 23, as local:bluezperipheralobjects.cpp:servicePathTemplate
static constexpr auto servicePathTemplate{"%1/service%2"_L1};

//  from ../qtconnectivity/src/bluetooth/bluez/bluezperipheralobjects.cpp, line 26, as local:bluezperipheralobjects.cpp:bluezServiceInterface
static constexpr auto bluezServiceInterface{"org.bluez.GattService1"_L1};

//  from ../qtconnectivity/src/bluetooth/bluez/bluezperipheralobjects.cpp, line 393, as _ZNK24QtBluezPeripheralService10propertiesEv
inline InterfaceList QtBluezPeripheralService::properties() const {
    InterfaceList interfaces;
    interfaces.insert(bluezServiceInterface,{
                          {"UUID"_L1, uuid},
                          {"Primary"_L1, m_isPrimary},
                          {"Includes"_L1, QVariant::fromValue(m_includedServices)}
                      });
    return interfaces;
}
//  -----------------------------------------------------------------------

//  const QMetaObject *QtBluezPeripheralService::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QtBluezPeripheralService10metaObjectEv(
    const QtBluezPeripheralService *self) {
  return self->metaObject();
}

//  void *QtBluezPeripheralService::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QtBluezPeripheralService11qt_metacastEPKc(
    QtBluezPeripheralService *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QtBluezPeripheralService::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QtBluezPeripheralService11qt_metacallEN11QMetaObject4CallEiPPv(
    QtBluezPeripheralService *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  InterfaceList QtBluezPeripheralService::properties() const
extern "C" Q_DECL_EXPORT
InterfaceList *ritual_ZNK24QtBluezPeripheralService10propertiesEv(
    const QtBluezPeripheralService *self) {
  return new InterfaceList(self->properties());
}

//  a InterfaceList a ritual of QtBluezPeripheralService gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtBluezPeripheralService__InterfaceList(
    InterfaceList *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)
#include <QtDBus/qdbusextratypes.h>
#include <QtCore/qlist.h>

//  reads the data member const bool QtBluezPeripheralService::m_isPrimary
extern "C" Q_DECL_EXPORT
bool ritual_get_24QtBluezPeripheralService11m_isPrimary(
    QtBluezPeripheralService *self) {
  return self->m_isPrimary;
}

//  reads the data member QtBluetoothPrivate::OrgBluezGattService1Adaptor *
//      QtBluezPeripheralService::m_adaptor
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgBluezGattService1Adaptor *ritual_get_24QtBluezPeripheralService9m_adaptor(
    QtBluezPeripheralService *self) {
  return self->m_adaptor;
}

//  writes the data member QtBluetoothPrivate::OrgBluezGattService1Adaptor *
//      QtBluezPeripheralService::m_adaptor
extern "C" Q_DECL_EXPORT
void ritual_set_24QtBluezPeripheralService9m_adaptor(
    QtBluezPeripheralService *self,
    QtBluetoothPrivate::OrgBluezGattService1Adaptor *value) {
  self->m_adaptor = value;
}

//  reads the data member QList<QDBusObjectPath>
//      QtBluezPeripheralService::m_includedServices
extern "C" Q_DECL_EXPORT
QList<QDBusObjectPath> *ritual_get_24QtBluezPeripheralService18m_includedServices(
    QtBluezPeripheralService *self) {
  return &self->m_includedServices;
}

//  writes the data member QList<QDBusObjectPath>
//      QtBluezPeripheralService::m_includedServices
extern "C" Q_DECL_EXPORT
void ritual_set_24QtBluezPeripheralService18m_includedServices(
    QtBluezPeripheralService *self,
    const QList<QDBusObjectPath> *value) {
  self->m_includedServices = *value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(bluez)

//  QMap<QLowEnergyHandle, QtBluezPeripheralService *>:
//      QMap<QLowEnergyHandle, QtBluezPeripheralService *>()
extern "C" Q_DECL_EXPORT
QMap<QLowEnergyHandle, QtBluezPeripheralService *> *ritual_map_make_QMap_quint16_QtBluezPeripheralService_ptr() {
  return new QMap<QLowEnergyHandle, QtBluezPeripheralService *>();
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralService *>: insert(const Key
//      &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_quint16_QtBluezPeripheralService_ptr(
    QMap<QLowEnergyHandle, QtBluezPeripheralService *> *self,
    QLowEnergyHandle key,
    QtBluezPeripheralService *value) {
  self->insert(key, value);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralService *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_quint16_QtBluezPeripheralService_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralService *> *self) {
  return self->size();
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralService *>: the key at a place
extern "C" Q_DECL_EXPORT
QLowEnergyHandle ritual_map_key_QMap_quint16_QtBluezPeripheralService_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralService *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralService *>: the value at a place
extern "C" Q_DECL_EXPORT
QtBluezPeripheralService *ritual_map_value_QMap_quint16_QtBluezPeripheralService_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralService *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralService *>: contains(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_quint16_QtBluezPeripheralService_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralService *> *self,
    QLowEnergyHandle key) {
  return self->contains(key);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralService *>: value(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
QtBluezPeripheralService *ritual_map_get_QMap_quint16_QtBluezPeripheralService_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralService *> *self,
    QLowEnergyHandle key) {
  return self->value(key);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralService *>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_quint16_QtBluezPeripheralService_ptr(
    QMap<QLowEnergyHandle, QtBluezPeripheralService *> *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)
