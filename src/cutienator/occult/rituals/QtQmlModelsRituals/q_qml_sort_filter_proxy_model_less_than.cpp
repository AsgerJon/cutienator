//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qsortfilterproxymodelhelper_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qsortfilterproxymodelhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif

//  QQmlSortFilterProxyModelLessThan::QQmlSortFilterProxyModelLessThan(int
//      column, const QModelIndex &parent, const QAbstractItemModel *source,
//      const QSortFilterProxyModelHelper *helper)
extern "C" Q_DECL_EXPORT
QQmlSortFilterProxyModelLessThan *ritual_ZN32QQmlSortFilterProxyModelLessThanC1EiRK11QModelIndexPK18QAbstractItemModelPK27QSortFilterProxyModelHelper(
    int column,
    const QModelIndex *parent,
    const QAbstractItemModel *source,
    const QSortFilterProxyModelHelper *helper) {
  return new QQmlSortFilterProxyModelLessThan(
      column,
      *parent,
      source,
      helper);
}

//  bool QQmlSortFilterProxyModelLessThan::operator()(int r1, int r2) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QQmlSortFilterProxyModelLessThanclEii(
    const QQmlSortFilterProxyModelLessThan *self,
    int r1,
    int r2) {
  return self->operator()(r1, r2);
}

//  QQmlSortFilterProxyModelLessThan::~QQmlSortFilterProxyModelLessThan()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQmlSortFilterProxyModelLessThanD1Ev(
    QQmlSortFilterProxyModelLessThan *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  QQmlSortFilterProxyModelLessThan::QQmlSortFilterProxyModelLessThan(const
//      QQmlSortFilterProxyModelLessThan &other)
extern "C" Q_DECL_EXPORT
QQmlSortFilterProxyModelLessThan *ritual_ZN32QQmlSortFilterProxyModelLessThanC1ERKS_(
    const QQmlSortFilterProxyModelLessThan *other) {
  return new QQmlSortFilterProxyModelLessThan(*other);
}

//  reads the data member int QQmlSortFilterProxyModelLessThan::sort_column
extern "C" Q_DECL_EXPORT
int ritual_get_32QQmlSortFilterProxyModelLessThan11sort_column(
    QQmlSortFilterProxyModelLessThan *self) {
  return self->sort_column;
}

//  writes the data member int QQmlSortFilterProxyModelLessThan::sort_column
extern "C" Q_DECL_EXPORT
void ritual_set_32QQmlSortFilterProxyModelLessThan11sort_column(
    QQmlSortFilterProxyModelLessThan *self,
    int value) {
  self->sort_column = value;
}

//  reads the data member QModelIndex
//      QQmlSortFilterProxyModelLessThan::source_parent
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_32QQmlSortFilterProxyModelLessThan13source_parent(
    QQmlSortFilterProxyModelLessThan *self) {
  return &self->source_parent;
}

//  writes the data member QModelIndex
//      QQmlSortFilterProxyModelLessThan::source_parent
extern "C" Q_DECL_EXPORT
void ritual_set_32QQmlSortFilterProxyModelLessThan13source_parent(
    QQmlSortFilterProxyModelLessThan *self,
    const QModelIndex *value) {
  self->source_parent = *value;
}

//  reads the data member const QAbstractItemModel *
//      QQmlSortFilterProxyModelLessThan::source_model
extern "C" Q_DECL_EXPORT
const QAbstractItemModel *ritual_get_32QQmlSortFilterProxyModelLessThan12source_model(
    QQmlSortFilterProxyModelLessThan *self) {
  return self->source_model;
}

//  writes the data member const QAbstractItemModel *
//      QQmlSortFilterProxyModelLessThan::source_model
extern "C" Q_DECL_EXPORT
void ritual_set_32QQmlSortFilterProxyModelLessThan12source_model(
    QQmlSortFilterProxyModelLessThan *self,
    const QAbstractItemModel *value) {
  self->source_model = value;
}

//  reads the data member const QSortFilterProxyModelHelper *
//      QQmlSortFilterProxyModelLessThan::proxy_model
extern "C" Q_DECL_EXPORT
const QSortFilterProxyModelHelper *ritual_get_32QQmlSortFilterProxyModelLessThan11proxy_model(
    QQmlSortFilterProxyModelLessThan *self) {
  return self->proxy_model;
}

//  writes the data member const QSortFilterProxyModelHelper *
//      QQmlSortFilterProxyModelLessThan::proxy_model
extern "C" Q_DECL_EXPORT
void ritual_set_32QQmlSortFilterProxyModelLessThan11proxy_model(
    QQmlSortFilterProxyModelLessThan *self,
    const QSortFilterProxyModelHelper *value) {
  self->proxy_model = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  the QMetaType of QQmlSortFilterProxyModelLessThan, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSortFilterProxyModelLessThan() {
  return new QMetaType(QMetaType::fromType<QQmlSortFilterProxyModelLessThan>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
