//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qmodbusrtuserialserver_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtSerialBus/qtserialbusglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(modbus_serialport)
#include <QtCore/private/qglobal_p.h>
#include <QtSerialBus/qmodbusrtuserialserver.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/private/qmodbusrtuserialserver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qloggingcategory.h>
#include <QtSerialBus/qmodbusdeviceidentification.h>
#include <QtSerialBus/qmodbusserver.h>
#include <QtSerialBus/private/qmodbusserver_p.h>
#include <QtSerialBus/private/qmodbus_symbols_p.h>
#include <QtCore/qbitarray.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>
#include <QtCore/qloggingcategory.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtserialbus/src/serialbus/qmodbusdevice.cpp, line 372, as _Z13QT_MODBUS_LOWv
inline const QLoggingCategory &QT_MODBUS_LOW()
{
    static const QLoggingCategory category("qt.modbus.lowlevel");
    return category;
}

//  from ../qtserialbus/src/serialbus/qmodbusdevice.cpp, line 371, as _Z9QT_MODBUSv
inline const QLoggingCategory &QT_MODBUS()
{
    static const QLoggingCategory category("qt.modbus");
    return category;
}

//  from ../qtserialbus/src/serialbus/qmodbusserver.cpp, line 1270, as _ZN20QModbusServerPrivate20storeModbusCommEventERK16QModbusCommEvent
inline void QModbusServerPrivate::storeModbusCommEvent(const QModbusCommEvent &eventByte)
{
    // Inserts an event byte at the start of the event log. If the event log
    // is already full, the byte at the end of the log will be removed. The
    // event log size is 64 bytes, starting at index 0.
    m_commEventLog.push_front(eventByte);
    if (m_commEventLog.size() > 64)
        m_commEventLog.pop_back();
}
//  -----------------------------------------------------------------------

//  A QModbusRtuSerialServerPrivate that Python can take functions over in. Every QModbusRtuSerialServerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQModbusRtuSerialServerPrivateCall0)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQModbusRtuSerialServerPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQModbusRtuSerialServerPrivate : public QModbusRtuSerialServerPrivate {
public:
  using QModbusRtuSerialServerPrivate::QModbusRtuSerialServerPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK20QModbusDevicePrivate6deviceEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  QIODevice *QModbusRtuSerialServerPrivate::device() const
  QIODevice *device() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQModbusRtuSerialServerPrivateCall0 call = reinterpret_cast<CuteQModbusRtuSerialServerPrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QIODevice *>(given);
    }
    return QModbusRtuSerialServerPrivate::device();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQModbusRtuSerialServerPrivateCall1 call = reinterpret_cast<CuteQModbusRtuSerialServerPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QModbusRtuSerialServer *QModbusRtuSerialServerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QModbusRtuSerialServer *ritual_ZN29QModbusRtuSerialServerPrivate6q_funcEv(
    QModbusRtuSerialServerPrivate *self) {
  return self->q_func();
}

//  const QModbusRtuSerialServer *QModbusRtuSerialServerPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QModbusRtuSerialServer *ritual_ZNK29QModbusRtuSerialServerPrivate6q_funcEv(
    const QModbusRtuSerialServerPrivate *self) {
  return self->q_func();
}

//  void QModbusRtuSerialServerPrivate::setupSerialPort()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QModbusRtuSerialServerPrivate15setupSerialPortEv(
    QModbusRtuSerialServerPrivate *self) {
  self->setupSerialPort();
}

//  void QModbusRtuSerialServerPrivate::setupEnvironment()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QModbusRtuSerialServerPrivate16setupEnvironmentEv(
    QModbusRtuSerialServerPrivate *self) {
  self->setupEnvironment();
}

//  QIODevice *QModbusRtuSerialServerPrivate::device() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK29QModbusRtuSerialServerPrivate6deviceEv(
    const QModbusRtuSerialServerPrivate *self) {
  return self->device();
}

//  a Python function taken by a CuteQModbusRtuSerialServerPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QModbusRtuSerialServerPrivate(
    QModbusRtuSerialServerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQModbusRtuSerialServerPrivate *>(self)->take(key, call);
}

//  QIODevice *QModbusRtuSerialServerPrivate::device() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_own_ZNK29QModbusRtuSerialServerPrivate6deviceEv(
    const QModbusRtuSerialServerPrivate *self) {
  return self->QModbusRtuSerialServerPrivate::device();
}

#endif  // QT_CONFIG(modbus_serialport)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(modbus_serialport)
#include <QtCore/qbytearray.h>
#include <QtCore/qelapsedtimer.h>

//  QModbusRtuSerialServerPrivate::QModbusRtuSerialServerPrivate()
extern "C" Q_DECL_EXPORT
QModbusRtuSerialServerPrivate *ritual_ZN29QModbusRtuSerialServerPrivateC1Ev() {
  return new CuteQModbusRtuSerialServerPrivate();
}

//  reads the data member QByteArray
//      QModbusRtuSerialServerPrivate::m_requestBuffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_29QModbusRtuSerialServerPrivate15m_requestBuffer(
    QModbusRtuSerialServerPrivate *self) {
  return &self->m_requestBuffer;
}

//  writes the data member QByteArray
//      QModbusRtuSerialServerPrivate::m_requestBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_29QModbusRtuSerialServerPrivate15m_requestBuffer(
    QModbusRtuSerialServerPrivate *self,
    const QByteArray *value) {
  self->m_requestBuffer = *value;
}

//  reads the data member bool
//      QModbusRtuSerialServerPrivate::m_processesBroadcast
extern "C" Q_DECL_EXPORT
bool ritual_get_29QModbusRtuSerialServerPrivate20m_processesBroadcast(
    QModbusRtuSerialServerPrivate *self) {
  return self->m_processesBroadcast;
}

//  writes the data member bool
//      QModbusRtuSerialServerPrivate::m_processesBroadcast
extern "C" Q_DECL_EXPORT
void ritual_set_29QModbusRtuSerialServerPrivate20m_processesBroadcast(
    QModbusRtuSerialServerPrivate *self,
    bool value) {
  self->m_processesBroadcast = value;
}

//  reads the data member QSerialPort *
//      QModbusRtuSerialServerPrivate::m_serialPort
extern "C" Q_DECL_EXPORT
QSerialPort *ritual_get_29QModbusRtuSerialServerPrivate12m_serialPort(
    QModbusRtuSerialServerPrivate *self) {
  return self->m_serialPort;
}

//  writes the data member QSerialPort *
//      QModbusRtuSerialServerPrivate::m_serialPort
extern "C" Q_DECL_EXPORT
void ritual_set_29QModbusRtuSerialServerPrivate12m_serialPort(
    QModbusRtuSerialServerPrivate *self,
    QSerialPort *value) {
  self->m_serialPort = value;
}

//  reads the data member QElapsedTimer
//      QModbusRtuSerialServerPrivate::m_interFrameTimer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_29QModbusRtuSerialServerPrivate17m_interFrameTimer(
    QModbusRtuSerialServerPrivate *self) {
  return &self->m_interFrameTimer;
}

//  writes the data member QElapsedTimer
//      QModbusRtuSerialServerPrivate::m_interFrameTimer
extern "C" Q_DECL_EXPORT
void ritual_set_29QModbusRtuSerialServerPrivate17m_interFrameTimer(
    QModbusRtuSerialServerPrivate *self,
    const QElapsedTimer *value) {
  self->m_interFrameTimer = *value;
}

#endif  // QT_CONFIG(modbus_serialport)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(modbus_serialport)

//  the QMetaType of QModbusRtuSerialServerPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QModbusRtuSerialServerPrivate() {
  return new QMetaType(QMetaType::fromType<QModbusRtuSerialServerPrivate>());
}

#endif  // QT_CONFIG(modbus_serialport)
