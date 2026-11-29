//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4module_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4module_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::ModuleData::~ModuleData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap10ModuleDataD1Ev(QV4::Heap::ModuleData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::ModuleData::ModuleData()
extern "C" Q_DECL_EXPORT
QV4::Heap::ModuleData *ritual_ZN3QV44Heap10ModuleDataC1Ev() {
  return new QV4::Heap::ModuleData();
}

//  QV4::Heap::ModuleData::ModuleData(const QV4::Heap::ModuleData &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::ModuleData *ritual_ZN3QV44Heap10ModuleDataC1ERKS1_(
    const QV4::Heap::ModuleData *other) {
  return new QV4::Heap::ModuleData(*other);
}

//  reads the data member ExecutableCompilationUnit *
//      QV4::Heap::ModuleData::unit
extern "C" Q_DECL_EXPORT
QV4::ExecutableCompilationUnit *ritual_get_3QV44Heap10ModuleData4unit(
    QV4::Heap::ModuleData *self) {
  return self->unit;
}

//  writes the data member ExecutableCompilationUnit *
//      QV4::Heap::ModuleData::unit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap10ModuleData4unit(
    QV4::Heap::ModuleData *self,
    QV4::ExecutableCompilationUnit *value) {
  self->unit = value;
}

//  reads the data member bool QV4::Heap::ModuleData::evaluated
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV44Heap10ModuleData9evaluated(
    QV4::Heap::ModuleData *self) {
  return self->evaluated;
}

//  writes the data member bool QV4::Heap::ModuleData::evaluated
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap10ModuleData9evaluated(
    QV4::Heap::ModuleData *self,
    bool value) {
  self->evaluated = value;
}
