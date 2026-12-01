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

//  QQmlTreeModelToTableModel::SignalFreezer::SignalFreezer(QQmlTreeModelToTa
//      bleModel *parent)
extern "C" Q_DECL_EXPORT
QQmlTreeModelToTableModel::SignalFreezer *ritual_ZN25QQmlTreeModelToTableModel13SignalFreezerC1EPS_(
    QQmlTreeModelToTableModel *parent) {
  return new QQmlTreeModelToTableModel::SignalFreezer(parent);
}

//  QQmlTreeModelToTableModel::SignalFreezer::~SignalFreezer()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlTreeModelToTableModel13SignalFreezerD1Ev(
    QQmlTreeModelToTableModel::SignalFreezer *self) {
  delete self;
}

//  reads the data member QQmlTreeModelToTableModel *
//      QQmlTreeModelToTableModel::SignalFreezer::m_parent
extern "C" Q_DECL_EXPORT
QQmlTreeModelToTableModel *ritual_get_25QQmlTreeModelToTableModel13SignalFreezer8m_parent(
    QQmlTreeModelToTableModel::SignalFreezer *self) {
  return self->m_parent;
}

//  writes the data member QQmlTreeModelToTableModel *
//      QQmlTreeModelToTableModel::SignalFreezer::m_parent
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlTreeModelToTableModel13SignalFreezer8m_parent(
    QQmlTreeModelToTableModel::SignalFreezer *self,
    QQmlTreeModelToTableModel *value) {
  self->m_parent = value;
}

#endif  // QT_CONFIG(qml_table_model)
