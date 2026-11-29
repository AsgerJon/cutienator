//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtPrivate::ModelIndex::ModelIndex()
extern "C" Q_DECL_EXPORT
QtPrivate::ModelIndex *ritual_ZN9QtPrivate10ModelIndexC1Ev() {
  return new QtPrivate::ModelIndex();
}

//  QtPrivate::ModelIndex::ModelIndex(int row_, int column_)
extern "C" Q_DECL_EXPORT
QtPrivate::ModelIndex *ritual_ZN9QtPrivate10ModelIndexC1Eii(
    int row_,
    int column_) {
  return new QtPrivate::ModelIndex(row_, column_);
}

//  bool QtPrivate::ModelIndex::operator==(const ModelIndex &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate10ModelIndexeqERKS0_(
    const QtPrivate::ModelIndex *self,
    const QtPrivate::ModelIndex *other) {
  return self->operator==(*other);
}

//  bool QtPrivate::ModelIndex::operator!=(const ModelIndex &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate10ModelIndexneERKS0_(
    const QtPrivate::ModelIndex *self,
    const QtPrivate::ModelIndex *other) {
  return self->operator!=(*other);
}

//  QtPrivate::ModelIndex::~ModelIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate10ModelIndexD1Ev(QtPrivate::ModelIndex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QtPrivate::ModelIndex::ModelIndex(const QtPrivate::ModelIndex &other)
extern "C" Q_DECL_EXPORT
QtPrivate::ModelIndex *ritual_ZN9QtPrivate10ModelIndexC1ERKS0_(
    const QtPrivate::ModelIndex *other) {
  return new QtPrivate::ModelIndex(*other);
}

//  reads the data member int QtPrivate::ModelIndex::row
extern "C" Q_DECL_EXPORT
int ritual_get_9QtPrivate10ModelIndex3row(QtPrivate::ModelIndex *self) {
  return self->row;
}

//  writes the data member int QtPrivate::ModelIndex::row
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate10ModelIndex3row(
    QtPrivate::ModelIndex *self,
    int value) {
  self->row = value;
}

//  reads the data member int QtPrivate::ModelIndex::column
extern "C" Q_DECL_EXPORT
int ritual_get_9QtPrivate10ModelIndex6column(QtPrivate::ModelIndex *self) {
  return self->column;
}

//  writes the data member int QtPrivate::ModelIndex::column
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate10ModelIndex6column(
    QtPrivate::ModelIndex *self,
    int value) {
  self->column = value;
}

//  QList<QtPrivate::ModelIndex>::QList()
extern "C" Q_DECL_EXPORT
QList<QtPrivate::ModelIndex> *ritual_list_make_QtPrivate__ModelIndex() {
  return new QList<QtPrivate::ModelIndex>();
}

//  void QList<QtPrivate::ModelIndex>::append(const QtPrivate::ModelIndex
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QtPrivate__ModelIndex(
    QList<QtPrivate::ModelIndex> *self,
    const QtPrivate::ModelIndex *element) {
  self->append(*element);
}

//  qsizetype QList<QtPrivate::ModelIndex>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QtPrivate__ModelIndex(
    const QList<QtPrivate::ModelIndex> *self) {
  return self->size();
}

//  const QtPrivate::ModelIndex &QList<QtPrivate::ModelIndex>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QtPrivate::ModelIndex *ritual_list_at_QtPrivate__ModelIndex(
    const QList<QtPrivate::ModelIndex> *self,
    long long index) {
  return new QtPrivate::ModelIndex(self->at(index));
}

//  QList<QtPrivate::ModelIndex>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QtPrivate__ModelIndex(
    QList<QtPrivate::ModelIndex> *self) {
  delete self;
}
