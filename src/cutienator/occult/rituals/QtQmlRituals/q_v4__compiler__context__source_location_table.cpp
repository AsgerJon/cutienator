//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::Context::SourceLocationTable::~SourceLocationTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Context19SourceLocationTableD1Ev(
    QV4::Compiler::Context::SourceLocationTable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QV4::Compiler::Context::SourceLocationTable::SourceLocationTable()
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::SourceLocationTable *ritual_ZN3QV48Compiler7Context19SourceLocationTableC1Ev() {
  return new QV4::Compiler::Context::SourceLocationTable();
}

//  QV4::Compiler::Context::SourceLocationTable::SourceLocationTable(const
//      QV4::Compiler::Context::SourceLocationTable &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::SourceLocationTable *ritual_ZN3QV48Compiler7Context19SourceLocationTableC1ERKS2_(
    const QV4::Compiler::Context::SourceLocationTable *other) {
  return new QV4::Compiler::Context::SourceLocationTable(*other);
}

//  reads the data member QList<Entry>
//      QV4::Compiler::Context::SourceLocationTable::entries
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::Context::SourceLocationTable::Entry> *ritual_get_3QV48Compiler7Context19SourceLocationTable7entries(
    QV4::Compiler::Context::SourceLocationTable *self) {
  return &self->entries;
}

//  writes the data member QList<Entry>
//      QV4::Compiler::Context::SourceLocationTable::entries
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context19SourceLocationTable7entries(
    QV4::Compiler::Context::SourceLocationTable *self,
    const QList<QV4::Compiler::Context::SourceLocationTable::Entry> *value) {
  self->entries = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Context::SourceLocationTable, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Context_SourceLocationTable() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Context::SourceLocationTable>());
}
