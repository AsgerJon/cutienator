//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qsharedmemory_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(sharedmemory)
#if QT_CONFIG(systemsemaphore)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qsharedmemory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSharedMemoryLocker::QSharedMemoryLocker(QSharedMemory *sharedMemory)
extern "C" Q_DECL_EXPORT
QSharedMemoryLocker *ritual_ZN19QSharedMemoryLockerC1EP13QSharedMemory(
    QSharedMemory *sharedMemory) {
  return new QSharedMemoryLocker(sharedMemory);
}

//  QSharedMemoryLocker::QSharedMemoryLocker(QSharedMemoryLocker &&other)
extern "C" Q_DECL_EXPORT
QSharedMemoryLocker *ritual_ZN19QSharedMemoryLockerC1EOS_(
    QSharedMemoryLocker *other) {
  return new QSharedMemoryLocker(std::move(*other));
}

//  QSharedMemoryLocker &QSharedMemoryLocker::operator=(QSharedMemoryLocker
//      &&other)
extern "C" Q_DECL_EXPORT
QSharedMemoryLocker *ritual_ZN19QSharedMemoryLockeraSEOS_(
    QSharedMemoryLocker *self,
    QSharedMemoryLocker *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QSharedMemoryLocker::swap(QSharedMemoryLocker &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSharedMemoryLocker4swapERS_(
    QSharedMemoryLocker *self,
    QSharedMemoryLocker *other) {
  self->swap(*other);
}

//  QSharedMemoryLocker::~QSharedMemoryLocker()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSharedMemoryLockerD1Ev(QSharedMemoryLocker *self) {
  delete self;
}

//  bool QSharedMemoryLocker::lock()
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QSharedMemoryLocker4lockEv(QSharedMemoryLocker *self) {
  return self->lock();
}

#endif  // QT_CONFIG(systemsemaphore)
#endif  // QT_CONFIG(sharedmemory)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(sharedmemory)
#if QT_CONFIG(systemsemaphore)

//  reads the data member QSharedMemory * QSharedMemoryLocker::q_sm
extern "C" Q_DECL_EXPORT
QSharedMemory *ritual_get_19QSharedMemoryLocker4q_sm(
    QSharedMemoryLocker *self) {
  return self->q_sm;
}

//  writes the data member QSharedMemory * QSharedMemoryLocker::q_sm
extern "C" Q_DECL_EXPORT
void ritual_set_19QSharedMemoryLocker4q_sm(
    QSharedMemoryLocker *self,
    QSharedMemory *value) {
  self->q_sm = value;
}

#endif  // QT_CONFIG(systemsemaphore)
#endif  // QT_CONFIG(sharedmemory)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(sharedmemory)
#if QT_CONFIG(systemsemaphore)

//  the QMetaType of QSharedMemoryLocker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSharedMemoryLocker() {
  return new QMetaType(QMetaType::fromType<QSharedMemoryLocker>());
}

#endif  // QT_CONFIG(systemsemaphore)
#endif  // QT_CONFIG(sharedmemory)
