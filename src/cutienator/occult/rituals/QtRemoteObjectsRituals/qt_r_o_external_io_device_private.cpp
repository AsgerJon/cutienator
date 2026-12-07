//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnectionfactories_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qconnectionfactories_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QtROExternalIoDevicePrivate that Python can take functions over in. Every QtROExternalIoDevicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQtROExternalIoDevicePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQtROExternalIoDevicePrivate : public QtROExternalIoDevicePrivate {
public:
  using QtROExternalIoDevicePrivate::QtROExternalIoDevicePrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQtROExternalIoDevicePrivateCall0 cuteCall = reinterpret_cast<CuteQtROExternalIoDevicePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QtROExternalIoDevice *QtROExternalIoDevicePrivate::q_func()
extern "C" Q_DECL_EXPORT
QtROExternalIoDevice *ritual_ZN27QtROExternalIoDevicePrivate6q_funcEv(
    QtROExternalIoDevicePrivate *self) {
  return self->q_func();
}

//  const QtROExternalIoDevice *QtROExternalIoDevicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QtROExternalIoDevice *ritual_ZNK27QtROExternalIoDevicePrivate6q_funcEv(
    const QtROExternalIoDevicePrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qiodevice.h>

//  reads the data member QPointer<QIODevice>
//      QtROExternalIoDevicePrivate::m_device
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_27QtROExternalIoDevicePrivate8m_device(
    QtROExternalIoDevicePrivate *self) {
  return (self->m_device).data();
}

//  writes the data member QPointer<QIODevice>
//      QtROExternalIoDevicePrivate::m_device
extern "C" Q_DECL_EXPORT
void ritual_set_27QtROExternalIoDevicePrivate8m_device(
    QtROExternalIoDevicePrivate *self,
    QIODevice *value) {
  self->m_device = QPointer<QIODevice>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQtROExternalIoDevicePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtROExternalIoDevicePrivate(
    QtROExternalIoDevicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtROExternalIoDevicePrivate *>(self)->take(key, call);
}

//  the QMetaType of QtROExternalIoDevicePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtROExternalIoDevicePrivate() {
  return new QMetaType(QMetaType::fromType<QtROExternalIoDevicePrivate>());
}
