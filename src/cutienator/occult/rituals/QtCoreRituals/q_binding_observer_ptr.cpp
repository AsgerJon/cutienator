//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QBindingObserverPtr::QBindingObserverPtr()
extern "C" Q_DECL_EXPORT
QBindingObserverPtr *ritual_ZN19QBindingObserverPtrC1Ev() {
  return new QBindingObserverPtr();
}

//  void QBindingObserverPtr::swap(QBindingObserverPtr &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QBindingObserverPtr4swapERS_(
    QBindingObserverPtr *self,
    QBindingObserverPtr *other) {
  self->swap(*other);
}

//  QBindingObserverPtr::QBindingObserverPtr(QBindingObserverPtr &&other)
extern "C" Q_DECL_EXPORT
QBindingObserverPtr *ritual_ZN19QBindingObserverPtrC1EOS_(
    QBindingObserverPtr *other) {
  return new QBindingObserverPtr(std::move(*other));
}

//  QBindingObserverPtr &QBindingObserverPtr::operator=(QBindingObserverPtr
//      &&other)
extern "C" Q_DECL_EXPORT
QBindingObserverPtr *ritual_ZN19QBindingObserverPtraSEOS_(
    QBindingObserverPtr *self,
    QBindingObserverPtr *other) {
  return &(self->operator=(std::move(*other)));
}

//  QBindingObserverPtr::QBindingObserverPtr(QPropertyObserver *observer)
extern "C" Q_DECL_EXPORT
QBindingObserverPtr *ritual_ZN19QBindingObserverPtrC1EP17QPropertyObserver(
    QPropertyObserver *observer) {
  return new QBindingObserverPtr(observer);
}

//  QBindingObserverPtr::~QBindingObserverPtr()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QBindingObserverPtrD1Ev(QBindingObserverPtr *self) {
  delete self;
}

//  QPropertyBindingPrivate *QBindingObserverPtr::binding() const
extern "C" Q_DECL_EXPORT
QPropertyBindingPrivate *ritual_ZNK19QBindingObserverPtr7bindingEv(
    const QBindingObserverPtr *self) {
  return self->binding();
}

//  QPropertyObserver *QBindingObserverPtr::operator->()
extern "C" Q_DECL_EXPORT
QPropertyObserver *ritual_ZN19QBindingObserverPtrptEv(
    QBindingObserverPtr *self) {
  return self->operator->();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPropertyObserver * QBindingObserverPtr::d
extern "C" Q_DECL_EXPORT
QPropertyObserver *ritual_get_19QBindingObserverPtr1d(
    QBindingObserverPtr *self) {
  return self->d;
}

//  writes the data member QPropertyObserver * QBindingObserverPtr::d
extern "C" Q_DECL_EXPORT
void ritual_set_19QBindingObserverPtr1d(
    QBindingObserverPtr *self,
    QPropertyObserver *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBindingObserverPtr, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBindingObserverPtr() {
  return new QMetaType(QMetaType::fromType<QBindingObserverPtr>());
}
