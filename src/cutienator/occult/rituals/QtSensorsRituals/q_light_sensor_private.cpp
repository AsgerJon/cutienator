//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qlightsensor_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qlightsensor_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QLightSensorPrivate that Python can take functions over in. Every QLightSensorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQLightSensorPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQLightSensorPrivate : public QLightSensorPrivate {
public:
  using QLightSensorPrivate::QLightSensorPrivate;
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
      CuteQLightSensorPrivateCall0 cuteCall = reinterpret_cast<CuteQLightSensorPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QLightSensorPrivate::QLightSensorPrivate()
extern "C" Q_DECL_EXPORT
QLightSensorPrivate *ritual_ZN19QLightSensorPrivateC1Ev() {
  return new CuteQLightSensorPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QLightSensorPrivate::fieldOfView
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QLightSensorPrivate11fieldOfView(
    QLightSensorPrivate *self) {
  return self->fieldOfView;
}

//  writes the data member qreal QLightSensorPrivate::fieldOfView
extern "C" Q_DECL_EXPORT
void ritual_set_19QLightSensorPrivate11fieldOfView(
    QLightSensorPrivate *self,
    qreal value) {
  self->fieldOfView = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQLightSensorPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLightSensorPrivate(
    QLightSensorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLightSensorPrivate *>(self)->take(key, call);
}

//  the QMetaType of QLightSensorPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLightSensorPrivate() {
  return new QMetaType(QMetaType::fromType<QLightSensorPrivate>());
}
