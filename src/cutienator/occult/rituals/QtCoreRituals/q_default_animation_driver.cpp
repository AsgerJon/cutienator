//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractanimation_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QDefaultAnimationDriver'
//  is pasted in, cut from what the moc of Qt 6.12.0 writes for its header:
//  Qt's library keeps it to itself; added are 2 rituals that lean on what
//  moc writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qabstractanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtCore/qabstractanimation.h>
#include <QtCore/qanimationgroup.h>
#include <QtCore/qdebug.h>
#include <QtCore/private/qabstractanimation_p.h>
#if defined(Q_OS_WASM)
#include <QtCore/private/qwasmanimationdriver_p.h>
#endif
#include <QtCore/qmath.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qnumeric.h>
#include <QtCore/qpointer.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtCore/q26numeric.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtCore__QDefaultAnimationDriver.cpp, line 1, as moc:QDefaultAnimationDriver
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN23QDefaultAnimationDriverE_t {};
} // unnamed namespace

template <> constexpr inline auto QDefaultAnimationDriver::qt_create_metaobjectdata<qt_meta_tag_ZN23QDefaultAnimationDriverE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QDefaultAnimationDriver",
        "startTimer",
        "",
        "stopTimer"
    };

    QtMocHelpers::UintData qt_methods {
        // Slot 'startTimer'
        QtMocHelpers::SlotData<void()>(1, 2, QMC::AccessPrivate, QMetaType::Void),
        // Slot 'stopTimer'
        QtMocHelpers::SlotData<void()>(3, 2, QMC::AccessPrivate, QMetaType::Void),
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QDefaultAnimationDriver, qt_meta_tag_ZN23QDefaultAnimationDriverE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QDefaultAnimationDriver::staticMetaObject = { {
    QMetaObject::SuperData::link<QAnimationDriver::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23QDefaultAnimationDriverE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23QDefaultAnimationDriverE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN23QDefaultAnimationDriverE_t>.metaTypes,
    nullptr
} };

void QDefaultAnimationDriver::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QDefaultAnimationDriver *>(_o);
    if (_c == QMetaObject::InvokeMetaMethod) {
        switch (_id) {
        case 0: _t->startTimer(); break;
        case 1: _t->stopTimer(); break;
        default: ;
        }
    }
    (void)_a;
}

const QMetaObject *QDefaultAnimationDriver::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QDefaultAnimationDriver::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23QDefaultAnimationDriverE_t>.strings))
        return static_cast<void*>(this);
    return QAnimationDriver::qt_metacast(_clname);
}

int QDefaultAnimationDriver::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QAnimationDriver::qt_metacall(_c, _id, _a);
    if (_id < 0)
        return _id;
    if (_c == QMetaObject::InvokeMetaMethod) {
        if (_id < 2)
            qt_static_metacall(this, _c, _id, _a);
        _id -= 2;
    }
    if (_c == QMetaObject::RegisterMethodArgumentMetaType) {
        if (_id < 2)
            *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType();
        _id -= 2;
    }
    return _id;
}
QT_WARNING_POP

//  from src/corelib/animation/qabstractanimation.cpp, line 903, as _ZN23QDefaultAnimationDriver10startTimerEv
inline void QDefaultAnimationDriver::startTimer()
{
    // always use a precise timer to drive animations
    m_timer.start(m_unified_timer->timingInterval, Qt::PreciseTimer, this);
}

//  from src/corelib/animation/qabstractanimation.cpp, line 896, as _ZN23QDefaultAnimationDriver10timerEventEP11QTimerEvent
inline void QDefaultAnimationDriver::timerEvent(QTimerEvent *e)
{
    Q_ASSERT(e->id() == m_timer.id());
    Q_UNUSED(e); // if the assertions are disabled
    advance();
}

//  from src/corelib/animation/qabstractanimation.cpp, line 909, as _ZN23QDefaultAnimationDriver9stopTimerEv
inline void QDefaultAnimationDriver::stopTimer()
{
    m_timer.stop();
}

//  from src/corelib/animation/qabstractanimation.cpp, line 890, as _ZN23QDefaultAnimationDriverD0Ev
inline QDefaultAnimationDriver::~QDefaultAnimationDriver()
{
    disconnect(this, &QAnimationDriver::started, this, &QDefaultAnimationDriver::startTimer);
    disconnect(this, &QAnimationDriver::stopped, this, &QDefaultAnimationDriver::stopTimer);
}

//  from src/corelib/animation/qabstractanimation.cpp, line 883, as _ZN23QDefaultAnimationDriverC1EP13QUnifiedTimer
inline QDefaultAnimationDriver::QDefaultAnimationDriver(QUnifiedTimer *timer)
    : QAnimationDriver(nullptr), m_unified_timer(timer)
{
    connect(this, &QAnimationDriver::started, this, &QDefaultAnimationDriver::startTimer);
    connect(this, &QAnimationDriver::stopped, this, &QDefaultAnimationDriver::stopTimer);
}
//  -----------------------------------------------------------------------

//  Only a class built on QDefaultAnimationDriver may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQDefaultAnimationDriver : QDefaultAnimationDriver {
  using QDefaultAnimationDriver::timerEvent;
};

//  A QDefaultAnimationDriver that Python can take functions over in. Every QDefaultAnimationDriver
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef void (*CuteQDefaultAnimationDriverCall0)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef void (*CuteQDefaultAnimationDriverCall1)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef qint64 (*CuteQDefaultAnimationDriverCall2)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQDefaultAnimationDriverCall3)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQDefaultAnimationDriverCall4)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDefaultAnimationDriverCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDefaultAnimationDriverCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDefaultAnimationDriverCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDefaultAnimationDriverCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDefaultAnimationDriverCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDefaultAnimationDriverCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDefaultAnimationDriver : public QDefaultAnimationDriver {
public:
  using QDefaultAnimationDriver::QDefaultAnimationDriver;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN16QAnimationDriver7advanceEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK16QAnimationDriver7elapsedEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN16QAnimationDriver5startEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN16QAnimationDriver4stopEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
  //  void QDefaultAnimationDriver::timerEvent(QTimerEvent *e)
  void timerEvent(QTimerEvent *e) override {
    if (taken[0]) {
      int handled = 0;
      CuteQDefaultAnimationDriverCall0 call = reinterpret_cast<CuteQDefaultAnimationDriverCall0>(taken[0]);
      call(this, e, &handled);
      if (handled) return;
    }
    QDefaultAnimationDriver::timerEvent(e);
  }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(animation)
  //  void QAnimationDriver::advance()
  void advance() override {
    if (taken[1]) {
      int handled = 0;
      CuteQDefaultAnimationDriverCall1 call = reinterpret_cast<CuteQDefaultAnimationDriverCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QAnimationDriver::advance();
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  qint64 QAnimationDriver::elapsed() const
  qint64 elapsed() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQDefaultAnimationDriverCall2 call = reinterpret_cast<CuteQDefaultAnimationDriverCall2>(taken[2]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QAnimationDriver::elapsed();
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QAnimationDriver::start()
  void start() override {
    if (taken[3]) {
      int handled = 0;
      CuteQDefaultAnimationDriverCall3 call = reinterpret_cast<CuteQDefaultAnimationDriverCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QAnimationDriver::start();
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QAnimationDriver::stop()
  void stop() override {
    if (taken[4]) {
      int handled = 0;
      CuteQDefaultAnimationDriverCall4 call = reinterpret_cast<CuteQDefaultAnimationDriverCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QAnimationDriver::stop();
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQDefaultAnimationDriverCall5 call = reinterpret_cast<CuteQDefaultAnimationDriverCall5>(taken[5]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQDefaultAnimationDriverCall6 call = reinterpret_cast<CuteQDefaultAnimationDriverCall6>(taken[6]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQDefaultAnimationDriverCall7 call = reinterpret_cast<CuteQDefaultAnimationDriverCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQDefaultAnimationDriverCall8 call = reinterpret_cast<CuteQDefaultAnimationDriverCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQDefaultAnimationDriverCall9 call = reinterpret_cast<CuteQDefaultAnimationDriverCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQDefaultAnimationDriverCall10 call = reinterpret_cast<CuteQDefaultAnimationDriverCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QDefaultAnimationDriver::metaObject();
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
    return QDefaultAnimationDriver::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDefaultAnimationDriver::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QDefaultAnimationDriver10metaObjectEv(
    const QDefaultAnimationDriver *self) {
  return self->metaObject();
}

//  void *QDefaultAnimationDriver::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QDefaultAnimationDriver11qt_metacastEPKc(
    QDefaultAnimationDriver *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDefaultAnimationDriver::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QDefaultAnimationDriver11qt_metacallEN11QMetaObject4CallEiPPv(
    QDefaultAnimationDriver *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDefaultAnimationDriver::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QDefaultAnimationDriver2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDefaultAnimationDriver::tr(s, c, n));
}

//  QDefaultAnimationDriver::QDefaultAnimationDriver(QUnifiedTimer *timer)
extern "C" Q_DECL_EXPORT
QDefaultAnimationDriver *ritual_ZN23QDefaultAnimationDriverC1EP13QUnifiedTimer(
    QUnifiedTimer *timer) {
  return new CuteQDefaultAnimationDriver(timer);
}

//  QDefaultAnimationDriver::~QDefaultAnimationDriver()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDefaultAnimationDriverD1Ev(QDefaultAnimationDriver *self) {
  delete self;
}

//  void QDefaultAnimationDriver::timerEvent(QTimerEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDefaultAnimationDriver10timerEventEP11QTimerEvent(
    QDefaultAnimationDriver *self,
    QTimerEvent *e) {
  self->timerEvent(e);
}

//  void QDefaultAnimationDriver::startTimer()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDefaultAnimationDriver10startTimerEv(
    QDefaultAnimationDriver *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDefaultAnimationDriver")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "startTimer()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "startTimer()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QDefaultAnimationDriver::stopTimer()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDefaultAnimationDriver9stopTimerEv(
    QDefaultAnimationDriver *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDefaultAnimationDriver")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "stopTimer()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "stopTimer()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a Python function taken by a CuteQDefaultAnimationDriver, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDefaultAnimationDriver(
    QDefaultAnimationDriver *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDefaultAnimationDriver *>(self)->take(key, call);
}

//  the method list moc wrote for QDefaultAnimationDriver, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDefaultAnimationDriver() {
  return &QDefaultAnimationDriver::staticMetaObject;
}

//  void QDefaultAnimationDriver::timerEvent(QTimerEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QDefaultAnimationDriver10timerEventEP11QTimerEvent(
    QDefaultAnimationDriver *self,
    QTimerEvent *e) {
  static_cast<OwnQDefaultAnimationDriver *>(self)->OwnQDefaultAnimationDriver::timerEvent(
      e);
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  reads the data member QUnifiedTimer *
//      QDefaultAnimationDriver::m_unified_timer
extern "C" Q_DECL_EXPORT
QUnifiedTimer *ritual_get_23QDefaultAnimationDriver15m_unified_timer(
    QDefaultAnimationDriver *self) {
  return self->m_unified_timer;
}

//  writes the data member QUnifiedTimer *
//      QDefaultAnimationDriver::m_unified_timer
extern "C" Q_DECL_EXPORT
void ritual_set_23QDefaultAnimationDriver15m_unified_timer(
    QDefaultAnimationDriver *self,
    QUnifiedTimer *value) {
  self->m_unified_timer = value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
