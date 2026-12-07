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

//  QSortFilterProxyModelHelper::Mapping::~Mapping()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSortFilterProxyModelHelper7MappingD1Ev(
    QSortFilterProxyModelHelper::Mapping *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qlist.h>

//  QSortFilterProxyModelHelper::Mapping::Mapping()
extern "C" Q_DECL_EXPORT
QSortFilterProxyModelHelper::Mapping *ritual_ZN27QSortFilterProxyModelHelper7MappingC1Ev() {
  return new QSortFilterProxyModelHelper::Mapping();
}

//  QSortFilterProxyModelHelper::Mapping::Mapping(const
//      QSortFilterProxyModelHelper::Mapping &other)
extern "C" Q_DECL_EXPORT
QSortFilterProxyModelHelper::Mapping *ritual_ZN27QSortFilterProxyModelHelper7MappingC1ERKS0_(
    const QSortFilterProxyModelHelper::Mapping *other) {
  return new QSortFilterProxyModelHelper::Mapping(*other);
}

//  reads the data member QList<int>
//      QSortFilterProxyModelHelper::Mapping::source_rows
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_27QSortFilterProxyModelHelper7Mapping11source_rows(
    QSortFilterProxyModelHelper::Mapping *self) {
  return &self->source_rows;
}

//  writes the data member QList<int>
//      QSortFilterProxyModelHelper::Mapping::source_rows
extern "C" Q_DECL_EXPORT
void ritual_set_27QSortFilterProxyModelHelper7Mapping11source_rows(
    QSortFilterProxyModelHelper::Mapping *self,
    const QList<int> *value) {
  self->source_rows = *value;
}

//  reads the data member QList<int>
//      QSortFilterProxyModelHelper::Mapping::source_columns
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_27QSortFilterProxyModelHelper7Mapping14source_columns(
    QSortFilterProxyModelHelper::Mapping *self) {
  return &self->source_columns;
}

//  writes the data member QList<int>
//      QSortFilterProxyModelHelper::Mapping::source_columns
extern "C" Q_DECL_EXPORT
void ritual_set_27QSortFilterProxyModelHelper7Mapping14source_columns(
    QSortFilterProxyModelHelper::Mapping *self,
    const QList<int> *value) {
  self->source_columns = *value;
}

//  reads the data member QList<int>
//      QSortFilterProxyModelHelper::Mapping::proxy_rows
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_27QSortFilterProxyModelHelper7Mapping10proxy_rows(
    QSortFilterProxyModelHelper::Mapping *self) {
  return &self->proxy_rows;
}

//  writes the data member QList<int>
//      QSortFilterProxyModelHelper::Mapping::proxy_rows
extern "C" Q_DECL_EXPORT
void ritual_set_27QSortFilterProxyModelHelper7Mapping10proxy_rows(
    QSortFilterProxyModelHelper::Mapping *self,
    const QList<int> *value) {
  self->proxy_rows = *value;
}

//  reads the data member QList<int>
//      QSortFilterProxyModelHelper::Mapping::proxy_columns
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_27QSortFilterProxyModelHelper7Mapping13proxy_columns(
    QSortFilterProxyModelHelper::Mapping *self) {
  return &self->proxy_columns;
}

//  writes the data member QList<int>
//      QSortFilterProxyModelHelper::Mapping::proxy_columns
extern "C" Q_DECL_EXPORT
void ritual_set_27QSortFilterProxyModelHelper7Mapping13proxy_columns(
    QSortFilterProxyModelHelper::Mapping *self,
    const QList<int> *value) {
  self->proxy_columns = *value;
}

//  reads the data member QList<QModelIndex>
//      QSortFilterProxyModelHelper::Mapping::mapped_children
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_get_27QSortFilterProxyModelHelper7Mapping15mapped_children(
    QSortFilterProxyModelHelper::Mapping *self) {
  return &self->mapped_children;
}

//  writes the data member QList<QModelIndex>
//      QSortFilterProxyModelHelper::Mapping::mapped_children
extern "C" Q_DECL_EXPORT
void ritual_set_27QSortFilterProxyModelHelper7Mapping15mapped_children(
    QSortFilterProxyModelHelper::Mapping *self,
    const QList<QModelIndex> *value) {
  self->mapped_children = *value;
}

//  reads the data member QModelIndex
//      QSortFilterProxyModelHelper::Mapping::source_parent
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_27QSortFilterProxyModelHelper7Mapping13source_parent(
    QSortFilterProxyModelHelper::Mapping *self) {
  return &self->source_parent;
}

//  writes the data member QModelIndex
//      QSortFilterProxyModelHelper::Mapping::source_parent
extern "C" Q_DECL_EXPORT
void ritual_set_27QSortFilterProxyModelHelper7Mapping13source_parent(
    QSortFilterProxyModelHelper::Mapping *self,
    const QModelIndex *value) {
  self->source_parent = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  the QMetaType of QSortFilterProxyModelHelper::Mapping, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSortFilterProxyModelHelper_Mapping() {
  return new QMetaType(QMetaType::fromType<QSortFilterProxyModelHelper::Mapping>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
