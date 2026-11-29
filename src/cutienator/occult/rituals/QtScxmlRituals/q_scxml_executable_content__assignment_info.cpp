//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmlexecutablecontent.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmlexecutablecontent.h>

//  QScxmlExecutableContent::AssignmentInfo::~AssignmentInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent14AssignmentInfoD1Ev(
    QScxmlExecutableContent::AssignmentInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QScxmlExecutableContent::AssignmentInfo::AssignmentInfo()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::AssignmentInfo *ritual_ZN23QScxmlExecutableContent14AssignmentInfoC1Ev() {
  return new QScxmlExecutableContent::AssignmentInfo();
}

//  QScxmlExecutableContent::AssignmentInfo::AssignmentInfo(const
//      QScxmlExecutableContent::AssignmentInfo &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::AssignmentInfo *ritual_ZN23QScxmlExecutableContent14AssignmentInfoC1ERKS0_(
    const QScxmlExecutableContent::AssignmentInfo *other) {
  return new QScxmlExecutableContent::AssignmentInfo(*other);
}

//  reads the data member StringId
//      QScxmlExecutableContent::AssignmentInfo::dest
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent14AssignmentInfo4dest(
    QScxmlExecutableContent::AssignmentInfo *self) {
  return self->dest;
}

//  writes the data member StringId
//      QScxmlExecutableContent::AssignmentInfo::dest
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent14AssignmentInfo4dest(
    QScxmlExecutableContent::AssignmentInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->dest = value;
}

//  reads the data member StringId
//      QScxmlExecutableContent::AssignmentInfo::expr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent14AssignmentInfo4expr(
    QScxmlExecutableContent::AssignmentInfo *self) {
  return self->expr;
}

//  writes the data member StringId
//      QScxmlExecutableContent::AssignmentInfo::expr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent14AssignmentInfo4expr(
    QScxmlExecutableContent::AssignmentInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->expr = value;
}

//  reads the data member StringId
//      QScxmlExecutableContent::AssignmentInfo::context
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent14AssignmentInfo7context(
    QScxmlExecutableContent::AssignmentInfo *self) {
  return self->context;
}

//  writes the data member StringId
//      QScxmlExecutableContent::AssignmentInfo::context
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent14AssignmentInfo7context(
    QScxmlExecutableContent::AssignmentInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->context = value;
}

//  QList<QScxmlExecutableContent::AssignmentInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QScxmlExecutableContent::AssignmentInfo> *ritual_list_make_QScxmlExecutableContent__AssignmentInfo() {
  return new QList<QScxmlExecutableContent::AssignmentInfo>();
}

//  void QList<QScxmlExecutableContent::AssignmentInfo>::append(const
//      QScxmlExecutableContent::AssignmentInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScxmlExecutableContent__AssignmentInfo(
    QList<QScxmlExecutableContent::AssignmentInfo> *self,
    const QScxmlExecutableContent::AssignmentInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QScxmlExecutableContent::AssignmentInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScxmlExecutableContent__AssignmentInfo(
    const QList<QScxmlExecutableContent::AssignmentInfo> *self) {
  return self->size();
}

//  const QScxmlExecutableContent::AssignmentInfo
//      &QList<QScxmlExecutableContent::AssignmentInfo>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::AssignmentInfo *ritual_list_at_QScxmlExecutableContent__AssignmentInfo(
    const QList<QScxmlExecutableContent::AssignmentInfo> *self,
    long long index) {
  return new QScxmlExecutableContent::AssignmentInfo(self->at(index));
}

//  QList<QScxmlExecutableContent::AssignmentInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScxmlExecutableContent__AssignmentInfo(
    QList<QScxmlExecutableContent::AssignmentInfo> *self) {
  delete self;
}
