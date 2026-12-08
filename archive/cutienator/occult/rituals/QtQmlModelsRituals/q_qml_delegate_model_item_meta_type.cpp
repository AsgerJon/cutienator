//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmldelegatemodel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QQmlDelegateModelItemMetaType::QQmlDelegateModelItemMetaType(QV4::Executi
//      onEngine *engine, QQmlDelegateModel *model, const QStringList
//      &groupNames)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelItemMetaType *ritual_ZN29QQmlDelegateModelItemMetaTypeC1EPN3QV415ExecutionEngineEP17QQmlDelegateModelRK5QListI7QStringE(
    QV4::ExecutionEngine *engine,
    QQmlDelegateModel *model,
    const QList<QString> *groupNames) {
  return new QQmlDelegateModelItemMetaType(engine, model, *groupNames);
}

//  QQmlDelegateModelItemMetaType::QQmlDelegateModelItemMetaType(QV4::Executi
//      onEngine *engine, QQmlTableInstanceModel *model)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelItemMetaType *ritual_ZN29QQmlDelegateModelItemMetaTypeC1EPN3QV415ExecutionEngineEP22QQmlTableInstanceModel(
    QV4::ExecutionEngine *engine,
    QQmlTableInstanceModel *model) {
  return new QQmlDelegateModelItemMetaType(engine, model);
}

//  QQmlDelegateModelItemMetaType::~QQmlDelegateModelItemMetaType()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlDelegateModelItemMetaTypeD1Ev(
    QQmlDelegateModelItemMetaType *self) {
  delete self;
}

//  void QQmlDelegateModelItemMetaType::initializeAttachedMetaObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlDelegateModelItemMetaType28initializeAttachedMetaObjectEv(
    QQmlDelegateModelItemMetaType *self) {
  self->initializeAttachedMetaObject();
}

//  void QQmlDelegateModelItemMetaType::initializePrototype()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlDelegateModelItemMetaType19initializePrototypeEv(
    QQmlDelegateModelItemMetaType *self) {
  self->initializePrototype();
}

//  int QQmlDelegateModelItemMetaType::parseGroups(const QStringList
//      &groupNames) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QQmlDelegateModelItemMetaType11parseGroupsERK5QListI7QStringE(
    const QQmlDelegateModelItemMetaType *self,
    const QList<QString> *groupNames) {
  return self->parseGroups(*groupNames);
}

//  int QQmlDelegateModelItemMetaType::parseGroups(const QV4::Value
//      &groupNames) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QQmlDelegateModelItemMetaType11parseGroupsERKN3QV45ValueE(
    const QQmlDelegateModelItemMetaType *self,
    const QV4::Value *groupNames) {
  return self->parseGroups(*groupNames);
}

//  QQmlDelegateModel *QQmlDelegateModelItemMetaType::delegateModel() const
extern "C" Q_DECL_EXPORT
QQmlDelegateModel *ritual_ZNK29QQmlDelegateModelItemMetaType13delegateModelEv(
    const QQmlDelegateModelItemMetaType *self) {
  return self->delegateModel();
}

//  qsizetype QQmlDelegateModelItemMetaType::groupCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK29QQmlDelegateModelItemMetaType10groupCountEv(
    const QQmlDelegateModelItemMetaType *self) {
  return self->groupCount();
}

//  void QQmlDelegateModelItemMetaType::emitModelChanged() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK29QQmlDelegateModelItemMetaType16emitModelChangedEv(
    const QQmlDelegateModelItemMetaType *self) {
  self->emitModelChanged();
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQml/private/qv4persistent_p.h>

//  reads the data member QV4::ExecutionEngine *const
//      QQmlDelegateModelItemMetaType::v4Engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_29QQmlDelegateModelItemMetaType8v4Engine(
    QQmlDelegateModelItemMetaType *self) {
  return self->v4Engine;
}

//  reads the data member const QStringList
//      QQmlDelegateModelItemMetaType::groupNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_29QQmlDelegateModelItemMetaType10groupNames(
    QQmlDelegateModelItemMetaType *self) {
  return new QList<QString>(self->groupNames);
}

//  reads the data member QV4::PersistentValue
//      QQmlDelegateModelItemMetaType::modelItemProto
extern "C" Q_DECL_EXPORT
QV4::PersistentValue *ritual_get_29QQmlDelegateModelItemMetaType14modelItemProto(
    QQmlDelegateModelItemMetaType *self) {
  return &self->modelItemProto;
}

//  writes the data member QV4::PersistentValue
//      QQmlDelegateModelItemMetaType::modelItemProto
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlDelegateModelItemMetaType14modelItemProto(
    QQmlDelegateModelItemMetaType *self,
    const QV4::PersistentValue *value) {
  self->modelItemProto = *value;
}

//  reads the data member ModelKind QQmlDelegateModelItemMetaType::modelKind
extern "C" Q_DECL_EXPORT
QQmlDelegateModelItemMetaType::ModelKind ritual_get_29QQmlDelegateModelItemMetaType9modelKind(
    QQmlDelegateModelItemMetaType *self) {
  return self->modelKind;
}

//  writes the data member ModelKind QQmlDelegateModelItemMetaType::modelKind
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlDelegateModelItemMetaType9modelKind(
    QQmlDelegateModelItemMetaType *self,
    QQmlDelegateModelItemMetaType::ModelKind value) {
  self->modelKind = value;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  reads the data member QPointer<QQmlInstanceModel>
//      QQmlDelegateModelItemMetaType::model
extern "C" Q_DECL_EXPORT
QQmlInstanceModel *ritual_get_29QQmlDelegateModelItemMetaType5model(
    QQmlDelegateModelItemMetaType *self) {
  return (self->model).data();
}

//  writes the data member QPointer<QQmlInstanceModel>
//      QQmlDelegateModelItemMetaType::model
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlDelegateModelItemMetaType5model(
    QQmlDelegateModelItemMetaType *self,
    QQmlInstanceModel *value) {
  self->model = QPointer<QQmlInstanceModel>(value);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  the QMetaType of QQmlDelegateModelItemMetaType, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDelegateModelItemMetaType() {
  return new QMetaType(QMetaType::fromType<QQmlDelegateModelItemMetaType>());
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
