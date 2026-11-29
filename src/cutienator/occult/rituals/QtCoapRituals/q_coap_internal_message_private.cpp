//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapinternalmessage_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/6.12.0/QtCoap/private/qcoapinternalmessage_p.h>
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

//  from ../qtcoap/src/coap/qcoapinternalmessage.cpp, line 21, as _ZN27QCoapInternalMessagePrivateD1Ev
inline QCoapInternalMessagePrivate::~QCoapInternalMessagePrivate()
{
}
//  -----------------------------------------------------------------------

//  QCoapInternalMessagePrivate::QCoapInternalMessagePrivate()
extern "C" Q_DECL_EXPORT
QCoapInternalMessagePrivate *ritual_ZN27QCoapInternalMessagePrivateC1Ev() {
  return new QCoapInternalMessagePrivate();
}

//  QCoapInternalMessagePrivate::~QCoapInternalMessagePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QCoapInternalMessagePrivateD1Ev(
    QCoapInternalMessagePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCoap/qcoapmessage.h>

//  reads the data member QCoapMessage QCoapInternalMessagePrivate::message
extern "C" Q_DECL_EXPORT
QCoapMessage *ritual_get_27QCoapInternalMessagePrivate7message(
    QCoapInternalMessagePrivate *self) {
  return &self->message;
}

//  writes the data member QCoapMessage QCoapInternalMessagePrivate::message
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalMessagePrivate7message(
    QCoapInternalMessagePrivate *self,
    const QCoapMessage *value) {
  self->message = *value;
}

//  reads the data member uint
//      QCoapInternalMessagePrivate::currentBlockNumber
extern "C" Q_DECL_EXPORT
uint ritual_get_27QCoapInternalMessagePrivate18currentBlockNumber(
    QCoapInternalMessagePrivate *self) {
  return self->currentBlockNumber;
}

//  writes the data member uint
//      QCoapInternalMessagePrivate::currentBlockNumber
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalMessagePrivate18currentBlockNumber(
    QCoapInternalMessagePrivate *self,
    uint value) {
  self->currentBlockNumber = value;
}

//  reads the data member bool QCoapInternalMessagePrivate::hasNextBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_27QCoapInternalMessagePrivate12hasNextBlock(
    QCoapInternalMessagePrivate *self) {
  return self->hasNextBlock;
}

//  writes the data member bool QCoapInternalMessagePrivate::hasNextBlock
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalMessagePrivate12hasNextBlock(
    QCoapInternalMessagePrivate *self,
    bool value) {
  self->hasNextBlock = value;
}

//  reads the data member uint QCoapInternalMessagePrivate::blockSize
extern "C" Q_DECL_EXPORT
uint ritual_get_27QCoapInternalMessagePrivate9blockSize(
    QCoapInternalMessagePrivate *self) {
  return self->blockSize;
}

//  writes the data member uint QCoapInternalMessagePrivate::blockSize
extern "C" Q_DECL_EXPORT
void ritual_set_27QCoapInternalMessagePrivate9blockSize(
    QCoapInternalMessagePrivate *self,
    uint value) {
  self->blockSize = value;
}
