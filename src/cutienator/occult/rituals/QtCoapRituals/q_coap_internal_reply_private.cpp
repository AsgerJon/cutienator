//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapinternalreply_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/6.12.0/QtCoap/private/qcoapinternalreply_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapinternalmessage_p.h>
#include <QtCoap/private/qcoaprequest_p.h>
#include <QtCoap/qcoaprequest.h>
#include <QtCore/qloggingcategory.h>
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

//  QCoapInternalReplyPrivate::QCoapInternalReplyPrivate()
extern "C" Q_DECL_EXPORT
QCoapInternalReplyPrivate *ritual_ZN25QCoapInternalReplyPrivateC1Ev() {
  return new QCoapInternalReplyPrivate();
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
