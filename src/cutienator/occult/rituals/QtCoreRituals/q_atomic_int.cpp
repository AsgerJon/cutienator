//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qatomic.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qatomic.h>

//  QAtomicInt::QAtomicInt(int value)
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_ZN10QAtomicIntC1Ei(int value) {
  return new QAtomicInt(value);
}

//  QAtomicInt::~QAtomicInt()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAtomicIntD1Ev(QAtomicInt *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAtomicInt::QAtomicInt(const QAtomicInt &other)
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_ZN10QAtomicIntC1ERKS_(const QAtomicInt *other) {
  return new QAtomicInt(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAtomicInt, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAtomicInt() {
  return new QMetaType(QMetaType::fromType<QAtomicInt>());
}
