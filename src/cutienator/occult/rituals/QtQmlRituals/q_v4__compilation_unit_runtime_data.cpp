//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4executablecompilationunit_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4executablecompilationunit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::CompilationUnitRuntimeData::~CompilationUnitRuntimeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV426CompilationUnitRuntimeDataD1Ev(
    QV4::CompilationUnitRuntimeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4function_p.h>
#include <QtQml/private/qv4internalclass_p.h>
#include <QtQml/private/qv4object_p.h>
#include <QtCore/qlist.h>

//  QV4::CompilationUnitRuntimeData::CompilationUnitRuntimeData()
extern "C" Q_DECL_EXPORT
QV4::CompilationUnitRuntimeData *ritual_ZN3QV426CompilationUnitRuntimeDataC1Ev() {
  return new QV4::CompilationUnitRuntimeData();
}

//  QV4::CompilationUnitRuntimeData::CompilationUnitRuntimeData(const
//      QV4::CompilationUnitRuntimeData &other)
extern "C" Q_DECL_EXPORT
QV4::CompilationUnitRuntimeData *ritual_ZN3QV426CompilationUnitRuntimeDataC1ERKS0_(
    const QV4::CompilationUnitRuntimeData *other) {
  return new QV4::CompilationUnitRuntimeData(*other);
}

//  reads the data member Heap::String **
//      QV4::CompilationUnitRuntimeData::runtimeStrings
extern "C" Q_DECL_EXPORT
QV4::Heap::String **ritual_get_3QV426CompilationUnitRuntimeData14runtimeStrings(
    QV4::CompilationUnitRuntimeData *self) {
  return self->runtimeStrings;
}

//  writes the data member Heap::String **
//      QV4::CompilationUnitRuntimeData::runtimeStrings
extern "C" Q_DECL_EXPORT
void ritual_set_3QV426CompilationUnitRuntimeData14runtimeStrings(
    QV4::CompilationUnitRuntimeData *self,
    QV4::Heap::String **value) {
  self->runtimeStrings = value;
}

//  reads the data member const StaticValue *
//      QV4::CompilationUnitRuntimeData::constants
extern "C" Q_DECL_EXPORT
const QV4::StaticValue *ritual_get_3QV426CompilationUnitRuntimeData9constants(
    QV4::CompilationUnitRuntimeData *self) {
  return self->constants;
}

//  writes the data member const StaticValue *
//      QV4::CompilationUnitRuntimeData::constants
extern "C" Q_DECL_EXPORT
void ritual_set_3QV426CompilationUnitRuntimeData9constants(
    QV4::CompilationUnitRuntimeData *self,
    const QV4::StaticValue *value) {
  self->constants = value;
}

//  reads the data member QV4::StaticValue *
//      QV4::CompilationUnitRuntimeData::runtimeRegularExpressions
extern "C" Q_DECL_EXPORT
QV4::StaticValue *ritual_get_3QV426CompilationUnitRuntimeData25runtimeRegularExpressions(
    QV4::CompilationUnitRuntimeData *self) {
  return self->runtimeRegularExpressions;
}

//  writes the data member QV4::StaticValue *
//      QV4::CompilationUnitRuntimeData::runtimeRegularExpressions
extern "C" Q_DECL_EXPORT
void ritual_set_3QV426CompilationUnitRuntimeData25runtimeRegularExpressions(
    QV4::CompilationUnitRuntimeData *self,
    QV4::StaticValue *value) {
  self->runtimeRegularExpressions = value;
}

//  reads the data member Heap::InternalClass **
//      QV4::CompilationUnitRuntimeData::runtimeClasses
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass **ritual_get_3QV426CompilationUnitRuntimeData14runtimeClasses(
    QV4::CompilationUnitRuntimeData *self) {
  return self->runtimeClasses;
}

//  writes the data member Heap::InternalClass **
//      QV4::CompilationUnitRuntimeData::runtimeClasses
extern "C" Q_DECL_EXPORT
void ritual_set_3QV426CompilationUnitRuntimeData14runtimeClasses(
    QV4::CompilationUnitRuntimeData *self,
    QV4::Heap::InternalClass **value) {
  self->runtimeClasses = value;
}

//  reads the data member const StaticValue **
//      QV4::CompilationUnitRuntimeData::imports
extern "C" Q_DECL_EXPORT
const QV4::StaticValue **ritual_get_3QV426CompilationUnitRuntimeData7imports(
    QV4::CompilationUnitRuntimeData *self) {
  return self->imports;
}

//  writes the data member const StaticValue **
//      QV4::CompilationUnitRuntimeData::imports
extern "C" Q_DECL_EXPORT
void ritual_set_3QV426CompilationUnitRuntimeData7imports(
    QV4::CompilationUnitRuntimeData *self,
    const QV4::StaticValue **value) {
  self->imports = value;
}

//  reads the data member QV4::Lookup *
//      QV4::CompilationUnitRuntimeData::runtimeLookups
extern "C" Q_DECL_EXPORT
QV4::Lookup *ritual_get_3QV426CompilationUnitRuntimeData14runtimeLookups(
    QV4::CompilationUnitRuntimeData *self) {
  return self->runtimeLookups;
}

//  writes the data member QV4::Lookup *
//      QV4::CompilationUnitRuntimeData::runtimeLookups
extern "C" Q_DECL_EXPORT
void ritual_set_3QV426CompilationUnitRuntimeData14runtimeLookups(
    QV4::CompilationUnitRuntimeData *self,
    QV4::Lookup *value) {
  self->runtimeLookups = value;
}

//  reads the data member QList<QV4::Function *>
//      QV4::CompilationUnitRuntimeData::runtimeFunctions
extern "C" Q_DECL_EXPORT
QList<QV4::Function *> *ritual_get_3QV426CompilationUnitRuntimeData16runtimeFunctions(
    QV4::CompilationUnitRuntimeData *self) {
  return &self->runtimeFunctions;
}

//  writes the data member QList<QV4::Function *>
//      QV4::CompilationUnitRuntimeData::runtimeFunctions
extern "C" Q_DECL_EXPORT
void ritual_set_3QV426CompilationUnitRuntimeData16runtimeFunctions(
    QV4::CompilationUnitRuntimeData *self,
    const QList<QV4::Function *> *value) {
  self->runtimeFunctions = *value;
}

//  reads the data member QList<QV4::Heap::InternalClass *>
//      QV4::CompilationUnitRuntimeData::runtimeBlocks
extern "C" Q_DECL_EXPORT
QList<QV4::Heap::InternalClass *> *ritual_get_3QV426CompilationUnitRuntimeData13runtimeBlocks(
    QV4::CompilationUnitRuntimeData *self) {
  return &self->runtimeBlocks;
}

//  writes the data member QList<QV4::Heap::InternalClass *>
//      QV4::CompilationUnitRuntimeData::runtimeBlocks
extern "C" Q_DECL_EXPORT
void ritual_set_3QV426CompilationUnitRuntimeData13runtimeBlocks(
    QV4::CompilationUnitRuntimeData *self,
    const QList<QV4::Heap::InternalClass *> *value) {
  self->runtimeBlocks = *value;
}

//  reads the data member QList<QV4::Heap::Object *>
//      QV4::CompilationUnitRuntimeData::templateObjects
extern "C" Q_DECL_EXPORT
QList<QV4::Heap::Object *> *ritual_get_3QV426CompilationUnitRuntimeData15templateObjects(
    QV4::CompilationUnitRuntimeData *self) {
  return &self->templateObjects;
}

//  writes the data member QList<QV4::Heap::Object *>
//      QV4::CompilationUnitRuntimeData::templateObjects
extern "C" Q_DECL_EXPORT
void ritual_set_3QV426CompilationUnitRuntimeData15templateObjects(
    QV4::CompilationUnitRuntimeData *self,
    const QList<QV4::Heap::Object *> *value) {
  self->templateObjects = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompilationUnitRuntimeData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompilationUnitRuntimeData() {
  return new QMetaType(QMetaType::fromType<QV4::CompilationUnitRuntimeData>());
}
