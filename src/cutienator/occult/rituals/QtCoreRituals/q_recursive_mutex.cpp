//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmutex.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by hand,
//  instances of templates of the class: 1. Kept as it is when the generator
//  runs again.
#include <QtCore/qglobal.h>
#if QT_CONFIG(thread) || defined(Q_QDOC)
#include <QtCore/qmutex.h>
#include <QtCore/qdeadlinetimer.h>
#include <chrono>

//  QRecursiveMutex::QRecursiveMutex()
extern "C" Q_DECL_EXPORT
QRecursiveMutex *ritual_ZN15QRecursiveMutexC1Ev() {
  return new QRecursiveMutex();
}

//  QRecursiveMutex::~QRecursiveMutex()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QRecursiveMutexD1Ev(QRecursiveMutex *self) {
  delete self;
}

//  void QRecursiveMutex::lock()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QRecursiveMutex4lockEv(QRecursiveMutex *self) {
  self->lock();
}

//  bool QRecursiveMutex::tryLock(int timeout)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QRecursiveMutex7tryLockEi(
    QRecursiveMutex *self,
    int timeout) {
  return self->tryLock(timeout);
}

//  bool QRecursiveMutex::tryLock(QDeadlineTimer timer)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QRecursiveMutex7tryLockE14QDeadlineTimer(
    QRecursiveMutex *self,
    const QDeadlineTimer *timer) {
  return self->tryLock(*timer);
}

//  void QRecursiveMutex::unlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QRecursiveMutex6unlockEv(QRecursiveMutex *self) {
  self->unlock();
}

//  bool QRecursiveMutex::try_lock()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QRecursiveMutex8try_lockEv(QRecursiveMutex *self) {
  return self->try_lock();
}

//  bool QRecursiveMutex::try_lock_for<long, std::ratio<1,
//      1000>>(std::chrono::duration<long, std::ratio<1, 1000>> duration)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QRecursiveMutex12try_lock_forIlSt5ratioILl1ELl1000EEEEbNSt6chrono8durationIT_T0_EE(
    QRecursiveMutex *self,
    long long duration) {
  return self->try_lock_for(std::chrono::milliseconds(duration));
}

#endif  // QT_CONFIG(thread) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(thread) || defined(Q_QDOC)

//  reads the data member uint QRecursiveMutex::count
extern "C" Q_DECL_EXPORT
uint ritual_get_15QRecursiveMutex5count(QRecursiveMutex *self) {
  return self->count;
}

//  writes the data member uint QRecursiveMutex::count
extern "C" Q_DECL_EXPORT
void ritual_set_15QRecursiveMutex5count(QRecursiveMutex *self, uint value) {
  self->count = value;
}

#endif  // QT_CONFIG(thread) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(thread) || defined(Q_QDOC)

//  the QMetaType of QRecursiveMutex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRecursiveMutex() {
  return new QMetaType(QMetaType::fromType<QRecursiveMutex>());
}

#endif  // QT_CONFIG(thread) || defined(Q_QDOC)
