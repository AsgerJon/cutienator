//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmlexecutablecontent.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmlexecutablecontent.h>

//  QScxmlExecutableContent::EvaluatorInfo::~EvaluatorInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent13EvaluatorInfoD1Ev(
    QScxmlExecutableContent::EvaluatorInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QScxmlExecutableContent::EvaluatorInfo::EvaluatorInfo()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorInfo *ritual_ZN23QScxmlExecutableContent13EvaluatorInfoC1Ev() {
  return new QScxmlExecutableContent::EvaluatorInfo();
}

//  QScxmlExecutableContent::EvaluatorInfo::EvaluatorInfo(const
//      QScxmlExecutableContent::EvaluatorInfo &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorInfo *ritual_ZN23QScxmlExecutableContent13EvaluatorInfoC1ERKS0_(
    const QScxmlExecutableContent::EvaluatorInfo *other) {
  return new QScxmlExecutableContent::EvaluatorInfo(*other);
}

//  reads the data member StringId
//      QScxmlExecutableContent::EvaluatorInfo::expr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent13EvaluatorInfo4expr(
    QScxmlExecutableContent::EvaluatorInfo *self) {
  return self->expr;
}

//  writes the data member StringId
//      QScxmlExecutableContent::EvaluatorInfo::expr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent13EvaluatorInfo4expr(
    QScxmlExecutableContent::EvaluatorInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->expr = value;
}

//  reads the data member StringId
//      QScxmlExecutableContent::EvaluatorInfo::context
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent13EvaluatorInfo7context(
    QScxmlExecutableContent::EvaluatorInfo *self) {
  return self->context;
}

//  writes the data member StringId
//      QScxmlExecutableContent::EvaluatorInfo::context
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent13EvaluatorInfo7context(
    QScxmlExecutableContent::EvaluatorInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->context = value;
}

//  QList<QScxmlExecutableContent::EvaluatorInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QScxmlExecutableContent::EvaluatorInfo> *ritual_list_make_QScxmlExecutableContent__EvaluatorInfo() {
  return new QList<QScxmlExecutableContent::EvaluatorInfo>();
}

//  void QList<QScxmlExecutableContent::EvaluatorInfo>::append(const
//      QScxmlExecutableContent::EvaluatorInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScxmlExecutableContent__EvaluatorInfo(
    QList<QScxmlExecutableContent::EvaluatorInfo> *self,
    const QScxmlExecutableContent::EvaluatorInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QScxmlExecutableContent::EvaluatorInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScxmlExecutableContent__EvaluatorInfo(
    const QList<QScxmlExecutableContent::EvaluatorInfo> *self) {
  return self->size();
}

//  const QScxmlExecutableContent::EvaluatorInfo
//      &QList<QScxmlExecutableContent::EvaluatorInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorInfo *ritual_list_at_QScxmlExecutableContent__EvaluatorInfo(
    const QList<QScxmlExecutableContent::EvaluatorInfo> *self,
    long long index) {
  return new QScxmlExecutableContent::EvaluatorInfo(self->at(index));
}

//  QList<QScxmlExecutableContent::EvaluatorInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScxmlExecutableContent__EvaluatorInfo(
    QList<QScxmlExecutableContent::EvaluatorInfo> *self) {
  delete self;
}
