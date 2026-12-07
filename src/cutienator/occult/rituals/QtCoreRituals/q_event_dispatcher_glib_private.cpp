//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qeventdispatcher_glib_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(glib) && defined(Q_OS_UNIX)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qeventdispatcher_glib_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QEventDispatcherGlibPrivate that Python can take functions over in. Every QEventDispatcherGlibPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQEventDispatcherGlibPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQEventDispatcherGlibPrivate : public QEventDispatcherGlibPrivate {
public:
  using QEventDispatcherGlibPrivate::QEventDispatcherGlibPrivate;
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
      CuteQEventDispatcherGlibPrivateCall0 cuteCall = reinterpret_cast<CuteQEventDispatcherGlibPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QEventDispatcherGlibPrivate::QEventDispatcherGlibPrivate(GMainContext
//      *context)
extern "C" Q_DECL_EXPORT
QEventDispatcherGlibPrivate *ritual_ZN27QEventDispatcherGlibPrivateC1EP13_GMainContext(
    GMainContext *context) {
  return new CuteQEventDispatcherGlibPrivate(context);
}

//  QEventDispatcherGlibPrivate::~QEventDispatcherGlibPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QEventDispatcherGlibPrivateD1Ev(
    QEventDispatcherGlibPrivate *self) {
  delete self;
}

//  void QEventDispatcherGlibPrivate::runTimersOnceWithNormalPriority()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QEventDispatcherGlibPrivate31runTimersOnceWithNormalPriorityEv(
    QEventDispatcherGlibPrivate *self) {
  self->runTimersOnceWithNormalPriority();
}

#endif  // QT_CONFIG(glib) && defined(Q_OS_UNIX)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(glib) && defined(Q_OS_UNIX)

//  reads the data member GMainContext *
//      QEventDispatcherGlibPrivate::mainContext
extern "C" Q_DECL_EXPORT
GMainContext *ritual_get_27QEventDispatcherGlibPrivate11mainContext(
    QEventDispatcherGlibPrivate *self) {
  return self->mainContext;
}

//  writes the data member GMainContext *
//      QEventDispatcherGlibPrivate::mainContext
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherGlibPrivate11mainContext(
    QEventDispatcherGlibPrivate *self,
    GMainContext *value) {
  self->mainContext = value;
}

//  reads the data member GPostEventSource *
//      QEventDispatcherGlibPrivate::postEventSource
extern "C" Q_DECL_EXPORT
GPostEventSource *ritual_get_27QEventDispatcherGlibPrivate15postEventSource(
    QEventDispatcherGlibPrivate *self) {
  return self->postEventSource;
}

//  writes the data member GPostEventSource *
//      QEventDispatcherGlibPrivate::postEventSource
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherGlibPrivate15postEventSource(
    QEventDispatcherGlibPrivate *self,
    GPostEventSource *value) {
  self->postEventSource = value;
}

//  reads the data member GSocketNotifierSource *
//      QEventDispatcherGlibPrivate::socketNotifierSource
extern "C" Q_DECL_EXPORT
GSocketNotifierSource *ritual_get_27QEventDispatcherGlibPrivate20socketNotifierSource(
    QEventDispatcherGlibPrivate *self) {
  return self->socketNotifierSource;
}

//  writes the data member GSocketNotifierSource *
//      QEventDispatcherGlibPrivate::socketNotifierSource
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherGlibPrivate20socketNotifierSource(
    QEventDispatcherGlibPrivate *self,
    GSocketNotifierSource *value) {
  self->socketNotifierSource = value;
}

//  reads the data member GTimerSource *
//      QEventDispatcherGlibPrivate::timerSource
extern "C" Q_DECL_EXPORT
GTimerSource *ritual_get_27QEventDispatcherGlibPrivate11timerSource(
    QEventDispatcherGlibPrivate *self) {
  return self->timerSource;
}

//  writes the data member GTimerSource *
//      QEventDispatcherGlibPrivate::timerSource
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherGlibPrivate11timerSource(
    QEventDispatcherGlibPrivate *self,
    GTimerSource *value) {
  self->timerSource = value;
}

//  reads the data member GIdleTimerSource *
//      QEventDispatcherGlibPrivate::idleTimerSource
extern "C" Q_DECL_EXPORT
GIdleTimerSource *ritual_get_27QEventDispatcherGlibPrivate15idleTimerSource(
    QEventDispatcherGlibPrivate *self) {
  return self->idleTimerSource;
}

//  writes the data member GIdleTimerSource *
//      QEventDispatcherGlibPrivate::idleTimerSource
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherGlibPrivate15idleTimerSource(
    QEventDispatcherGlibPrivate *self,
    GIdleTimerSource *value) {
  self->idleTimerSource = value;
}

//  reads the data member bool QEventDispatcherGlibPrivate::wakeUpCalled
extern "C" Q_DECL_EXPORT
bool ritual_get_27QEventDispatcherGlibPrivate12wakeUpCalled(
    QEventDispatcherGlibPrivate *self) {
  return self->wakeUpCalled;
}

//  writes the data member bool QEventDispatcherGlibPrivate::wakeUpCalled
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherGlibPrivate12wakeUpCalled(
    QEventDispatcherGlibPrivate *self,
    bool value) {
  self->wakeUpCalled = value;
}

#endif  // QT_CONFIG(glib) && defined(Q_OS_UNIX)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(glib) && defined(Q_OS_UNIX)

//  a Python function taken by a CuteQEventDispatcherGlibPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QEventDispatcherGlibPrivate(
    QEventDispatcherGlibPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQEventDispatcherGlibPrivate *>(self)->take(key, call);
}

//  the QMetaType of QEventDispatcherGlibPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEventDispatcherGlibPrivate() {
  return new QMetaType(QMetaType::fromType<QEventDispatcherGlibPrivate>());
}

#endif  // QT_CONFIG(glib) && defined(Q_OS_UNIX)
