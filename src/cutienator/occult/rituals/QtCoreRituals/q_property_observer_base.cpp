//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qproperty.h>
#include <QtCore/qmetatype.h>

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

//  QPropertyObserverBase::~QPropertyObserverBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPropertyObserverBaseD1Ev(QPropertyObserverBase *self) {
  delete self;
}

//  the QMetaType of QPropertyObserverBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPropertyObserverBase() {
  return new QMetaType(QMetaType::fromType<QPropertyObserverBase>());
}
