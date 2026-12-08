//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qsslpresharedkeyauthenticator_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qsslpresharedkeyauthenticator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qsslpresharedkeyauthenticator.h>
#include <QtNetwork/private/qsslpresharedkeyauthenticator_p.h>
#include <QtCore/QSharedData>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/network/ssl/qsslpresharedkeyauthenticator.cpp, line 18, as _ZN36QSslPreSharedKeyAuthenticatorPrivateC1Ev
inline QSslPreSharedKeyAuthenticatorPrivate::QSslPreSharedKeyAuthenticatorPrivate()
    : maximumIdentityLength(0),
      maximumPreSharedKeyLength(0)
{
}
//  -----------------------------------------------------------------------

//  QSslPreSharedKeyAuthenticatorPrivate::QSslPreSharedKeyAuthenticatorPrivat
//      e()
extern "C" Q_DECL_EXPORT
QSslPreSharedKeyAuthenticatorPrivate *ritual_ZN36QSslPreSharedKeyAuthenticatorPrivateC1Ev() {
  return new QSslPreSharedKeyAuthenticatorPrivate();
}

//  QSslPreSharedKeyAuthenticatorPrivate::~QSslPreSharedKeyAuthenticatorPriva
//      te()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QSslPreSharedKeyAuthenticatorPrivateD1Ev(
    QSslPreSharedKeyAuthenticatorPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(ssl)
#include <QtCore/qbytearray.h>

//  QSslPreSharedKeyAuthenticatorPrivate::QSslPreSharedKeyAuthenticatorPrivat
//      e(const QSslPreSharedKeyAuthenticatorPrivate &other)
extern "C" Q_DECL_EXPORT
QSslPreSharedKeyAuthenticatorPrivate *ritual_ZN36QSslPreSharedKeyAuthenticatorPrivateC1ERKS_(
    const QSslPreSharedKeyAuthenticatorPrivate *other) {
  return new QSslPreSharedKeyAuthenticatorPrivate(*other);
}

//  reads the data member QByteArray
//      QSslPreSharedKeyAuthenticatorPrivate::identityHint
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_36QSslPreSharedKeyAuthenticatorPrivate12identityHint(
    QSslPreSharedKeyAuthenticatorPrivate *self) {
  return &self->identityHint;
}

//  writes the data member QByteArray
//      QSslPreSharedKeyAuthenticatorPrivate::identityHint
extern "C" Q_DECL_EXPORT
void ritual_set_36QSslPreSharedKeyAuthenticatorPrivate12identityHint(
    QSslPreSharedKeyAuthenticatorPrivate *self,
    const QByteArray *value) {
  self->identityHint = *value;
}

//  reads the data member QByteArray
//      QSslPreSharedKeyAuthenticatorPrivate::identity
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_36QSslPreSharedKeyAuthenticatorPrivate8identity(
    QSslPreSharedKeyAuthenticatorPrivate *self) {
  return &self->identity;
}

//  writes the data member QByteArray
//      QSslPreSharedKeyAuthenticatorPrivate::identity
extern "C" Q_DECL_EXPORT
void ritual_set_36QSslPreSharedKeyAuthenticatorPrivate8identity(
    QSslPreSharedKeyAuthenticatorPrivate *self,
    const QByteArray *value) {
  self->identity = *value;
}

//  reads the data member int
//      QSslPreSharedKeyAuthenticatorPrivate::maximumIdentityLength
extern "C" Q_DECL_EXPORT
int ritual_get_36QSslPreSharedKeyAuthenticatorPrivate21maximumIdentityLength(
    QSslPreSharedKeyAuthenticatorPrivate *self) {
  return self->maximumIdentityLength;
}

//  writes the data member int
//      QSslPreSharedKeyAuthenticatorPrivate::maximumIdentityLength
extern "C" Q_DECL_EXPORT
void ritual_set_36QSslPreSharedKeyAuthenticatorPrivate21maximumIdentityLength(
    QSslPreSharedKeyAuthenticatorPrivate *self,
    int value) {
  self->maximumIdentityLength = value;
}

//  reads the data member QByteArray
//      QSslPreSharedKeyAuthenticatorPrivate::preSharedKey
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_36QSslPreSharedKeyAuthenticatorPrivate12preSharedKey(
    QSslPreSharedKeyAuthenticatorPrivate *self) {
  return &self->preSharedKey;
}

//  writes the data member QByteArray
//      QSslPreSharedKeyAuthenticatorPrivate::preSharedKey
extern "C" Q_DECL_EXPORT
void ritual_set_36QSslPreSharedKeyAuthenticatorPrivate12preSharedKey(
    QSslPreSharedKeyAuthenticatorPrivate *self,
    const QByteArray *value) {
  self->preSharedKey = *value;
}

//  reads the data member int
//      QSslPreSharedKeyAuthenticatorPrivate::maximumPreSharedKeyLength
extern "C" Q_DECL_EXPORT
int ritual_get_36QSslPreSharedKeyAuthenticatorPrivate25maximumPreSharedKeyLength(
    QSslPreSharedKeyAuthenticatorPrivate *self) {
  return self->maximumPreSharedKeyLength;
}

//  writes the data member int
//      QSslPreSharedKeyAuthenticatorPrivate::maximumPreSharedKeyLength
extern "C" Q_DECL_EXPORT
void ritual_set_36QSslPreSharedKeyAuthenticatorPrivate25maximumPreSharedKeyLength(
    QSslPreSharedKeyAuthenticatorPrivate *self,
    int value) {
  self->maximumPreSharedKeyLength = value;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(ssl)

//  the QMetaType of QSslPreSharedKeyAuthenticatorPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSslPreSharedKeyAuthenticatorPrivate() {
  return new QMetaType(QMetaType::fromType<QSslPreSharedKeyAuthenticatorPrivate>());
}

#endif  // QT_CONFIG(ssl)
