//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qproperty.h>

//  QPropertyObserverBase::~QPropertyObserverBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPropertyObserverBaseD1Ev(QPropertyObserverBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPropertyObserverBase::QPropertyObserverBase()
extern "C" Q_DECL_EXPORT
QPropertyObserverBase *ritual_ZN21QPropertyObserverBaseC1Ev() {
  return new QPropertyObserverBase();
}

//  QPropertyObserverBase::QPropertyObserverBase(const QPropertyObserverBase
//      &other)
extern "C" Q_DECL_EXPORT
QPropertyObserverBase *ritual_ZN21QPropertyObserverBaseC1ERKS_(
    const QPropertyObserverBase *other) {
  return new QPropertyObserverBase(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPropertyObserverBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPropertyObserverBase() {
  return new QMetaType(QMetaType::fromType<QPropertyObserverBase>());
}
