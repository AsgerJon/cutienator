//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qtimer_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qtimer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qtimer.h>
#include <QtCore/private/qtimer_p.h>
#include <QtCore/private/qsingleshottimer_p.h>
#include <QtCore/qabstracteventdispatcher.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/private/qcoreapplication_p.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/private/qmetaobject_p.h>
#include <QtCore/private/qobject_p.h>
#include <QtCore/private/qproperty_p.h>
#include <QtCore/qthread.h>
#include <QtCore/q26numeric.h> // for q26::staturate_cast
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

//  from src/corelib/kernel/qtimer.cpp, line 25, as _ZN13QTimerPrivateD1Ev
inline QTimerPrivate::~QTimerPrivate()
    = default;
//  -----------------------------------------------------------------------

//  A QTimerPrivate that Python can take functions over in. Every QTimerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQTimerPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQTimerPrivate : public QTimerPrivate {
public:
  using QTimerPrivate::QTimerPrivate;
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
      CuteQTimerPrivateCall0 cuteCall = reinterpret_cast<CuteQTimerPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QTimerPrivate::QTimerPrivate(QTimer *qq)
extern "C" Q_DECL_EXPORT
QTimerPrivate *ritual_ZN13QTimerPrivateC1EP6QTimer(QTimer *qq) {
  return new CuteQTimerPrivate(qq);
}

//  QTimerPrivate::QTimerPrivate(std::chrono::nanoseconds nsec, QChronoTimer
//      *qq)
extern "C" Q_DECL_EXPORT
QTimerPrivate *ritual_ZN13QTimerPrivateC1ENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEEP12QChronoTimer(
    long long nsec,
    QChronoTimer *qq) {
  return new CuteQTimerPrivate(std::chrono::nanoseconds(nsec), qq);
}

//  QTimerPrivate::~QTimerPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTimerPrivateD1Ev(QTimerPrivate *self) {
  delete self;
}

//  void QTimerPrivate::setIntervalDuration(std::chrono::nanoseconds nsec)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTimerPrivate19setIntervalDurationENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEE(
    QTimerPrivate *self,
    long long nsec) {
  self->setIntervalDuration(std::chrono::nanoseconds(nsec));
}

//  void QTimerPrivate::setInterval(int msec)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTimerPrivate11setIntervalEi(QTimerPrivate *self, int msec) {
  self->setInterval(msec);
}

//  bool QTimerPrivate::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QTimerPrivate8isActiveEv(const QTimerPrivate *self) {
  return self->isActive();
}

//  size_t QTimerPrivate::_qt_property_inter_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN13QTimerPrivate25_qt_property_inter_offsetEv() {
  return QTimerPrivate::_qt_property_inter_offset();
}

//  size_t QTimerPrivate::_qt_property_intervalDuration_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN13QTimerPrivate36_qt_property_intervalDuration_offsetEv() {
  return QTimerPrivate::_qt_property_intervalDuration_offset();
}

//  size_t QTimerPrivate::_qt_property_single_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN13QTimerPrivate26_qt_property_single_offsetEv() {
  return QTimerPrivate::_qt_property_single_offset();
}

//  size_t QTimerPrivate::_qt_property_type_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN13QTimerPrivate24_qt_property_type_offsetEv() {
  return QTimerPrivate::_qt_property_type_offset();
}

//  size_t QTimerPrivate::_qt_property_isActiveData_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN13QTimerPrivate32_qt_property_isActiveData_offsetEv() {
  return QTimerPrivate::_qt_property_isActiveData_offset();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt::TimerId QTimerPrivate::id
extern "C" Q_DECL_EXPORT
Qt::TimerId ritual_get_13QTimerPrivate2id(QTimerPrivate *self) {
  return self->id;
}

//  writes the data member Qt::TimerId QTimerPrivate::id
extern "C" Q_DECL_EXPORT
void ritual_set_13QTimerPrivate2id(QTimerPrivate *self, Qt::TimerId value) {
  self->id = value;
}

//  reads the data member QObject * QTimerPrivate::q
extern "C" Q_DECL_EXPORT
QObject *ritual_get_13QTimerPrivate1q(QTimerPrivate *self) {
  return self->q;
}

//  writes the data member QObject * QTimerPrivate::q
extern "C" Q_DECL_EXPORT
void ritual_set_13QTimerPrivate1q(QTimerPrivate *self, QObject *value) {
  self->q = value;
}

//  reads the data member const bool QTimerPrivate::isQTimer
extern "C" Q_DECL_EXPORT
bool ritual_get_13QTimerPrivate8isQTimer(QTimerPrivate *self) {
  return self->isQTimer;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQTimerPrivate, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTimerPrivate(
    QTimerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTimerPrivate *>(self)->take(key, call);
}

//  the QMetaType of QTimerPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTimerPrivate() {
  return new QMetaType(QMetaType::fromType<QTimerPrivate>());
}
