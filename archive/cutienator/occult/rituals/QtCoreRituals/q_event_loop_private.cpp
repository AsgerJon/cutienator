//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qeventloop_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qeventloop.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qeventloop_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qeventloop.h>
#include <QtCore/qabstracteventdispatcher.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/private/qcoreapplication_p.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/private/qobject_p.h>
#include <QtCore/private/qeventloop_p.h>
#include <QtCore/private/qthread_p.h>
#include <cstring>
#if __has_include(<cxxabi.h>)
#  include <cxxabi.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/kernel/qeventloop.cpp, line 22, as _ZN17QEventLoopPrivateD1Ev
inline QEventLoopPrivate::~QEventLoopPrivate()
    = default;
//  -----------------------------------------------------------------------

//  A QEventLoopPrivate that Python can take functions over in. Every QEventLoopPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQEventLoopPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQEventLoopPrivate : public QEventLoopPrivate {
public:
  using QEventLoopPrivate::QEventLoopPrivate;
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
      CuteQEventLoopPrivateCall0 cuteCall = reinterpret_cast<CuteQEventLoopPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QEventLoop *QEventLoopPrivate::q_func()
extern "C" Q_DECL_EXPORT
QEventLoop *ritual_ZN17QEventLoopPrivate6q_funcEv(QEventLoopPrivate *self) {
  return self->q_func();
}

//  const QEventLoop *QEventLoopPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QEventLoop *ritual_ZNK17QEventLoopPrivate6q_funcEv(
    const QEventLoopPrivate *self) {
  return self->q_func();
}

//  QEventLoopPrivate::QEventLoopPrivate()
extern "C" Q_DECL_EXPORT
QEventLoopPrivate *ritual_ZN17QEventLoopPrivateC1Ev() {
  return new CuteQEventLoopPrivate();
}

//  QEventLoopPrivate::~QEventLoopPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QEventLoopPrivateD1Ev(QEventLoopPrivate *self) {
  delete self;
}

//  void QEventLoopPrivate::ref()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QEventLoopPrivate3refEv(QEventLoopPrivate *self) {
  self->ref();
}

//  void QEventLoopPrivate::deref()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QEventLoopPrivate5derefEv(QEventLoopPrivate *self) {
  self->deref();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt QEventLoopPrivate::quitLockRef
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_17QEventLoopPrivate11quitLockRef(
    QEventLoopPrivate *self) {
  return &self->quitLockRef;
}

//  writes the data member QAtomicInt QEventLoopPrivate::quitLockRef
extern "C" Q_DECL_EXPORT
void ritual_set_17QEventLoopPrivate11quitLockRef(
    QEventLoopPrivate *self,
    const QAtomicInt *value) {
  self->quitLockRef = *value;
}

//  reads the data member QAtomicInt QEventLoopPrivate::exit
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_17QEventLoopPrivate4exit(QEventLoopPrivate *self) {
  return &self->exit;
}

//  writes the data member QAtomicInt QEventLoopPrivate::exit
extern "C" Q_DECL_EXPORT
void ritual_set_17QEventLoopPrivate4exit(
    QEventLoopPrivate *self,
    const QAtomicInt *value) {
  self->exit = *value;
}

//  reads the data member QAtomicInt QEventLoopPrivate::returnCode
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_17QEventLoopPrivate10returnCode(
    QEventLoopPrivate *self) {
  return &self->returnCode;
}

//  writes the data member QAtomicInt QEventLoopPrivate::returnCode
extern "C" Q_DECL_EXPORT
void ritual_set_17QEventLoopPrivate10returnCode(
    QEventLoopPrivate *self,
    const QAtomicInt *value) {
  self->returnCode = *value;
}

//  reads the data member bool QEventLoopPrivate::inExec
extern "C" Q_DECL_EXPORT
bool ritual_get_17QEventLoopPrivate6inExec(QEventLoopPrivate *self) {
  return self->inExec;
}

//  writes the data member bool QEventLoopPrivate::inExec
extern "C" Q_DECL_EXPORT
void ritual_set_17QEventLoopPrivate6inExec(
    QEventLoopPrivate *self,
    bool value) {
  self->inExec = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQEventLoopPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QEventLoopPrivate(
    QEventLoopPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQEventLoopPrivate *>(self)->take(key, call);
}

//  the QMetaType of QEventLoopPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEventLoopPrivate() {
  return new QMetaType(QMetaType::fromType<QEventLoopPrivate>());
}
