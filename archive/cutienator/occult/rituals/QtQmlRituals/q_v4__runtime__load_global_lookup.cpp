//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4runtimeapi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ReturnedValue QV4::Runtime::LoadGlobalLookup::call(ExecutionEngine *a0,
//      Function *a1, int a2)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV47Runtime16LoadGlobalLookup4callEPNS_15ExecutionEngineEPNS_8FunctionEi(
    QV4::ExecutionEngine *a0,
    QV4::Function *a1,
    int a2) {
  return QV4::Runtime::LoadGlobalLookup::call(a0, a1, a2);
}

//  QV4::Runtime::LoadGlobalLookup::~LoadGlobalLookup()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime16LoadGlobalLookupD1Ev(
    QV4::Runtime::LoadGlobalLookup *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::LoadGlobalLookup::LoadGlobalLookup()
extern "C" Q_DECL_EXPORT
QV4::Runtime::LoadGlobalLookup *ritual_ZN3QV47Runtime16LoadGlobalLookupC1Ev() {
  return new QV4::Runtime::LoadGlobalLookup();
}

//  QV4::Runtime::LoadGlobalLookup::LoadGlobalLookup(const
//      QV4::Runtime::LoadGlobalLookup &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::LoadGlobalLookup *ritual_ZN3QV47Runtime16LoadGlobalLookupC1ERKS1_(
    const QV4::Runtime::LoadGlobalLookup *other) {
  return new QV4::Runtime::LoadGlobalLookup(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Runtime::LoadGlobalLookup, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Runtime_LoadGlobalLookup() {
  return new QMetaType(QMetaType::fromType<QV4::Runtime::LoadGlobalLookup>());
}
