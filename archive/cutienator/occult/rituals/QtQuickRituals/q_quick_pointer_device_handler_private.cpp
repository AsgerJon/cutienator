//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpointerdevicehandler_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpointerdevicehandler_p.h>
#include <QtQuick/private/qquickpointerdevicehandler_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickPointerDeviceHandlerPrivate that Python can take functions over in. Every QQuickPointerDeviceHandlerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickPointerDeviceHandlerPrivateCall0)(const void *, QQuickItem *, QQuickItem *, int *);
typedef void (*CuteQQuickPointerDeviceHandlerPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickPointerDeviceHandlerPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickPointerDeviceHandlerPrivate : public QQuickPointerDeviceHandlerPrivate {
public:
  using QQuickPointerDeviceHandlerPrivate::QQuickPointerDeviceHandlerPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QQuickPointerHandlerPrivate15onParentChangedEP10QQuickItemS1_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QQuickPointerHandlerPrivate16onEnabledChangedEv")) {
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

  //  void QQuickPointerHandlerPrivate::onParentChanged(QQuickItem *a0,
  //      QQuickItem *a1)
  void onParentChanged(QQuickItem *a0, QQuickItem *a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickPointerDeviceHandlerPrivateCall0 call = reinterpret_cast<CuteQQuickPointerDeviceHandlerPrivateCall0>(taken[0]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickPointerHandlerPrivate::onParentChanged(a0, a1);
  }

  //  void QQuickPointerHandlerPrivate::onEnabledChanged()
  void onEnabledChanged() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickPointerDeviceHandlerPrivateCall1 call = reinterpret_cast<CuteQQuickPointerDeviceHandlerPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickPointerHandlerPrivate::onEnabledChanged();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickPointerDeviceHandlerPrivateCall2 call = reinterpret_cast<CuteQQuickPointerDeviceHandlerPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickPointerDeviceHandler *QQuickPointerDeviceHandlerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickPointerDeviceHandler *ritual_ZN33QQuickPointerDeviceHandlerPrivate6q_funcEv(
    QQuickPointerDeviceHandlerPrivate *self) {
  return self->q_func();
}

//  const QQuickPointerDeviceHandler
//      *QQuickPointerDeviceHandlerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickPointerDeviceHandler *ritual_ZNK33QQuickPointerDeviceHandlerPrivate6q_funcEv(
    const QQuickPointerDeviceHandlerPrivate *self) {
  return self->q_func();
}

//  QQuickPointerDeviceHandlerPrivate
//      *QQuickPointerDeviceHandlerPrivate::get(QQuickPointerDeviceHandler
//      *q)
extern "C" Q_DECL_EXPORT
QQuickPointerDeviceHandlerPrivate *ritual_ZN33QQuickPointerDeviceHandlerPrivate3getEP26QQuickPointerDeviceHandler(
    QQuickPointerDeviceHandler *q) {
  return QQuickPointerDeviceHandlerPrivate::get(q);
}

//  const QQuickPointerDeviceHandlerPrivate
//      *QQuickPointerDeviceHandlerPrivate::get(const
//      QQuickPointerDeviceHandler *q)
extern "C" Q_DECL_EXPORT
const QQuickPointerDeviceHandlerPrivate *ritual_ZN33QQuickPointerDeviceHandlerPrivate3getEPK26QQuickPointerDeviceHandler(
    const QQuickPointerDeviceHandler *q) {
  return QQuickPointerDeviceHandlerPrivate::get(q);
}

//  a Python function taken by a CuteQQuickPointerDeviceHandlerPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPointerDeviceHandlerPrivate(
    QQuickPointerDeviceHandlerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPointerDeviceHandlerPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickPointerDeviceHandlerPrivate::QQuickPointerDeviceHandlerPrivate()
extern "C" Q_DECL_EXPORT
QQuickPointerDeviceHandlerPrivate *ritual_ZN33QQuickPointerDeviceHandlerPrivateC1Ev() {
  return new CuteQQuickPointerDeviceHandlerPrivate();
}

//  reads the data member QPointingDevice::DeviceTypes
//      QQuickPointerDeviceHandlerPrivate::acceptedDevices
extern "C" Q_DECL_EXPORT
int ritual_get_33QQuickPointerDeviceHandlerPrivate15acceptedDevices(
    QQuickPointerDeviceHandlerPrivate *self) {
  return static_cast<int>(self->acceptedDevices.toInt());
}

//  writes the data member QPointingDevice::DeviceTypes
//      QQuickPointerDeviceHandlerPrivate::acceptedDevices
extern "C" Q_DECL_EXPORT
void ritual_set_33QQuickPointerDeviceHandlerPrivate15acceptedDevices(
    QQuickPointerDeviceHandlerPrivate *self,
    int value) {
  self->acceptedDevices = QFlags<QInputDevice::DeviceType>::fromInt(value);
}

//  reads the data member QPointingDevice::PointerTypes
//      QQuickPointerDeviceHandlerPrivate::acceptedPointerTypes
extern "C" Q_DECL_EXPORT
int ritual_get_33QQuickPointerDeviceHandlerPrivate20acceptedPointerTypes(
    QQuickPointerDeviceHandlerPrivate *self) {
  return static_cast<int>(self->acceptedPointerTypes.toInt());
}

//  writes the data member QPointingDevice::PointerTypes
//      QQuickPointerDeviceHandlerPrivate::acceptedPointerTypes
extern "C" Q_DECL_EXPORT
void ritual_set_33QQuickPointerDeviceHandlerPrivate20acceptedPointerTypes(
    QQuickPointerDeviceHandlerPrivate *self,
    int value) {
  self->acceptedPointerTypes = QFlags<QPointingDevice::PointerType>::fromInt(value);
}

//  reads the data member Qt::MouseButtons
//      QQuickPointerDeviceHandlerPrivate::acceptedButtons
extern "C" Q_DECL_EXPORT
int ritual_get_33QQuickPointerDeviceHandlerPrivate15acceptedButtons(
    QQuickPointerDeviceHandlerPrivate *self) {
  return static_cast<int>(self->acceptedButtons.toInt());
}

//  writes the data member Qt::MouseButtons
//      QQuickPointerDeviceHandlerPrivate::acceptedButtons
extern "C" Q_DECL_EXPORT
void ritual_set_33QQuickPointerDeviceHandlerPrivate15acceptedButtons(
    QQuickPointerDeviceHandlerPrivate *self,
    int value) {
  self->acceptedButtons = QFlags<Qt::MouseButton>::fromInt(value);
}

//  reads the data member Qt::KeyboardModifiers
//      QQuickPointerDeviceHandlerPrivate::acceptedModifiers
extern "C" Q_DECL_EXPORT
int ritual_get_33QQuickPointerDeviceHandlerPrivate17acceptedModifiers(
    QQuickPointerDeviceHandlerPrivate *self) {
  return static_cast<int>(self->acceptedModifiers.toInt());
}

//  writes the data member Qt::KeyboardModifiers
//      QQuickPointerDeviceHandlerPrivate::acceptedModifiers
extern "C" Q_DECL_EXPORT
void ritual_set_33QQuickPointerDeviceHandlerPrivate17acceptedModifiers(
    QQuickPointerDeviceHandlerPrivate *self,
    int value) {
  self->acceptedModifiers = QFlags<Qt::KeyboardModifier>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickPointerDeviceHandlerPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPointerDeviceHandlerPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickPointerDeviceHandlerPrivate>());
}
