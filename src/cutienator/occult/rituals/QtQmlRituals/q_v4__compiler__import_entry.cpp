//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::ImportEntry::~ImportEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler11ImportEntryD1Ev(
    QV4::Compiler::ImportEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtQml/private/qv4compileddata_p.h>
#include <QtCore/qlist.h>

//  QV4::Compiler::ImportEntry::ImportEntry()
extern "C" Q_DECL_EXPORT
QV4::Compiler::ImportEntry *ritual_ZN3QV48Compiler11ImportEntryC1Ev() {
  return new QV4::Compiler::ImportEntry();
}

//  QV4::Compiler::ImportEntry::ImportEntry(const QV4::Compiler::ImportEntry
//      &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::ImportEntry *ritual_ZN3QV48Compiler11ImportEntryC1ERKS1_(
    const QV4::Compiler::ImportEntry *other) {
  return new QV4::Compiler::ImportEntry(*other);
}

//  reads the data member QString QV4::Compiler::ImportEntry::moduleRequest
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler11ImportEntry13moduleRequest(
    QV4::Compiler::ImportEntry *self) {
  return new QString(self->moduleRequest);
}

//  writes the data member QString QV4::Compiler::ImportEntry::moduleRequest
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler11ImportEntry13moduleRequest(
    QV4::Compiler::ImportEntry *self,
    const QString *value) {
  self->moduleRequest = *value;
}

//  reads the data member QString QV4::Compiler::ImportEntry::importName
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler11ImportEntry10importName(
    QV4::Compiler::ImportEntry *self) {
  return new QString(self->importName);
}

//  writes the data member QString QV4::Compiler::ImportEntry::importName
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler11ImportEntry10importName(
    QV4::Compiler::ImportEntry *self,
    const QString *value) {
  self->importName = *value;
}

//  reads the data member QString QV4::Compiler::ImportEntry::localName
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler11ImportEntry9localName(
    QV4::Compiler::ImportEntry *self) {
  return new QString(self->localName);
}

//  writes the data member QString QV4::Compiler::ImportEntry::localName
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler11ImportEntry9localName(
    QV4::Compiler::ImportEntry *self,
    const QString *value) {
  self->localName = *value;
}

//  reads the data member CompiledData::Location
//      QV4::Compiler::ImportEntry::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV48Compiler11ImportEntry8location(
    QV4::Compiler::ImportEntry *self) {
  return &self->location;
}

//  writes the data member CompiledData::Location
//      QV4::Compiler::ImportEntry::location
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler11ImportEntry8location(
    QV4::Compiler::ImportEntry *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  QList<QV4::Compiler::ImportEntry>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::ImportEntry> *ritual_list_make_QV4__Compiler__ImportEntry() {
  return new QList<QV4::Compiler::ImportEntry>();
}

//  void QList<QV4::Compiler::ImportEntry>::append(const
//      QV4::Compiler::ImportEntry &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Compiler__ImportEntry(
    QList<QV4::Compiler::ImportEntry> *self,
    const QV4::Compiler::ImportEntry *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::Compiler::ImportEntry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Compiler__ImportEntry(
    const QList<QV4::Compiler::ImportEntry> *self) {
  return self->size();
}

//  const QV4::Compiler::ImportEntry
//      &QList<QV4::Compiler::ImportEntry>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::Compiler::ImportEntry *ritual_list_at_QV4__Compiler__ImportEntry(
    const QList<QV4::Compiler::ImportEntry> *self,
    long long index) {
  return new QV4::Compiler::ImportEntry(self->at(index));
}

//  QList<QV4::Compiler::ImportEntry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Compiler__ImportEntry(
    QList<QV4::Compiler::ImportEntry> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::ImportEntry, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_ImportEntry() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::ImportEntry>());
}

//  the QMetaType of QList<QV4::Compiler::ImportEntry>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__Compiler__ImportEntry() {
  return new QMetaType(QMetaType::fromType<QList<QV4::Compiler::ImportEntry>>());
}

//  the QMetaSequence of QList<QV4::Compiler::ImportEntry>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__Compiler__ImportEntry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::Compiler::ImportEntry>>());
}
