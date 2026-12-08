//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnectionfactories_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/qconnectionfactories.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qconnectionfactories_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QtROClientIoDevicePrivate that Python can take functions over in. Every QtROClientIoDevicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQtROClientIoDevicePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQtROClientIoDevicePrivate : public QtROClientIoDevicePrivate {
public:
  using QtROClientIoDevicePrivate::QtROClientIoDevicePrivate;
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
      CuteQtROClientIoDevicePrivateCall0 cuteCall = reinterpret_cast<CuteQtROClientIoDevicePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QtROClientIoDevice *QtROClientIoDevicePrivate::q_func()
extern "C" Q_DECL_EXPORT
QtROClientIoDevice *ritual_ZN25QtROClientIoDevicePrivate6q_funcEv(
    QtROClientIoDevicePrivate *self) {
  return self->q_func();
}

//  const QtROClientIoDevice *QtROClientIoDevicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QtROClientIoDevice *ritual_ZNK25QtROClientIoDevicePrivate6q_funcEv(
    const QtROClientIoDevicePrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>

//  reads the data member QUrl QtROClientIoDevicePrivate::m_url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_25QtROClientIoDevicePrivate5m_url(
    QtROClientIoDevicePrivate *self) {
  return &self->m_url;
}

//  writes the data member QUrl QtROClientIoDevicePrivate::m_url
extern "C" Q_DECL_EXPORT
void ritual_set_25QtROClientIoDevicePrivate5m_url(
    QtROClientIoDevicePrivate *self,
    const QUrl *value) {
  self->m_url = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a Python function taken by a CuteQtROClientIoDevicePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtROClientIoDevicePrivate(
    QtROClientIoDevicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtROClientIoDevicePrivate *>(self)->take(key, call);
}
