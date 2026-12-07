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

//  QQmlSortFilterProxyModelGreaterThan::QQmlSortFilterProxyModelGreaterThan(
//      int column, const QModelIndex &parent, const QAbstractItemModel
//      *source, const QSortFilterProxyModelHelper *helper)
extern "C" Q_DECL_EXPORT
QQmlSortFilterProxyModelGreaterThan *ritual_ZN35QQmlSortFilterProxyModelGreaterThanC1EiRK11QModelIndexPK18QAbstractItemModelPK27QSortFilterProxyModelHelper(
    int column,
    const QModelIndex *parent,
    const QAbstractItemModel *source,
    const QSortFilterProxyModelHelper *helper) {
  return new QQmlSortFilterProxyModelGreaterThan(
      column,
      *parent,
      source,
      helper);
}

//  bool QQmlSortFilterProxyModelGreaterThan::operator()(int r1, int r2)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK35QQmlSortFilterProxyModelGreaterThanclEii(
    const QQmlSortFilterProxyModelGreaterThan *self,
    int r1,
    int r2) {
  return self->operator()(r1, r2);
}

//  QQmlSortFilterProxyModelGreaterThan::~QQmlSortFilterProxyModelGreaterThan
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QQmlSortFilterProxyModelGreaterThanD1Ev(
    QQmlSortFilterProxyModelGreaterThan *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  QQmlSortFilterProxyModelGreaterThan::QQmlSortFilterProxyModelGreaterThan(
//      const QQmlSortFilterProxyModelGreaterThan &other)
extern "C" Q_DECL_EXPORT
QQmlSortFilterProxyModelGreaterThan *ritual_ZN35QQmlSortFilterProxyModelGreaterThanC1ERKS_(
    const QQmlSortFilterProxyModelGreaterThan *other) {
  return new QQmlSortFilterProxyModelGreaterThan(*other);
}

//  reads the data member int
//      QQmlSortFilterProxyModelGreaterThan::sort_column
extern "C" Q_DECL_EXPORT
int ritual_get_35QQmlSortFilterProxyModelGreaterThan11sort_column(
    QQmlSortFilterProxyModelGreaterThan *self) {
  return self->sort_column;
}

//  writes the data member int
//      QQmlSortFilterProxyModelGreaterThan::sort_column
extern "C" Q_DECL_EXPORT
void ritual_set_35QQmlSortFilterProxyModelGreaterThan11sort_column(
    QQmlSortFilterProxyModelGreaterThan *self,
    int value) {
  self->sort_column = value;
}

//  reads the data member QModelIndex
//      QQmlSortFilterProxyModelGreaterThan::source_parent
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_35QQmlSortFilterProxyModelGreaterThan13source_parent(
    QQmlSortFilterProxyModelGreaterThan *self) {
  return &self->source_parent;
}

//  writes the data member QModelIndex
//      QQmlSortFilterProxyModelGreaterThan::source_parent
extern "C" Q_DECL_EXPORT
void ritual_set_35QQmlSortFilterProxyModelGreaterThan13source_parent(
    QQmlSortFilterProxyModelGreaterThan *self,
    const QModelIndex *value) {
  self->source_parent = *value;
}

//  reads the data member const QAbstractItemModel *
//      QQmlSortFilterProxyModelGreaterThan::source_model
extern "C" Q_DECL_EXPORT
const QAbstractItemModel *ritual_get_35QQmlSortFilterProxyModelGreaterThan12source_model(
    QQmlSortFilterProxyModelGreaterThan *self) {
  return self->source_model;
}

//  writes the data member const QAbstractItemModel *
//      QQmlSortFilterProxyModelGreaterThan::source_model
extern "C" Q_DECL_EXPORT
void ritual_set_35QQmlSortFilterProxyModelGreaterThan12source_model(
    QQmlSortFilterProxyModelGreaterThan *self,
    const QAbstractItemModel *value) {
  self->source_model = value;
}

//  reads the data member const QSortFilterProxyModelHelper *
//      QQmlSortFilterProxyModelGreaterThan::proxy_model
extern "C" Q_DECL_EXPORT
const QSortFilterProxyModelHelper *ritual_get_35QQmlSortFilterProxyModelGreaterThan11proxy_model(
    QQmlSortFilterProxyModelGreaterThan *self) {
  return self->proxy_model;
}

//  writes the data member const QSortFilterProxyModelHelper *
//      QQmlSortFilterProxyModelGreaterThan::proxy_model
extern "C" Q_DECL_EXPORT
void ritual_set_35QQmlSortFilterProxyModelGreaterThan11proxy_model(
    QQmlSortFilterProxyModelGreaterThan *self,
    const QSortFilterProxyModelHelper *value) {
  self->proxy_model = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  the QMetaType of QQmlSortFilterProxyModelGreaterThan, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSortFilterProxyModelGreaterThan() {
  return new QMetaType(QMetaType::fromType<QQmlSortFilterProxyModelGreaterThan>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
