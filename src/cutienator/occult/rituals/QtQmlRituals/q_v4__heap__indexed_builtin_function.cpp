//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4functionobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::Heap::IndexedBuiltinFunction::init(QV4::ExecutionEngine
//      *engine, qsizetype index, VTable::Call call)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap22IndexedBuiltinFunction4initEPNS_15ExecutionEngineExPFyPKNS_14FunctionObjectEPKNS_5ValueES9_iE(
    QV4::Heap::IndexedBuiltinFunction *self,
    QV4::ExecutionEngine *engine,
    qsizetype index,
    void *call) {
  self->init(engine, index, reinterpret_cast<QV4::VTable::Call>(call));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qsizetype QV4::Heap::IndexedBuiltinFunction::index
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_3QV44Heap22IndexedBuiltinFunction5index(
    QV4::Heap::IndexedBuiltinFunction *self) {
  return self->index;
}

//  writes the data member qsizetype QV4::Heap::IndexedBuiltinFunction::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap22IndexedBuiltinFunction5index(
    QV4::Heap::IndexedBuiltinFunction *self,
    qsizetype value) {
  self->index = value;
}
