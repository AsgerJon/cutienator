//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qeventdispatcher_glib_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(glib) && defined(Q_OS_UNIX)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qeventdispatcher_glib_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QPAEventDispatcherGlibPrivate that Python can take functions over in. Every QPAEventDispatcherGlibPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQPAEventDispatcherGlibPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQPAEventDispatcherGlibPrivate : public QPAEventDispatcherGlibPrivate {
public:
  using QPAEventDispatcherGlibPrivate::QPAEventDispatcherGlibPrivate;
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
      CuteQPAEventDispatcherGlibPrivateCall0 cuteCall = reinterpret_cast<CuteQPAEventDispatcherGlibPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QPAEventDispatcherGlib *QPAEventDispatcherGlibPrivate::q_func()
extern "C" Q_DECL_EXPORT
QPAEventDispatcherGlib *ritual_ZN29QPAEventDispatcherGlibPrivate6q_funcEv(
    QPAEventDispatcherGlibPrivate *self) {
  return self->q_func();
}

//  const QPAEventDispatcherGlib *QPAEventDispatcherGlibPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QPAEventDispatcherGlib *ritual_ZNK29QPAEventDispatcherGlibPrivate6q_funcEv(
    const QPAEventDispatcherGlibPrivate *self) {
  return self->q_func();
}

//  QPAEventDispatcherGlibPrivate::~QPAEventDispatcherGlibPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QPAEventDispatcherGlibPrivateD1Ev(
    QPAEventDispatcherGlibPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(glib) && defined(Q_OS_UNIX)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(glib) && defined(Q_OS_UNIX)

//  reads the data member GUserEventSource *
//      QPAEventDispatcherGlibPrivate::userEventSource
extern "C" Q_DECL_EXPORT
GUserEventSource *ritual_get_29QPAEventDispatcherGlibPrivate15userEventSource(
    QPAEventDispatcherGlibPrivate *self) {
  return self->userEventSource;
}

//  writes the data member GUserEventSource *
//      QPAEventDispatcherGlibPrivate::userEventSource
extern "C" Q_DECL_EXPORT
void ritual_set_29QPAEventDispatcherGlibPrivate15userEventSource(
    QPAEventDispatcherGlibPrivate *self,
    GUserEventSource *value) {
  self->userEventSource = value;
}

#endif  // QT_CONFIG(glib) && defined(Q_OS_UNIX)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(glib) && defined(Q_OS_UNIX)

//  a Python function taken by a CuteQPAEventDispatcherGlibPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPAEventDispatcherGlibPrivate(
    QPAEventDispatcherGlibPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPAEventDispatcherGlibPrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(glib) && defined(Q_OS_UNIX)
