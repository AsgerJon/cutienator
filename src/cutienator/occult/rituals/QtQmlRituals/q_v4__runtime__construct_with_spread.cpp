//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4runtimeapi_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ReturnedValue QV4::Runtime::ConstructWithSpread::call(ExecutionEngine
//      *a0, const Value &a1, const Value &a2, Value *a3, int a4)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV47Runtime19ConstructWithSpread4callEPNS_15ExecutionEngineERKNS_5ValueES6_PS4_i(
    QV4::ExecutionEngine *a0,
    const QV4::Value *a1,
    const QV4::Value *a2,
    QV4::Value *a3,
    int a4) {
  return QV4::Runtime::ConstructWithSpread::call(a0, *a1, *a2, a3, a4);
}

//  QV4::Runtime::ConstructWithSpread::~ConstructWithSpread()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime19ConstructWithSpreadD1Ev(
    QV4::Runtime::ConstructWithSpread *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::ConstructWithSpread::ConstructWithSpread()
extern "C" Q_DECL_EXPORT
QV4::Runtime::ConstructWithSpread *ritual_ZN3QV47Runtime19ConstructWithSpreadC1Ev() {
  return new QV4::Runtime::ConstructWithSpread();
}

//  QV4::Runtime::ConstructWithSpread::ConstructWithSpread(const
//      QV4::Runtime::ConstructWithSpread &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::ConstructWithSpread *ritual_ZN3QV47Runtime19ConstructWithSpreadC1ERKS1_(
    const QV4::Runtime::ConstructWithSpread *other) {
  return new QV4::Runtime::ConstructWithSpread(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Runtime::ConstructWithSpread, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Runtime_ConstructWithSpread() {
  return new QMetaType(QMetaType::fromType<QV4::Runtime::ConstructWithSpread>());
}
