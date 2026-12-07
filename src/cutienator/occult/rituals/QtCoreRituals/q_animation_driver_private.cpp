//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractanimation_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qabstractanimation_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QAnimationDriverPrivate that Python can take functions over in. Every QAnimationDriverPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQAnimationDriverPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQAnimationDriverPrivate : public QAnimationDriverPrivate {
public:
  using QAnimationDriverPrivate::QAnimationDriverPrivate;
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
      CuteQAnimationDriverPrivateCall0 cuteCall = reinterpret_cast<CuteQAnimationDriverPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAnimationDriverPrivate::QAnimationDriverPrivate()
extern "C" Q_DECL_EXPORT
QAnimationDriverPrivate *ritual_ZN23QAnimationDriverPrivateC1Ev() {
  return new CuteQAnimationDriverPrivate();
}

//  QAnimationDriverPrivate::~QAnimationDriverPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAnimationDriverPrivateD1Ev(QAnimationDriverPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/qelapsedtimer.h>

//  reads the data member QElapsedTimer QAnimationDriverPrivate::timer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_23QAnimationDriverPrivate5timer(
    QAnimationDriverPrivate *self) {
  return &self->timer;
}

//  writes the data member QElapsedTimer QAnimationDriverPrivate::timer
extern "C" Q_DECL_EXPORT
void ritual_set_23QAnimationDriverPrivate5timer(
    QAnimationDriverPrivate *self,
    const QElapsedTimer *value) {
  self->timer = *value;
}

//  reads the data member bool QAnimationDriverPrivate::running
extern "C" Q_DECL_EXPORT
bool ritual_get_23QAnimationDriverPrivate7running(
    QAnimationDriverPrivate *self) {
  return self->running;
}

//  writes the data member bool QAnimationDriverPrivate::running
extern "C" Q_DECL_EXPORT
void ritual_set_23QAnimationDriverPrivate7running(
    QAnimationDriverPrivate *self,
    bool value) {
  self->running = value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  a Python function taken by a CuteQAnimationDriverPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAnimationDriverPrivate(
    QAnimationDriverPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAnimationDriverPrivate *>(self)->take(key, call);
}

//  the QMetaType of QAnimationDriverPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAnimationDriverPrivate() {
  return new QMetaType(QMetaType::fromType<QAnimationDriverPrivate>());
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
