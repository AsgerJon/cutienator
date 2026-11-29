//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qsortfilterproxymodelhelper_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qsortfilterproxymodelhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif

//  QSortFilterProxyModelDataChanged::QSortFilterProxyModelDataChanged(const
//      QModelIndex &tl, const QModelIndex &br)
extern "C" Q_DECL_EXPORT
QSortFilterProxyModelDataChanged *ritual_ZN32QSortFilterProxyModelDataChangedC1ERK11QModelIndexS2_(
    const QModelIndex *tl,
    const QModelIndex *br) {
  return new QSortFilterProxyModelDataChanged(*tl, *br);
}

//  QSortFilterProxyModelDataChanged::~QSortFilterProxyModelDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSortFilterProxyModelDataChangedD1Ev(
    QSortFilterProxyModelDataChanged *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  QSortFilterProxyModelDataChanged::QSortFilterProxyModelDataChanged(const
//      QSortFilterProxyModelDataChanged &other)
extern "C" Q_DECL_EXPORT
QSortFilterProxyModelDataChanged *ritual_ZN32QSortFilterProxyModelDataChangedC1ERKS_(
    const QSortFilterProxyModelDataChanged *other) {
  return new QSortFilterProxyModelDataChanged(*other);
}

//  reads the data member QModelIndex
//      QSortFilterProxyModelDataChanged::topLeft
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_32QSortFilterProxyModelDataChanged7topLeft(
    QSortFilterProxyModelDataChanged *self) {
  return &self->topLeft;
}

//  writes the data member QModelIndex
//      QSortFilterProxyModelDataChanged::topLeft
extern "C" Q_DECL_EXPORT
void ritual_set_32QSortFilterProxyModelDataChanged7topLeft(
    QSortFilterProxyModelDataChanged *self,
    const QModelIndex *value) {
  self->topLeft = *value;
}

//  reads the data member QModelIndex
//      QSortFilterProxyModelDataChanged::bottomRight
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_32QSortFilterProxyModelDataChanged11bottomRight(
    QSortFilterProxyModelDataChanged *self) {
  return &self->bottomRight;
}

//  writes the data member QModelIndex
//      QSortFilterProxyModelDataChanged::bottomRight
extern "C" Q_DECL_EXPORT
void ritual_set_32QSortFilterProxyModelDataChanged11bottomRight(
    QSortFilterProxyModelDataChanged *self,
    const QModelIndex *value) {
  self->bottomRight = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
