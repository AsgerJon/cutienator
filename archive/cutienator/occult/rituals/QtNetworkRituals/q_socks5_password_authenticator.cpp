//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qsocks5socketengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(socks5)
#if QT_CONFIG(socks5)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qsocks5socketengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qsocks5socketengine_p.h>
#include <QtNetwork/qtcpsocket.h>
#include <QtNetwork/qudpsocket.h>
#include <QtNetwork/qtcpserver.h>
#include <QtCore/qdebug.h>
#include <QtCore/qhash.h>
#include <QtCore/qqueue.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qmutex.h>
#include <QtCore/qthread.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qurl.h>
#include <QtNetwork/qauthenticator.h>
#include <QtCore/private/qiodevice_p.h>
#include <QtCore/private/qringbuffer_p.h>
#include <QtCore/qendian.h>
#include <QtNetwork/qnetworkinterface.h>
#include <QtCore/qbasictimer.h>
#include <QtCore/qpointer.h>
#include <memory>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/network/socket/qsocks5socketengine.cpp, line 68, as local:qsocks5socketengine.cpp:S5_PASSWORDAUTH_VERSION
#define S5_PASSWORDAUTH_VERSION 0x01

//  from src/network/socket/qsocks5socketengine.cpp, line 389, as _ZN20QSocks5AuthenticatorC2Ev
inline QSocks5Authenticator::QSocks5Authenticator()
{
}

//  from src/network/socket/qsocks5socketengine.cpp, line 439, as _ZN28QSocks5PasswordAuthenticator8methodIdEv
inline char QSocks5PasswordAuthenticator::methodId()
{
    return 0x02;
}

//  from src/network/socket/qsocks5socketengine.cpp, line 444, as _ZN28QSocks5PasswordAuthenticator17beginAuthenticateEP10QTcpSocketPb
inline bool QSocks5PasswordAuthenticator::beginAuthenticate(QTcpSocket *socket, bool *completed)
{
    *completed = false;
    QByteArray uname = userName.toLatin1();
    QByteArray passwd = password.toLatin1();
    QByteArray dataBuf(3 + uname.size() + passwd.size(), 0);
    char *buf = dataBuf.data();
    int pos = 0;
    buf[pos++] = S5_PASSWORDAUTH_VERSION;
    buf[pos++] = uname.size();
    memcpy(&buf[pos], uname.data(), uname.size());
    pos += uname.size();
    buf[pos++] = passwd.size();
    memcpy(&buf[pos], passwd.data(), passwd.size());
    return socket->write(dataBuf) == dataBuf.size();
}

//  from src/network/socket/qsocks5socketengine.cpp, line 479, as _ZN28QSocks5PasswordAuthenticator11errorStringEv
inline QString QSocks5PasswordAuthenticator::errorString()
{
    return "Socks5 user name or password incorrect"_L1;
}

//  from src/network/socket/qsocks5socketengine.cpp, line 393, as _ZN20QSocks5AuthenticatorD2Ev
inline QSocks5Authenticator::~QSocks5Authenticator()
{
}

//  from src/network/socket/qsocks5socketengine.cpp, line 461, as _ZN28QSocks5PasswordAuthenticator20continueAuthenticateEP10QTcpSocketPb
inline bool QSocks5PasswordAuthenticator::continueAuthenticate(QTcpSocket *socket, bool *completed)
{
    *completed = false;

    if (socket->bytesAvailable() < 2)
        return true;

    QByteArray buf = socket->read(2);
    if (buf.at(0) == S5_PASSWORDAUTH_VERSION && buf.at(1) == 0x00) {
        *completed = true;
        return true;
    }

    // must disconnect
    socket->close();
    return false;
}

//  from src/network/socket/qsocks5socketengine.cpp, line 397, as _ZN20QSocks5Authenticator8methodIdEv
inline char QSocks5Authenticator::methodId()
{
    return 0x00;
}

//  from src/network/socket/qsocks5socketengine.cpp, line 402, as _ZN20QSocks5Authenticator17beginAuthenticateEP10QTcpSocketPb
inline bool QSocks5Authenticator::beginAuthenticate(QTcpSocket *socket, bool *completed)
{
    Q_UNUSED(socket);
    *completed = true;
    return true;
}

//  from src/network/socket/qsocks5socketengine.cpp, line 409, as _ZN20QSocks5Authenticator20continueAuthenticateEP10QTcpSocketPb
inline bool QSocks5Authenticator::continueAuthenticate(QTcpSocket *socket, bool *completed)
{
    Q_UNUSED(socket);
    *completed = true;
    return true;
}

//  from src/network/socket/qsocks5socketengine.cpp, line 433, as _ZN28QSocks5PasswordAuthenticatorC1ERK7QStringS2_
inline QSocks5PasswordAuthenticator::QSocks5PasswordAuthenticator(const QString &userName, const QString &password)
{
    this->userName = userName;
    this->password = password;
}
//  -----------------------------------------------------------------------

//  char QSocks5PasswordAuthenticator::methodId()
extern "C" Q_DECL_EXPORT
char ritual_ZN28QSocks5PasswordAuthenticator8methodIdEv(
    QSocks5PasswordAuthenticator *self) {
  return self->methodId();
}

//  bool QSocks5PasswordAuthenticator::beginAuthenticate(QTcpSocket *socket,
//      bool *completed)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QSocks5PasswordAuthenticator17beginAuthenticateEP10QTcpSocketPb(
    QSocks5PasswordAuthenticator *self,
    QTcpSocket *socket,
    bool *completed) {
  return self->beginAuthenticate(socket, completed);
}

//  bool QSocks5PasswordAuthenticator::continueAuthenticate(QTcpSocket
//      *socket, bool *completed)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QSocks5PasswordAuthenticator20continueAuthenticateEP10QTcpSocketPb(
    QSocks5PasswordAuthenticator *self,
    QTcpSocket *socket,
    bool *completed) {
  return self->continueAuthenticate(socket, completed);
}

//  QString QSocks5PasswordAuthenticator::errorString()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QSocks5PasswordAuthenticator11errorStringEv(
    QSocks5PasswordAuthenticator *self) {
  return new QString(self->errorString());
}

//  QSocks5PasswordAuthenticator::~QSocks5PasswordAuthenticator()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSocks5PasswordAuthenticatorD1Ev(
    QSocks5PasswordAuthenticator *self) {
  delete self;
}

//  char QSocks5PasswordAuthenticator::methodId()
extern "C" Q_DECL_EXPORT
char ritual_own_ZN28QSocks5PasswordAuthenticator8methodIdEv(
    QSocks5PasswordAuthenticator *self) {
  return self->QSocks5PasswordAuthenticator::methodId();
}

//  QString QSocks5PasswordAuthenticator::errorString()
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZN28QSocks5PasswordAuthenticator11errorStringEv(
    QSocks5PasswordAuthenticator *self) {
  return new QString(self->QSocks5PasswordAuthenticator::errorString());
}

#endif  // QT_CONFIG(socks5)
#endif  // QT_CONFIG(socks5)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(socks5)
#if QT_CONFIG(socks5)

//  reads the data member QString QSocks5PasswordAuthenticator::userName
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QSocks5PasswordAuthenticator8userName(
    QSocks5PasswordAuthenticator *self) {
  return new QString(self->userName);
}

//  writes the data member QString QSocks5PasswordAuthenticator::userName
extern "C" Q_DECL_EXPORT
void ritual_set_28QSocks5PasswordAuthenticator8userName(
    QSocks5PasswordAuthenticator *self,
    const QString *value) {
  self->userName = *value;
}

//  reads the data member QString QSocks5PasswordAuthenticator::password
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QSocks5PasswordAuthenticator8password(
    QSocks5PasswordAuthenticator *self) {
  return new QString(self->password);
}

//  writes the data member QString QSocks5PasswordAuthenticator::password
extern "C" Q_DECL_EXPORT
void ritual_set_28QSocks5PasswordAuthenticator8password(
    QSocks5PasswordAuthenticator *self,
    const QString *value) {
  self->password = *value;
}

#endif  // QT_CONFIG(socks5)
#endif  // QT_CONFIG(socks5)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(socks5)
#if QT_CONFIG(socks5)

//  the QMetaType of QSocks5PasswordAuthenticator, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSocks5PasswordAuthenticator() {
  return new QMetaType(QMetaType::fromType<QSocks5PasswordAuthenticator>());
}

#endif  // QT_CONFIG(socks5)
#endif  // QT_CONFIG(socks5)
