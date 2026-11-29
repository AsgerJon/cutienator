//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4functionobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::FunctionObjectOffsetStruct::~FunctionObjectOffsetStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap26FunctionObjectOffsetStructD1Ev(
    QV4::Heap::FunctionObjectOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::FunctionObjectOffsetStruct::FunctionObjectOffsetStruct()
extern "C" Q_DECL_EXPORT
QV4::Heap::FunctionObjectOffsetStruct *ritual_ZN3QV44Heap26FunctionObjectOffsetStructC1Ev() {
  return new QV4::Heap::FunctionObjectOffsetStruct();
}

//  QV4::Heap::FunctionObjectOffsetStruct::FunctionObjectOffsetStruct(const
//      QV4::Heap::FunctionObjectOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::FunctionObjectOffsetStruct *ritual_ZN3QV44Heap26FunctionObjectOffsetStructC1ERKS1_(
    const QV4::Heap::FunctionObjectOffsetStruct *other) {
  return new QV4::Heap::FunctionObjectOffsetStruct(*other);
}
