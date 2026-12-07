//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapinternalmessage_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapinternalmessage_p.h>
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

//  from ../qtcoap/src/coap/qcoapinternalmessage.cpp, line 21, as _ZN27QCoapInternalMessagePrivateD1Ev
inline QCoapInternalMessagePrivate::~QCoapInternalMessagePrivate()
{
}
//  -----------------------------------------------------------------------

//  A QCoapInternalMessagePrivate that Python can take functions over in. Every QCoapInternalMessagePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQCoapInternalMessagePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQCoapInternalMessagePrivate : public QCoapInternalMessagePrivate {
public:
  using QCoapInternalMessagePrivate::QCoapInternalMessagePrivate;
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
      CuteQCoapInternalMessagePrivateCall0 cuteCall = reinterpret_cast<CuteQCoapInternalMessagePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QCoapInternalMessagePrivate::QCoapInternalMessagePrivate()
extern "C" Q_DECL_EXPORT
QCoapInternalMessagePrivate *ritual_ZN27QCoapInternalMessagePrivateC1Ev() {
  return new CuteQCoapInternalMessagePrivate();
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQCoapInternalMessagePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCoapInternalMessagePrivate(
    QCoapInternalMessagePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCoapInternalMessagePrivate *>(self)->take(key, call);
}

//  the QMetaType of QCoapInternalMessagePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCoapInternalMessagePrivate() {
  return new QMetaType(QMetaType::fromType<QCoapInternalMessagePrivate>());
}
