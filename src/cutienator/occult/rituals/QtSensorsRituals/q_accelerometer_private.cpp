//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qaccelerometer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qaccelerometer_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QAccelerometerPrivate that Python can take functions over in. Every QAccelerometerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQAccelerometerPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQAccelerometerPrivate : public QAccelerometerPrivate {
public:
  using QAccelerometerPrivate::QAccelerometerPrivate;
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
      CuteQAccelerometerPrivateCall0 cuteCall = reinterpret_cast<CuteQAccelerometerPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAccelerometerPrivate::QAccelerometerPrivate()
extern "C" Q_DECL_EXPORT
QAccelerometerPrivate *ritual_ZN21QAccelerometerPrivateC1Ev() {
  return new CuteQAccelerometerPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QAccelerometer::AccelerationMode
//      QAccelerometerPrivate::accelerationMode
extern "C" Q_DECL_EXPORT
QAccelerometer::AccelerationMode ritual_get_21QAccelerometerPrivate16accelerationMode(
    QAccelerometerPrivate *self) {
  return self->accelerationMode;
}

//  writes the data member QAccelerometer::AccelerationMode
//      QAccelerometerPrivate::accelerationMode
extern "C" Q_DECL_EXPORT
void ritual_set_21QAccelerometerPrivate16accelerationMode(
    QAccelerometerPrivate *self,
    QAccelerometer::AccelerationMode value) {
  self->accelerationMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQAccelerometerPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccelerometerPrivate(
    QAccelerometerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccelerometerPrivate *>(self)->take(key, call);
}

//  the QMetaType of QAccelerometerPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccelerometerPrivate() {
  return new QMetaType(QMetaType::fromType<QAccelerometerPrivate>());
}
