//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qloggingcategory.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qloggingcategory.h>

//  QLoggingCategory::UnregisteredInitialization::UnregisteredInitialization(
//      )
extern "C" Q_DECL_EXPORT
QLoggingCategory::UnregisteredInitialization *ritual_ZN16QLoggingCategory26UnregisteredInitializationC1Ev() {
  return new QLoggingCategory::UnregisteredInitialization();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QLoggingCategory::UnregisteredInitialization::~UnregisteredInitialization
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLoggingCategory26UnregisteredInitializationD1Ev(
    QLoggingCategory::UnregisteredInitialization *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLoggingCategory::UnregisteredInitialization, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLoggingCategory_UnregisteredInitialization() {
  return new QMetaType(QMetaType::fromType<QLoggingCategory::UnregisteredInitialization>());
}
