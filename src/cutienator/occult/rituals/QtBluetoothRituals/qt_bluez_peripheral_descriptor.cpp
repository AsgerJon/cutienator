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
#include <QtCore/qbytearray.h>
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

//  from ../qtconnectivity/src/bluetooth/bluez/bluezperipheralobjects.cpp, line 22, as local:bluezperipheralobjects.cpp:descriptorPathTemplate
static constexpr auto descriptorPathTemplate{"%1/desc%2"_L1};

//  from ../qtconnectivity/src/bluetooth/bluez/bluezperipheralobjects.cpp, line 28, as local:bluezperipheralobjects.cpp:bluezDescriptorInterface
static constexpr auto bluezDescriptorInterface{"org.bluez.GattDescriptor1"_L1};

//  from ../qtconnectivity/src/bluetooth/bluez/bluezperipheralobjects.cpp, line 34, as local:bluezperipheralobjects.cpp:maximumAttributeLength
static constexpr int maximumAttributeLength{512};

//  from ../qtconnectivity/src/bluetooth/bluez/bluezperipheralobjects.cpp, line 101, as _ZNK27QtBluezPeripheralDescriptor10propertiesEv
inline InterfaceList QtBluezPeripheralDescriptor::properties() const
{
    InterfaceList properties;
    properties.insert(bluezDescriptorInterface,
                      {
                          {"UUID"_L1, uuid},
                          {"Characteristic"_L1, QDBusObjectPath(m_characteristicPath)},
                          {"Flags"_L1, m_flags}
                      });
    return  properties;
}
//  -----------------------------------------------------------------------

//  const QMetaObject *QtBluezPeripheralDescriptor::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QtBluezPeripheralDescriptor10metaObjectEv(
    const QtBluezPeripheralDescriptor *self) {
  return self->metaObject();
}

//  void *QtBluezPeripheralDescriptor::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QtBluezPeripheralDescriptor11qt_metacastEPKc(
    QtBluezPeripheralDescriptor *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QtBluezPeripheralDescriptor::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QtBluezPeripheralDescriptor11qt_metacallEN11QMetaObject4CallEiPPv(
    QtBluezPeripheralDescriptor *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  InterfaceList QtBluezPeripheralDescriptor::properties() const
extern "C" Q_DECL_EXPORT
InterfaceList *ritual_ZNK27QtBluezPeripheralDescriptor10propertiesEv(
    const QtBluezPeripheralDescriptor *self) {
  return new InterfaceList(self->properties());
}

//  void QtBluezPeripheralDescriptor::valueUpdatedByRemote(QLowEnergyHandle
//      characteristicHandle, QLowEnergyHandle descriptorHandle, const
//      QByteArray &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QtBluezPeripheralDescriptor20valueUpdatedByRemoteEttRK10QByteArray(
    QtBluezPeripheralDescriptor *self,
    QLowEnergyHandle characteristicHandle,
    QLowEnergyHandle descriptorHandle,
    const QByteArray *value) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QtBluezPeripheralDescriptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "valueUpdatedByRemote(QLowEnergyHandle,QLowEnergyHandle,const QByteArray &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "valueUpdatedByRemote(QLowEnergyHandle,QLowEnergyHandle,const QByteArray &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&characteristicHandle)),
      const_cast<void *>(static_cast<const void *>(&descriptorHandle)),
      const_cast<void *>(static_cast<const void *>(value)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a InterfaceList a ritual of QtBluezPeripheralDescriptor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtBluezPeripheralDescriptor__InterfaceList(
    InterfaceList *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QtBluetoothPrivate::OrgBluezGattDescriptor1Adaptor
//      * QtBluezPeripheralDescriptor::m_adaptor
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgBluezGattDescriptor1Adaptor *ritual_get_27QtBluezPeripheralDescriptor9m_adaptor(
    QtBluezPeripheralDescriptor *self) {
  return self->m_adaptor;
}

//  writes the data member QtBluetoothPrivate::OrgBluezGattDescriptor1Adaptor
//      * QtBluezPeripheralDescriptor::m_adaptor
extern "C" Q_DECL_EXPORT
void ritual_set_27QtBluezPeripheralDescriptor9m_adaptor(
    QtBluezPeripheralDescriptor *self,
    QtBluetoothPrivate::OrgBluezGattDescriptor1Adaptor *value) {
  self->m_adaptor = value;
}

//  reads the data member QString
//      QtBluezPeripheralDescriptor::m_characteristicPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QtBluezPeripheralDescriptor20m_characteristicPath(
    QtBluezPeripheralDescriptor *self) {
  return new QString(self->m_characteristicPath);
}

//  writes the data member QString
//      QtBluezPeripheralDescriptor::m_characteristicPath
extern "C" Q_DECL_EXPORT
void ritual_set_27QtBluezPeripheralDescriptor20m_characteristicPath(
    QtBluezPeripheralDescriptor *self,
    const QString *value) {
  self->m_characteristicPath = *value;
}

//  reads the data member QByteArray QtBluezPeripheralDescriptor::m_value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_27QtBluezPeripheralDescriptor7m_value(
    QtBluezPeripheralDescriptor *self) {
  return &self->m_value;
}

//  writes the data member QByteArray QtBluezPeripheralDescriptor::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_27QtBluezPeripheralDescriptor7m_value(
    QtBluezPeripheralDescriptor *self,
    const QByteArray *value) {
  self->m_value = *value;
}

//  reads the data member QStringList QtBluezPeripheralDescriptor::m_flags
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_27QtBluezPeripheralDescriptor7m_flags(
    QtBluezPeripheralDescriptor *self) {
  return &self->m_flags;
}

//  writes the data member QStringList QtBluezPeripheralDescriptor::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_27QtBluezPeripheralDescriptor7m_flags(
    QtBluezPeripheralDescriptor *self,
    const QList<QString> *value) {
  self->m_flags = *value;
}

//  reads the data member QLowEnergyHandle
//      QtBluezPeripheralDescriptor::m_characteristicHandle
extern "C" Q_DECL_EXPORT
QLowEnergyHandle ritual_get_27QtBluezPeripheralDescriptor22m_characteristicHandle(
    QtBluezPeripheralDescriptor *self) {
  return self->m_characteristicHandle;
}

//  writes the data member QLowEnergyHandle
//      QtBluezPeripheralDescriptor::m_characteristicHandle
extern "C" Q_DECL_EXPORT
void ritual_set_27QtBluezPeripheralDescriptor22m_characteristicHandle(
    QtBluezPeripheralDescriptor *self,
    QLowEnergyHandle value) {
  self->m_characteristicHandle = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(bluez)

//  QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *>:
//      QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *>()
extern "C" Q_DECL_EXPORT
QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *> *ritual_map_make_QMap_quint16_QtBluezPeripheralDescriptor_ptr() {
  return new QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *>();
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *>: insert(const Key
//      &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_quint16_QtBluezPeripheralDescriptor_ptr(
    QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *> *self,
    QLowEnergyHandle key,
    QtBluezPeripheralDescriptor *value) {
  self->insert(key, value);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_quint16_QtBluezPeripheralDescriptor_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *> *self) {
  return self->size();
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *>: the key at a place
extern "C" Q_DECL_EXPORT
QLowEnergyHandle ritual_map_key_QMap_quint16_QtBluezPeripheralDescriptor_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *>: the value at a
//      place
extern "C" Q_DECL_EXPORT
QtBluezPeripheralDescriptor *ritual_map_value_QMap_quint16_QtBluezPeripheralDescriptor_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *>: contains(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_quint16_QtBluezPeripheralDescriptor_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *> *self,
    QLowEnergyHandle key) {
  return self->contains(key);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *>: value(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
QtBluezPeripheralDescriptor *ritual_map_get_QMap_quint16_QtBluezPeripheralDescriptor_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *> *self,
    QLowEnergyHandle key) {
  return self->value(key);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_quint16_QtBluezPeripheralDescriptor_ptr(
    QMap<QLowEnergyHandle, QtBluezPeripheralDescriptor *> *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)
