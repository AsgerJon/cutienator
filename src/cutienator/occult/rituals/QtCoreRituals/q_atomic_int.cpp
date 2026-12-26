//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qatomic.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-26 (the ledger's P325): ritual_cute_atomic_int.
#include <QtCore/qatomic.h>
#include <QtCore/qmetatype.h>

//  QAtomicInt::QAtomicInt(int value)
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_ZN10QAtomicIntC1Ei(int value) {
  return new QAtomicInt(value);
}

//  QAtomicInt::QAtomicInt(const QAtomicInt &other)
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_ZN10QAtomicIntC1ERKS_(const QAtomicInt *other) {
  return new QAtomicInt(*other);
}

//  QAtomicInt::~QAtomicInt()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAtomicIntD1Ev(QAtomicInt *self) {
  delete self;
}

//  the QMetaType of QAtomicInt, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAtomicInt() {
  return new QMetaType(QMetaType::fromType<QAtomicInt>());
}

//  All a QAtomicInt can do, by a number for each: what it held before, or
//  what 'ref', 'deref' and 'testAndSet' say. The strictest of the four orders
//  Qt has names for, which is right for each. By hand on 2026-12-26 (the
//  ledger's P325).
extern "C" Q_DECL_EXPORT
int ritual_cute_atomic_int(QAtomicInt *self, int what, int one, int other) {
  switch (what) {
    case 0: return self->loadAcquire();
    case 1: self->storeRelease(one); return 0;
    case 2: return self->ref();
    case 3: return self->deref();
    case 4: return self->testAndSetOrdered(one, other);
    case 5: return self->fetchAndStoreOrdered(one);
    case 6: return self->fetchAndAddOrdered(one);
    case 7: return self->fetchAndSubOrdered(one);
    case 8: return self->fetchAndAndOrdered(one);
    case 9: return self->fetchAndOrOrdered(one);
    case 10: return self->fetchAndXorOrdered(one);
    case 11: return QAtomicInt::isReferenceCountingNative();
    case 12: return QAtomicInt::isReferenceCountingWaitFree();
    case 13: return QAtomicInt::isTestAndSetNative();
    case 14: return QAtomicInt::isTestAndSetWaitFree();
    case 15: return QAtomicInt::isFetchAndStoreNative();
    case 16: return QAtomicInt::isFetchAndStoreWaitFree();
    case 17: return QAtomicInt::isFetchAndAddNative();
    case 18: return QAtomicInt::isFetchAndAddWaitFree();
  }
  return 0;
}
