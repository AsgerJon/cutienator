//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4writebarrier_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4writebarrier_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::WriteBarrier::HeapObjectWrapperBase::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412WriteBarrier21HeapObjectWrapperBase5clearEv(
    QV4::WriteBarrier::HeapObjectWrapperBase *self) {
  self->clear();
}

//  QV4::WriteBarrier::HeapObjectWrapperBase::~HeapObjectWrapperBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412WriteBarrier21HeapObjectWrapperBaseD1Ev(
    QV4::WriteBarrier::HeapObjectWrapperBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::WriteBarrier::HeapObjectWrapperBase::HeapObjectWrapperBase()
extern "C" Q_DECL_EXPORT
QV4::WriteBarrier::HeapObjectWrapperBase *ritual_ZN3QV412WriteBarrier21HeapObjectWrapperBaseC1Ev() {
  return new QV4::WriteBarrier::HeapObjectWrapperBase();
}

//  QV4::WriteBarrier::HeapObjectWrapperBase::HeapObjectWrapperBase(const
//      QV4::WriteBarrier::HeapObjectWrapperBase &other)
extern "C" Q_DECL_EXPORT
QV4::WriteBarrier::HeapObjectWrapperBase *ritual_ZN3QV412WriteBarrier21HeapObjectWrapperBaseC1ERKS1_(
    const QV4::WriteBarrier::HeapObjectWrapperBase *other) {
  return new QV4::WriteBarrier::HeapObjectWrapperBase(*other);
}

//  reads the data member PointerWrapper
//      QV4::WriteBarrier::HeapObjectWrapperBase::wrapped
extern "C" Q_DECL_EXPORT
QV4::WriteBarrier::HeapObjectWrapperBase::PointerWrapper ritual_get_3QV412WriteBarrier21HeapObjectWrapperBase7wrapped(
    QV4::WriteBarrier::HeapObjectWrapperBase *self) {
  return self->wrapped;
}

//  writes the data member PointerWrapper
//      QV4::WriteBarrier::HeapObjectWrapperBase::wrapped
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412WriteBarrier21HeapObjectWrapperBase7wrapped(
    QV4::WriteBarrier::HeapObjectWrapperBase *self,
    QV4::WriteBarrier::HeapObjectWrapperBase::PointerWrapper value) {
  self->wrapped = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::WriteBarrier::HeapObjectWrapperBase, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_WriteBarrier_HeapObjectWrapperBase() {
  return new QMetaType(QMetaType::fromType<QV4::WriteBarrier::HeapObjectWrapperBase>());
}
