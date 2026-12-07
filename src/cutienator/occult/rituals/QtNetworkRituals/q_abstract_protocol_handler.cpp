//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qabstractprotocolhandler_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qabstractprotocolhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qabstractprotocolhandler_p.h>
#include <QtNetwork/private/qhttpnetworkconnectionchannel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/network/access/qabstractprotocolhandler.cpp, line 18, as _ZN24QAbstractProtocolHandlerD2Ev
inline QAbstractProtocolHandler::~QAbstractProtocolHandler()
{
}

//  from src/network/access/qabstractprotocolhandler.cpp, line 10, as _ZN24QAbstractProtocolHandlerC1EP29QHttpNetworkConnectionChannel
inline QAbstractProtocolHandler::QAbstractProtocolHandler(QHttpNetworkConnectionChannel *channel)
    : m_channel(channel), m_reply(nullptr), m_socket(m_channel->socket), m_connection(m_channel->connection)
{
    Q_ASSERT(m_channel);
    Q_ASSERT(m_socket);
    Q_ASSERT(m_connection);
}

//  from src/network/access/qabstractprotocolhandler.cpp, line 22, as _ZN24QAbstractProtocolHandler8setReplyEP17QHttpNetworkReply
inline void QAbstractProtocolHandler::setReply(QHttpNetworkReply *reply)
{
    m_reply = reply;
}
//  -----------------------------------------------------------------------

//  A QAbstractProtocolHandler that Python can take functions over in. Every QAbstractProtocolHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(http)
typedef void (*CuteQAbstractProtocolHandlerCall0)(const void *, int *);
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
typedef void (*CuteQAbstractProtocolHandlerCall1)(const void *, int *);
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
typedef bool (*CuteQAbstractProtocolHandlerCall2)(const void *, int *);
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
typedef bool (*CuteQAbstractProtocolHandlerCall3)(const void *, QHttpNetworkReply *, int *);
#endif  // QT_CONFIG(http)
class CuteQAbstractProtocolHandler : public QAbstractProtocolHandler {
public:
  using QAbstractProtocolHandler::QAbstractProtocolHandler;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(http)
    if (!std::strcmp(key, "_ZN24QAbstractProtocolHandler15_q_receiveReplyEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
    if (!std::strcmp(key, "_ZN24QAbstractProtocolHandler12_q_readyReadEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
    if (!std::strcmp(key, "_ZN24QAbstractProtocolHandler11sendRequestEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(http)
#if QT_CONFIG(http)
    if (!std::strcmp(key, "_ZN24QAbstractProtocolHandler14tryRemoveReplyEP17QHttpNetworkReply")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(http)
    return false;
  }

#if QT_CONFIG(http)
  //  void QAbstractProtocolHandler::_q_receiveReply()
  void _q_receiveReply() override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractProtocolHandlerCall0 call = reinterpret_cast<CuteQAbstractProtocolHandlerCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
  //  void QAbstractProtocolHandler::_q_readyRead()
  void _q_readyRead() override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstractProtocolHandlerCall1 call = reinterpret_cast<CuteQAbstractProtocolHandlerCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
  //  bool QAbstractProtocolHandler::sendRequest()
  bool sendRequest() override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstractProtocolHandlerCall2 call = reinterpret_cast<CuteQAbstractProtocolHandlerCall2>(taken[2]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }
#endif  // QT_CONFIG(http)

#if QT_CONFIG(http)
  //  bool QAbstractProtocolHandler::tryRemoveReply(QHttpNetworkReply
  //      *reply)
  bool tryRemoveReply(QHttpNetworkReply *reply) override {
    if (taken[3]) {
      int handled = 0;
      CuteQAbstractProtocolHandlerCall3 call = reinterpret_cast<CuteQAbstractProtocolHandlerCall3>(taken[3]);
      bool given = call(this, reply, &handled);
      if (handled) return given;
    }
    return QAbstractProtocolHandler::tryRemoveReply(reply);
  }
#endif  // QT_CONFIG(http)
};

//  QAbstractProtocolHandler::QAbstractProtocolHandler(QHttpNetworkConnection
//      Channel *channel)
extern "C" Q_DECL_EXPORT
QAbstractProtocolHandler *ritual_ZN24QAbstractProtocolHandlerC1EP29QHttpNetworkConnectionChannel(
    QHttpNetworkConnectionChannel *channel) {
  return new CuteQAbstractProtocolHandler(channel);
}

//  QAbstractProtocolHandler::~QAbstractProtocolHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractProtocolHandlerD1Ev(
    QAbstractProtocolHandler *self) {
  delete self;
}

//  void QAbstractProtocolHandler::_q_receiveReply()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractProtocolHandler15_q_receiveReplyEv(
    QAbstractProtocolHandler *self) {
  self->_q_receiveReply();
}

//  void QAbstractProtocolHandler::_q_readyRead()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractProtocolHandler12_q_readyReadEv(
    QAbstractProtocolHandler *self) {
  self->_q_readyRead();
}

//  bool QAbstractProtocolHandler::sendRequest()
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QAbstractProtocolHandler11sendRequestEv(
    QAbstractProtocolHandler *self) {
  return self->sendRequest();
}

//  bool QAbstractProtocolHandler::tryRemoveReply(QHttpNetworkReply *reply)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QAbstractProtocolHandler14tryRemoveReplyEP17QHttpNetworkReply(
    QAbstractProtocolHandler *self,
    QHttpNetworkReply *reply) {
  return self->tryRemoveReply(reply);
}

//  void QAbstractProtocolHandler::setReply(QHttpNetworkReply *reply)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractProtocolHandler8setReplyEP17QHttpNetworkReply(
    QAbstractProtocolHandler *self,
    QHttpNetworkReply *reply) {
  self->setReply(reply);
}

//  a Python function taken by a CuteQAbstractProtocolHandler, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractProtocolHandler(
    QAbstractProtocolHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractProtocolHandler *>(self)->take(key, call);
}

//  bool QAbstractProtocolHandler::tryRemoveReply(QHttpNetworkReply *reply)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN24QAbstractProtocolHandler14tryRemoveReplyEP17QHttpNetworkReply(
    QAbstractProtocolHandler *self,
    QHttpNetworkReply *reply) {
  return self->QAbstractProtocolHandler::tryRemoveReply(reply);
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)
#if QT_CONFIG(http)

//  reads the data member QHttpNetworkConnectionChannel *
//      QAbstractProtocolHandler::m_channel
extern "C" Q_DECL_EXPORT
QHttpNetworkConnectionChannel *ritual_get_24QAbstractProtocolHandler9m_channel(
    QAbstractProtocolHandler *self) {
  return self->m_channel;
}

//  writes the data member QHttpNetworkConnectionChannel *
//      QAbstractProtocolHandler::m_channel
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstractProtocolHandler9m_channel(
    QAbstractProtocolHandler *self,
    QHttpNetworkConnectionChannel *value) {
  self->m_channel = value;
}

//  reads the data member QHttpNetworkReply *
//      QAbstractProtocolHandler::m_reply
extern "C" Q_DECL_EXPORT
QHttpNetworkReply *ritual_get_24QAbstractProtocolHandler7m_reply(
    QAbstractProtocolHandler *self) {
  return self->m_reply;
}

//  writes the data member QHttpNetworkReply *
//      QAbstractProtocolHandler::m_reply
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstractProtocolHandler7m_reply(
    QAbstractProtocolHandler *self,
    QHttpNetworkReply *value) {
  self->m_reply = value;
}

//  reads the data member QIODevice * QAbstractProtocolHandler::m_socket
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_24QAbstractProtocolHandler8m_socket(
    QAbstractProtocolHandler *self) {
  return self->m_socket;
}

//  writes the data member QIODevice * QAbstractProtocolHandler::m_socket
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstractProtocolHandler8m_socket(
    QAbstractProtocolHandler *self,
    QIODevice *value) {
  self->m_socket = value;
}

//  reads the data member QHttpNetworkConnection *
//      QAbstractProtocolHandler::m_connection
extern "C" Q_DECL_EXPORT
QHttpNetworkConnection *ritual_get_24QAbstractProtocolHandler12m_connection(
    QAbstractProtocolHandler *self) {
  return self->m_connection;
}

//  writes the data member QHttpNetworkConnection *
//      QAbstractProtocolHandler::m_connection
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstractProtocolHandler12m_connection(
    QAbstractProtocolHandler *self,
    QHttpNetworkConnection *value) {
  self->m_connection = value;
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)
#if QT_CONFIG(http)

//  the QMetaType of QAbstractProtocolHandler, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractProtocolHandler() {
  return new QMetaType(QMetaType::fromType<QAbstractProtocolHandler>());
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)
