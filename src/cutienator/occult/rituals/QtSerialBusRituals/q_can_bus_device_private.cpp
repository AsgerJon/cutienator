//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qcanbusdevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialBus/qcanbusdevice.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/private/qcanbusdevice_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QCanBusDevicePrivate that Python can take functions over in. Every QCanBusDevicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQCanBusDevicePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQCanBusDevicePrivate : public QCanBusDevicePrivate {
public:
  using QCanBusDevicePrivate::QCanBusDevicePrivate;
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
      CuteQCanBusDevicePrivateCall0 cuteCall = reinterpret_cast<CuteQCanBusDevicePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QCanBusDevice *QCanBusDevicePrivate::q_func()
extern "C" Q_DECL_EXPORT
QCanBusDevice *ritual_ZN20QCanBusDevicePrivate6q_funcEv(
    QCanBusDevicePrivate *self) {
  return self->q_func();
}

//  const QCanBusDevice *QCanBusDevicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCanBusDevice *ritual_ZNK20QCanBusDevicePrivate6q_funcEv(
    const QCanBusDevicePrivate *self) {
  return self->q_func();
}

//  QCanBusDevicePrivate::QCanBusDevicePrivate()
extern "C" Q_DECL_EXPORT
QCanBusDevicePrivate *ritual_ZN20QCanBusDevicePrivateC1Ev() {
  return new CuteQCanBusDevicePrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtSerialBus/qcanbusframe.h>
#include <QtCore/qlist.h>

//  reads the data member QCanBusDevice::CanBusError
//      QCanBusDevicePrivate::lastError
extern "C" Q_DECL_EXPORT
QCanBusDevice::CanBusError ritual_get_20QCanBusDevicePrivate9lastError(
    QCanBusDevicePrivate *self) {
  return self->lastError;
}

//  writes the data member QCanBusDevice::CanBusError
//      QCanBusDevicePrivate::lastError
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate9lastError(
    QCanBusDevicePrivate *self,
    QCanBusDevice::CanBusError value) {
  self->lastError = value;
}

//  reads the data member QCanBusDevice::CanBusDeviceState
//      QCanBusDevicePrivate::state
extern "C" Q_DECL_EXPORT
QCanBusDevice::CanBusDeviceState ritual_get_20QCanBusDevicePrivate5state(
    QCanBusDevicePrivate *self) {
  return self->state;
}

//  writes the data member QCanBusDevice::CanBusDeviceState
//      QCanBusDevicePrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate5state(
    QCanBusDevicePrivate *self,
    QCanBusDevice::CanBusDeviceState value) {
  self->state = value;
}

//  reads the data member QString QCanBusDevicePrivate::errorText
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QCanBusDevicePrivate9errorText(
    QCanBusDevicePrivate *self) {
  return new QString(self->errorText);
}

//  writes the data member QString QCanBusDevicePrivate::errorText
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate9errorText(
    QCanBusDevicePrivate *self,
    const QString *value) {
  self->errorText = *value;
}

//  reads the data member QList<QCanBusFrame>
//      QCanBusDevicePrivate::incomingFrames
extern "C" Q_DECL_EXPORT
QList<QCanBusFrame> *ritual_get_20QCanBusDevicePrivate14incomingFrames(
    QCanBusDevicePrivate *self) {
  return &self->incomingFrames;
}

//  writes the data member QList<QCanBusFrame>
//      QCanBusDevicePrivate::incomingFrames
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate14incomingFrames(
    QCanBusDevicePrivate *self,
    const QList<QCanBusFrame> *value) {
  self->incomingFrames = *value;
}

//  reads the data member QList<QCanBusFrame>
//      QCanBusDevicePrivate::outgoingFrames
extern "C" Q_DECL_EXPORT
QList<QCanBusFrame> *ritual_get_20QCanBusDevicePrivate14outgoingFrames(
    QCanBusDevicePrivate *self) {
  return &self->outgoingFrames;
}

//  writes the data member QList<QCanBusFrame>
//      QCanBusDevicePrivate::outgoingFrames
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate14outgoingFrames(
    QCanBusDevicePrivate *self,
    const QList<QCanBusFrame> *value) {
  self->outgoingFrames = *value;
}

//  reads the data member bool QCanBusDevicePrivate::waitForReceivedEntered
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCanBusDevicePrivate22waitForReceivedEntered(
    QCanBusDevicePrivate *self) {
  return self->waitForReceivedEntered;
}

//  writes the data member bool QCanBusDevicePrivate::waitForReceivedEntered
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate22waitForReceivedEntered(
    QCanBusDevicePrivate *self,
    bool value) {
  self->waitForReceivedEntered = value;
}

//  reads the data member bool QCanBusDevicePrivate::waitForWrittenEntered
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCanBusDevicePrivate21waitForWrittenEntered(
    QCanBusDevicePrivate *self) {
  return self->waitForWrittenEntered;
}

//  writes the data member bool QCanBusDevicePrivate::waitForWrittenEntered
extern "C" Q_DECL_EXPORT
void ritual_set_20QCanBusDevicePrivate21waitForWrittenEntered(
    QCanBusDevicePrivate *self,
    bool value) {
  self->waitForWrittenEntered = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQCanBusDevicePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCanBusDevicePrivate(
    QCanBusDevicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCanBusDevicePrivate *>(self)->take(key, call);
}

//  the QMetaType of QCanBusDevicePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanBusDevicePrivate() {
  return new QMetaType(QMetaType::fromType<QCanBusDevicePrivate>());
}
