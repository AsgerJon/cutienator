//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistmodel_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmllistmodel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  ListModel::ElementSync::ElementSync()
extern "C" Q_DECL_EXPORT
ListModel::ElementSync *ritual_ZN9ListModel11ElementSyncC1Ev() {
  return new ListModel::ElementSync();
}

//  reads the data member ListElement * ListModel::ElementSync::src
extern "C" Q_DECL_EXPORT
ListElement *ritual_get_9ListModel11ElementSync3src(
    ListModel::ElementSync *self) {
  return self->src;
}

//  writes the data member ListElement * ListModel::ElementSync::src
extern "C" Q_DECL_EXPORT
void ritual_set_9ListModel11ElementSync3src(
    ListModel::ElementSync *self,
    ListElement *value) {
  self->src = value;
}

//  reads the data member ListElement * ListModel::ElementSync::target
extern "C" Q_DECL_EXPORT
ListElement *ritual_get_9ListModel11ElementSync6target(
    ListModel::ElementSync *self) {
  return self->target;
}

//  writes the data member ListElement * ListModel::ElementSync::target
extern "C" Q_DECL_EXPORT
void ritual_set_9ListModel11ElementSync6target(
    ListModel::ElementSync *self,
    ListElement *value) {
  self->target = value;
}

//  reads the data member int ListModel::ElementSync::srcIndex
extern "C" Q_DECL_EXPORT
int ritual_get_9ListModel11ElementSync8srcIndex(
    ListModel::ElementSync *self) {
  return self->srcIndex;
}

//  writes the data member int ListModel::ElementSync::srcIndex
extern "C" Q_DECL_EXPORT
void ritual_set_9ListModel11ElementSync8srcIndex(
    ListModel::ElementSync *self,
    int value) {
  self->srcIndex = value;
}

//  reads the data member int ListModel::ElementSync::targetIndex
extern "C" Q_DECL_EXPORT
int ritual_get_9ListModel11ElementSync11targetIndex(
    ListModel::ElementSync *self) {
  return self->targetIndex;
}

//  writes the data member int ListModel::ElementSync::targetIndex
extern "C" Q_DECL_EXPORT
void ritual_set_9ListModel11ElementSync11targetIndex(
    ListModel::ElementSync *self,
    int value) {
  self->targetIndex = value;
}

//  reads the data member QList<int> ListModel::ElementSync::changedRoles
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_9ListModel11ElementSync12changedRoles(
    ListModel::ElementSync *self) {
  return &self->changedRoles;
}

//  writes the data member QList<int> ListModel::ElementSync::changedRoles
extern "C" Q_DECL_EXPORT
void ritual_set_9ListModel11ElementSync12changedRoles(
    ListModel::ElementSync *self,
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

//  ListModel::ElementSync::~ElementSync()
extern "C" Q_DECL_EXPORT
void ritual_ZN9ListModel11ElementSyncD1Ev(ListModel::ElementSync *self) {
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

//  the QMetaType of ListModel::ElementSync, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ListModel_ElementSync() {
  return new QMetaType(QMetaType::fromType<ListModel::ElementSync>());
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)
