//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qiooperation_p_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(async_io)
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(async_io)
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qiooperation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qiooperation_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qiooperation_p.h>
#include <QtCore/private/qiooperation_p_p.h>
#include <QtCore/private/qobject_p.h>
#include <QtCore/private/qrandomaccessasyncfile_p_p.h>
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

//  from src/corelib/io/qiooperation.cpp, line 13, as _ZN19QIOOperationPrivateC1EPN9QtPrivate23QIOOperationDataStorageE
inline QIOOperationPrivate::QIOOperationPrivate(QtPrivate::QIOOperationDataStorage *storage)
    : dataStorage(storage)
{
    Q_ASSERT(storage);
}

//  from src/corelib/io/qiooperation.cpp, line 19, as _ZN19QIOOperationPrivateD1Ev
inline QIOOperationPrivate::~QIOOperationPrivate()
{
}

//  from src/corelib/io/qiooperation.cpp, line 23, as _ZN19QIOOperationPrivate20appendBytesProcessedEx
inline void QIOOperationPrivate::appendBytesProcessed(qint64 num)
{
    processed += num;
}

//  from src/corelib/io/qiooperation.cpp, line 28, as _ZN19QIOOperationPrivate17operationCompleteEN12QIOOperation5ErrorE
inline void QIOOperationPrivate::operationComplete(QIOOperation::Error err)
{
    Q_Q(QIOOperation);

    error = err;
    state = State::Finished;
    if (err != QIOOperation::Error::None)
        Q_EMIT q->errorOccurred(err);
    Q_EMIT q->finished();
}

//  from src/corelib/io/qiooperation.cpp, line 39, as _ZN19QIOOperationPrivate8setErrorEN12QIOOperation5ErrorE
inline void QIOOperationPrivate::setError(QIOOperation::Error err)
{
    Q_Q(QIOOperation);
    error = err;
    if (err != QIOOperation::Error::None) {
        state = State::Finished;
        Q_EMIT q->errorOccurred(err);
        Q_EMIT q->finished();
    }
}
//  -----------------------------------------------------------------------

//  A QIOOperationPrivate that Python can take functions over in. Every QIOOperationPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQIOOperationPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQIOOperationPrivate : public QIOOperationPrivate {
public:
  using QIOOperationPrivate::QIOOperationPrivate;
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
      CuteQIOOperationPrivateCall0 cuteCall = reinterpret_cast<CuteQIOOperationPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QIOOperation *QIOOperationPrivate::q_func()
extern "C" Q_DECL_EXPORT
QIOOperation *ritual_ZN19QIOOperationPrivate6q_funcEv(
    QIOOperationPrivate *self) {
  return self->q_func();
}

//  const QIOOperation *QIOOperationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QIOOperation *ritual_ZNK19QIOOperationPrivate6q_funcEv(
    const QIOOperationPrivate *self) {
  return self->q_func();
}

//  QIOOperationPrivate::QIOOperationPrivate(QtPrivate::QIOOperationDataStora
//      ge *storage)
extern "C" Q_DECL_EXPORT
QIOOperationPrivate *ritual_ZN19QIOOperationPrivateC1EPN9QtPrivate23QIOOperationDataStorageE(
    QtPrivate::QIOOperationDataStorage *storage) {
  return new CuteQIOOperationPrivate(storage);
}

//  QIOOperationPrivate::~QIOOperationPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QIOOperationPrivateD1Ev(QIOOperationPrivate *self) {
  delete self;
}

//  QIOOperationPrivate *QIOOperationPrivate::get(QIOOperation *op)
extern "C" Q_DECL_EXPORT
QIOOperationPrivate *ritual_ZN19QIOOperationPrivate3getEP12QIOOperation(
    QIOOperation *op) {
  return QIOOperationPrivate::get(op);
}

//  void QIOOperationPrivate::appendBytesProcessed(qint64 num)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QIOOperationPrivate20appendBytesProcessedEx(
    QIOOperationPrivate *self,
    qint64 num) {
  self->appendBytesProcessed(num);
}

//  void QIOOperationPrivate::operationComplete(QIOOperation::Error err)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QIOOperationPrivate17operationCompleteEN12QIOOperation5ErrorE(
    QIOOperationPrivate *self,
    QIOOperation::Error err) {
  self->operationComplete(err);
}

//  void QIOOperationPrivate::setError(QIOOperation::Error err)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QIOOperationPrivate8setErrorEN12QIOOperation5ErrorE(
    QIOOperationPrivate *self,
    QIOOperation::Error err) {
  self->setError(err);
}

#endif  // QT_CONFIG(async_io)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(async_io)

//  reads the data member qint64 QIOOperationPrivate::offset
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QIOOperationPrivate6offset(QIOOperationPrivate *self) {
  return self->offset;
}

//  writes the data member qint64 QIOOperationPrivate::offset
extern "C" Q_DECL_EXPORT
void ritual_set_19QIOOperationPrivate6offset(
    QIOOperationPrivate *self,
    qint64 value) {
  self->offset = value;
}

//  reads the data member qint64 QIOOperationPrivate::processed
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QIOOperationPrivate9processed(
    QIOOperationPrivate *self) {
  return self->processed;
}

//  writes the data member qint64 QIOOperationPrivate::processed
extern "C" Q_DECL_EXPORT
void ritual_set_19QIOOperationPrivate9processed(
    QIOOperationPrivate *self,
    qint64 value) {
  self->processed = value;
}

//  reads the data member QIOOperation::Error QIOOperationPrivate::error
extern "C" Q_DECL_EXPORT
QIOOperation::Error ritual_get_19QIOOperationPrivate5error(
    QIOOperationPrivate *self) {
  return self->error;
}

//  writes the data member QIOOperation::Error QIOOperationPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_19QIOOperationPrivate5error(
    QIOOperationPrivate *self,
    QIOOperation::Error value) {
  self->error = value;
}

//  reads the data member QIOOperation::Type QIOOperationPrivate::type
extern "C" Q_DECL_EXPORT
QIOOperation::Type ritual_get_19QIOOperationPrivate4type(
    QIOOperationPrivate *self) {
  return self->type;
}

//  writes the data member QIOOperation::Type QIOOperationPrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_19QIOOperationPrivate4type(
    QIOOperationPrivate *self,
    QIOOperation::Type value) {
  self->type = value;
}

//  reads the data member State QIOOperationPrivate::state
extern "C" Q_DECL_EXPORT
QIOOperationPrivate::State ritual_get_19QIOOperationPrivate5state(
    QIOOperationPrivate *self) {
  return self->state;
}

//  writes the data member State QIOOperationPrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_19QIOOperationPrivate5state(
    QIOOperationPrivate *self,
    QIOOperationPrivate::State value) {
  self->state = value;
}

#endif  // QT_CONFIG(async_io)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(async_io)

//  reads the data member QPointer<QRandomAccessAsyncFile>
//      QIOOperationPrivate::file
extern "C" Q_DECL_EXPORT
QRandomAccessAsyncFile *ritual_get_19QIOOperationPrivate4file(
    QIOOperationPrivate *self) {
  return (self->file).data();
}

//  writes the data member QPointer<QRandomAccessAsyncFile>
//      QIOOperationPrivate::file
extern "C" Q_DECL_EXPORT
void ritual_set_19QIOOperationPrivate4file(
    QIOOperationPrivate *self,
    QRandomAccessAsyncFile *value) {
  self->file = QPointer<QRandomAccessAsyncFile>(value);
}

#endif  // QT_CONFIG(async_io)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(async_io)

//  a Python function taken by a CuteQIOOperationPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QIOOperationPrivate(
    QIOOperationPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQIOOperationPrivate *>(self)->take(key, call);
}

//  the QMetaType of QIOOperationPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIOOperationPrivate() {
  return new QMetaType(QMetaType::fromType<QIOOperationPrivate>());
}

#endif  // QT_CONFIG(async_io)
