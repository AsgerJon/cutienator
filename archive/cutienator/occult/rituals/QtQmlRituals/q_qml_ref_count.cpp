//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlrefcount_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlrefcount_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlRefCount::QQmlRefCount()
extern "C" Q_DECL_EXPORT
QQmlRefCount *ritual_ZN12QQmlRefCountC1Ev() {
  return new QQmlRefCount();
}

//  void QQmlRefCount::addref() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12QQmlRefCount6addrefEv(const QQmlRefCount *self) {
  self->addref();
}

//  int QQmlRefCount::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QQmlRefCount5countEv(const QQmlRefCount *self) {
  return self->count();
}

//  QQmlRefCount::~QQmlRefCount()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlRefCountD1Ev(QQmlRefCount *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt QQmlRefCount::refCount
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_12QQmlRefCount8refCount(QQmlRefCount *self) {
  return &self->refCount;
}

//  writes the data member QAtomicInt QQmlRefCount::refCount
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlRefCount8refCount(
    QQmlRefCount *self,
    const QAtomicInt *value) {
  self->refCount = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlRefCount, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlRefCount() {
  return new QMetaType(QMetaType::fromType<QQmlRefCount>());
}
