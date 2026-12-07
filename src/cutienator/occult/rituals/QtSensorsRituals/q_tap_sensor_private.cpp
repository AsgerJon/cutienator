//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qtapsensor_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qtapsensor_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QTapSensorPrivate that Python can take functions over in. Every QTapSensorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQTapSensorPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQTapSensorPrivate : public QTapSensorPrivate {
public:
  using QTapSensorPrivate::QTapSensorPrivate;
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
      CuteQTapSensorPrivateCall0 cuteCall = reinterpret_cast<CuteQTapSensorPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QTapSensorPrivate::QTapSensorPrivate()
extern "C" Q_DECL_EXPORT
QTapSensorPrivate *ritual_ZN17QTapSensorPrivateC1Ev() {
  return new CuteQTapSensorPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QTapSensorPrivate::returnDoubleTapEvents
extern "C" Q_DECL_EXPORT
bool ritual_get_17QTapSensorPrivate21returnDoubleTapEvents(
    QTapSensorPrivate *self) {
  return self->returnDoubleTapEvents;
}

//  writes the data member bool QTapSensorPrivate::returnDoubleTapEvents
extern "C" Q_DECL_EXPORT
void ritual_set_17QTapSensorPrivate21returnDoubleTapEvents(
    QTapSensorPrivate *self,
    bool value) {
  self->returnDoubleTapEvents = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQTapSensorPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTapSensorPrivate(
    QTapSensorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTapSensorPrivate *>(self)->take(key, call);
}

//  the QMetaType of QTapSensorPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTapSensorPrivate() {
  return new QMetaType(QMetaType::fromType<QTapSensorPrivate>());
}
