//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialPort/6.12.0/QtSerialPort/private/qserialport_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the lines pulling in the headers of Unix,
//  copied from Qt's 'qserialport_unix.cpp', and the code taken from that
//  file stand under the condition its rituals stand under,
//  '(!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))', as Qt builds that
//  file on Unix alone. Edited by hand on 2026-11-27: code taken from Qt's
//  source no longer stands under defined(Q_OS_LINUX), which Qt does not
//  write there. Edited by hand on 2026-11-30: where termios has no CMSPAR,
//  as on macOS, Qt's writePerChar, evenParity, getTermios, setTermios and
//  getSystemError are taken from qserialport_unix.cpp, as writeToPort calls
//  the first there. Kept as it is when the generator runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialPort/qserialport.h>
#include <QtSerialPort/QtSerialPort>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialPort/private/qserialport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialPort/qserialport.h>
#include <QtSerialPort/qserialportinfo.h>
#include <QtSerialPort/private/qserialportinfo_p.h>
#include <QtSerialPort/private/qserialport_p.h>
#include <QtCore/qdebug.h>
#include <QtSerialPort/private/qserialport_p.h>
#include <QtSerialPort/private/qserialportinfo_p.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qmap.h>
#include <QtCore/qsocketnotifier.h>
#include <QtCore/qstandardpaths.h>
#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
#include <QtCore/private/qcore_unix_p.h>
#include <errno.h>
#include <fcntl.h>
#include <sys/ioctl.h>
#include <sys/time.h>
#include <unistd.h>
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
#ifdef Q_OS_MACOS
#if defined(MAC_OS_X_VERSION_10_4) && (MAC_OS_X_VERSION_MIN_REQUIRED >= MAC_OS_X_VERSION_10_4)
#include <IOKit/serial/ioss.h>
#endif
#endif
#ifdef Q_OS_LINUX
# ifdef Q_OS_ANDROID
#  include <android/api-level.h>
# else
# endif
#endif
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

//  from ../qtserialport/src/serialport/qserialport_unix.cpp, line 1088, as _ZN18QSerialPortPrivate12readFromPortEPcx
#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
inline qint64 QSerialPortPrivate::readFromPort(char *data, qint64 maxSize)
{
    return qt_safe_read(descriptor, data, maxSize);
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

//  from ../qtserialport/src/serialport/qserialport.cpp, line 54, as _ZN18QSerialPortPrivateC1Ev
inline QSerialPortPrivate::QSerialPortPrivate()
#if defined(Q_OS_WIN32)
    : readChunkBuffer(QSERIALPORT_BUFFERSIZE, 0)
#endif
{
    writeBufferChunkSize = QSERIALPORT_BUFFERSIZE;
    readBufferChunkSize = QSERIALPORT_BUFFERSIZE;
}

//  from ../qtserialport/src/serialport/qserialport.cpp, line 63, as _ZN18QSerialPortPrivate8setErrorERK20QSerialPortErrorInfo
inline void QSerialPortPrivate::setError(const QSerialPortErrorInfo &errorInfo)
{
    Q_Q(QSerialPort);

    q->setErrorString(errorInfo.errorString);
    error.setValue(errorInfo.errorCode);
    error.notify();
    emit q->errorOccurred(error);
}

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  from ../qtserialport/src/serialport/qserialport_unix.cpp, line 1020, as _ZNK18QSerialPortPrivate25isReadNotificationEnabledEv
inline bool QSerialPortPrivate::isReadNotificationEnabled() const
{
    return readNotifier && readNotifier->isEnabled();
}

//  from ../qtserialport/src/serialport/qserialport_unix.cpp, line 1037, as _ZNK18QSerialPortPrivate26isWriteNotificationEnabledEv
inline bool QSerialPortPrivate::isWriteNotificationEnabled() const
{
    return writeNotifier && writeNotifier->isEnabled();
}

//  from ../qtserialport/src/serialport/qserialport_unix.cpp, line 1093, as _ZN18QSerialPortPrivate11writeToPortEPKcx
inline qint64 QSerialPortPrivate::writeToPort(const char *data, qint64 maxSize)
{
    qint64 bytesWritten = 0;
#if defined(CMSPAR)
    bytesWritten = qt_safe_write(descriptor, data, maxSize);
#else
    if (parity != QSerialPort::MarkParity
            && parity != QSerialPort::SpaceParity) {
        bytesWritten = qt_safe_write(descriptor, data, maxSize);
    } else {// Perform parity emulation.
        bytesWritten = writePerChar(data, maxSize);
    }
#endif

    return bytesWritten;
}

//  from ../qtserialport/src/serialport/qserialport_unix.cpp, line 876, as _ZN18QSerialPortPrivate15handleExceptionEv
inline void QSerialPortPrivate::handleException()
{
    gotException = true;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX)) && !defined(CMSPAR)
//  Taken by hand on 2026-11-30: where termios has no CMSPAR, as on
//  macOS, writeToPort emulates mark and space parity by
//  writePerChar, which Qt writes under the same condition, and it
//  calls these; Qt's library there exports none of them.
//  from ../qtserialport/src/serialport/qserialport_unix.cpp, line 937, taken by hand
inline bool QSerialPortPrivate::setTermios(const termios *tio)
{
    if (::tcsetattr(descriptor, TCSANOW, tio) == -1) {
        setError(getSystemError());
        return false;
    }
    return true;
}

//  from ../qtserialport/src/serialport/qserialport_unix.cpp, line 946, taken by hand
inline bool QSerialPortPrivate::getTermios(termios *tio)
{
    ::memset(tio, 0, sizeof(termios));
    if (::tcgetattr(descriptor, tio) == -1) {
        setError(getSystemError());
        return false;
    }
    return true;
}

//  from ../qtserialport/src/serialport/qserialport_unix.cpp, line 956, taken by hand
inline QSerialPortErrorInfo QSerialPortPrivate::getSystemError(int systemErrorCode) const
{
    if (systemErrorCode == -1)
        systemErrorCode = errno;

    QSerialPortErrorInfo error;
    error.errorString = qt_error_string(systemErrorCode);

    switch (systemErrorCode) {
    case ENODEV:
        error.errorCode = QSerialPort::DeviceNotFoundError;
        break;
#ifdef ENOENT
    case ENOENT:
        error.errorCode = QSerialPort::DeviceNotFoundError;
        break;
#endif
    case EACCES:
        error.errorCode = QSerialPort::PermissionError;
        break;
    case EBUSY:
        error.errorCode = QSerialPort::PermissionError;
        break;
    case EAGAIN:
        error.errorCode = QSerialPort::ResourceError;
        break;
    case EIO:
        error.errorCode = QSerialPort::ResourceError;
        break;
    case EBADF:
        error.errorCode = QSerialPort::ResourceError;
        break;
#ifdef Q_OS_MACOS
    case ENXIO:
        error.errorCode = QSerialPort::ResourceError;
        break;
#endif
#ifdef EINVAL
    case EINVAL:
        error.errorCode = QSerialPort::UnsupportedOperationError;
        break;
#endif
#ifdef ENOIOCTLCMD
    case ENOIOCTLCMD:
        error.errorCode = QSerialPort::UnsupportedOperationError;
        break;
#endif
#ifdef ENOTTY
    case ENOTTY:
        error.errorCode = QSerialPort::UnsupportedOperationError;
        break;
#endif
#ifdef EPERM
    case EPERM:
        error.errorCode = QSerialPort::PermissionError;
        break;
#endif
    default:
        error.errorCode = QSerialPort::UnknownError;
        break;
    }
    return error;
}

//  from ../qtserialport/src/serialport/qserialport_unix.cpp, line 1112, taken by hand
static inline bool evenParity(quint8 c)
{
    c ^= c >> 4;        //(c7 ^ c3)(c6 ^ c2)(c5 ^ c1)(c4 ^ c0)
    c ^= c >> 2;        //[(c7 ^ c3)(c5 ^ c1)][(c6 ^ c2)(c4 ^ c0)]
    c ^= c >> 1;
    return c & 1;       //(c7 ^ c3)(c5 ^ c1)(c6 ^ c2)(c4 ^ c0)
}

//  from ../qtserialport/src/serialport/qserialport_unix.cpp, line 1120, taken by hand
inline qint64 QSerialPortPrivate::writePerChar(const char *data, qint64 maxSize)
{
    termios tio;
    if (!getTermios(&tio))
        return -1;

    qint64 ret = 0;
    quint8 const charMask = (0xFF >> (8 - dataBits));

    while (ret < maxSize) {

        bool par = evenParity(*data & charMask);
        // False if need EVEN, true if need ODD.
        par ^= parity == QSerialPort::MarkParity;
        if (par ^ (tio.c_cflag & PARODD)) { // Need switch parity mode?
            tio.c_cflag ^= PARODD;
            //force sending already buffered data, because setTermios(&tio); cleares buffers
            if (::tcdrain(descriptor) == -1) {
                setError(getSystemError());
                break;
            }
            //todo: add receiving buffered data!!!
            if (!setTermios(&tio))
                break;
        }

        int r = qt_safe_write(descriptor, data, 1);
        if (r < 0)
            return -1;
        if (r > 0) {
            data += r;
            ret += r;
        }
    }
    return ret;
}
#endif  // !defined(CMSPAR)
//  -----------------------------------------------------------------------

//  A QSerialPortPrivate that Python can take functions over in. Every QSerialPortPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSerialPortPrivateCall0)(const void *, char, int *);
typedef qint64 (*CuteQSerialPortPrivateCall1)(const void *, char *, qint64, int *);
typedef const QByteArray * (*CuteQSerialPortPrivateCall2)(const void *, qint64, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQSerialPortPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQSerialPortPrivate : public QSerialPortPrivate {
public:
  using QSerialPortPrivate::QSerialPortPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QIODevicePrivate13putCharHelperEc")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QIODevicePrivate4peekEPcx")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QIODevicePrivate4peekEx")) {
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

  //  bool QIODevicePrivate::putCharHelper(char c)
  bool putCharHelper(char c) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSerialPortPrivateCall0 call = reinterpret_cast<CuteQSerialPortPrivateCall0>(taken[0]);
      bool given = call(this, c, &handled);
      if (handled) return given;
    }
    return QIODevicePrivate::putCharHelper(c);
  }

  //  qint64 QIODevicePrivate::peek(char *data, qint64 maxSize)
  qint64 peek(char *data, qint64 maxSize) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSerialPortPrivateCall1 call = reinterpret_cast<CuteQSerialPortPrivateCall1>(taken[1]);
      qint64 given = call(this, data, maxSize, &handled);
      if (handled) return given;
    }
    return QIODevicePrivate::peek(data, maxSize);
  }

  //  QByteArray QIODevicePrivate::peek(qint64 maxSize)
  QByteArray peek(qint64 maxSize) override {
    if (taken[2]) {
      int handled = 0;
      CuteQSerialPortPrivateCall2 call = reinterpret_cast<CuteQSerialPortPrivateCall2>(taken[2]);
      const QByteArray * given = call(this, maxSize, &handled);
      if (handled && given) return *given;
    }
    return QIODevicePrivate::peek(maxSize);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSerialPortPrivateCall3 call = reinterpret_cast<CuteQSerialPortPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QSerialPort *QSerialPortPrivate::q_func()
extern "C" Q_DECL_EXPORT
QSerialPort *ritual_ZN18QSerialPortPrivate6q_funcEv(
    QSerialPortPrivate *self) {
  return self->q_func();
}

//  const QSerialPort *QSerialPortPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSerialPort *ritual_ZNK18QSerialPortPrivate6q_funcEv(
    const QSerialPortPrivate *self) {
  return self->q_func();
}

//  QSerialPortPrivate::QSerialPortPrivate()
extern "C" Q_DECL_EXPORT
QSerialPortPrivate *ritual_ZN18QSerialPortPrivateC1Ev() {
  return new CuteQSerialPortPrivate();
}

//  void QSerialPortPrivate::setError(const QSerialPortErrorInfo &errorInfo)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSerialPortPrivate8setErrorERK20QSerialPortErrorInfo(
    QSerialPortPrivate *self,
    const QSerialPortErrorInfo *errorInfo) {
  self->setError(*errorInfo);
}

//  void QSerialPortPrivate::setBindableError(QSerialPort::SerialPortError
//      error)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSerialPortPrivate16setBindableErrorEN11QSerialPort15SerialPortErrorE(
    QSerialPortPrivate *self,
    QSerialPort::SerialPortError error) {
  self->setBindableError(error);
}

//  bool QSerialPortPrivate::setBindableDataBits(QSerialPort::DataBits
//      dataBits)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QSerialPortPrivate19setBindableDataBitsEN11QSerialPort8DataBitsE(
    QSerialPortPrivate *self,
    QSerialPort::DataBits dataBits) {
  return self->setBindableDataBits(dataBits);
}

//  bool QSerialPortPrivate::setBindableParity(QSerialPort::Parity parity)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QSerialPortPrivate17setBindableParityEN11QSerialPort6ParityE(
    QSerialPortPrivate *self,
    QSerialPort::Parity parity) {
  return self->setBindableParity(parity);
}

//  bool QSerialPortPrivate::setBindableStopBits(QSerialPort::StopBits
//      stopBits)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QSerialPortPrivate19setBindableStopBitsEN11QSerialPort8StopBitsE(
    QSerialPortPrivate *self,
    QSerialPort::StopBits stopBits) {
  return self->setBindableStopBits(stopBits);
}

//  bool QSerialPortPrivate::setBindableFlowControl(QSerialPort::FlowControl
//      flowControl)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QSerialPortPrivate22setBindableFlowControlEN11QSerialPort11FlowControlE(
    QSerialPortPrivate *self,
    QSerialPort::FlowControl flowControl) {
  return self->setBindableFlowControl(flowControl);
}

//  bool QSerialPortPrivate::setBindableBreakEnabled(bool isBreakEnabled)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QSerialPortPrivate23setBindableBreakEnabledEb(
    QSerialPortPrivate *self,
    bool isBreakEnabled) {
  return self->setBindableBreakEnabled(isBreakEnabled);
}

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  bool QSerialPortPrivate::isReadNotificationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QSerialPortPrivate25isReadNotificationEnabledEv(
    const QSerialPortPrivate *self) {
  return self->isReadNotificationEnabled();
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  bool QSerialPortPrivate::isWriteNotificationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QSerialPortPrivate26isWriteNotificationEnabledEv(
    const QSerialPortPrivate *self) {
  return self->isWriteNotificationEnabled();
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  qint64 QSerialPortPrivate::writeToPort(const char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN18QSerialPortPrivate11writeToPortEPKcx(
    QSerialPortPrivate *self,
    const char *data,
    qint64 maxSize) {
  return self->writeToPort(data, maxSize);
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  void QSerialPortPrivate::handleException()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSerialPortPrivate15handleExceptionEv(
    QSerialPortPrivate *self) {
  self->handleException();
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

//  a Python function taken by a CuteQSerialPortPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSerialPortPrivate(
    QSerialPortPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSerialPortPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member qint64 QSerialPortPrivate::readBufferMaxSize
extern "C" Q_DECL_EXPORT
qint64 ritual_get_18QSerialPortPrivate17readBufferMaxSize(
    QSerialPortPrivate *self) {
  return self->readBufferMaxSize;
}

//  writes the data member qint64 QSerialPortPrivate::readBufferMaxSize
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate17readBufferMaxSize(
    QSerialPortPrivate *self,
    qint64 value) {
  self->readBufferMaxSize = value;
}

//  reads the data member qint64 QSerialPortPrivate::writeBufferMaxSize
extern "C" Q_DECL_EXPORT
qint64 ritual_get_18QSerialPortPrivate18writeBufferMaxSize(
    QSerialPortPrivate *self) {
  return self->writeBufferMaxSize;
}

//  writes the data member qint64 QSerialPortPrivate::writeBufferMaxSize
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate18writeBufferMaxSize(
    QSerialPortPrivate *self,
    qint64 value) {
  self->writeBufferMaxSize = value;
}

//  reads the data member QString QSerialPortPrivate::systemLocation
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QSerialPortPrivate14systemLocation(
    QSerialPortPrivate *self) {
  return new QString(self->systemLocation);
}

//  writes the data member QString QSerialPortPrivate::systemLocation
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate14systemLocation(
    QSerialPortPrivate *self,
    const QString *value) {
  self->systemLocation = *value;
}

//  reads the data member qint32 QSerialPortPrivate::inputBaudRate
extern "C" Q_DECL_EXPORT
qint32 ritual_get_18QSerialPortPrivate13inputBaudRate(
    QSerialPortPrivate *self) {
  return self->inputBaudRate;
}

//  writes the data member qint32 QSerialPortPrivate::inputBaudRate
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate13inputBaudRate(
    QSerialPortPrivate *self,
    qint32 value) {
  self->inputBaudRate = value;
}

//  reads the data member qint32 QSerialPortPrivate::outputBaudRate
extern "C" Q_DECL_EXPORT
qint32 ritual_get_18QSerialPortPrivate14outputBaudRate(
    QSerialPortPrivate *self) {
  return self->outputBaudRate;
}

//  writes the data member qint32 QSerialPortPrivate::outputBaudRate
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate14outputBaudRate(
    QSerialPortPrivate *self,
    qint32 value) {
  self->outputBaudRate = value;
}

//  reads the data member bool QSerialPortPrivate::settingsRestoredOnClose
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSerialPortPrivate23settingsRestoredOnClose(
    QSerialPortPrivate *self) {
  return self->settingsRestoredOnClose;
}

//  writes the data member bool QSerialPortPrivate::settingsRestoredOnClose
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate23settingsRestoredOnClose(
    QSerialPortPrivate *self,
    bool value) {
  self->settingsRestoredOnClose = value;
}

//  reads the data member bool QSerialPortPrivate::emittedReadyRead
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSerialPortPrivate16emittedReadyRead(
    QSerialPortPrivate *self) {
  return self->emittedReadyRead;
}

//  writes the data member bool QSerialPortPrivate::emittedReadyRead
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate16emittedReadyRead(
    QSerialPortPrivate *self,
    bool value) {
  self->emittedReadyRead = value;
}

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  reads the data member int QSerialPortPrivate::descriptor
extern "C" Q_DECL_EXPORT
int ritual_get_18QSerialPortPrivate10descriptor(QSerialPortPrivate *self) {
  return self->descriptor;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  writes the data member int QSerialPortPrivate::descriptor
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate10descriptor(
    QSerialPortPrivate *self,
    int value) {
  self->descriptor = value;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  reads the data member QSocketNotifier * QSerialPortPrivate::readNotifier
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_18QSerialPortPrivate12readNotifier(
    QSerialPortPrivate *self) {
  return self->readNotifier;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  writes the data member QSocketNotifier * QSerialPortPrivate::readNotifier
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate12readNotifier(
    QSerialPortPrivate *self,
    QSocketNotifier *value) {
  self->readNotifier = value;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  reads the data member QSocketNotifier * QSerialPortPrivate::writeNotifier
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_18QSerialPortPrivate13writeNotifier(
    QSerialPortPrivate *self) {
  return self->writeNotifier;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  writes the data member QSocketNotifier *
//      QSerialPortPrivate::writeNotifier
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate13writeNotifier(
    QSerialPortPrivate *self,
    QSocketNotifier *value) {
  self->writeNotifier = value;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  reads the data member QSocketNotifier *
//      QSerialPortPrivate::exceptionNotifier
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_18QSerialPortPrivate17exceptionNotifier(
    QSerialPortPrivate *self) {
  return self->exceptionNotifier;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  writes the data member QSocketNotifier *
//      QSerialPortPrivate::exceptionNotifier
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate17exceptionNotifier(
    QSerialPortPrivate *self,
    QSocketNotifier *value) {
  self->exceptionNotifier = value;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  reads the data member bool QSerialPortPrivate::readPortNotifierCalled
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSerialPortPrivate22readPortNotifierCalled(
    QSerialPortPrivate *self) {
  return self->readPortNotifierCalled;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  writes the data member bool QSerialPortPrivate::readPortNotifierCalled
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate22readPortNotifierCalled(
    QSerialPortPrivate *self,
    bool value) {
  self->readPortNotifierCalled = value;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  reads the data member bool QSerialPortPrivate::readPortNotifierState
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSerialPortPrivate21readPortNotifierState(
    QSerialPortPrivate *self) {
  return self->readPortNotifierState;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  writes the data member bool QSerialPortPrivate::readPortNotifierState
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate21readPortNotifierState(
    QSerialPortPrivate *self,
    bool value) {
  self->readPortNotifierState = value;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  reads the data member bool QSerialPortPrivate::readPortNotifierStateSet
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSerialPortPrivate24readPortNotifierStateSet(
    QSerialPortPrivate *self) {
  return self->readPortNotifierStateSet;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  writes the data member bool QSerialPortPrivate::readPortNotifierStateSet
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate24readPortNotifierStateSet(
    QSerialPortPrivate *self,
    bool value) {
  self->readPortNotifierStateSet = value;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  reads the data member bool QSerialPortPrivate::emittedBytesWritten
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSerialPortPrivate19emittedBytesWritten(
    QSerialPortPrivate *self) {
  return self->emittedBytesWritten;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  writes the data member bool QSerialPortPrivate::emittedBytesWritten
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate19emittedBytesWritten(
    QSerialPortPrivate *self,
    bool value) {
  self->emittedBytesWritten = value;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  reads the data member qint64 QSerialPortPrivate::pendingBytesWritten
extern "C" Q_DECL_EXPORT
qint64 ritual_get_18QSerialPortPrivate19pendingBytesWritten(
    QSerialPortPrivate *self) {
  return self->pendingBytesWritten;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  writes the data member qint64 QSerialPortPrivate::pendingBytesWritten
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate19pendingBytesWritten(
    QSerialPortPrivate *self,
    qint64 value) {
  self->pendingBytesWritten = value;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  reads the data member bool QSerialPortPrivate::writeSequenceStarted
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSerialPortPrivate20writeSequenceStarted(
    QSerialPortPrivate *self) {
  return self->writeSequenceStarted;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  writes the data member bool QSerialPortPrivate::writeSequenceStarted
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate20writeSequenceStarted(
    QSerialPortPrivate *self,
    bool value) {
  self->writeSequenceStarted = value;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  reads the data member bool QSerialPortPrivate::gotException
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSerialPortPrivate12gotException(
    QSerialPortPrivate *self) {
  return self->gotException;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  writes the data member bool QSerialPortPrivate::gotException
extern "C" Q_DECL_EXPORT
void ritual_set_18QSerialPortPrivate12gotException(
    QSerialPortPrivate *self,
    bool value) {
  self->gotException = value;
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  size_t QSerialPortPrivate::_qt_property_error_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN18QSerialPortPrivate25_qt_property_error_offsetEv() {
  return QSerialPortPrivate::_qt_property_error_offset();
}

//  size_t QSerialPortPrivate::_qt_property_dataBits_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN18QSerialPortPrivate28_qt_property_dataBits_offsetEv() {
  return QSerialPortPrivate::_qt_property_dataBits_offset();
}

//  size_t QSerialPortPrivate::_qt_property_parity_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN18QSerialPortPrivate26_qt_property_parity_offsetEv() {
  return QSerialPortPrivate::_qt_property_parity_offset();
}

//  size_t QSerialPortPrivate::_qt_property_stopBits_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN18QSerialPortPrivate28_qt_property_stopBits_offsetEv() {
  return QSerialPortPrivate::_qt_property_stopBits_offset();
}

//  size_t QSerialPortPrivate::_qt_property_flowControl_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN18QSerialPortPrivate31_qt_property_flowControl_offsetEv() {
  return QSerialPortPrivate::_qt_property_flowControl_offset();
}

//  size_t QSerialPortPrivate::_qt_property_isBreakEnabled_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN18QSerialPortPrivate34_qt_property_isBreakEnabled_offsetEv() {
  return QSerialPortPrivate::_qt_property_isBreakEnabled_offset();
}

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source by hand, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/serialport/qserialport_unix.cpp, lines 1159 to 1315, taken by
//  hand: the map is built from the system's constants once, as Qt builds
//  its own; this one is a second one, holding the same values.
typedef QMap<qint32, qint32> BaudRateMap;

// The OS specific defines can be found in termios.h

static const BaudRateMap createStandardBaudRateMap()
{
    BaudRateMap baudRateMap;

#ifdef B50
    baudRateMap.insert(50, B50);
#endif

#ifdef B75
    baudRateMap.insert(75, B75);
#endif

#ifdef B110
    baudRateMap.insert(110, B110);
#endif

#ifdef B134
    baudRateMap.insert(134, B134);
#endif

#ifdef B150
    baudRateMap.insert(150, B150);
#endif

#ifdef B200
    baudRateMap.insert(200, B200);
#endif

#ifdef B300
    baudRateMap.insert(300, B300);
#endif

#ifdef B600
    baudRateMap.insert(600, B600);
#endif

#ifdef B1200
    baudRateMap.insert(1200, B1200);
#endif

#ifdef B1800
    baudRateMap.insert(1800, B1800);
#endif

#ifdef B2400
    baudRateMap.insert(2400, B2400);
#endif

#ifdef B4800
    baudRateMap.insert(4800, B4800);
#endif

#ifdef B7200
    baudRateMap.insert(7200, B7200);
#endif

#ifdef B9600
    baudRateMap.insert(9600, B9600);
#endif

#ifdef B14400
    baudRateMap.insert(14400, B14400);
#endif

#ifdef B19200
    baudRateMap.insert(19200, B19200);
#endif

#ifdef B28800
    baudRateMap.insert(28800, B28800);
#endif

#ifdef B38400
    baudRateMap.insert(38400, B38400);
#endif

#ifdef B57600
    baudRateMap.insert(57600, B57600);
#endif

#ifdef B76800
    baudRateMap.insert(76800, B76800);
#endif

#ifdef B115200
    baudRateMap.insert(115200, B115200);
#endif

#ifdef B230400
    baudRateMap.insert(230400, B230400);
#endif

#ifdef B460800
    baudRateMap.insert(460800, B460800);
#endif

#ifdef B500000
    baudRateMap.insert(500000, B500000);
#endif

#ifdef B576000
    baudRateMap.insert(576000, B576000);
#endif

#ifdef B921600
    baudRateMap.insert(921600, B921600);
#endif

#ifdef B1000000
    baudRateMap.insert(1000000, B1000000);
#endif

#ifdef B1152000
    baudRateMap.insert(1152000, B1152000);
#endif

#ifdef B1500000
    baudRateMap.insert(1500000, B1500000);
#endif

#ifdef B2000000
    baudRateMap.insert(2000000, B2000000);
#endif

#ifdef B2500000
    baudRateMap.insert(2500000, B2500000);
#endif

#ifdef B3000000
    baudRateMap.insert(3000000, B3000000);
#endif

#ifdef B3500000
    baudRateMap.insert(3500000, B3500000);
#endif

#ifdef B4000000
    baudRateMap.insert(4000000, B4000000);
#endif

    return baudRateMap;
}

static const BaudRateMap& standardBaudRateMap()
{
    static const BaudRateMap baudRateMap = createStandardBaudRateMap();
    return baudRateMap;
}

inline qint32 QSerialPortPrivate::settingFromBaudRate(qint32 baudRate)
{
    return standardBaudRateMap().value(baudRate);
}

//  -----------------------------------------------------------------------

//  qint32 QSerialPortPrivate::settingFromBaudRate(qint32 baudRate)
extern "C" Q_DECL_EXPORT
qint32 ritual_ZN18QSerialPortPrivate19settingFromBaudRateEi(
    qint32 baudRate) {
  return QSerialPortPrivate::settingFromBaudRate(baudRate);
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))
//  qint64 QSerialPortPrivate::readFromPort(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN18QSerialPortPrivate12readFromPortEPcx(
    QSerialPortPrivate *self,
    char *data,
    qint64 maxSize) {
  return self->readFromPort(data, maxSize);
}
#endif  // (!(defined(Q_OS_WIN32))) && (defined(Q_OS_UNIX))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSerialPortPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSerialPortPrivate() {
  return new QMetaType(QMetaType::fromType<QSerialPortPrivate>());
}
