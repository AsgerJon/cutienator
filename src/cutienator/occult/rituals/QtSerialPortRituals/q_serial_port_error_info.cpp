//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialPort/6.12.0/QtSerialPort/private/qserialport_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialPort/QtSerialPort>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialPort/private/qserialport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialPort/qserialport.h>
#include <QtSerialPort/qserialportinfo.h>
#include <QtSerialPort/private/qserialportinfo_p.h>
#include <QtSerialPort/private/qserialport_p.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtserialport/src/serialport/qserialport.cpp, line 18, as _ZN20QSerialPortErrorInfoC1EN11QSerialPort15SerialPortErrorERK7QString
inline QSerialPortErrorInfo::QSerialPortErrorInfo(QSerialPort::SerialPortError newErrorCode,
                                           const QString &newErrorString)
    : errorCode(newErrorCode)
    , errorString(newErrorString)
{
    if (errorString.isNull()) {
        switch (errorCode) {
        case QSerialPort::NoError:
            errorString = QSerialPort::tr("No error");
            break;
        case QSerialPort::OpenError:
            errorString = QSerialPort::tr("Device is already open");
            break;
        case QSerialPort::NotOpenError:
            errorString = QSerialPort::tr("Device is not open");
            break;
        case QSerialPort::TimeoutError:
            errorString = QSerialPort::tr("Operation timed out");
            break;
        case QSerialPort::ReadError:
            errorString = QSerialPort::tr("Error reading from device");
            break;
        case QSerialPort::WriteError:
            errorString = QSerialPort::tr("Error writing to device");
            break;
        case QSerialPort::ResourceError:
            errorString = QSerialPort::tr("Device disappeared from the system");
            break;
        default:
            // an empty string will be interpreted as "Unknown error"
            // from the QIODevice::errorString()
            break;
        }
    }
}
//  -----------------------------------------------------------------------

//  QSerialPortErrorInfo::QSerialPortErrorInfo(QSerialPort::SerialPortError
//      newErrorCode, const QString &newErrorString)
extern "C" Q_DECL_EXPORT
QSerialPortErrorInfo *ritual_ZN20QSerialPortErrorInfoC1EN11QSerialPort15SerialPortErrorERK7QString(
    QSerialPort::SerialPortError newErrorCode,
    const QString *newErrorString) {
  return new QSerialPortErrorInfo(newErrorCode, *newErrorString);
}

//  QSerialPortErrorInfo::~QSerialPortErrorInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSerialPortErrorInfoD1Ev(QSerialPortErrorInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSerialPortErrorInfo::QSerialPortErrorInfo(const QSerialPortErrorInfo
//      &other)
extern "C" Q_DECL_EXPORT
QSerialPortErrorInfo *ritual_ZN20QSerialPortErrorInfoC1ERKS_(
    const QSerialPortErrorInfo *other) {
  return new QSerialPortErrorInfo(*other);
}

//  reads the data member QSerialPort::SerialPortError
//      QSerialPortErrorInfo::errorCode
extern "C" Q_DECL_EXPORT
QSerialPort::SerialPortError ritual_get_20QSerialPortErrorInfo9errorCode(
    QSerialPortErrorInfo *self) {
  return self->errorCode;
}

//  writes the data member QSerialPort::SerialPortError
//      QSerialPortErrorInfo::errorCode
extern "C" Q_DECL_EXPORT
void ritual_set_20QSerialPortErrorInfo9errorCode(
    QSerialPortErrorInfo *self,
    QSerialPort::SerialPortError value) {
  self->errorCode = value;
}

//  reads the data member QString QSerialPortErrorInfo::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QSerialPortErrorInfo11errorString(
    QSerialPortErrorInfo *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QSerialPortErrorInfo::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_20QSerialPortErrorInfo11errorString(
    QSerialPortErrorInfo *self,
    const QString *value) {
  self->errorString = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSerialPortErrorInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSerialPortErrorInfo() {
  return new QMetaType(QMetaType::fromType<QSerialPortErrorInfo>());
}
