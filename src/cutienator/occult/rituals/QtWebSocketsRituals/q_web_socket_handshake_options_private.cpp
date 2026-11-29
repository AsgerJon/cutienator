//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebSockets/6.12.0/QtWebSockets/private/qwebsockethandshakeoptions_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtWebSockets/QtWebSockets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebSockets/6.12.0/QtWebSockets/private/qwebsockethandshakeoptions_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QWebSocketHandshakeOptionsPrivate::operator==(const
//      QWebSocketHandshakeOptionsPrivate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK33QWebSocketHandshakeOptionsPrivateeqERKS_(
    const QWebSocketHandshakeOptionsPrivate *self,
    const QWebSocketHandshakeOptionsPrivate *other) {
  return self->operator==(*other);
}

//  QWebSocketHandshakeOptionsPrivate::~QWebSocketHandshakeOptionsPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QWebSocketHandshakeOptionsPrivateD1Ev(
    QWebSocketHandshakeOptionsPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QWebSocketHandshakeOptionsPrivate::QWebSocketHandshakeOptionsPrivate()
extern "C" Q_DECL_EXPORT
QWebSocketHandshakeOptionsPrivate *ritual_ZN33QWebSocketHandshakeOptionsPrivateC1Ev() {
  return new QWebSocketHandshakeOptionsPrivate();
}

//  QWebSocketHandshakeOptionsPrivate::QWebSocketHandshakeOptionsPrivate(cons
//      t QWebSocketHandshakeOptionsPrivate &other)
extern "C" Q_DECL_EXPORT
QWebSocketHandshakeOptionsPrivate *ritual_ZN33QWebSocketHandshakeOptionsPrivateC1ERKS_(
    const QWebSocketHandshakeOptionsPrivate *other) {
  return new QWebSocketHandshakeOptionsPrivate(*other);
}

//  reads the data member QStringList
//      QWebSocketHandshakeOptionsPrivate::subprotocols
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_33QWebSocketHandshakeOptionsPrivate12subprotocols(
    QWebSocketHandshakeOptionsPrivate *self) {
  return &self->subprotocols;
}

//  writes the data member QStringList
//      QWebSocketHandshakeOptionsPrivate::subprotocols
extern "C" Q_DECL_EXPORT
void ritual_set_33QWebSocketHandshakeOptionsPrivate12subprotocols(
    QWebSocketHandshakeOptionsPrivate *self,
    const QList<QString> *value) {
  self->subprotocols = *value;
}
