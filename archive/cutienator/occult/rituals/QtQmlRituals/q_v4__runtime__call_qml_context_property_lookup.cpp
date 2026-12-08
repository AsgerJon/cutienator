//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4runtimeapi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ReturnedValue
//      QV4::Runtime::CallQmlContextPropertyLookup::call(ExecutionEngine *a0,
//      uint a1, Value *a2, int a3)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV47Runtime28CallQmlContextPropertyLookup4callEPNS_15ExecutionEngineEjPNS_5ValueEi(
    QV4::ExecutionEngine *a0,
    uint a1,
    QV4::Value *a2,
    int a3) {
  return QV4::Runtime::CallQmlContextPropertyLookup::call(a0, a1, a2, a3);
}

//  QV4::Runtime::CallQmlContextPropertyLookup::~CallQmlContextPropertyLookup
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime28CallQmlContextPropertyLookupD1Ev(
    QV4::Runtime::CallQmlContextPropertyLookup *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::CallQmlContextPropertyLookup::CallQmlContextPropertyLookup(
//      )
extern "C" Q_DECL_EXPORT
QV4::Runtime::CallQmlContextPropertyLookup *ritual_ZN3QV47Runtime28CallQmlContextPropertyLookupC1Ev() {
  return new QV4::Runtime::CallQmlContextPropertyLookup();
}

//  QV4::Runtime::CallQmlContextPropertyLookup::CallQmlContextPropertyLookup(
//      const QV4::Runtime::CallQmlContextPropertyLookup &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::CallQmlContextPropertyLookup *ritual_ZN3QV47Runtime28CallQmlContextPropertyLookupC1ERKS1_(
    const QV4::Runtime::CallQmlContextPropertyLookup *other) {
  return new QV4::Runtime::CallQmlContextPropertyLookup(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Runtime::CallQmlContextPropertyLookup, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Runtime_CallQmlContextPropertyLookup() {
  return new QMetaType(QMetaType::fromType<QV4::Runtime::CallQmlContextPropertyLookup>());
}
