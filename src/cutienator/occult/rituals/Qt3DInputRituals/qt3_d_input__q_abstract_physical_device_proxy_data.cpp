//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qabstractphysicaldeviceproxy_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qabstractphysicaldeviceproxy_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QAbstractPhysicalDeviceProxyData::~QAbstractPhysicalDeviceProx
//      yData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput32QAbstractPhysicalDeviceProxyDataD1Ev(
    Qt3DInput::QAbstractPhysicalDeviceProxyData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  Qt3DInput::QAbstractPhysicalDeviceProxyData::QAbstractPhysicalDeviceProxy
//      Data()
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDeviceProxyData *ritual_ZN9Qt3DInput32QAbstractPhysicalDeviceProxyDataC1Ev() {
  return new Qt3DInput::QAbstractPhysicalDeviceProxyData();
}

//  Qt3DInput::QAbstractPhysicalDeviceProxyData::QAbstractPhysicalDeviceProxy
//      Data(const Qt3DInput::QAbstractPhysicalDeviceProxyData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDeviceProxyData *ritual_ZN9Qt3DInput32QAbstractPhysicalDeviceProxyDataC1ERKS0_(
    const Qt3DInput::QAbstractPhysicalDeviceProxyData *other) {
  return new Qt3DInput::QAbstractPhysicalDeviceProxyData(*other);
}

//  reads the data member QString
//      Qt3DInput::QAbstractPhysicalDeviceProxyData::deviceName
extern "C" Q_DECL_EXPORT
QString *ritual_get_9Qt3DInput32QAbstractPhysicalDeviceProxyData10deviceName(
    Qt3DInput::QAbstractPhysicalDeviceProxyData *self) {
  return new QString(self->deviceName);
}

//  writes the data member QString
//      Qt3DInput::QAbstractPhysicalDeviceProxyData::deviceName
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput32QAbstractPhysicalDeviceProxyData10deviceName(
    Qt3DInput::QAbstractPhysicalDeviceProxyData *self,
    const QString *value) {
  self->deviceName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QAbstractPhysicalDeviceProxyData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QAbstractPhysicalDeviceProxyData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QAbstractPhysicalDeviceProxyData>());
}
