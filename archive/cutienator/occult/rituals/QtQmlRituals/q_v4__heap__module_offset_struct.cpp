//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4module_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4module_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::ModuleOffsetStruct::~ModuleOffsetStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap18ModuleOffsetStructD1Ev(
    QV4::Heap::ModuleOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::ModuleOffsetStruct::ModuleOffsetStruct()
extern "C" Q_DECL_EXPORT
QV4::Heap::ModuleOffsetStruct *ritual_ZN3QV44Heap18ModuleOffsetStructC1Ev() {
  return new QV4::Heap::ModuleOffsetStruct();
}

//  QV4::Heap::ModuleOffsetStruct::ModuleOffsetStruct(const
//      QV4::Heap::ModuleOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::ModuleOffsetStruct *ritual_ZN3QV44Heap18ModuleOffsetStructC1ERKS1_(
    const QV4::Heap::ModuleOffsetStruct *other) {
  return new QV4::Heap::ModuleOffsetStruct(*other);
}

//  reads the data member ExecutableCompilationUnit *
//      QV4::Heap::ModuleOffsetStruct::unit
extern "C" Q_DECL_EXPORT
QV4::ExecutableCompilationUnit *ritual_get_3QV44Heap18ModuleOffsetStruct4unit(
    QV4::Heap::ModuleOffsetStruct *self) {
  return self->unit;
}

//  writes the data member ExecutableCompilationUnit *
//      QV4::Heap::ModuleOffsetStruct::unit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap18ModuleOffsetStruct4unit(
    QV4::Heap::ModuleOffsetStruct *self,
    QV4::ExecutableCompilationUnit *value) {
  self->unit = value;
}

//  reads the data member bool QV4::Heap::ModuleOffsetStruct::evaluated
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV44Heap18ModuleOffsetStruct9evaluated(
    QV4::Heap::ModuleOffsetStruct *self) {
  return self->evaluated;
}

//  writes the data member bool QV4::Heap::ModuleOffsetStruct::evaluated
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap18ModuleOffsetStruct9evaluated(
    QV4::Heap::ModuleOffsetStruct *self,
    bool value) {
  self->evaluated = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::ModuleOffsetStruct, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_ModuleOffsetStruct() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::ModuleOffsetStruct>());
}
