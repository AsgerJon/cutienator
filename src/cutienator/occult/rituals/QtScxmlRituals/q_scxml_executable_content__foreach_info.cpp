//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmlexecutablecontent.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmlexecutablecontent.h>

//  QScxmlExecutableContent::ForeachInfo::~ForeachInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent11ForeachInfoD1Ev(
    QScxmlExecutableContent::ForeachInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QScxmlExecutableContent::ForeachInfo::ForeachInfo()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::ForeachInfo *ritual_ZN23QScxmlExecutableContent11ForeachInfoC1Ev() {
  return new QScxmlExecutableContent::ForeachInfo();
}

//  QScxmlExecutableContent::ForeachInfo::ForeachInfo(const
//      QScxmlExecutableContent::ForeachInfo &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::ForeachInfo *ritual_ZN23QScxmlExecutableContent11ForeachInfoC1ERKS0_(
    const QScxmlExecutableContent::ForeachInfo *other) {
  return new QScxmlExecutableContent::ForeachInfo(*other);
}

//  reads the data member StringId
//      QScxmlExecutableContent::ForeachInfo::array
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent11ForeachInfo5array(
    QScxmlExecutableContent::ForeachInfo *self) {
  return self->array;
}

//  writes the data member StringId
//      QScxmlExecutableContent::ForeachInfo::array
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent11ForeachInfo5array(
    QScxmlExecutableContent::ForeachInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->array = value;
}

//  reads the data member StringId QScxmlExecutableContent::ForeachInfo::item
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent11ForeachInfo4item(
    QScxmlExecutableContent::ForeachInfo *self) {
  return self->item;
}

//  writes the data member StringId
//      QScxmlExecutableContent::ForeachInfo::item
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent11ForeachInfo4item(
    QScxmlExecutableContent::ForeachInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->item = value;
}

//  reads the data member StringId
//      QScxmlExecutableContent::ForeachInfo::index
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent11ForeachInfo5index(
    QScxmlExecutableContent::ForeachInfo *self) {
  return self->index;
}

//  writes the data member StringId
//      QScxmlExecutableContent::ForeachInfo::index
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent11ForeachInfo5index(
    QScxmlExecutableContent::ForeachInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->index = value;
}

//  reads the data member StringId
//      QScxmlExecutableContent::ForeachInfo::context
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent11ForeachInfo7context(
    QScxmlExecutableContent::ForeachInfo *self) {
  return self->context;
}

//  writes the data member StringId
//      QScxmlExecutableContent::ForeachInfo::context
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent11ForeachInfo7context(
    QScxmlExecutableContent::ForeachInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->context = value;
}

//  QList<QScxmlExecutableContent::ForeachInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QScxmlExecutableContent::ForeachInfo> *ritual_list_make_QScxmlExecutableContent__ForeachInfo() {
  return new QList<QScxmlExecutableContent::ForeachInfo>();
}

//  void QList<QScxmlExecutableContent::ForeachInfo>::append(const
//      QScxmlExecutableContent::ForeachInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScxmlExecutableContent__ForeachInfo(
    QList<QScxmlExecutableContent::ForeachInfo> *self,
    const QScxmlExecutableContent::ForeachInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QScxmlExecutableContent::ForeachInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScxmlExecutableContent__ForeachInfo(
    const QList<QScxmlExecutableContent::ForeachInfo> *self) {
  return self->size();
}

//  const QScxmlExecutableContent::ForeachInfo
//      &QList<QScxmlExecutableContent::ForeachInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::ForeachInfo *ritual_list_at_QScxmlExecutableContent__ForeachInfo(
    const QList<QScxmlExecutableContent::ForeachInfo> *self,
    long long index) {
  return new QScxmlExecutableContent::ForeachInfo(self->at(index));
}

//  QList<QScxmlExecutableContent::ForeachInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScxmlExecutableContent__ForeachInfo(
    QList<QScxmlExecutableContent::ForeachInfo> *self) {
  delete self;
}
