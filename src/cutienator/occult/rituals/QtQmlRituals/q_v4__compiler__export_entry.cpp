//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QV4::Compiler::ExportEntry::lessThan(const ExportEntry &lhs, const
//      ExportEntry &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV48Compiler11ExportEntry8lessThanERKS1_S3_(
    const QV4::Compiler::ExportEntry *lhs,
    const QV4::Compiler::ExportEntry *rhs) {
  return QV4::Compiler::ExportEntry::lessThan(*lhs, *rhs);
}

//  QV4::Compiler::ExportEntry::~ExportEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler11ExportEntryD1Ev(
    QV4::Compiler::ExportEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtQml/private/qv4compileddata_p.h>
#include <QtCore/qlist.h>

//  QV4::Compiler::ExportEntry::ExportEntry()
extern "C" Q_DECL_EXPORT
QV4::Compiler::ExportEntry *ritual_ZN3QV48Compiler11ExportEntryC1Ev() {
  return new QV4::Compiler::ExportEntry();
}

//  QV4::Compiler::ExportEntry::ExportEntry(const QV4::Compiler::ExportEntry
//      &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::ExportEntry *ritual_ZN3QV48Compiler11ExportEntryC1ERKS1_(
    const QV4::Compiler::ExportEntry *other) {
  return new QV4::Compiler::ExportEntry(*other);
}

//  reads the data member QString QV4::Compiler::ExportEntry::exportName
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler11ExportEntry10exportName(
    QV4::Compiler::ExportEntry *self) {
  return new QString(self->exportName);
}

//  writes the data member QString QV4::Compiler::ExportEntry::exportName
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler11ExportEntry10exportName(
    QV4::Compiler::ExportEntry *self,
    const QString *value) {
  self->exportName = *value;
}

//  reads the data member QString QV4::Compiler::ExportEntry::moduleRequest
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler11ExportEntry13moduleRequest(
    QV4::Compiler::ExportEntry *self) {
  return new QString(self->moduleRequest);
}

//  writes the data member QString QV4::Compiler::ExportEntry::moduleRequest
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler11ExportEntry13moduleRequest(
    QV4::Compiler::ExportEntry *self,
    const QString *value) {
  self->moduleRequest = *value;
}

//  reads the data member QString QV4::Compiler::ExportEntry::importName
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler11ExportEntry10importName(
    QV4::Compiler::ExportEntry *self) {
  return new QString(self->importName);
}

//  writes the data member QString QV4::Compiler::ExportEntry::importName
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler11ExportEntry10importName(
    QV4::Compiler::ExportEntry *self,
    const QString *value) {
  self->importName = *value;
}

//  reads the data member QString QV4::Compiler::ExportEntry::localName
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler11ExportEntry9localName(
    QV4::Compiler::ExportEntry *self) {
  return new QString(self->localName);
}

//  writes the data member QString QV4::Compiler::ExportEntry::localName
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler11ExportEntry9localName(
    QV4::Compiler::ExportEntry *self,
    const QString *value) {
  self->localName = *value;
}

//  reads the data member CompiledData::Location
//      QV4::Compiler::ExportEntry::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV48Compiler11ExportEntry8location(
    QV4::Compiler::ExportEntry *self) {
  return &self->location;
}

//  writes the data member CompiledData::Location
//      QV4::Compiler::ExportEntry::location
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler11ExportEntry8location(
    QV4::Compiler::ExportEntry *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  QList<QV4::Compiler::ExportEntry>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::ExportEntry> *ritual_list_make_QV4__Compiler__ExportEntry() {
  return new QList<QV4::Compiler::ExportEntry>();
}

//  void QList<QV4::Compiler::ExportEntry>::append(const
//      QV4::Compiler::ExportEntry &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Compiler__ExportEntry(
    QList<QV4::Compiler::ExportEntry> *self,
    const QV4::Compiler::ExportEntry *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::Compiler::ExportEntry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Compiler__ExportEntry(
    const QList<QV4::Compiler::ExportEntry> *self) {
  return self->size();
}

//  const QV4::Compiler::ExportEntry
//      &QList<QV4::Compiler::ExportEntry>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::Compiler::ExportEntry *ritual_list_at_QV4__Compiler__ExportEntry(
    const QList<QV4::Compiler::ExportEntry> *self,
    long long index) {
  return new QV4::Compiler::ExportEntry(self->at(index));
}

//  QList<QV4::Compiler::ExportEntry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Compiler__ExportEntry(
    QList<QV4::Compiler::ExportEntry> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::ExportEntry, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_ExportEntry() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::ExportEntry>());
}

//  the QMetaType of QList<QV4::Compiler::ExportEntry>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__Compiler__ExportEntry() {
  return new QMetaType(QMetaType::fromType<QList<QV4::Compiler::ExportEntry>>());
}

//  the QMetaSequence of QList<QV4::Compiler::ExportEntry>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__Compiler__ExportEntry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::Compiler::ExportEntry>>());
}
