//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/qlinkedlist.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore5Compat/qlinkedlist.h>
#include <QtCore/qmetatype.h>

//  QLinkedListData::QLinkedListData()
extern "C" Q_DECL_EXPORT
QLinkedListData *ritual_ZN15QLinkedListDataC1Ev() {
  return new QLinkedListData();
}

//  reads the data member QLinkedListData * QLinkedListData::n
extern "C" Q_DECL_EXPORT
QLinkedListData *ritual_get_15QLinkedListData1n(QLinkedListData *self) {
  return self->n;
}

//  writes the data member QLinkedListData * QLinkedListData::n
extern "C" Q_DECL_EXPORT
void ritual_set_15QLinkedListData1n(
    QLinkedListData *self,
    QLinkedListData *value) {
  self->n = value;
}

//  reads the data member QLinkedListData * QLinkedListData::p
extern "C" Q_DECL_EXPORT
QLinkedListData *ritual_get_15QLinkedListData1p(QLinkedListData *self) {
  return self->p;
}

//  writes the data member QLinkedListData * QLinkedListData::p
extern "C" Q_DECL_EXPORT
void ritual_set_15QLinkedListData1p(
    QLinkedListData *self,
    QLinkedListData *value) {
  self->p = value;
}

//  reads the data member int QLinkedListData::size
extern "C" Q_DECL_EXPORT
int ritual_get_15QLinkedListData4size(QLinkedListData *self) {
  return self->size;
}

//  writes the data member int QLinkedListData::size
extern "C" Q_DECL_EXPORT
void ritual_set_15QLinkedListData4size(QLinkedListData *self, int value) {
  self->size = value;
}

//  reads the data member uint QLinkedListData::sharable
extern "C" Q_DECL_EXPORT
uint ritual_get_15QLinkedListData8sharable(QLinkedListData *self) {
  return self->sharable;
}

//  writes the data member uint QLinkedListData::sharable
extern "C" Q_DECL_EXPORT
void ritual_set_15QLinkedListData8sharable(
    QLinkedListData *self,
    uint value) {
  self->sharable = value;
}

//  the QMetaType of QLinkedListData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLinkedListData() {
  return new QMetaType(QMetaType::fromType<QLinkedListData>());
}
