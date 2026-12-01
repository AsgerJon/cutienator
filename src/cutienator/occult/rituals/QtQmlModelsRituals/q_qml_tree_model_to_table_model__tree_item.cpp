//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmltreemodeltotablemodel_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_table_model)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmltreemodeltotablemodel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>

//  QQmlTreeModelToTableModel::TreeItem::TreeItem(const QModelIndex &idx, int
//      d, int e)
extern "C" Q_DECL_EXPORT
QQmlTreeModelToTableModel::TreeItem *ritual_ZN25QQmlTreeModelToTableModel8TreeItemC1ERK11QModelIndexii(
    const QModelIndex *idx,
    int d,
    int e) {
  return new QQmlTreeModelToTableModel::TreeItem(*idx, d, e);
}

//  bool QQmlTreeModelToTableModel::TreeItem::operator==(const TreeItem
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QQmlTreeModelToTableModel8TreeItemeqERKS0_(
    const QQmlTreeModelToTableModel::TreeItem *self,
    const QQmlTreeModelToTableModel::TreeItem *other) {
  return self->operator==(*other);
}

//  reads the data member QPersistentModelIndex
//      QQmlTreeModelToTableModel::TreeItem::index
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_get_25QQmlTreeModelToTableModel8TreeItem5index(
    QQmlTreeModelToTableModel::TreeItem *self) {
  return &self->index;
}

//  writes the data member QPersistentModelIndex
//      QQmlTreeModelToTableModel::TreeItem::index
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlTreeModelToTableModel8TreeItem5index(
    QQmlTreeModelToTableModel::TreeItem *self,
    const QPersistentModelIndex *value) {
  self->index = *value;
}

//  reads the data member int QQmlTreeModelToTableModel::TreeItem::depth
extern "C" Q_DECL_EXPORT
int ritual_get_25QQmlTreeModelToTableModel8TreeItem5depth(
    QQmlTreeModelToTableModel::TreeItem *self) {
  return self->depth;
}

//  writes the data member int QQmlTreeModelToTableModel::TreeItem::depth
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlTreeModelToTableModel8TreeItem5depth(
    QQmlTreeModelToTableModel::TreeItem *self,
    int value) {
  self->depth = value;
}

//  reads the data member bool QQmlTreeModelToTableModel::TreeItem::expanded
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQmlTreeModelToTableModel8TreeItem8expanded(
    QQmlTreeModelToTableModel::TreeItem *self) {
  return self->expanded;
}

//  writes the data member bool QQmlTreeModelToTableModel::TreeItem::expanded
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlTreeModelToTableModel8TreeItem8expanded(
    QQmlTreeModelToTableModel::TreeItem *self,
    bool value) {
  self->expanded = value;
}

#endif  // QT_CONFIG(qml_table_model)
