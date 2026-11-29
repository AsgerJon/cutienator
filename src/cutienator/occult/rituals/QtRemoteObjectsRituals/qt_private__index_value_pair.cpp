//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <QtCore/QVariant>
#include <QtCore/QSize>

//  QtPrivate::IndexValuePair::IndexValuePair(const IndexList index_, const
//      QVariantList &data_, bool hasChildren_, const Qt::ItemFlags &flags_,
//      const QSize &size_)
extern "C" Q_DECL_EXPORT
QtPrivate::IndexValuePair *ritual_ZN9QtPrivate14IndexValuePairC1E5QListINS_10ModelIndexEERKS1_I8QVariantEbRK6QFlagsIN2Qt8ItemFlagEERK5QSize(
    const QtPrivate::IndexList *index_,
    const QList<QVariant> *data_,
    bool hasChildren_,
    const Qt::ItemFlags *flags_,
    const QSize *size_) {
  return new QtPrivate::IndexValuePair(
      *index_,
      *data_,
      hasChildren_,
      *flags_,
      *size_);
}

//  bool QtPrivate::IndexValuePair::operator==(const IndexValuePair &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate14IndexValuePaireqERKS0_(
    const QtPrivate::IndexValuePair *self,
    const QtPrivate::IndexValuePair *other) {
  return self->operator==(*other);
}

//  bool QtPrivate::IndexValuePair::operator!=(const IndexValuePair &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate14IndexValuePairneERKS0_(
    const QtPrivate::IndexValuePair *self,
    const QtPrivate::IndexValuePair *other) {
  return self->operator!=(*other);
}

//  QtPrivate::IndexValuePair::~IndexValuePair()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate14IndexValuePairD1Ev(
    QtPrivate::IndexValuePair *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::IndexValuePair::IndexValuePair(const QtPrivate::IndexValuePair
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::IndexValuePair *ritual_ZN9QtPrivate14IndexValuePairC1ERKS0_(
    const QtPrivate::IndexValuePair *other) {
  return new QtPrivate::IndexValuePair(*other);
}

//  reads the data member IndexList QtPrivate::IndexValuePair::index
extern "C" Q_DECL_EXPORT
QList<QtPrivate::ModelIndex> *ritual_get_9QtPrivate14IndexValuePair5index(
    QtPrivate::IndexValuePair *self) {
  return &self->index;
}

//  writes the data member IndexList QtPrivate::IndexValuePair::index
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate14IndexValuePair5index(
    QtPrivate::IndexValuePair *self,
    const QList<QtPrivate::ModelIndex> *value) {
  self->index = *value;
}

//  reads the data member QVariantList QtPrivate::IndexValuePair::data
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_get_9QtPrivate14IndexValuePair4data(
    QtPrivate::IndexValuePair *self) {
  return &self->data;
}

//  writes the data member QVariantList QtPrivate::IndexValuePair::data
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate14IndexValuePair4data(
    QtPrivate::IndexValuePair *self,
    const QList<QVariant> *value) {
  self->data = *value;
}

//  reads the data member Qt::ItemFlags QtPrivate::IndexValuePair::flags
extern "C" Q_DECL_EXPORT
int ritual_get_9QtPrivate14IndexValuePair5flags(
    QtPrivate::IndexValuePair *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member Qt::ItemFlags QtPrivate::IndexValuePair::flags
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate14IndexValuePair5flags(
    QtPrivate::IndexValuePair *self,
    int value) {
  self->flags = QFlags<Qt::ItemFlag>::fromInt(value);
}

//  reads the data member bool QtPrivate::IndexValuePair::hasChildren
extern "C" Q_DECL_EXPORT
bool ritual_get_9QtPrivate14IndexValuePair11hasChildren(
    QtPrivate::IndexValuePair *self) {
  return self->hasChildren;
}

//  writes the data member bool QtPrivate::IndexValuePair::hasChildren
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate14IndexValuePair11hasChildren(
    QtPrivate::IndexValuePair *self,
    bool value) {
  self->hasChildren = value;
}

//  reads the data member QList<IndexValuePair>
//      QtPrivate::IndexValuePair::children
extern "C" Q_DECL_EXPORT
QList<QtPrivate::IndexValuePair> *ritual_get_9QtPrivate14IndexValuePair8children(
    QtPrivate::IndexValuePair *self) {
  return &self->children;
}

//  writes the data member QList<IndexValuePair>
//      QtPrivate::IndexValuePair::children
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate14IndexValuePair8children(
    QtPrivate::IndexValuePair *self,
    const QList<QtPrivate::IndexValuePair> *value) {
  self->children = *value;
}

//  reads the data member QSize QtPrivate::IndexValuePair::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_9QtPrivate14IndexValuePair4size(
    QtPrivate::IndexValuePair *self) {
  return &self->size;
}

//  writes the data member QSize QtPrivate::IndexValuePair::size
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate14IndexValuePair4size(
    QtPrivate::IndexValuePair *self,
    const QSize *value) {
  self->size = *value;
}

//  QList<QtPrivate::IndexValuePair>::QList()
extern "C" Q_DECL_EXPORT
QList<QtPrivate::IndexValuePair> *ritual_list_make_QtPrivate__IndexValuePair() {
  return new QList<QtPrivate::IndexValuePair>();
}

//  void QList<QtPrivate::IndexValuePair>::append(const
//      QtPrivate::IndexValuePair &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QtPrivate__IndexValuePair(
    QList<QtPrivate::IndexValuePair> *self,
    const QtPrivate::IndexValuePair *element) {
  self->append(*element);
}

//  qsizetype QList<QtPrivate::IndexValuePair>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QtPrivate__IndexValuePair(
    const QList<QtPrivate::IndexValuePair> *self) {
  return self->size();
}

//  const QtPrivate::IndexValuePair
//      &QList<QtPrivate::IndexValuePair>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QtPrivate::IndexValuePair *ritual_list_at_QtPrivate__IndexValuePair(
    const QList<QtPrivate::IndexValuePair> *self,
    long long index) {
  return new QtPrivate::IndexValuePair(self->at(index));
}

//  QList<QtPrivate::IndexValuePair>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QtPrivate__IndexValuePair(
    QList<QtPrivate::IndexValuePair> *self) {
  delete self;
}
