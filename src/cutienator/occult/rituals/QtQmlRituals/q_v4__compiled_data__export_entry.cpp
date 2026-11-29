//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::CompiledData::ExportEntry::~ExportEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData11ExportEntryD1Ev(
    QV4::CompiledData::ExportEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::ExportEntry::ExportEntry()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::ExportEntry *ritual_ZN3QV412CompiledData11ExportEntryC1Ev() {
  return new QV4::CompiledData::ExportEntry();
}

//  QV4::CompiledData::ExportEntry::ExportEntry(const
//      QV4::CompiledData::ExportEntry &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::ExportEntry *ritual_ZN3QV412CompiledData11ExportEntryC1ERKS1_(
    const QV4::CompiledData::ExportEntry *other) {
  return new QV4::CompiledData::ExportEntry(*other);
}

//  reads the data member Location QV4::CompiledData::ExportEntry::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV412CompiledData11ExportEntry8location(
    QV4::CompiledData::ExportEntry *self) {
  return &self->location;
}

//  writes the data member Location QV4::CompiledData::ExportEntry::location
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData11ExportEntry8location(
    QV4::CompiledData::ExportEntry *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}
