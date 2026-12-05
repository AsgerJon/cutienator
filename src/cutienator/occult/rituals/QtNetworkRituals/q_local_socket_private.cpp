//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qlocalsocket_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the lines pulling in Unix's headers
//  'qnet_unix_p.h', 'sys/socket.h', 'sys/un.h' and 'unistd.h' stand
//  under 'defined(Q_OS_UNIX)', and the code taken from Qt's
//  'qlocalsocket_unix.cpp' under the condition that Qt's header and
//  the rituals have for those functions, for Windows has none of the
//  headers and Qt's header declares the functions only off Windows.
//  Kept as it is when the generator runs again.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/qlocalsocket.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qlocalsocket_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qlocalsocket.h>
#include <QtNetwork/private/qlocalsocket_p.h>
#if defined(Q_OS_UNIX)
#include <QtNetwork/private/qnet_unix_p.h>
#endif  // defined(Q_OS_UNIX)
#include <sys/types.h>
#if defined(Q_OS_UNIX)
#include <sys/socket.h>
#include <sys/un.h>
#include <unistd.h>
#endif  // defined(Q_OS_UNIX)
#include <fcntl.h>
#include <errno.h>
#include <QtCore/qdir.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qdebug.h>
#include <QtCore/qstringconverter.h>
#ifdef Q_OS_VXWORKS
#  include <selectLib.h>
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

//  from src/network/socket/qlocalsocket_unix.cpp, line 394, as _ZN19QLocalSocketPrivate13parseSockaddrERK11sockaddr_unjR7QStringS4_Rb
#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
inline bool QLocalSocketPrivate::parseSockaddr(const struct ::sockaddr_un &addr,
                                        uint len,
                                        QString &fullServerName,
                                        QString &serverName,
                                        bool &abstractNamespace)
{
    if (len <= offsetof(::sockaddr_un, sun_path))
        return false;
    len -= offsetof(::sockaddr_un, sun_path);
    // check for abstract socket address
    abstractNamespace = PlatformSupportsAbstractNamespace
                                 && (addr.sun_family == PF_UNIX && addr.sun_path[0] == 0);
    QStringDecoder toUtf16(QStringDecoder::System, QStringDecoder::Flag::Stateless);
    // An abstract socket address can be arbitrary binary. To properly handle such a case,
    // we'd have to add new access functions for this very specific case. Instead, we just
    // attempt to decode it according to OS text encoding. If it fails we ignore the result.
    QByteArrayView textData(addr.sun_path + (abstractNamespace ? 1 : 0),
                            len - (abstractNamespace ? 1 : 0));
    QString name = toUtf16(textData);
    if (!name.isEmpty() && !toUtf16.hasError()) {
        //conversion encodes the trailing zeros. So, in case of non-abstract namespace we
        //chop them off as \0 character is not allowed in filenames
        if (!abstractNamespace && (name.at(name.size() - 1) == QChar::fromLatin1('\0'))) {
            int truncPos = name.size() - 1;
            while (truncPos > 0 && name.at(truncPos - 1) == QChar::fromLatin1('\0'))
                truncPos--;
            name.truncate(truncPos);
        }
        fullServerName = name;
        serverName = abstractNamespace
                     ? name
                     : fullServerName.mid(fullServerName.lastIndexOf(u'/') + 1);
        if (serverName.isEmpty())
            serverName = fullServerName;
    }
    return true;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

//  from src/network/socket/qlocalsocket_unix.cpp, line 432, as _ZN19QLocalSocketPrivate25_q_abortConnectionAttemptEv
#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
inline void QLocalSocketPrivate::_q_abortConnectionAttempt()
{
    Q_Q(QLocalSocket);
    q->close();
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

//  from src/network/socket/qlocalsocket_unix.cpp, line 438, as _ZN19QLocalSocketPrivate20cancelDelayedConnectEv
#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
inline void QLocalSocketPrivate::cancelDelayedConnect()
{
    if (delayConnect) {
        delayConnect->setEnabled(false);
        delete delayConnect;
        delayConnect = nullptr;
        connectTimer->stop();
        delete connectTimer;
        connectTimer = nullptr;
    }
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

//  from src/network/socket/qlocalsocket_unix.cpp, line 374, as _ZN19QLocalSocketPrivate14describeSocketEx
#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
inline void QLocalSocketPrivate::describeSocket(qintptr socketDescriptor)
{
    bool abstractAddress = false;

    struct ::sockaddr_un addr;
    QT_SOCKLEN_T len = sizeof(addr);
    memset(&addr, 0, sizeof(addr));
    const int getpeernameStatus = ::getpeername(socketDescriptor, (sockaddr *)&addr, &len);
    if (getpeernameStatus != 0 || len == offsetof(sockaddr_un, sun_path)) {
        // this is the case when we call it from QLocalServer, then there is no peername
        len = sizeof(addr);
        if (::getsockname(socketDescriptor, (sockaddr *)&addr, &len) != 0)
            return;
    }
    if (parseSockaddr(addr, static_cast<uint>(len), fullServerName, serverName, abstractAddress)) {
        QLocalSocket::SocketOptions options = socketOptions.value();
        socketOptions = options.setFlag(QLocalSocket::AbstractNamespaceOption, abstractAddress);
    }
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  -----------------------------------------------------------------------

//  A QLocalSocketPrivate that Python can take functions over in. Every QLocalSocketPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQLocalSocketPrivateCall0)(const void *, char, int *);
typedef qint64 (*CuteQLocalSocketPrivateCall1)(const void *, char *, qint64, int *);
typedef const QByteArray * (*CuteQLocalSocketPrivateCall2)(const void *, qint64, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQLocalSocketPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQLocalSocketPrivate : public QLocalSocketPrivate {
public:
  using QLocalSocketPrivate::QLocalSocketPrivate;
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
      CuteQLocalSocketPrivateCall0 call = reinterpret_cast<CuteQLocalSocketPrivateCall0>(taken[0]);
      bool given = call(this, c, &handled);
      if (handled) return given;
    }
    return QIODevicePrivate::putCharHelper(c);
  }

  //  qint64 QIODevicePrivate::peek(char *data, qint64 maxSize)
  qint64 peek(char *data, qint64 maxSize) override {
    if (taken[1]) {
      int handled = 0;
      CuteQLocalSocketPrivateCall1 call = reinterpret_cast<CuteQLocalSocketPrivateCall1>(taken[1]);
      qint64 given = call(this, data, maxSize, &handled);
      if (handled) return given;
    }
    return QIODevicePrivate::peek(data, maxSize);
  }

  //  QByteArray QIODevicePrivate::peek(qint64 maxSize)
  QByteArray peek(qint64 maxSize) override {
    if (taken[2]) {
      int handled = 0;
      CuteQLocalSocketPrivateCall2 call = reinterpret_cast<CuteQLocalSocketPrivateCall2>(taken[2]);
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
      CuteQLocalSocketPrivateCall3 call = reinterpret_cast<CuteQLocalSocketPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QLocalSocket *QLocalSocketPrivate::q_func()
extern "C" Q_DECL_EXPORT
QLocalSocket *ritual_ZN19QLocalSocketPrivate6q_funcEv(
    QLocalSocketPrivate *self) {
  return self->q_func();
}

//  const QLocalSocket *QLocalSocketPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QLocalSocket *ritual_ZNK19QLocalSocketPrivate6q_funcEv(
    const QLocalSocketPrivate *self) {
  return self->q_func();
}

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  void QLocalSocketPrivate::_q_abortConnectionAttempt()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLocalSocketPrivate25_q_abortConnectionAttemptEv(
    QLocalSocketPrivate *self) {
  self->_q_abortConnectionAttempt();
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  void QLocalSocketPrivate::cancelDelayedConnect()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLocalSocketPrivate20cancelDelayedConnectEv(
    QLocalSocketPrivate *self) {
  self->cancelDelayedConnect();
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  void QLocalSocketPrivate::describeSocket(qintptr socketDescriptor)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLocalSocketPrivate14describeSocketEx(
    QLocalSocketPrivate *self,
    qintptr socketDescriptor) {
  self->describeSocket(socketDescriptor);
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

//  a Python function taken by a CuteQLocalSocketPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLocalSocketPrivate(
    QLocalSocketPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLocalSocketPrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(localserver)
#endif  // QT_CONFIG(localserver)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
#include <QtCore/qstring.h>

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  reads the data member QSocketNotifier * QLocalSocketPrivate::delayConnect
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_19QLocalSocketPrivate12delayConnect(
    QLocalSocketPrivate *self) {
  return self->delayConnect;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  writes the data member QSocketNotifier *
//      QLocalSocketPrivate::delayConnect
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalSocketPrivate12delayConnect(
    QLocalSocketPrivate *self,
    QSocketNotifier *value) {
  self->delayConnect = value;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  reads the data member QTimer * QLocalSocketPrivate::connectTimer
extern "C" Q_DECL_EXPORT
QTimer *ritual_get_19QLocalSocketPrivate12connectTimer(
    QLocalSocketPrivate *self) {
  return self->connectTimer;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  writes the data member QTimer * QLocalSocketPrivate::connectTimer
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalSocketPrivate12connectTimer(
    QLocalSocketPrivate *self,
    QTimer *value) {
  self->connectTimer = value;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  reads the data member QString QLocalSocketPrivate::connectingName
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QLocalSocketPrivate14connectingName(
    QLocalSocketPrivate *self) {
  return new QString(self->connectingName);
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  writes the data member QString QLocalSocketPrivate::connectingName
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalSocketPrivate14connectingName(
    QLocalSocketPrivate *self,
    const QString *value) {
  self->connectingName = *value;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  reads the data member int QLocalSocketPrivate::connectingSocket
extern "C" Q_DECL_EXPORT
int ritual_get_19QLocalSocketPrivate16connectingSocket(
    QLocalSocketPrivate *self) {
  return self->connectingSocket;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  writes the data member int QLocalSocketPrivate::connectingSocket
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalSocketPrivate16connectingSocket(
    QLocalSocketPrivate *self,
    int value) {
  self->connectingSocket = value;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  reads the data member QIODevice::OpenMode
//      QLocalSocketPrivate::connectingOpenMode
extern "C" Q_DECL_EXPORT
int ritual_get_19QLocalSocketPrivate18connectingOpenMode(
    QLocalSocketPrivate *self) {
  return static_cast<int>(self->connectingOpenMode.toInt());
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  writes the data member QIODevice::OpenMode
//      QLocalSocketPrivate::connectingOpenMode
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalSocketPrivate18connectingOpenMode(
    QLocalSocketPrivate *self,
    int value) {
  self->connectingOpenMode = QFlags<QIODeviceBase::OpenModeFlag>::fromInt(value);
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

//  reads the data member QLocalSocket::LocalSocketState
//      QLocalSocketPrivate::state
extern "C" Q_DECL_EXPORT
QLocalSocket::LocalSocketState ritual_get_19QLocalSocketPrivate5state(
    QLocalSocketPrivate *self) {
  return self->state;
}

//  writes the data member QLocalSocket::LocalSocketState
//      QLocalSocketPrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalSocketPrivate5state(
    QLocalSocketPrivate *self,
    QLocalSocket::LocalSocketState value) {
  self->state = value;
}

//  reads the data member QString QLocalSocketPrivate::serverName
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QLocalSocketPrivate10serverName(
    QLocalSocketPrivate *self) {
  return new QString(self->serverName);
}

//  writes the data member QString QLocalSocketPrivate::serverName
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalSocketPrivate10serverName(
    QLocalSocketPrivate *self,
    const QString *value) {
  self->serverName = *value;
}

//  reads the data member QString QLocalSocketPrivate::fullServerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QLocalSocketPrivate14fullServerName(
    QLocalSocketPrivate *self) {
  return new QString(self->fullServerName);
}

//  writes the data member QString QLocalSocketPrivate::fullServerName
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalSocketPrivate14fullServerName(
    QLocalSocketPrivate *self,
    const QString *value) {
  self->fullServerName = *value;
}

#endif  // QT_CONFIG(localserver)
#endif  // QT_CONFIG(localserver)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(localserver)
#if QT_CONFIG(localserver)

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/network/socket/qlocalsocket_unix.cpp, line 27, as local:qlocalsocket_unix.cpp:QT_CONNECT_TIMEOUT
#define QT_CONNECT_TIMEOUT 30000

//  from src/network/socket/qlocalsocket_unix.cpp, line 35, as local:qlocalsocket_unix.cpp:pathNameForConnection
namespace {
static QString pathNameForConnection(const QString &connectingName,
                                     QLocalSocket::SocketOptions options)
{
    if (options.testFlag(QLocalSocket::AbstractNamespaceOption)
        || connectingName.startsWith(u'/')) {
        return connectingName;
    }

    return QDir::tempPath() + u'/' + connectingName;
}
}  // namespace

//  from src/network/socket/qlocalsocket_unix.cpp, line 46, as local:qlocalsocket_unix.cpp:optionsForPlatform
namespace {
static QLocalSocket::SocketOptions optionsForPlatform(QLocalSocket::SocketOptions srcOptions)
{
    // For OS that does not support abstract namespace the AbstractNamespaceOption
    // option is cleared.
    if (!PlatformSupportsAbstractNamespace)
        return QLocalSocket::NoOptions;
    return srcOptions;
}
}  // namespace

//  -----------------------------------------------------------------------

//  size_t QLocalSocketPrivate::_qt_property_socketOptions_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN19QLocalSocketPrivate33_qt_property_socketOptions_offsetEv() {
  return QLocalSocketPrivate::_qt_property_socketOptions_offset();
}

#endif  // QT_CONFIG(localserver)
#endif  // QT_CONFIG(localserver)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(localserver)
#if QT_CONFIG(localserver)

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  bool QLocalSocketPrivate::parseSockaddr(const sockaddr_un &addr, uint
//      len, QString &fullServerName, QString &serverName, bool
//      &abstractNamespace)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QLocalSocketPrivate13parseSockaddrERK11sockaddr_unjR7QStringS4_Rb(
    const sockaddr_un *addr,
    uint len,
    QString *fullServerName,
    QString *serverName,
    bool *abstractNamespace) {
  return QLocalSocketPrivate::parseSockaddr(
      *addr,
      len,
      *fullServerName,
      *serverName,
      *abstractNamespace);
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#endif  // QT_CONFIG(localserver)
#endif  // QT_CONFIG(localserver)
