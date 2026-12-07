//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstracteventdispatcher_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qabstracteventdispatcher.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qabstracteventdispatcher_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QAbstractEventDispatcherPrivate that Python can take functions over in. Every QAbstractEventDispatcherPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQAbstractEventDispatcherPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQAbstractEventDispatcherPrivate : public QAbstractEventDispatcherPrivate {
public:
  using QAbstractEventDispatcherPrivate::QAbstractEventDispatcherPrivate;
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
      CuteQAbstractEventDispatcherPrivateCall0 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAbstractEventDispatcher *QAbstractEventDispatcherPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher *ritual_ZN31QAbstractEventDispatcherPrivate6q_funcEv(
    QAbstractEventDispatcherPrivate *self) {
  return self->q_func();
}

//  const QAbstractEventDispatcher *QAbstractEventDispatcherPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QAbstractEventDispatcher *ritual_ZNK31QAbstractEventDispatcherPrivate6q_funcEv(
    const QAbstractEventDispatcherPrivate *self) {
  return self->q_func();
}

//  QAbstractEventDispatcherPrivate::QAbstractEventDispatcherPrivate()
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcherPrivate *ritual_ZN31QAbstractEventDispatcherPrivateC1Ev() {
  return new CuteQAbstractEventDispatcherPrivate();
}

//  QAbstractEventDispatcherPrivate::~QAbstractEventDispatcherPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QAbstractEventDispatcherPrivateD1Ev(
    QAbstractEventDispatcherPrivate *self) {
  delete self;
}

//  Qt::TimerId QAbstractEventDispatcherPrivate::allocateTimerId()
extern "C" Q_DECL_EXPORT
Qt::TimerId ritual_ZN31QAbstractEventDispatcherPrivate15allocateTimerIdEv() {
  return QAbstractEventDispatcherPrivate::allocateTimerId();
}

//  void QAbstractEventDispatcherPrivate::releaseTimerId(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QAbstractEventDispatcherPrivate14releaseTimerIdEi(int id) {
  QAbstractEventDispatcherPrivate::releaseTimerId(id);
}

//  void QAbstractEventDispatcherPrivate::releaseTimerId(Qt::TimerId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QAbstractEventDispatcherPrivate14releaseTimerIdEN2Qt7TimerIdE(
    Qt::TimerId id) {
  QAbstractEventDispatcherPrivate::releaseTimerId(id);
}

//  QAbstractEventDispatcherPrivate
//      *QAbstractEventDispatcherPrivate::get(QAbstractEventDispatcher *o)
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcherPrivate *ritual_ZN31QAbstractEventDispatcherPrivate3getEP24QAbstractEventDispatcher(
    QAbstractEventDispatcher *o) {
  return QAbstractEventDispatcherPrivate::get(o);
}

//  const QAbstractEventDispatcherPrivate
//      *QAbstractEventDispatcherPrivate::get(const QAbstractEventDispatcher
//      *o)
extern "C" Q_DECL_EXPORT
const QAbstractEventDispatcherPrivate *ritual_ZN31QAbstractEventDispatcherPrivate3getEPK24QAbstractEventDispatcher(
    const QAbstractEventDispatcher *o) {
  return QAbstractEventDispatcherPrivate::get(o);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qabstractnativeeventfilter.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QAbstractNativeEventFilter *>
//      QAbstractEventDispatcherPrivate::eventFilters
extern "C" Q_DECL_EXPORT
QList<QAbstractNativeEventFilter *> *ritual_get_31QAbstractEventDispatcherPrivate12eventFilters(
    QAbstractEventDispatcherPrivate *self) {
  return &self->eventFilters;
}

//  writes the data member QList<QAbstractNativeEventFilter *>
//      QAbstractEventDispatcherPrivate::eventFilters
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstractEventDispatcherPrivate12eventFilters(
    QAbstractEventDispatcherPrivate *self,
    const QList<QAbstractNativeEventFilter *> *value) {
  self->eventFilters = *value;
}

//  reads the data member bool QAbstractEventDispatcherPrivate::isV2
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstractEventDispatcherPrivate4isV2(
    QAbstractEventDispatcherPrivate *self) {
  return self->isV2;
}

//  writes the data member bool QAbstractEventDispatcherPrivate::isV2
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstractEventDispatcherPrivate4isV2(
    QAbstractEventDispatcherPrivate *self,
    bool value) {
  self->isV2 = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQAbstractEventDispatcherPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractEventDispatcherPrivate(
    QAbstractEventDispatcherPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractEventDispatcherPrivate *>(self)->take(key, call);
}

//  the QMetaType of QAbstractEventDispatcherPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractEventDispatcherPrivate() {
  return new QMetaType(QMetaType::fromType<QAbstractEventDispatcherPrivate>());
}
