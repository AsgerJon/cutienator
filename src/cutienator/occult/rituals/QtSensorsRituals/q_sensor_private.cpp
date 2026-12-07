//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/6.12.0/QtSensors/private/qsensor_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSensors/qsensor.h>
#include <QtSensors/QtSensors>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/private/qsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensors/qsensor.h>
#include <QtSensors/private/qsensor_p.h>
#include <QtSensors/qsensorbackend.h>
#include <QtSensors/qsensormanager.h>
#include <QtCore/QDebug>
#include <QtCore/QMetaProperty>
#include <QtCore/QTimer>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtsensors/src/sensors/qsensor.cpp, line 122, as _ZN14QSensorPrivate4initERK10QByteArray
inline void QSensorPrivate::init(const QByteArray &sensorType)
{
    Q_Q(QSensor);
    type = sensorType;
    q->registerInstance(); // so the availableSensorsChanged() signal works
}
//  -----------------------------------------------------------------------

//  A QSensorPrivate that Python can take functions over in. Every QSensorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQSensorPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQSensorPrivate : public QSensorPrivate {
public:
  using QSensorPrivate::QSensorPrivate;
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
      CuteQSensorPrivateCall0 cuteCall = reinterpret_cast<CuteQSensorPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QSensor *QSensorPrivate::q_func()
extern "C" Q_DECL_EXPORT
QSensor *ritual_ZN14QSensorPrivate6q_funcEv(QSensorPrivate *self) {
  return self->q_func();
}

//  const QSensor *QSensorPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSensor *ritual_ZNK14QSensorPrivate6q_funcEv(
    const QSensorPrivate *self) {
  return self->q_func();
}

//  QSensorPrivate::QSensorPrivate()
extern "C" Q_DECL_EXPORT
QSensorPrivate *ritual_ZN14QSensorPrivateC1Ev() {
  return new CuteQSensorPrivate();
}

//  void QSensorPrivate::init(const QByteArray &sensorType)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorPrivate4initERK10QByteArray(
    QSensorPrivate *self,
    const QByteArray *sensorType) {
  self->init(*sensorType);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QByteArray QSensorPrivate::identifier
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14QSensorPrivate10identifier(QSensorPrivate *self) {
  return &self->identifier;
}

//  writes the data member QByteArray QSensorPrivate::identifier
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate10identifier(
    QSensorPrivate *self,
    const QByteArray *value) {
  self->identifier = *value;
}

//  reads the data member QByteArray QSensorPrivate::type
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14QSensorPrivate4type(QSensorPrivate *self) {
  return &self->type;
}

//  writes the data member QByteArray QSensorPrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate4type(
    QSensorPrivate *self,
    const QByteArray *value) {
  self->type = *value;
}

//  reads the data member QString QSensorPrivate::description
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QSensorPrivate11description(QSensorPrivate *self) {
  return new QString(self->description);
}

//  writes the data member QString QSensorPrivate::description
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate11description(
    QSensorPrivate *self,
    const QString *value) {
  self->description = *value;
}

//  reads the data member qoutputrangelist QSensorPrivate::outputRanges
extern "C" Q_DECL_EXPORT
QList<qoutputrange> *ritual_get_14QSensorPrivate12outputRanges(
    QSensorPrivate *self) {
  return &self->outputRanges;
}

//  writes the data member qoutputrangelist QSensorPrivate::outputRanges
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate12outputRanges(
    QSensorPrivate *self,
    const QList<qoutputrange> *value) {
  self->outputRanges = *value;
}

//  reads the data member int QSensorPrivate::outputRange
extern "C" Q_DECL_EXPORT
int ritual_get_14QSensorPrivate11outputRange(QSensorPrivate *self) {
  return self->outputRange;
}

//  writes the data member int QSensorPrivate::outputRange
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate11outputRange(
    QSensorPrivate *self,
    int value) {
  self->outputRange = value;
}

//  reads the data member int QSensorPrivate::dataRate
extern "C" Q_DECL_EXPORT
int ritual_get_14QSensorPrivate8dataRate(QSensorPrivate *self) {
  return self->dataRate;
}

//  writes the data member int QSensorPrivate::dataRate
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate8dataRate(QSensorPrivate *self, int value) {
  self->dataRate = value;
}

//  reads the data member QSensorBackend * QSensorPrivate::backend
extern "C" Q_DECL_EXPORT
QSensorBackend *ritual_get_14QSensorPrivate7backend(QSensorPrivate *self) {
  return self->backend;
}

//  writes the data member QSensorBackend * QSensorPrivate::backend
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate7backend(
    QSensorPrivate *self,
    QSensorBackend *value) {
  self->backend = value;
}

//  reads the data member QFilterList QSensorPrivate::filters
extern "C" Q_DECL_EXPORT
QList<QSensorFilter *> *ritual_get_14QSensorPrivate7filters(
    QSensorPrivate *self) {
  return &self->filters;
}

//  writes the data member QFilterList QSensorPrivate::filters
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate7filters(
    QSensorPrivate *self,
    const QList<QSensorFilter *> *value) {
  self->filters = *value;
}

//  reads the data member bool QSensorPrivate::active
extern "C" Q_DECL_EXPORT
bool ritual_get_14QSensorPrivate6active(QSensorPrivate *self) {
  return self->active;
}

//  writes the data member bool QSensorPrivate::active
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate6active(QSensorPrivate *self, bool value) {
  self->active = value;
}

//  reads the data member bool QSensorPrivate::busy
extern "C" Q_DECL_EXPORT
bool ritual_get_14QSensorPrivate4busy(QSensorPrivate *self) {
  return self->busy;
}

//  writes the data member bool QSensorPrivate::busy
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate4busy(QSensorPrivate *self, bool value) {
  self->busy = value;
}

//  reads the data member QSensorReading * QSensorPrivate::device_reading
extern "C" Q_DECL_EXPORT
QSensorReading *ritual_get_14QSensorPrivate14device_reading(
    QSensorPrivate *self) {
  return self->device_reading;
}

//  writes the data member QSensorReading * QSensorPrivate::device_reading
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate14device_reading(
    QSensorPrivate *self,
    QSensorReading *value) {
  self->device_reading = value;
}

//  reads the data member QSensorReading * QSensorPrivate::filter_reading
extern "C" Q_DECL_EXPORT
QSensorReading *ritual_get_14QSensorPrivate14filter_reading(
    QSensorPrivate *self) {
  return self->filter_reading;
}

//  writes the data member QSensorReading * QSensorPrivate::filter_reading
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate14filter_reading(
    QSensorPrivate *self,
    QSensorReading *value) {
  self->filter_reading = value;
}

//  reads the data member QSensorReading * QSensorPrivate::cache_reading
extern "C" Q_DECL_EXPORT
QSensorReading *ritual_get_14QSensorPrivate13cache_reading(
    QSensorPrivate *self) {
  return self->cache_reading;
}

//  writes the data member QSensorReading * QSensorPrivate::cache_reading
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate13cache_reading(
    QSensorPrivate *self,
    QSensorReading *value) {
  self->cache_reading = value;
}

//  reads the data member int QSensorPrivate::error
extern "C" Q_DECL_EXPORT
int ritual_get_14QSensorPrivate5error(QSensorPrivate *self) {
  return self->error;
}

//  writes the data member int QSensorPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate5error(QSensorPrivate *self, int value) {
  self->error = value;
}

//  reads the data member bool QSensorPrivate::alwaysOn
extern "C" Q_DECL_EXPORT
bool ritual_get_14QSensorPrivate8alwaysOn(QSensorPrivate *self) {
  return self->alwaysOn;
}

//  writes the data member bool QSensorPrivate::alwaysOn
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate8alwaysOn(QSensorPrivate *self, bool value) {
  self->alwaysOn = value;
}

//  reads the data member bool QSensorPrivate::skipDuplicates
extern "C" Q_DECL_EXPORT
bool ritual_get_14QSensorPrivate14skipDuplicates(QSensorPrivate *self) {
  return self->skipDuplicates;
}

//  writes the data member bool QSensorPrivate::skipDuplicates
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate14skipDuplicates(
    QSensorPrivate *self,
    bool value) {
  self->skipDuplicates = value;
}

//  reads the data member QSensor::AxesOrientationMode
//      QSensorPrivate::axesOrientationMode
extern "C" Q_DECL_EXPORT
QSensor::AxesOrientationMode ritual_get_14QSensorPrivate19axesOrientationMode(
    QSensorPrivate *self) {
  return self->axesOrientationMode;
}

//  writes the data member QSensor::AxesOrientationMode
//      QSensorPrivate::axesOrientationMode
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate19axesOrientationMode(
    QSensorPrivate *self,
    QSensor::AxesOrientationMode value) {
  self->axesOrientationMode = value;
}

//  reads the data member int QSensorPrivate::currentOrientation
extern "C" Q_DECL_EXPORT
int ritual_get_14QSensorPrivate18currentOrientation(QSensorPrivate *self) {
  return self->currentOrientation;
}

//  writes the data member int QSensorPrivate::currentOrientation
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate18currentOrientation(
    QSensorPrivate *self,
    int value) {
  self->currentOrientation = value;
}

//  reads the data member int QSensorPrivate::userOrientation
extern "C" Q_DECL_EXPORT
int ritual_get_14QSensorPrivate15userOrientation(QSensorPrivate *self) {
  return self->userOrientation;
}

//  writes the data member int QSensorPrivate::userOrientation
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate15userOrientation(
    QSensorPrivate *self,
    int value) {
  self->userOrientation = value;
}

//  reads the data member int QSensorPrivate::bufferSize
extern "C" Q_DECL_EXPORT
int ritual_get_14QSensorPrivate10bufferSize(QSensorPrivate *self) {
  return self->bufferSize;
}

//  writes the data member int QSensorPrivate::bufferSize
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate10bufferSize(
    QSensorPrivate *self,
    int value) {
  self->bufferSize = value;
}

//  reads the data member int QSensorPrivate::maxBufferSize
extern "C" Q_DECL_EXPORT
int ritual_get_14QSensorPrivate13maxBufferSize(QSensorPrivate *self) {
  return self->maxBufferSize;
}

//  writes the data member int QSensorPrivate::maxBufferSize
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate13maxBufferSize(
    QSensorPrivate *self,
    int value) {
  self->maxBufferSize = value;
}

//  reads the data member int QSensorPrivate::efficientBufferSize
extern "C" Q_DECL_EXPORT
int ritual_get_14QSensorPrivate19efficientBufferSize(QSensorPrivate *self) {
  return self->efficientBufferSize;
}

//  writes the data member int QSensorPrivate::efficientBufferSize
extern "C" Q_DECL_EXPORT
void ritual_set_14QSensorPrivate19efficientBufferSize(
    QSensorPrivate *self,
    int value) {
  self->efficientBufferSize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQSensorPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSensorPrivate(
    QSensorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSensorPrivate *>(self)->take(key, call);
}

//  the QMetaType of QSensorPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSensorPrivate() {
  return new QMetaType(QMetaType::fromType<QSensorPrivate>());
}
