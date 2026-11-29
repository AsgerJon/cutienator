//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4functionobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::DynamicFunctionObjectData::~DynamicFunctionObjectData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap25DynamicFunctionObjectDataD1Ev(
    QV4::Heap::DynamicFunctionObjectData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::DynamicFunctionObjectData::DynamicFunctionObjectData()
extern "C" Q_DECL_EXPORT
QV4::Heap::DynamicFunctionObjectData *ritual_ZN3QV44Heap25DynamicFunctionObjectDataC1Ev() {
  return new QV4::Heap::DynamicFunctionObjectData();
}

//  QV4::Heap::DynamicFunctionObjectData::DynamicFunctionObjectData(const
//      QV4::Heap::DynamicFunctionObjectData &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::DynamicFunctionObjectData *ritual_ZN3QV44Heap25DynamicFunctionObjectDataC1ERKS1_(
    const QV4::Heap::DynamicFunctionObjectData *other) {
  return new QV4::Heap::DynamicFunctionObjectData(*other);
}

//  reads the data member VTable::Call
//      QV4::Heap::DynamicFunctionObjectData::jsCall
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV44Heap25DynamicFunctionObjectData6jsCall(
    QV4::Heap::DynamicFunctionObjectData *self) {
  return reinterpret_cast<void *>(self->jsCall);
}

//  writes the data member VTable::Call
//      QV4::Heap::DynamicFunctionObjectData::jsCall
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap25DynamicFunctionObjectData6jsCall(
    QV4::Heap::DynamicFunctionObjectData *self,
    void *value) {
  self->jsCall = reinterpret_cast<QV4::VTable::Call>(value);
}
