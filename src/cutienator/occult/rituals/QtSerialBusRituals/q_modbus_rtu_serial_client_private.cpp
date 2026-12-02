//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qmodbusrtuserialclient_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-26: added are 1 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtSerialBus/qtserialbusglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(modbus_serialport)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtSerialBus/qmodbusrtuserialclient.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/6.12.0/QtSerialBus/private/qmodbusrtuserialclient_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/qmodbuspdu.h>
#include <QtSerialBus/qmodbusdataunit.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qloggingcategory.h>
#include <QtSerialBus/qmodbusclient.h>
#include <QtSerialBus/private/qmodbusclient_p.h>
#include <QtSerialBus/private/qmodbus_symbols_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qloggingcategory.h>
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

//  from ../qtserialbus/src/serialbus/qmodbusclient.cpp, line 320, as _ZN20QModbusClientPrivate19processQueueElementERK15QModbusResponseRKNS_12QueueElementE
inline void QModbusClientPrivate::processQueueElement(const QModbusResponse &pdu,
                                               const QueueElement &element)
{
    if (element.reply.isNull())
        return;

    element.reply->setRawResult(pdu);
    if (pdu.isException()) {
        element.reply->setError(QModbusDevice::ProtocolError,
            QModbusClient::tr("Modbus Exception Response."));
        return;
    }

    if (element.reply->type() == QModbusReply::Broadcast) {
        element.reply->setFinished(true);
        return;
    }

    QModbusDataUnit unit = element.unit;
    if (!q_func()->processResponse(pdu, &unit)) {
        element.reply->setError(QModbusDevice::InvalidResponseError,
            QModbusClient::tr("An invalid response has been received."));
        return;
    }

    element.reply->setResult(unit);
    element.reply->setFinished(true);
}
//  -----------------------------------------------------------------------

//  A QModbusRtuSerialClientPrivate that Python can take functions over in. Every QModbusRtuSerialClientPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQModbusRtuSerialClientPrivateCall0)(const void *, const QModbusRequest *, int, const QModbusDataUnit *, int, int *);
typedef bool (*CuteQModbusRtuSerialClientPrivateCall1)(const void *, int *);
typedef void * (*CuteQModbusRtuSerialClientPrivateCall2)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQModbusRtuSerialClientPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQModbusRtuSerialClientPrivate : public QModbusRtuSerialClientPrivate {
public:
  using QModbusRtuSerialClientPrivate::QModbusRtuSerialClientPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QModbusClientPrivate14enqueueRequestERK14QModbusRequestiRK15QModbusDataUnitN12QModbusReply9ReplyTypeE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QModbusClientPrivate6isOpenEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QModbusDevicePrivate6deviceEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  QModbusReply *QModbusRtuSerialClientPrivate::enqueueRequest(const
  //      QModbusRequest &request, int serverAddress, const QModbusDataUnit
  //      &unit, QModbusReply::ReplyType type)
  QModbusReply *enqueueRequest(
      const QModbusRequest &request,
      int serverAddress,
      const QModbusDataUnit &unit,
      QModbusReply::ReplyType type) override {
    if (taken[0]) {
      int handled = 0;
      CuteQModbusRtuSerialClientPrivateCall0 call = reinterpret_cast<CuteQModbusRtuSerialClientPrivateCall0>(taken[0]);
      void * given = call(this, &request, serverAddress, &unit, static_cast<int>(type), &handled);
      if (handled) return static_cast<QModbusReply *>(given);
    }
    return QModbusRtuSerialClientPrivate::enqueueRequest(request, serverAddress, unit, type);
  }

  //  bool QModbusRtuSerialClientPrivate::isOpen() const
  bool isOpen() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQModbusRtuSerialClientPrivateCall1 call = reinterpret_cast<CuteQModbusRtuSerialClientPrivateCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QModbusRtuSerialClientPrivate::isOpen();
  }

  //  QIODevice *QModbusRtuSerialClientPrivate::device() const
  QIODevice *device() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQModbusRtuSerialClientPrivateCall2 call = reinterpret_cast<CuteQModbusRtuSerialClientPrivateCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QIODevice *>(given);
    }
    return QModbusRtuSerialClientPrivate::device();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQModbusRtuSerialClientPrivateCall3 call = reinterpret_cast<CuteQModbusRtuSerialClientPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QModbusRtuSerialClient *QModbusRtuSerialClientPrivate::q_func()
extern "C" Q_DECL_EXPORT
QModbusRtuSerialClient *ritual_ZN29QModbusRtuSerialClientPrivate6q_funcEv(
    QModbusRtuSerialClientPrivate *self) {
  return self->q_func();
}

//  const QModbusRtuSerialClient *QModbusRtuSerialClientPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QModbusRtuSerialClient *ritual_ZNK29QModbusRtuSerialClientPrivate6q_funcEv(
    const QModbusRtuSerialClientPrivate *self) {
  return self->q_func();
}

//  void QModbusRtuSerialClientPrivate::onReadyRead()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QModbusRtuSerialClientPrivate11onReadyReadEv(
    QModbusRtuSerialClientPrivate *self) {
  self->onReadyRead();
}

//  void QModbusRtuSerialClientPrivate::onAboutToClose()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QModbusRtuSerialClientPrivate14onAboutToCloseEv(
    QModbusRtuSerialClientPrivate *self) {
  self->onAboutToClose();
}

//  void QModbusRtuSerialClientPrivate::onResponseTimeout(int timerId)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QModbusRtuSerialClientPrivate17onResponseTimeoutEi(
    QModbusRtuSerialClientPrivate *self,
    int timerId) {
  self->onResponseTimeout(timerId);
}

//  void QModbusRtuSerialClientPrivate::onBytesWritten(qint64 bytes)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QModbusRtuSerialClientPrivate14onBytesWrittenEx(
    QModbusRtuSerialClientPrivate *self,
    qint64 bytes) {
  self->onBytesWritten(bytes);
}

//  void QModbusRtuSerialClientPrivate::onError(QSerialPort::SerialPortError
//      error)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QModbusRtuSerialClientPrivate7onErrorEN11QSerialPort15SerialPortErrorE(
    QModbusRtuSerialClientPrivate *self,
    QSerialPort::SerialPortError error) {
  self->onError(error);
}

//  void QModbusRtuSerialClientPrivate::setupSerialPort()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QModbusRtuSerialClientPrivate15setupSerialPortEv(
    QModbusRtuSerialClientPrivate *self) {
  self->setupSerialPort();
}

//  void QModbusRtuSerialClientPrivate::setupEnvironment()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QModbusRtuSerialClientPrivate16setupEnvironmentEv(
    QModbusRtuSerialClientPrivate *self) {
  self->setupEnvironment();
}

//  QModbusReply *QModbusRtuSerialClientPrivate::enqueueRequest(const
//      QModbusRequest &request, int serverAddress, const QModbusDataUnit
//      &unit, QModbusReply::ReplyType type)
extern "C" Q_DECL_EXPORT
QModbusReply *ritual_ZN29QModbusRtuSerialClientPrivate14enqueueRequestERK14QModbusRequestiRK15QModbusDataUnitN12QModbusReply9ReplyTypeE(
    QModbusRtuSerialClientPrivate *self,
    const QModbusRequest *request,
    int serverAddress,
    const QModbusDataUnit *unit,
    QModbusReply::ReplyType type) {
  return self->enqueueRequest(*request, serverAddress, *unit, type);
}

//  void QModbusRtuSerialClientPrivate::scheduleNextRequest(int delay)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QModbusRtuSerialClientPrivate19scheduleNextRequestEi(
    QModbusRtuSerialClientPrivate *self,
    int delay) {
  self->scheduleNextRequest(delay);
}

//  void QModbusRtuSerialClientPrivate::processQueue()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QModbusRtuSerialClientPrivate12processQueueEv(
    QModbusRtuSerialClientPrivate *self) {
  self->processQueue();
}

//  bool QModbusRtuSerialClientPrivate::canMatchRequestAndResponse(const
//      QModbusResponse &response, int sendingServer) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QModbusRtuSerialClientPrivate26canMatchRequestAndResponseERK15QModbusResponsei(
    const QModbusRtuSerialClientPrivate *self,
    const QModbusResponse *response,
    int sendingServer) {
  return self->canMatchRequestAndResponse(*response, sendingServer);
}

//  bool QModbusRtuSerialClientPrivate::isOpen() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QModbusRtuSerialClientPrivate6isOpenEv(
    const QModbusRtuSerialClientPrivate *self) {
  return self->isOpen();
}

//  QIODevice *QModbusRtuSerialClientPrivate::device() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK29QModbusRtuSerialClientPrivate6deviceEv(
    const QModbusRtuSerialClientPrivate *self) {
  return self->device();
}

//  a Python function taken by a CuteQModbusRtuSerialClientPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QModbusRtuSerialClientPrivate(
    QModbusRtuSerialClientPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQModbusRtuSerialClientPrivate *>(self)->take(key, call);
}

//  QModbusReply *QModbusRtuSerialClientPrivate::enqueueRequest(const
//      QModbusRequest &request, int serverAddress, const QModbusDataUnit
//      &unit, QModbusReply::ReplyType type)
extern "C" Q_DECL_EXPORT
QModbusReply *ritual_own_ZN29QModbusRtuSerialClientPrivate14enqueueRequestERK14QModbusRequestiRK15QModbusDataUnitN12QModbusReply9ReplyTypeE(
    QModbusRtuSerialClientPrivate *self,
    const QModbusRequest *request,
    int serverAddress,
    const QModbusDataUnit *unit,
    QModbusReply::ReplyType type) {
  return self->QModbusRtuSerialClientPrivate::enqueueRequest(
      *request,
      serverAddress,
      *unit,
      type);
}

//  bool QModbusRtuSerialClientPrivate::isOpen() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK29QModbusRtuSerialClientPrivate6isOpenEv(
    const QModbusRtuSerialClientPrivate *self) {
  return self->QModbusRtuSerialClientPrivate::isOpen();
}

//  QIODevice *QModbusRtuSerialClientPrivate::device() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_own_ZNK29QModbusRtuSerialClientPrivate6deviceEv(
    const QModbusRtuSerialClientPrivate *self) {
  return self->QModbusRtuSerialClientPrivate::device();
}

#endif  // QT_CONFIG(modbus_serialport)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(modbus_serialport)
#include <QtCore/qbytearray.h>

//  reads the data member QByteArray
//      QModbusRtuSerialClientPrivate::m_responseBuffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_29QModbusRtuSerialClientPrivate16m_responseBuffer(
    QModbusRtuSerialClientPrivate *self) {
  return &self->m_responseBuffer;
}

//  writes the data member QByteArray
//      QModbusRtuSerialClientPrivate::m_responseBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_29QModbusRtuSerialClientPrivate16m_responseBuffer(
    QModbusRtuSerialClientPrivate *self,
    const QByteArray *value) {
  self->m_responseBuffer = *value;
}

//  reads the data member QSerialPort *
//      QModbusRtuSerialClientPrivate::m_serialPort
extern "C" Q_DECL_EXPORT
QSerialPort *ritual_get_29QModbusRtuSerialClientPrivate12m_serialPort(
    QModbusRtuSerialClientPrivate *self) {
  return self->m_serialPort;
}

//  writes the data member QSerialPort *
//      QModbusRtuSerialClientPrivate::m_serialPort
extern "C" Q_DECL_EXPORT
void ritual_set_29QModbusRtuSerialClientPrivate12m_serialPort(
    QModbusRtuSerialClientPrivate *self,
    QSerialPort *value) {
  self->m_serialPort = value;
}

//  reads the data member int
//      QModbusRtuSerialClientPrivate::m_turnaroundDelay
extern "C" Q_DECL_EXPORT
int ritual_get_29QModbusRtuSerialClientPrivate17m_turnaroundDelay(
    QModbusRtuSerialClientPrivate *self) {
  return self->m_turnaroundDelay;
}

//  writes the data member int
//      QModbusRtuSerialClientPrivate::m_turnaroundDelay
extern "C" Q_DECL_EXPORT
void ritual_set_29QModbusRtuSerialClientPrivate17m_turnaroundDelay(
    QModbusRtuSerialClientPrivate *self,
    int value) {
  self->m_turnaroundDelay = value;
}

#endif  // QT_CONFIG(modbus_serialport)
