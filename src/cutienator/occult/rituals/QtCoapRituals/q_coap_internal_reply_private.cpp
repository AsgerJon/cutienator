//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapinternalreply_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapinternalreply_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapinternalmessage_p.h>
#include <QtCoap/private/qcoaprequest_p.h>
#include <QtCoap/qcoaprequest.h>
#include <QtCore/qloggingcategory.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcoap/src/coap/qcoapinternalmessage.cpp, line 21, as _ZN27QCoapInternalMessagePrivateD2Ev
inline QCoapInternalMessagePrivate::~QCoapInternalMessagePrivate()
{
}
//  -----------------------------------------------------------------------

//  A QCoapInternalReplyPrivate that Python can take functions over in. Every QCoapInternalReplyPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQCoapInternalReplyPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQCoapInternalReplyPrivate : public QCoapInternalReplyPrivate {
public:
  using QCoapInternalReplyPrivate::QCoapInternalReplyPrivate;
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
      CuteQCoapInternalReplyPrivateCall0 cuteCall = reinterpret_cast<CuteQCoapInternalReplyPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QCoapInternalReplyPrivate::QCoapInternalReplyPrivate()
extern "C" Q_DECL_EXPORT
QCoapInternalReplyPrivate *ritual_ZN25QCoapInternalReplyPrivateC1Ev() {
  return new CuteQCoapInternalReplyPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNetwork/qhostaddress.h>

//  reads the data member QtCoap::ResponseCode
//      QCoapInternalReplyPrivate::responseCode
extern "C" Q_DECL_EXPORT
QtCoap::ResponseCode ritual_get_25QCoapInternalReplyPrivate12responseCode(
    QCoapInternalReplyPrivate *self) {
  return self->responseCode;
}

//  writes the data member QtCoap::ResponseCode
//      QCoapInternalReplyPrivate::responseCode
extern "C" Q_DECL_EXPORT
void ritual_set_25QCoapInternalReplyPrivate12responseCode(
    QCoapInternalReplyPrivate *self,
    QtCoap::ResponseCode value) {
  self->responseCode = value;
}

//  reads the data member QHostAddress
//      QCoapInternalReplyPrivate::senderAddress
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_25QCoapInternalReplyPrivate13senderAddress(
    QCoapInternalReplyPrivate *self) {
  return &self->senderAddress;
}

//  writes the data member QHostAddress
//      QCoapInternalReplyPrivate::senderAddress
extern "C" Q_DECL_EXPORT
void ritual_set_25QCoapInternalReplyPrivate13senderAddress(
    QCoapInternalReplyPrivate *self,
    const QHostAddress *value) {
  self->senderAddress = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQCoapInternalReplyPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCoapInternalReplyPrivate(
    QCoapInternalReplyPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCoapInternalReplyPrivate *>(self)->take(key, call);
}

//  the QMetaType of QCoapInternalReplyPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCoapInternalReplyPrivate() {
  return new QMetaType(QMetaType::fromType<QCoapInternalReplyPrivate>());
}
