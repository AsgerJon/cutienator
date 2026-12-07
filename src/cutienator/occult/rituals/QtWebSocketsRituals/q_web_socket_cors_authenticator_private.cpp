//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebSockets/6.12.0/QtWebSockets/private/qwebsocketcorsauthenticator_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtWebSockets/QtWebSockets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebSockets/private/qwebsocketcorsauthenticator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebSockets/qwebsocketcorsauthenticator.h>
#include <QtWebSockets/private/qwebsocketcorsauthenticator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtwebsockets/src/websockets/qwebsocketcorsauthenticator.cpp, line 46, as _ZN34QWebSocketCorsAuthenticatorPrivateC1ERK7QStringb
inline QWebSocketCorsAuthenticatorPrivate::QWebSocketCorsAuthenticatorPrivate(const QString &origin,
                                                                       bool allowed) :
    m_origin(origin),
    m_isAllowed(allowed)
{}

//  from ../qtwebsockets/src/websockets/qwebsocketcorsauthenticator.cpp, line 55, as _ZN34QWebSocketCorsAuthenticatorPrivateD1Ev
inline QWebSocketCorsAuthenticatorPrivate::~QWebSocketCorsAuthenticatorPrivate()
{}
//  -----------------------------------------------------------------------

//  QWebSocketCorsAuthenticatorPrivate::QWebSocketCorsAuthenticatorPrivate(co
//      nst QString &origin, bool allowed)
extern "C" Q_DECL_EXPORT
QWebSocketCorsAuthenticatorPrivate *ritual_ZN34QWebSocketCorsAuthenticatorPrivateC1ERK7QStringb(
    const QString *origin,
    bool allowed) {
  return new QWebSocketCorsAuthenticatorPrivate(*origin, allowed);
}

//  QWebSocketCorsAuthenticatorPrivate::~QWebSocketCorsAuthenticatorPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QWebSocketCorsAuthenticatorPrivateD1Ev(
    QWebSocketCorsAuthenticatorPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWebSocketCorsAuthenticatorPrivate::QWebSocketCorsAuthenticatorPrivate(co
//      nst QWebSocketCorsAuthenticatorPrivate &other)
extern "C" Q_DECL_EXPORT
QWebSocketCorsAuthenticatorPrivate *ritual_ZN34QWebSocketCorsAuthenticatorPrivateC1ERKS_(
    const QWebSocketCorsAuthenticatorPrivate *other) {
  return new QWebSocketCorsAuthenticatorPrivate(*other);
}

//  reads the data member QString
//      QWebSocketCorsAuthenticatorPrivate::m_origin
extern "C" Q_DECL_EXPORT
QString *ritual_get_34QWebSocketCorsAuthenticatorPrivate8m_origin(
    QWebSocketCorsAuthenticatorPrivate *self) {
  return new QString(self->m_origin);
}

//  writes the data member QString
//      QWebSocketCorsAuthenticatorPrivate::m_origin
extern "C" Q_DECL_EXPORT
void ritual_set_34QWebSocketCorsAuthenticatorPrivate8m_origin(
    QWebSocketCorsAuthenticatorPrivate *self,
    const QString *value) {
  self->m_origin = *value;
}

//  reads the data member bool
//      QWebSocketCorsAuthenticatorPrivate::m_isAllowed
extern "C" Q_DECL_EXPORT
bool ritual_get_34QWebSocketCorsAuthenticatorPrivate11m_isAllowed(
    QWebSocketCorsAuthenticatorPrivate *self) {
  return self->m_isAllowed;
}

//  writes the data member bool
//      QWebSocketCorsAuthenticatorPrivate::m_isAllowed
extern "C" Q_DECL_EXPORT
void ritual_set_34QWebSocketCorsAuthenticatorPrivate11m_isAllowed(
    QWebSocketCorsAuthenticatorPrivate *self,
    bool value) {
  self->m_isAllowed = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebSocketCorsAuthenticatorPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebSocketCorsAuthenticatorPrivate() {
  return new QMetaType(QMetaType::fromType<QWebSocketCorsAuthenticatorPrivate>());
}
