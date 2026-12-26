//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qproperty.h, Qt 6.12.0.
//  Edited by hand on 2026-12-26 (the ledger's P381): its destructor.
#include <QtCore/qproperty.h>
#include <QtCore/qmetatype.h>

//  QPropertyNotifier::QPropertyNotifier()
extern "C" Q_DECL_EXPORT
QPropertyNotifier *ritual_ZN17QPropertyNotifierC1Ev() {
  return new QPropertyNotifier();
}

//  the QMetaType of QPropertyNotifier, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPropertyNotifier() {
  return new QMetaType(QMetaType::fromType<QPropertyNotifier>());
}

//  QPropertyNotifier::~QPropertyNotifier(). By hand on 2026-12-26 (the
//      ledger's P381).
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPropertyNotifierD1Ev(QPropertyNotifier *self) {
  delete self;
}
