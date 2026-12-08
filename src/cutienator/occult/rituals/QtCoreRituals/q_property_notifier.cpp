//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost.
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
