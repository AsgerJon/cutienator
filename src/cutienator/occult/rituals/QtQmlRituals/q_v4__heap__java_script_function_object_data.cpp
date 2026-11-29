//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4functionobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::JavaScriptFunctionObjectData::~JavaScriptFunctionObjectData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap28JavaScriptFunctionObjectDataD1Ev(
    QV4::Heap::JavaScriptFunctionObjectData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::JavaScriptFunctionObjectData::JavaScriptFunctionObjectData()
extern "C" Q_DECL_EXPORT
QV4::Heap::JavaScriptFunctionObjectData *ritual_ZN3QV44Heap28JavaScriptFunctionObjectDataC1Ev() {
  return new QV4::Heap::JavaScriptFunctionObjectData();
}

//  QV4::Heap::JavaScriptFunctionObjectData::JavaScriptFunctionObjectData(con
//      st QV4::Heap::JavaScriptFunctionObjectData &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::JavaScriptFunctionObjectData *ritual_ZN3QV44Heap28JavaScriptFunctionObjectDataC1ERKS1_(
    const QV4::Heap::JavaScriptFunctionObjectData *other) {
  return new QV4::Heap::JavaScriptFunctionObjectData(*other);
}

//  reads the data member Function *
//      QV4::Heap::JavaScriptFunctionObjectData::function
extern "C" Q_DECL_EXPORT
QV4::Function *ritual_get_3QV44Heap28JavaScriptFunctionObjectData8function(
    QV4::Heap::JavaScriptFunctionObjectData *self) {
  return self->function;
}

//  writes the data member Function *
//      QV4::Heap::JavaScriptFunctionObjectData::function
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap28JavaScriptFunctionObjectData8function(
    QV4::Heap::JavaScriptFunctionObjectData *self,
    QV4::Function *value) {
  self->function = value;
}
