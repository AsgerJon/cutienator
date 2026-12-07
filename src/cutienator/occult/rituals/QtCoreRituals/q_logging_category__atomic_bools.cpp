//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qloggingcategory.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qloggingcategory.h>

//  QLoggingCategory::AtomicBools::AtomicBools()
extern "C" Q_DECL_EXPORT
QLoggingCategory::AtomicBools *ritual_ZN16QLoggingCategory11AtomicBoolsC1Ev() {
  return new QLoggingCategory::AtomicBools();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLoggingCategory::AtomicBools, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLoggingCategory_AtomicBools() {
  return new QMetaType(QMetaType::fromType<QLoggingCategory::AtomicBools>());
}
