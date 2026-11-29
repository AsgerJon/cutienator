//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::CompiledData::CodeOffsetToLineAndStatement::~CodeOffsetToLineAndStat
//      ement()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData28CodeOffsetToLineAndStatementD1Ev(
    QV4::CompiledData::CodeOffsetToLineAndStatement *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QV4::CompiledData::CodeOffsetToLineAndStatement::CodeOffsetToLineAndState
//      ment()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::CodeOffsetToLineAndStatement *ritual_ZN3QV412CompiledData28CodeOffsetToLineAndStatementC1Ev() {
  return new QV4::CompiledData::CodeOffsetToLineAndStatement();
}

//  QV4::CompiledData::CodeOffsetToLineAndStatement::CodeOffsetToLineAndState
//      ment(const QV4::CompiledData::CodeOffsetToLineAndStatement &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::CodeOffsetToLineAndStatement *ritual_ZN3QV412CompiledData28CodeOffsetToLineAndStatementC1ERKS1_(
    const QV4::CompiledData::CodeOffsetToLineAndStatement *other) {
  return new QV4::CompiledData::CodeOffsetToLineAndStatement(*other);
}

//  QList<QV4::CompiledData::CodeOffsetToLineAndStatement>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::CompiledData::CodeOffsetToLineAndStatement> *ritual_list_make_QV4__CompiledData__CodeOffsetToLineAndStatement() {
  return new QList<QV4::CompiledData::CodeOffsetToLineAndStatement>();
}

//  void QList<QV4::CompiledData::CodeOffsetToLineAndStatement>::append(const
//      QV4::CompiledData::CodeOffsetToLineAndStatement &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__CompiledData__CodeOffsetToLineAndStatement(
    QList<QV4::CompiledData::CodeOffsetToLineAndStatement> *self,
    const QV4::CompiledData::CodeOffsetToLineAndStatement *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::CompiledData::CodeOffsetToLineAndStatement>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__CompiledData__CodeOffsetToLineAndStatement(
    const QList<QV4::CompiledData::CodeOffsetToLineAndStatement> *self) {
  return self->size();
}

//  const QV4::CompiledData::CodeOffsetToLineAndStatement
//      &QList<QV4::CompiledData::CodeOffsetToLineAndStatement>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QV4::CompiledData::CodeOffsetToLineAndStatement *ritual_list_at_QV4__CompiledData__CodeOffsetToLineAndStatement(
    const QList<QV4::CompiledData::CodeOffsetToLineAndStatement> *self,
    long long index) {
  return new QV4::CompiledData::CodeOffsetToLineAndStatement(self->at(index));
}

//  QList<QV4::CompiledData::CodeOffsetToLineAndStatement>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__CompiledData__CodeOffsetToLineAndStatement(
    QList<QV4::CompiledData::CodeOffsetToLineAndStatement> *self) {
  delete self;
}
