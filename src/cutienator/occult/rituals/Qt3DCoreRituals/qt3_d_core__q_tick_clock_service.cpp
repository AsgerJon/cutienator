//  Written by hand on 2026-11-25 from
//  Qt3DCore/6.12.0/Qt3DCore/private/qtickclockservice_p.h, Qt 6.12.0, from
//  Qt's source. Kept as it is when the generator runs again. Qt's library
//  offers nothing of this class by name: only its virtual functions are
//  called, through the object. The class marks waitForNextFrame, start and
//  stop 'final', which would make the compiler call Qt's functions, which it
//  does not export, directly: those rituals take 'self' as the
//  QAbstractFrameAdvanceService that declares them, so the call stays
//  virtual. Not written: the constructor and 'tr'.
#include <Qt3DCore/6.12.0/Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/6.12.0/Qt3DCore/private/qtickclockservice_p.h>

//  const QMetaObject *Qt3DCore::QTickClockService::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8Qt3DCore17QTickClockService10metaObjectEv(
    const Qt3DCore::QTickClockService *self) {
  return self->metaObject();
}

//  Qt3DCore::QTickClockService::~QTickClockService()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore17QTickClockServiceD1Ev(
    Qt3DCore::QTickClockService *self) {
  delete self;
}

//  qint64 Qt3DCore::QTickClockService::waitForNextFrame()
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN8Qt3DCore17QTickClockService16waitForNextFrameEv(
    Qt3DCore::QAbstractFrameAdvanceService *self) {
  return self->waitForNextFrame();
}

//  void Qt3DCore::QTickClockService::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore17QTickClockService5startEv(
    Qt3DCore::QAbstractFrameAdvanceService *self) {
  self->start();
}

//  void Qt3DCore::QTickClockService::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore17QTickClockService4stopEv(
    Qt3DCore::QAbstractFrameAdvanceService *self) {
  self->stop();
}

//  QTickClockServicePrivate *Qt3DCore::QTickClockService::d_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QTickClockServicePrivate *ritual_ZN8Qt3DCore17QTickClockService6d_funcEv(
    Qt3DCore::QTickClockService *self) {
  return self->d_func();
}

//  const QTickClockServicePrivate *Qt3DCore::QTickClockService::d_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QTickClockServicePrivate *ritual_ZNK8Qt3DCore17QTickClockService6d_funcEv(
    const Qt3DCore::QTickClockService *self) {
  return self->d_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qtickclockservice_p.h>
#include <Qt3DCore/private/qabstractframeadvanceservice_p.h>
#include <Qt3DCore/private/qabstractframeadvanceservice_p_p.h>
#include <Qt3DCore/private/qtickclock_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/core/services/qtickclockservice.cpp, line 14, as local:qtickclockservice.cpp:QTickClockServicePrivate
namespace Qt3DCore {
class QTickClockServicePrivate : public QAbstractFrameAdvanceServicePrivate
{
public:
    QTickClockServicePrivate()
        : QAbstractFrameAdvanceServicePrivate(QStringLiteral("Default Frame Advance Service implementation"))
    {
        m_clock.setTickFrequency(60);
        m_clock.start();
    }

    QTickClock m_clock;
};
}  // namespace Qt3DCore

//  from ../qt3d/src/core/services/qtickclockservice.cpp, line 39, as _ZN8Qt3DCore17QTickClockServiceD1Ev
namespace Qt3DCore {
inline QTickClockService::~QTickClockService()
{
}
}  // namespace Qt3DCore

//  from ../qt3d/src/core/services/qtickclockservice.cpp, line 58, as _ZN8Qt3DCore17QTickClockService4stopEv
namespace Qt3DCore {
inline void QTickClockService::stop()
{
}
}  // namespace Qt3DCore

//  -----------------------------------------------------------------------

//  A Qt3DCore::QTickClockService that Python can take functions over in. Every Qt3DCore::QTickClockService
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QTickClockServiceCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QTickClockServiceCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QTickClockServiceCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QTickClockServiceCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QTickClockServiceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QTickClockServiceCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QTickClockServiceCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DCore_QTickClockService : public Qt3DCore::QTickClockService {
public:
  using Qt3DCore::QTickClockService::QTickClockService;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QTickClockServiceCall0 call = reinterpret_cast<CuteQt3DCore_QTickClockServiceCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QTickClockServiceCall1 call = reinterpret_cast<CuteQt3DCore_QTickClockServiceCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DCore_QTickClockServiceCall2 call = reinterpret_cast<CuteQt3DCore_QTickClockServiceCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DCore_QTickClockServiceCall3 call = reinterpret_cast<CuteQt3DCore_QTickClockServiceCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQt3DCore_QTickClockServiceCall4 call = reinterpret_cast<CuteQt3DCore_QTickClockServiceCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQt3DCore_QTickClockServiceCall5 call = reinterpret_cast<CuteQt3DCore_QTickClockServiceCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQt3DCore_QTickClockServiceCall6 call = reinterpret_cast<CuteQt3DCore_QTickClockServiceCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : Qt3DCore::QTickClockService::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return Qt3DCore::QTickClockService::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  a Python function taken by a CuteQt3DCore_QTickClockService, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QTickClockService(
    Qt3DCore::QTickClockService *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QTickClockService *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DCore::QTickClockService, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DCore_QTickClockService() {
  return &Qt3DCore::QTickClockService::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void *Qt3DCore::QTickClockService::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8Qt3DCore17QTickClockService11qt_metacastEPKc(
    Qt3DCore::QTickClockService *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DCore::QTickClockService::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8Qt3DCore17QTickClockService11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DCore::QTickClockService *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}
