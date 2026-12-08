//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractitemmodel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qabstractitemmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/private/qabstractitemmodel_p.h>
#include <QtCore/qcollator.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qsize.h>
#include <QtCore/qmimedata.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>
#if QT_CONFIG(regularexpression)
#  include <QtCore/qregularexpression.h>
#endif
#include <QtCore/qstack.h>
#include <QtCore/qmap.h>
#include <QtCore/qbitarray.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qloggingcategory.h>
#include <functional>
#include <limits.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/itemmodels/qabstractitemmodel.cpp, line 35, as _ZN25QPersistentModelIndexData6createERK11QModelIndex
inline QPersistentModelIndexData *QPersistentModelIndexData::create(const QModelIndex &index)
{
    Q_ASSERT(index.isValid()); // we will _never_ insert an invalid index in the list
    QPersistentModelIndexData *d = nullptr;
    QAbstractItemModel *model = const_cast<QAbstractItemModel *>(index.model());
    QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *> &indexes = model->d_func()->persistent.indexes;
    const auto it = indexes.constFind(index);
    if (it != indexes.cend()) {
        d = (*it);
    } else {
        d = new QPersistentModelIndexData(index);
        indexes.insert(index, d);
    }
    Q_ASSERT(d);
    return d;
}

//  from src/corelib/itemmodels/qabstractitemmodel.cpp, line 52, as _ZN25QPersistentModelIndexData7destroyEPS_
inline void QPersistentModelIndexData::destroy(QPersistentModelIndexData *data)
{
    Q_ASSERT(data);
    Q_ASSERT(data->ref.loadRelaxed() == 0);
    QAbstractItemModel *model = const_cast<QAbstractItemModel *>(data->index.model());
    // a valid persistent model index with a null model pointer can only happen if the model was destroyed
    if (model) {
        QAbstractItemModelPrivate *p = model->d_func();
        Q_ASSERT(p);
        p->removePersistentIndexData(data);
    }
    delete data;
}
//  -----------------------------------------------------------------------

//  QPersistentModelIndexData::QPersistentModelIndexData()
extern "C" Q_DECL_EXPORT
QPersistentModelIndexData *ritual_ZN25QPersistentModelIndexDataC1Ev() {
  return new QPersistentModelIndexData();
}

//  QPersistentModelIndexData::QPersistentModelIndexData(const QModelIndex
//      &idx)
extern "C" Q_DECL_EXPORT
QPersistentModelIndexData *ritual_ZN25QPersistentModelIndexDataC1ERK11QModelIndex(
    const QModelIndex *idx) {
  return new QPersistentModelIndexData(*idx);
}

//  QPersistentModelIndexData *QPersistentModelIndexData::create(const
//      QModelIndex &index)
extern "C" Q_DECL_EXPORT
QPersistentModelIndexData *ritual_ZN25QPersistentModelIndexData6createERK11QModelIndex(
    const QModelIndex *index) {
  return QPersistentModelIndexData::create(*index);
}

//  void QPersistentModelIndexData::destroy(QPersistentModelIndexData *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPersistentModelIndexData7destroyEPS_(
    QPersistentModelIndexData *data) {
  QPersistentModelIndexData::destroy(data);
}

//  QPersistentModelIndexData::~QPersistentModelIndexData()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPersistentModelIndexDataD1Ev(
    QPersistentModelIndexData *self) {
  delete self;
}

//  QList<QPersistentModelIndexData *>::QList()
extern "C" Q_DECL_EXPORT
QList<QPersistentModelIndexData *> *ritual_list_make_QPersistentModelIndexData_ptr() {
  return new QList<QPersistentModelIndexData *>();
}

//  void QList<QPersistentModelIndexData *>::append(const
//      QPersistentModelIndexData * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPersistentModelIndexData_ptr(
    QList<QPersistentModelIndexData *> *self,
    QPersistentModelIndexData *element) {
  self->append(element);
}

//  qsizetype QList<QPersistentModelIndexData *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPersistentModelIndexData_ptr(
    const QList<QPersistentModelIndexData *> *self) {
  return self->size();
}

//  const QPersistentModelIndexData * &QList<QPersistentModelIndexData
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPersistentModelIndexData *ritual_list_at_QPersistentModelIndexData_ptr(
    const QList<QPersistentModelIndexData *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QPersistentModelIndexData *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPersistentModelIndexData_ptr(
    QList<QPersistentModelIndexData *> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#include <QtCore/qatomic.h>

//  QPersistentModelIndexData::QPersistentModelIndexData(const
//      QPersistentModelIndexData &other)
extern "C" Q_DECL_EXPORT
QPersistentModelIndexData *ritual_ZN25QPersistentModelIndexDataC1ERKS_(
    const QPersistentModelIndexData *other) {
  return new QPersistentModelIndexData(*other);
}

//  reads the data member QModelIndex QPersistentModelIndexData::index
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_25QPersistentModelIndexData5index(
    QPersistentModelIndexData *self) {
  return &self->index;
}

//  writes the data member QModelIndex QPersistentModelIndexData::index
extern "C" Q_DECL_EXPORT
void ritual_set_25QPersistentModelIndexData5index(
    QPersistentModelIndexData *self,
    const QModelIndex *value) {
  self->index = *value;
}

//  reads the data member QAtomicInt QPersistentModelIndexData::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_25QPersistentModelIndexData3ref(
    QPersistentModelIndexData *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QPersistentModelIndexData::ref
extern "C" Q_DECL_EXPORT
void ritual_set_25QPersistentModelIndexData3ref(
    QPersistentModelIndexData *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *>:
//      QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData
//      *>()
extern "C" Q_DECL_EXPORT
QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *> *ritual_map_make_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr() {
  return new QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *>();
}

//  QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *>:
//      insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr(
    QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *> *self,
    const QtPrivate::QModelIndexWrapper *key,
    QPersistentModelIndexData *value) {
  self->insert(*key, value);
}

//  QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *>:
//      size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr(
    const QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *> *self) {
  return self->size();
}

//  QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *>:
//      the key at a place
extern "C" Q_DECL_EXPORT
QtPrivate::QModelIndexWrapper *ritual_map_key_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr(
    const QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *> *self,
    long long index) {
  return new QtPrivate::QModelIndexWrapper(*std::next(self->keyBegin(), index));
}

//  QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *>:
//      the value at a place
extern "C" Q_DECL_EXPORT
QPersistentModelIndexData *ritual_map_value_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr(
    const QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *>:
//      contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr(
    const QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *> *self,
    const QtPrivate::QModelIndexWrapper *key) {
  return self->contains(*key);
}

//  QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *>:
//      value(const Key &key) const
extern "C" Q_DECL_EXPORT
QPersistentModelIndexData *ritual_map_get_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr(
    const QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *> *self,
    const QtPrivate::QModelIndexWrapper *key) {
  return self->value(*key);
}

//  QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *>:
//      ~QMultiHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr(
    QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  the QMetaType of QPersistentModelIndexData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPersistentModelIndexData() {
  return new QMetaType(QMetaType::fromType<QPersistentModelIndexData>());
}

//  the QMetaType of QList<QPersistentModelIndexData *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPersistentModelIndexData_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QPersistentModelIndexData *>>());
}

//  the QMetaSequence of QList<QPersistentModelIndexData *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPersistentModelIndexData_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPersistentModelIndexData *>>());
}

//  the QMetaType of QMultiHash<QtPrivate::QModelIndexWrapper,
//      QPersistentModelIndexData *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr() {
  return new QMetaType(QMetaType::fromType<QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *>>());
}

//  the QMetaAssociation of QMultiHash<QtPrivate::QModelIndexWrapper,
//      QPersistentModelIndexData *>, as QMetaAssociation::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData *>>());
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)
