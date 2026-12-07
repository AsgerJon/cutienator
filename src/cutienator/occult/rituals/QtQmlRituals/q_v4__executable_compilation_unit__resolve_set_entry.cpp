//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4executablecompilationunit_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4executablecompilationunit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::ExecutableCompilationUnit::ResolveSetEntry::ResolveSetEntry()
extern "C" Q_DECL_EXPORT
QV4::ExecutableCompilationUnit::ResolveSetEntry *ritual_ZN3QV425ExecutableCompilationUnit15ResolveSetEntryC1Ev() {
  return new QV4::ExecutableCompilationUnit::ResolveSetEntry();
}

//  QV4::ExecutableCompilationUnit::ResolveSetEntry::ResolveSetEntry(const
//      ExecutableCompilationUnit *module, QV4::String *exportName)
extern "C" Q_DECL_EXPORT
QV4::ExecutableCompilationUnit::ResolveSetEntry *ritual_ZN3QV425ExecutableCompilationUnit15ResolveSetEntryC1EPKS0_PNS_6StringE(
    const QV4::ExecutableCompilationUnit *module,
    QV4::String *exportName) {
  return new QV4::ExecutableCompilationUnit::ResolveSetEntry(
      module,
      exportName);
}

//  reads the data member const ExecutableCompilationUnit *
//      QV4::ExecutableCompilationUnit::ResolveSetEntry::module
extern "C" Q_DECL_EXPORT
const QV4::ExecutableCompilationUnit *ritual_get_3QV425ExecutableCompilationUnit15ResolveSetEntry6module(
    QV4::ExecutableCompilationUnit::ResolveSetEntry *self) {
  return self->module;
}

//  writes the data member const ExecutableCompilationUnit *
//      QV4::ExecutableCompilationUnit::ResolveSetEntry::module
extern "C" Q_DECL_EXPORT
void ritual_set_3QV425ExecutableCompilationUnit15ResolveSetEntry6module(
    QV4::ExecutableCompilationUnit::ResolveSetEntry *self,
    const QV4::ExecutableCompilationUnit *value) {
  self->module = value;
}

//  reads the data member QV4::String *
//      QV4::ExecutableCompilationUnit::ResolveSetEntry::exportName
extern "C" Q_DECL_EXPORT
QV4::String *ritual_get_3QV425ExecutableCompilationUnit15ResolveSetEntry10exportName(
    QV4::ExecutableCompilationUnit::ResolveSetEntry *self) {
  return self->exportName;
}

//  writes the data member QV4::String *
//      QV4::ExecutableCompilationUnit::ResolveSetEntry::exportName
extern "C" Q_DECL_EXPORT
void ritual_set_3QV425ExecutableCompilationUnit15ResolveSetEntry10exportName(
    QV4::ExecutableCompilationUnit::ResolveSetEntry *self,
    QV4::String *value) {
  self->exportName = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QV4::ExecutableCompilationUnit::ResolveSetEntry::~ResolveSetEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV425ExecutableCompilationUnit15ResolveSetEntryD1Ev(
    QV4::ExecutableCompilationUnit::ResolveSetEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::ExecutableCompilationUnit::ResolveSetEntry, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_ExecutableCompilationUnit_ResolveSetEntry() {
  return new QMetaType(QMetaType::fromType<QV4::ExecutableCompilationUnit::ResolveSetEntry>());
}
