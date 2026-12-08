//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qmodbusdevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialBus/qmodbusdevice.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/private/qmodbusdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QModbusDevicePrivate that Python can take functions over in. Every QModbusDevicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQModbusDevicePrivateCall0)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQModbusDevicePrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQModbusDevicePrivate : public QModbusDevicePrivate {
public:
  using QModbusDevicePrivate::QModbusDevicePrivate;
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

  //  QIODevice *QModbusDevicePrivate::device() const
  QIODevice *device() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQModbusDevicePrivateCall0 call = reinterpret_cast<CuteQModbusDevicePrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QIODevice *>(given);
    }
    return QModbusDevicePrivate::device();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQModbusDevicePrivateCall1 call = reinterpret_cast<CuteQModbusDevicePrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QModbusDevice *QModbusDevicePrivate::q_func()
extern "C" Q_DECL_EXPORT
QModbusDevice *ritual_ZN20QModbusDevicePrivate6q_funcEv(
    QModbusDevicePrivate *self) {
  return self->q_func();
}

//  const QModbusDevice *QModbusDevicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QModbusDevice *ritual_ZNK20QModbusDevicePrivate6q_funcEv(
    const QModbusDevicePrivate *self) {
  return self->q_func();
}

#if QT_CONFIG(modbus_serialport)
//  void QModbusDevicePrivate::calculateInterFrameDelay()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QModbusDevicePrivate24calculateInterFrameDelayEv(
    QModbusDevicePrivate *self) {
  self->calculateInterFrameDelay();
}
#endif  // QT_CONFIG(modbus_serialport)

//  QIODevice *QModbusDevicePrivate::device() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK20QModbusDevicePrivate6deviceEv(
    const QModbusDevicePrivate *self) {
  return self->device();
}

//  a Python function taken by a CuteQModbusDevicePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QModbusDevicePrivate(
    QModbusDevicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQModbusDevicePrivate *>(self)->take(key, call);
}

//  QIODevice *QModbusDevicePrivate::device() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_own_ZNK20QModbusDevicePrivate6deviceEv(
    const QModbusDevicePrivate *self) {
  return self->QModbusDevicePrivate::device();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QModbusDevicePrivate::QModbusDevicePrivate()
extern "C" Q_DECL_EXPORT
QModbusDevicePrivate *ritual_ZN20QModbusDevicePrivateC1Ev() {
  return new CuteQModbusDevicePrivate();
}

//  reads the data member QModbusDevice::State QModbusDevicePrivate::state
extern "C" Q_DECL_EXPORT
QModbusDevice::State ritual_get_20QModbusDevicePrivate5state(
    QModbusDevicePrivate *self) {
  return self->state;
}

//  writes the data member QModbusDevice::State QModbusDevicePrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusDevicePrivate5state(
    QModbusDevicePrivate *self,
    QModbusDevice::State value) {
  self->state = value;
}

//  reads the data member QModbusDevice::Error QModbusDevicePrivate::error
extern "C" Q_DECL_EXPORT
QModbusDevice::Error ritual_get_20QModbusDevicePrivate5error(
    QModbusDevicePrivate *self) {
  return self->error;
}

//  writes the data member QModbusDevice::Error QModbusDevicePrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusDevicePrivate5error(
    QModbusDevicePrivate *self,
    QModbusDevice::Error value) {
  self->error = value;
}

//  reads the data member QString QModbusDevicePrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QModbusDevicePrivate11errorString(
    QModbusDevicePrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QModbusDevicePrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusDevicePrivate11errorString(
    QModbusDevicePrivate *self,
    const QString *value) {
  self->errorString = *value;
}

#if QT_CONFIG(modbus_serialport)
//  reads the data member QString QModbusDevicePrivate::m_comPort
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QModbusDevicePrivate9m_comPort(
    QModbusDevicePrivate *self) {
  return new QString(self->m_comPort);
}
#endif  // QT_CONFIG(modbus_serialport)

#if QT_CONFIG(modbus_serialport)
//  writes the data member QString QModbusDevicePrivate::m_comPort
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusDevicePrivate9m_comPort(
    QModbusDevicePrivate *self,
    const QString *value) {
  self->m_comPort = *value;
}
#endif  // QT_CONFIG(modbus_serialport)

#if QT_CONFIG(modbus_serialport)
//  reads the data member QSerialPort::DataBits
//      QModbusDevicePrivate::m_dataBits
extern "C" Q_DECL_EXPORT
QSerialPort::DataBits ritual_get_20QModbusDevicePrivate10m_dataBits(
    QModbusDevicePrivate *self) {
  return self->m_dataBits;
}
#endif  // QT_CONFIG(modbus_serialport)

#if QT_CONFIG(modbus_serialport)
//  writes the data member QSerialPort::DataBits
//      QModbusDevicePrivate::m_dataBits
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusDevicePrivate10m_dataBits(
    QModbusDevicePrivate *self,
    QSerialPort::DataBits value) {
  self->m_dataBits = value;
}
#endif  // QT_CONFIG(modbus_serialport)

#if QT_CONFIG(modbus_serialport)
//  reads the data member QSerialPort::Parity QModbusDevicePrivate::m_parity
extern "C" Q_DECL_EXPORT
QSerialPort::Parity ritual_get_20QModbusDevicePrivate8m_parity(
    QModbusDevicePrivate *self) {
  return self->m_parity;
}
#endif  // QT_CONFIG(modbus_serialport)

#if QT_CONFIG(modbus_serialport)
//  writes the data member QSerialPort::Parity QModbusDevicePrivate::m_parity
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusDevicePrivate8m_parity(
    QModbusDevicePrivate *self,
    QSerialPort::Parity value) {
  self->m_parity = value;
}
#endif  // QT_CONFIG(modbus_serialport)

#if QT_CONFIG(modbus_serialport)
//  reads the data member QSerialPort::StopBits
//      QModbusDevicePrivate::m_stopBits
extern "C" Q_DECL_EXPORT
QSerialPort::StopBits ritual_get_20QModbusDevicePrivate10m_stopBits(
    QModbusDevicePrivate *self) {
  return self->m_stopBits;
}
#endif  // QT_CONFIG(modbus_serialport)

#if QT_CONFIG(modbus_serialport)
//  writes the data member QSerialPort::StopBits
//      QModbusDevicePrivate::m_stopBits
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusDevicePrivate10m_stopBits(
    QModbusDevicePrivate *self,
    QSerialPort::StopBits value) {
  self->m_stopBits = value;
}
#endif  // QT_CONFIG(modbus_serialport)

#if QT_CONFIG(modbus_serialport)
//  reads the data member QSerialPort::BaudRate
//      QModbusDevicePrivate::m_baudRate
extern "C" Q_DECL_EXPORT
QSerialPort::BaudRate ritual_get_20QModbusDevicePrivate10m_baudRate(
    QModbusDevicePrivate *self) {
  return self->m_baudRate;
}
#endif  // QT_CONFIG(modbus_serialport)

#if QT_CONFIG(modbus_serialport)
//  writes the data member QSerialPort::BaudRate
//      QModbusDevicePrivate::m_baudRate
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusDevicePrivate10m_baudRate(
    QModbusDevicePrivate *self,
    QSerialPort::BaudRate value) {
  self->m_baudRate = value;
}
#endif  // QT_CONFIG(modbus_serialport)

#if QT_CONFIG(modbus_serialport)
//  reads the data member int
//      QModbusDevicePrivate::m_interFrameDelayMilliseconds
extern "C" Q_DECL_EXPORT
int ritual_get_20QModbusDevicePrivate29m_interFrameDelayMilliseconds(
    QModbusDevicePrivate *self) {
  return self->m_interFrameDelayMilliseconds;
}
#endif  // QT_CONFIG(modbus_serialport)

#if QT_CONFIG(modbus_serialport)
//  writes the data member int
//      QModbusDevicePrivate::m_interFrameDelayMilliseconds
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusDevicePrivate29m_interFrameDelayMilliseconds(
    QModbusDevicePrivate *self,
    int value) {
  self->m_interFrameDelayMilliseconds = value;
}
#endif  // QT_CONFIG(modbus_serialport)

//  reads the data member int QModbusDevicePrivate::m_networkPort
extern "C" Q_DECL_EXPORT
int ritual_get_20QModbusDevicePrivate13m_networkPort(
    QModbusDevicePrivate *self) {
  return self->m_networkPort;
}

//  writes the data member int QModbusDevicePrivate::m_networkPort
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusDevicePrivate13m_networkPort(
    QModbusDevicePrivate *self,
    int value) {
  self->m_networkPort = value;
}

//  reads the data member QString QModbusDevicePrivate::m_networkAddress
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QModbusDevicePrivate16m_networkAddress(
    QModbusDevicePrivate *self) {
  return new QString(self->m_networkAddress);
}

//  writes the data member QString QModbusDevicePrivate::m_networkAddress
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusDevicePrivate16m_networkAddress(
    QModbusDevicePrivate *self,
    const QString *value) {
  self->m_networkAddress = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QModbusDevicePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QModbusDevicePrivate() {
  return new QMetaType(QMetaType::fromType<QModbusDevicePrivate>());
}
