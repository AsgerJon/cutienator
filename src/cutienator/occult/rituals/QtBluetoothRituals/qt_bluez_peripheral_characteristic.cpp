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

//  from ../qtconnectivity/src/bluetooth/bluez/bluezperipheralobjects.cpp, line 21, as local:bluezperipheralobjects.cpp:characteristicPathTemplate
static constexpr auto characteristicPathTemplate{"%1/char%2"_L1};

//  from ../qtconnectivity/src/bluetooth/bluez/bluezperipheralobjects.cpp, line 27, as local:bluezperipheralobjects.cpp:bluezCharacteristicInterface
static constexpr auto bluezCharacteristicInterface{"org.bluez.GattCharacteristic1"_L1};

//  from ../qtconnectivity/src/bluetooth/bluez/bluezperipheralobjects.cpp, line 34, as local:bluezperipheralobjects.cpp:maximumAttributeLength
static constexpr int maximumAttributeLength{512};

//  from ../qtconnectivity/src/bluetooth/bluez/bluezperipheralobjects.cpp, line 215, as _ZNK31QtBluezPeripheralCharacteristic10propertiesEv
inline InterfaceList QtBluezPeripheralCharacteristic::properties() const
{
    InterfaceList properties;
    properties.insert(bluezCharacteristicInterface,
                      {
                          {"UUID"_L1, uuid},
                          {"Service"_L1, QDBusObjectPath(m_servicePath)},
                          {"Flags"_L1, m_flags}
                      });
    return properties;
}
//  -----------------------------------------------------------------------

//  const QMetaObject *QtBluezPeripheralCharacteristic::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK31QtBluezPeripheralCharacteristic10metaObjectEv(
    const QtBluezPeripheralCharacteristic *self) {
  return self->metaObject();
}

//  void *QtBluezPeripheralCharacteristic::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN31QtBluezPeripheralCharacteristic11qt_metacastEPKc(
    QtBluezPeripheralCharacteristic *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QtBluezPeripheralCharacteristic::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN31QtBluezPeripheralCharacteristic11qt_metacallEN11QMetaObject4CallEiPPv(
    QtBluezPeripheralCharacteristic *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  InterfaceList QtBluezPeripheralCharacteristic::properties() const
extern "C" Q_DECL_EXPORT
InterfaceList *ritual_ZNK31QtBluezPeripheralCharacteristic10propertiesEv(
    const QtBluezPeripheralCharacteristic *self) {
  return new InterfaceList(self->properties());
}

//  void QtBluezPeripheralCharacteristic::StartNotify()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QtBluezPeripheralCharacteristic11StartNotifyEv(
    QtBluezPeripheralCharacteristic *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QtBluezPeripheralCharacteristic")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "StartNotify()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "StartNotify()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QtBluezPeripheralCharacteristic::StopNotify()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QtBluezPeripheralCharacteristic10StopNotifyEv(
    QtBluezPeripheralCharacteristic *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QtBluezPeripheralCharacteristic")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "StopNotify()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "StopNotify()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void
//      QtBluezPeripheralCharacteristic::valueUpdatedByRemote(QLowEnergyHandl
//      e handle, const QByteArray &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QtBluezPeripheralCharacteristic20valueUpdatedByRemoteEtRK10QByteArray(
    QtBluezPeripheralCharacteristic *self,
    QLowEnergyHandle handle,
    const QByteArray *value) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QtBluezPeripheralCharacteristic")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "valueUpdatedByRemote(QLowEnergyHandle,const QByteArray &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "valueUpdatedByRemote(QLowEnergyHandle,const QByteArray &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&handle)),
      const_cast<void *>(static_cast<const void *>(value)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a InterfaceList a ritual of QtBluezPeripheralCharacteristic gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtBluezPeripheralCharacteristic__InterfaceList(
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

//  reads the data member
//      QtBluetoothPrivate::OrgBluezGattCharacteristic1Adaptor *
//      QtBluezPeripheralCharacteristic::m_adaptor
extern "C" Q_DECL_EXPORT
QtBluetoothPrivate::OrgBluezGattCharacteristic1Adaptor *ritual_get_31QtBluezPeripheralCharacteristic9m_adaptor(
    QtBluezPeripheralCharacteristic *self) {
  return self->m_adaptor;
}

//  writes the data member
//      QtBluetoothPrivate::OrgBluezGattCharacteristic1Adaptor *
//      QtBluezPeripheralCharacteristic::m_adaptor
extern "C" Q_DECL_EXPORT
void ritual_set_31QtBluezPeripheralCharacteristic9m_adaptor(
    QtBluezPeripheralCharacteristic *self,
    QtBluetoothPrivate::OrgBluezGattCharacteristic1Adaptor *value) {
  self->m_adaptor = value;
}

//  reads the data member QString
//      QtBluezPeripheralCharacteristic::m_servicePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_31QtBluezPeripheralCharacteristic13m_servicePath(
    QtBluezPeripheralCharacteristic *self) {
  return new QString(self->m_servicePath);
}

//  writes the data member QString
//      QtBluezPeripheralCharacteristic::m_servicePath
extern "C" Q_DECL_EXPORT
void ritual_set_31QtBluezPeripheralCharacteristic13m_servicePath(
    QtBluezPeripheralCharacteristic *self,
    const QString *value) {
  self->m_servicePath = *value;
}

//  reads the data member bool QtBluezPeripheralCharacteristic::m_notifying
extern "C" Q_DECL_EXPORT
bool ritual_get_31QtBluezPeripheralCharacteristic11m_notifying(
    QtBluezPeripheralCharacteristic *self) {
  return self->m_notifying;
}

//  writes the data member bool QtBluezPeripheralCharacteristic::m_notifying
extern "C" Q_DECL_EXPORT
void ritual_set_31QtBluezPeripheralCharacteristic11m_notifying(
    QtBluezPeripheralCharacteristic *self,
    bool value) {
  self->m_notifying = value;
}

//  reads the data member QByteArray QtBluezPeripheralCharacteristic::m_value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_31QtBluezPeripheralCharacteristic7m_value(
    QtBluezPeripheralCharacteristic *self) {
  return &self->m_value;
}

//  writes the data member QByteArray
//      QtBluezPeripheralCharacteristic::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_31QtBluezPeripheralCharacteristic7m_value(
    QtBluezPeripheralCharacteristic *self,
    const QByteArray *value) {
  self->m_value = *value;
}

//  reads the data member QStringList
//      QtBluezPeripheralCharacteristic::m_flags
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_31QtBluezPeripheralCharacteristic7m_flags(
    QtBluezPeripheralCharacteristic *self) {
  return &self->m_flags;
}

//  writes the data member QStringList
//      QtBluezPeripheralCharacteristic::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_31QtBluezPeripheralCharacteristic7m_flags(
    QtBluezPeripheralCharacteristic *self,
    const QList<QString> *value) {
  self->m_flags = *value;
}

//  reads the data member int
//      QtBluezPeripheralCharacteristic::m_minimumValueLength
extern "C" Q_DECL_EXPORT
int ritual_get_31QtBluezPeripheralCharacteristic20m_minimumValueLength(
    QtBluezPeripheralCharacteristic *self) {
  return self->m_minimumValueLength;
}

//  writes the data member int
//      QtBluezPeripheralCharacteristic::m_minimumValueLength
extern "C" Q_DECL_EXPORT
void ritual_set_31QtBluezPeripheralCharacteristic20m_minimumValueLength(
    QtBluezPeripheralCharacteristic *self,
    int value) {
  self->m_minimumValueLength = value;
}

//  reads the data member int
//      QtBluezPeripheralCharacteristic::m_maximumValueLength
extern "C" Q_DECL_EXPORT
int ritual_get_31QtBluezPeripheralCharacteristic20m_maximumValueLength(
    QtBluezPeripheralCharacteristic *self) {
  return self->m_maximumValueLength;
}

//  writes the data member int
//      QtBluezPeripheralCharacteristic::m_maximumValueLength
extern "C" Q_DECL_EXPORT
void ritual_set_31QtBluezPeripheralCharacteristic20m_maximumValueLength(
    QtBluezPeripheralCharacteristic *self,
    int value) {
  self->m_maximumValueLength = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(bluez)

//  QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *>:
//      QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *>()
extern "C" Q_DECL_EXPORT
QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *> *ritual_map_make_QMap_quint16_QtBluezPeripheralCharacteristic_ptr() {
  return new QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *>();
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *>: insert(const
//      Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_quint16_QtBluezPeripheralCharacteristic_ptr(
    QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *> *self,
    QLowEnergyHandle key,
    QtBluezPeripheralCharacteristic *value) {
  self->insert(key, value);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_quint16_QtBluezPeripheralCharacteristic_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *> *self) {
  return self->size();
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *>: the key at a
//      place
extern "C" Q_DECL_EXPORT
QLowEnergyHandle ritual_map_key_QMap_quint16_QtBluezPeripheralCharacteristic_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *>: the value at a
//      place
extern "C" Q_DECL_EXPORT
QtBluezPeripheralCharacteristic *ritual_map_value_QMap_quint16_QtBluezPeripheralCharacteristic_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *>: contains(const
//      Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_quint16_QtBluezPeripheralCharacteristic_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *> *self,
    QLowEnergyHandle key) {
  return self->contains(key);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *>: value(const
//      Key &key) const
extern "C" Q_DECL_EXPORT
QtBluezPeripheralCharacteristic *ritual_map_get_QMap_quint16_QtBluezPeripheralCharacteristic_ptr(
    const QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *> *self,
    QLowEnergyHandle key) {
  return self->value(key);
}

//  QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_quint16_QtBluezPeripheralCharacteristic_ptr(
    QMap<QLowEnergyHandle, QtBluezPeripheralCharacteristic *> *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)
