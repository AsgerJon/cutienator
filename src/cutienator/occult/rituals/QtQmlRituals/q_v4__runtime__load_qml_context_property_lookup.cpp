//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ReturnedValue
//      QV4::Runtime::LoadQmlContextPropertyLookup::call(ExecutionEngine *a0,
//      uint a1)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV47Runtime28LoadQmlContextPropertyLookup4callEPNS_15ExecutionEngineEj(
    QV4::ExecutionEngine *a0,
    uint a1) {
  return QV4::Runtime::LoadQmlContextPropertyLookup::call(a0, a1);
}

//  QV4::Runtime::LoadQmlContextPropertyLookup::~LoadQmlContextPropertyLookup
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47Runtime28LoadQmlContextPropertyLookupD1Ev(
    QV4::Runtime::LoadQmlContextPropertyLookup *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Runtime::LoadQmlContextPropertyLookup::LoadQmlContextPropertyLookup(
//      )
extern "C" Q_DECL_EXPORT
QV4::Runtime::LoadQmlContextPropertyLookup *ritual_ZN3QV47Runtime28LoadQmlContextPropertyLookupC1Ev() {
  return new QV4::Runtime::LoadQmlContextPropertyLookup();
}

//  QV4::Runtime::LoadQmlContextPropertyLookup::LoadQmlContextPropertyLookup(
//      const QV4::Runtime::LoadQmlContextPropertyLookup &other)
extern "C" Q_DECL_EXPORT
QV4::Runtime::LoadQmlContextPropertyLookup *ritual_ZN3QV47Runtime28LoadQmlContextPropertyLookupC1ERKS1_(
    const QV4::Runtime::LoadQmlContextPropertyLookup *other) {
  return new QV4::Runtime::LoadQmlContextPropertyLookup(*other);
}
