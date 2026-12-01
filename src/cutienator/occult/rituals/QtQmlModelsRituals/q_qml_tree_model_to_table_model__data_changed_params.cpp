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

//  QQmlTreeModelToTableModel::DataChangedParams::DataChangedParams()
extern "C" Q_DECL_EXPORT
QQmlTreeModelToTableModel::DataChangedParams *ritual_ZN25QQmlTreeModelToTableModel17DataChangedParamsC1Ev() {
  return new QQmlTreeModelToTableModel::DataChangedParams();
}

//  reads the data member int
//      QQmlTreeModelToTableModel::DataChangedParams::top
extern "C" Q_DECL_EXPORT
int ritual_get_25QQmlTreeModelToTableModel17DataChangedParams3top(
    QQmlTreeModelToTableModel::DataChangedParams *self) {
  return self->top;
}

//  writes the data member int
//      QQmlTreeModelToTableModel::DataChangedParams::top
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlTreeModelToTableModel17DataChangedParams3top(
    QQmlTreeModelToTableModel::DataChangedParams *self,
    int value) {
  self->top = value;
}

//  reads the data member int
//      QQmlTreeModelToTableModel::DataChangedParams::bottom
extern "C" Q_DECL_EXPORT
int ritual_get_25QQmlTreeModelToTableModel17DataChangedParams6bottom(
    QQmlTreeModelToTableModel::DataChangedParams *self) {
  return self->bottom;
}

//  writes the data member int
//      QQmlTreeModelToTableModel::DataChangedParams::bottom
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlTreeModelToTableModel17DataChangedParams6bottom(
    QQmlTreeModelToTableModel::DataChangedParams *self,
    int value) {
  self->bottom = value;
}

#endif  // QT_CONFIG(qml_table_model)
