//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::Context::SourceLocationTable::Entry::~Entry()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Context19SourceLocationTable5EntryD1Ev(
    QV4::Compiler::Context::SourceLocationTable::Entry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/6.12.0/QtQml/private/qqmljssourcelocation_p.h>
#include <QtCore/qlist.h>

//  QV4::Compiler::Context::SourceLocationTable::Entry::Entry()
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::SourceLocationTable::Entry *ritual_ZN3QV48Compiler7Context19SourceLocationTable5EntryC1Ev() {
  return new QV4::Compiler::Context::SourceLocationTable::Entry();
}

//  QV4::Compiler::Context::SourceLocationTable::Entry::Entry(const
//      QV4::Compiler::Context::SourceLocationTable::Entry &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::SourceLocationTable::Entry *ritual_ZN3QV48Compiler7Context19SourceLocationTable5EntryC1ERKS3_(
    const QV4::Compiler::Context::SourceLocationTable::Entry *other) {
  return new QV4::Compiler::Context::SourceLocationTable::Entry(*other);
}

//  reads the data member quint32
//      QV4::Compiler::Context::SourceLocationTable::Entry::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_3QV48Compiler7Context19SourceLocationTable5Entry6offset(
    QV4::Compiler::Context::SourceLocationTable::Entry *self) {
  return self->offset;
}

//  writes the data member quint32
//      QV4::Compiler::Context::SourceLocationTable::Entry::offset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context19SourceLocationTable5Entry6offset(
    QV4::Compiler::Context::SourceLocationTable::Entry *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member QQmlJS::SourceLocation
//      QV4::Compiler::Context::SourceLocationTable::Entry::location
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_3QV48Compiler7Context19SourceLocationTable5Entry8location(
    QV4::Compiler::Context::SourceLocationTable::Entry *self) {
  return &self->location;
}

//  writes the data member QQmlJS::SourceLocation
//      QV4::Compiler::Context::SourceLocationTable::Entry::location
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context19SourceLocationTable5Entry8location(
    QV4::Compiler::Context::SourceLocationTable::Entry *self,
    const QQmlJS::SourceLocation *value) {
  self->location = *value;
}

//  QList<QV4::Compiler::Context::SourceLocationTable::Entry>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::Context::SourceLocationTable::Entry> *ritual_list_make_QV4__Compiler__Context__SourceLocationTable__Entry() {
  return new QList<QV4::Compiler::Context::SourceLocationTable::Entry>();
}

//  void
//      QList<QV4::Compiler::Context::SourceLocationTable::Entry>::append(con
//      st QV4::Compiler::Context::SourceLocationTable::Entry &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Compiler__Context__SourceLocationTable__Entry(
    QList<QV4::Compiler::Context::SourceLocationTable::Entry> *self,
    const QV4::Compiler::Context::SourceLocationTable::Entry *element) {
  self->append(*element);
}

//  qsizetype
//      QList<QV4::Compiler::Context::SourceLocationTable::Entry>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Compiler__Context__SourceLocationTable__Entry(
    const QList<QV4::Compiler::Context::SourceLocationTable::Entry> *self) {
  return self->size();
}

//  const QV4::Compiler::Context::SourceLocationTable::Entry
//      &QList<QV4::Compiler::Context::SourceLocationTable::Entry>::at(qsizet
//      ype i) const
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::SourceLocationTable::Entry *ritual_list_at_QV4__Compiler__Context__SourceLocationTable__Entry(
    const QList<QV4::Compiler::Context::SourceLocationTable::Entry> *self,
    long long index) {
  return new QV4::Compiler::Context::SourceLocationTable::Entry(self->at(index));
}

//  QList<QV4::Compiler::Context::SourceLocationTable::Entry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Compiler__Context__SourceLocationTable__Entry(
    QList<QV4::Compiler::Context::SourceLocationTable::Entry> *self) {
  delete self;
}
