//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::CompiledData::ImportEntry::~ImportEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData11ImportEntryD1Ev(
    QV4::CompiledData::ImportEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::ImportEntry::ImportEntry()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::ImportEntry *ritual_ZN3QV412CompiledData11ImportEntryC1Ev() {
  return new QV4::CompiledData::ImportEntry();
}

//  QV4::CompiledData::ImportEntry::ImportEntry(const
//      QV4::CompiledData::ImportEntry &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::ImportEntry *ritual_ZN3QV412CompiledData11ImportEntryC1ERKS1_(
    const QV4::CompiledData::ImportEntry *other) {
  return new QV4::CompiledData::ImportEntry(*other);
}

//  reads the data member Location QV4::CompiledData::ImportEntry::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV412CompiledData11ImportEntry8location(
    QV4::CompiledData::ImportEntry *self) {
  return &self->location;
}

//  writes the data member Location QV4::CompiledData::ImportEntry::location
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData11ImportEntry8location(
    QV4::CompiledData::ImportEntry *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::ImportEntry, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_ImportEntry() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::ImportEntry>());
}
