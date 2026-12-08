//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qdtls_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(dtls) && QT_CONFIG(ssl)
#if QT_CONFIG(dtls)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qdtls_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qsslconfiguration.h>
#include <QtNetwork/private/qsslsocket_p.h>
#include <QtNetwork/qudpsocket.h>
#include <QtNetwork/qsslcipher.h>
#include <QtNetwork/private/qdtls_p.h>
#include <QtNetwork/private/qssl_p.h>
#include <QtNetwork/qdtls.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/network/ssl/qdtls.cpp, line 347, as _ZN26QDtlsClientVerifierPrivateD1Ev
inline QDtlsClientVerifierPrivate::~QDtlsClientVerifierPrivate() = default;
//  -----------------------------------------------------------------------

//  A QDtlsClientVerifierPrivate that Python can take functions over in. Every QDtlsClientVerifierPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQDtlsClientVerifierPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQDtlsClientVerifierPrivate : public QDtlsClientVerifierPrivate {
public:
  using QDtlsClientVerifierPrivate::QDtlsClientVerifierPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDtlsClientVerifierPrivateCall0 cuteCall = reinterpret_cast<CuteQDtlsClientVerifierPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QDtlsClientVerifierPrivate::~QDtlsClientVerifierPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QDtlsClientVerifierPrivateD1Ev(
    QDtlsClientVerifierPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(dtls)
#endif  // QT_CONFIG(dtls) && QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(dtls) && QT_CONFIG(ssl)
#if QT_CONFIG(dtls)

//  a Python function taken by a CuteQDtlsClientVerifierPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDtlsClientVerifierPrivate(
    QDtlsClientVerifierPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDtlsClientVerifierPrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(dtls)
#endif  // QT_CONFIG(dtls) && QT_CONFIG(ssl)
