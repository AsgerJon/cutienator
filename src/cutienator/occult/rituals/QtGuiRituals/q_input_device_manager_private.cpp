//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qinputdevicemanager_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qinputdevicemanager_p.h>
#include <QtGui/private/qinputdevicemanager_p_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QInputDeviceManagerPrivate that Python can take functions over in. Every QInputDeviceManagerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQInputDeviceManagerPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQInputDeviceManagerPrivate : public QInputDeviceManagerPrivate {
public:
  using QInputDeviceManagerPrivate::QInputDeviceManagerPrivate;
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
      CuteQInputDeviceManagerPrivateCall0 cuteCall = reinterpret_cast<CuteQInputDeviceManagerPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QInputDeviceManager *QInputDeviceManagerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QInputDeviceManager *ritual_ZN26QInputDeviceManagerPrivate6q_funcEv(
    QInputDeviceManagerPrivate *self) {
  return self->q_func();
}

//  const QInputDeviceManager *QInputDeviceManagerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QInputDeviceManager *ritual_ZNK26QInputDeviceManagerPrivate6q_funcEv(
    const QInputDeviceManagerPrivate *self) {
  return self->q_func();
}

//  QInputDeviceManagerPrivate
//      *QInputDeviceManagerPrivate::get(QInputDeviceManager *mgr)
extern "C" Q_DECL_EXPORT
QInputDeviceManagerPrivate *ritual_ZN26QInputDeviceManagerPrivate3getEP19QInputDeviceManager(
    QInputDeviceManager *mgr) {
  return QInputDeviceManagerPrivate::get(mgr);
}

//  int
//      QInputDeviceManagerPrivate::deviceCount(QInputDeviceManager::DeviceTy
//      pe type) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QInputDeviceManagerPrivate11deviceCountEN19QInputDeviceManager10DeviceTypeE(
    const QInputDeviceManagerPrivate *self,
    QInputDeviceManager::DeviceType type) {
  return self->deviceCount(type);
}

//  void QInputDeviceManagerPrivate::setDeviceCount(QInputDeviceManager::Devi
//      ceType type, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QInputDeviceManagerPrivate14setDeviceCountEN19QInputDeviceManager10DeviceTypeEi(
    QInputDeviceManagerPrivate *self,
    QInputDeviceManager::DeviceType type,
    int count) {
  self->setDeviceCount(type, count);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QInputDeviceManagerPrivate::QInputDeviceManagerPrivate()
extern "C" Q_DECL_EXPORT
QInputDeviceManagerPrivate *ritual_ZN26QInputDeviceManagerPrivateC1Ev() {
  return new CuteQInputDeviceManagerPrivate();
}

//  reads the data member Qt::KeyboardModifiers
//      QInputDeviceManagerPrivate::keyboardModifiers
extern "C" Q_DECL_EXPORT
int ritual_get_26QInputDeviceManagerPrivate17keyboardModifiers(
    QInputDeviceManagerPrivate *self) {
  return static_cast<int>(self->keyboardModifiers.toInt());
}

//  writes the data member Qt::KeyboardModifiers
//      QInputDeviceManagerPrivate::keyboardModifiers
extern "C" Q_DECL_EXPORT
void ritual_set_26QInputDeviceManagerPrivate17keyboardModifiers(
    QInputDeviceManagerPrivate *self,
    int value) {
  self->keyboardModifiers = QFlags<Qt::KeyboardModifier>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQInputDeviceManagerPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QInputDeviceManagerPrivate(
    QInputDeviceManagerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQInputDeviceManagerPrivate *>(self)->take(key, call);
}

//  the QMetaType of QInputDeviceManagerPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QInputDeviceManagerPrivate() {
  return new QMetaType(QMetaType::fromType<QInputDeviceManagerPrivate>());
}
