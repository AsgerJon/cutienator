//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistmodel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmllistmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QQmlListModel::ElementSync::ElementSync()
extern "C" Q_DECL_EXPORT
QQmlListModel::ElementSync *ritual_ZN13QQmlListModel11ElementSyncC1Ev() {
  return new QQmlListModel::ElementSync();
}

//  reads the data member DynamicRoleModelNode *
//      QQmlListModel::ElementSync::src
extern "C" Q_DECL_EXPORT
DynamicRoleModelNode *ritual_get_13QQmlListModel11ElementSync3src(
    QQmlListModel::ElementSync *self) {
  return self->src;
}

//  writes the data member DynamicRoleModelNode *
//      QQmlListModel::ElementSync::src
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel11ElementSync3src(
    QQmlListModel::ElementSync *self,
    DynamicRoleModelNode *value) {
  self->src = value;
}

//  reads the data member DynamicRoleModelNode *
//      QQmlListModel::ElementSync::target
extern "C" Q_DECL_EXPORT
DynamicRoleModelNode *ritual_get_13QQmlListModel11ElementSync6target(
    QQmlListModel::ElementSync *self) {
  return self->target;
}

//  writes the data member DynamicRoleModelNode *
//      QQmlListModel::ElementSync::target
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel11ElementSync6target(
    QQmlListModel::ElementSync *self,
    DynamicRoleModelNode *value) {
  self->target = value;
}

//  reads the data member int QQmlListModel::ElementSync::srcIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlListModel11ElementSync8srcIndex(
    QQmlListModel::ElementSync *self) {
  return self->srcIndex;
}

//  writes the data member int QQmlListModel::ElementSync::srcIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel11ElementSync8srcIndex(
    QQmlListModel::ElementSync *self,
    int value) {
  self->srcIndex = value;
}

//  reads the data member int QQmlListModel::ElementSync::targetIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlListModel11ElementSync11targetIndex(
    QQmlListModel::ElementSync *self) {
  return self->targetIndex;
}

//  writes the data member int QQmlListModel::ElementSync::targetIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel11ElementSync11targetIndex(
    QQmlListModel::ElementSync *self,
    int value) {
  self->targetIndex = value;
}

//  reads the data member QList<int> QQmlListModel::ElementSync::changedRoles
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_13QQmlListModel11ElementSync12changedRoles(
    QQmlListModel::ElementSync *self) {
  return &self->changedRoles;
}

//  writes the data member QList<int>
//      QQmlListModel::ElementSync::changedRoles
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel11ElementSync12changedRoles(
    QQmlListModel::ElementSync *self,
    const QList<int> *value) {
  self->changedRoles = *value;
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)

//  QQmlListModel::ElementSync::~ElementSync()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel11ElementSyncD1Ev(
    QQmlListModel::ElementSync *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)

//  the QMetaType of QQmlListModel::ElementSync, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlListModel_ElementSync() {
  return new QMetaType(QMetaType::fromType<QQmlListModel::ElementSync>());
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)
