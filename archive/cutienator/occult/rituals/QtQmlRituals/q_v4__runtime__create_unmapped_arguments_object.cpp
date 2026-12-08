//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4runtimeapi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ReturnedValue
//      QV4::Runtime::CreateUnmappedArgumentsObject::call(ExecutionEngine
//      *a0)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV47Runtime29CreateUnmappedArgumentsObject4callEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *a0) {
  return QV4::Runtime::CreateUnmappedArgumentsObject::call(a0);
}

//  QV4::Runtime::CreateUnmappedArgumentsObject::~CreateUnmappedArgumentsObje
//      ct()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime29CreateUnmappedArgumentsObjectD1Ev(
    QV4::Runtime::CreateUnmappedArgumentsObject *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::CreateUnmappedArgumentsObject::CreateUnmappedArgumentsObjec
//      t()
extern "C" Q_DECL_EXPORT
QV4::Runtime::CreateUnmappedArgumentsObject *ritual_ZN3QV47Runtime29CreateUnmappedArgumentsObjectC1Ev() {
  return new QV4::Runtime::CreateUnmappedArgumentsObject();
}

//  QV4::Runtime::CreateUnmappedArgumentsObject::CreateUnmappedArgumentsObjec
//      t(const QV4::Runtime::CreateUnmappedArgumentsObject &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::CreateUnmappedArgumentsObject *ritual_ZN3QV47Runtime29CreateUnmappedArgumentsObjectC1ERKS1_(
    const QV4::Runtime::CreateUnmappedArgumentsObject *other) {
  return new QV4::Runtime::CreateUnmappedArgumentsObject(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Runtime::CreateUnmappedArgumentsObject, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Runtime_CreateUnmappedArgumentsObject() {
  return new QMetaType(QMetaType::fromType<QV4::Runtime::CreateUnmappedArgumentsObject>());
}
