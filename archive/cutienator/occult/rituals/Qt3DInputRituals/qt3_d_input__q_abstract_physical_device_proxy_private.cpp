//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qabstractphysicaldeviceproxy_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qabstractphysicaldeviceproxy_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A Qt3DInput::QAbstractPhysicalDeviceProxyPrivate that Python can take functions over in. Every Qt3DInput::QAbstractPhysicalDeviceProxyPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivate : public Qt3DInput::QAbstractPhysicalDeviceProxyPrivate {
public:
  using Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::QAbstractPhysicalDeviceProxyPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivateCall0 call = reinterpret_cast<CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivateCall1 call = reinterpret_cast<CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivateCall2 call = reinterpret_cast<CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::QAbstractPhysicalDevicePr
//      oxyPrivate(const QString &deviceName)
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *ritual_ZN9Qt3DInput35QAbstractPhysicalDeviceProxyPrivateC1ERK7QString(
    const QString *deviceName) {
  return new CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivate(*deviceName);
}

//  Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::~QAbstractPhysicalDeviceP
//      roxyPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput35QAbstractPhysicalDeviceProxyPrivateD1Ev(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self) {
  delete self;
}

//  QAbstractPhysicalDeviceProxy
//      *Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDeviceProxy *ritual_ZN9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate6q_funcEv(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self) {
  return self->q_func();
}

//  const QAbstractPhysicalDeviceProxy
//      *Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DInput::QAbstractPhysicalDeviceProxy *ritual_ZNK9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate6q_funcEv(
    const Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self) {
  return self->q_func();
}

//  void Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::setDevice(QAbstractP
//      hysicalDevice *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate9setDeviceEPNS_23QAbstractPhysicalDeviceE(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self,
    Qt3DInput::QAbstractPhysicalDevice *device) {
  self->setDevice(device);
}

//  void Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::resetDevice(QAbstrac
//      tPhysicalDevice *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate11resetDeviceEPNS_23QAbstractPhysicalDeviceE(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self,
    Qt3DInput::QAbstractPhysicalDevice *device) {
  self->resetDevice(device);
}

//  void Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::setStatus(QAbstractP
//      hysicalDeviceProxy::DeviceStatus status)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate9setStatusENS_28QAbstractPhysicalDeviceProxy12DeviceStatusE(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self,
    Qt3DInput::QAbstractPhysicalDeviceProxy::DeviceStatus status) {
  self->setStatus(status);
}

//  a Python function taken by a
//      CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_QAbstractPhysicalDeviceProxyPrivate(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_QAbstractPhysicalDeviceProxyPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString
//      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_deviceName
extern "C" Q_DECL_EXPORT
QString *ritual_get_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate12m_deviceName(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self) {
  return new QString(self->m_deviceName);
}

//  writes the data member QString
//      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_deviceName
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate12m_deviceName(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self,
    const QString *value) {
  self->m_deviceName = *value;
}

//  reads the data member QAbstractPhysicalDeviceProxy::DeviceStatus
//      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_status
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDeviceProxy::DeviceStatus ritual_get_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate8m_status(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self) {
  return self->m_status;
}

//  writes the data member QAbstractPhysicalDeviceProxy::DeviceStatus
//      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate8m_status(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self,
    Qt3DInput::QAbstractPhysicalDeviceProxy::DeviceStatus value) {
  self->m_status = value;
}

//  reads the data member QAbstractPhysicalDevice *
//      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_device
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDevice *ritual_get_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate8m_device(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self) {
  return self->m_device;
}

//  writes the data member QAbstractPhysicalDevice *
//      Qt3DInput::QAbstractPhysicalDeviceProxyPrivate::m_device
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput35QAbstractPhysicalDeviceProxyPrivate8m_device(
    Qt3DInput::QAbstractPhysicalDeviceProxyPrivate *self,
    Qt3DInput::QAbstractPhysicalDevice *value) {
  self->m_device = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QAbstractPhysicalDeviceProxyPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QAbstractPhysicalDeviceProxyPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QAbstractPhysicalDeviceProxyPrivate>());
}
