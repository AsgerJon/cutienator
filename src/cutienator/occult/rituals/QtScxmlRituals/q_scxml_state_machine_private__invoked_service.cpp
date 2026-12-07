//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlstatemachine_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlstatemachine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QScxmlStateMachinePrivate::InvokedService::InvokedService()
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate::InvokedService *ritual_ZN25QScxmlStateMachinePrivate14InvokedServiceC1Ev() {
  return new QScxmlStateMachinePrivate::InvokedService();
}

//  reads the data member int
//      QScxmlStateMachinePrivate::InvokedService::invokingState
extern "C" Q_DECL_EXPORT
int ritual_get_25QScxmlStateMachinePrivate14InvokedService13invokingState(
    QScxmlStateMachinePrivate::InvokedService *self) {
  return self->invokingState;
}

//  writes the data member int
//      QScxmlStateMachinePrivate::InvokedService::invokingState
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate14InvokedService13invokingState(
    QScxmlStateMachinePrivate::InvokedService *self,
    int value) {
  self->invokingState = value;
}

//  reads the data member QScxmlInvokableService *
//      QScxmlStateMachinePrivate::InvokedService::service
extern "C" Q_DECL_EXPORT
QScxmlInvokableService *ritual_get_25QScxmlStateMachinePrivate14InvokedService7service(
    QScxmlStateMachinePrivate::InvokedService *self) {
  return self->service;
}

//  writes the data member QScxmlInvokableService *
//      QScxmlStateMachinePrivate::InvokedService::service
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate14InvokedService7service(
    QScxmlStateMachinePrivate::InvokedService *self,
    QScxmlInvokableService *value) {
  self->service = value;
}

//  reads the data member QString
//      QScxmlStateMachinePrivate::InvokedService::serviceName
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QScxmlStateMachinePrivate14InvokedService11serviceName(
    QScxmlStateMachinePrivate::InvokedService *self) {
  return new QString(self->serviceName);
}

//  writes the data member QString
//      QScxmlStateMachinePrivate::InvokedService::serviceName
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate14InvokedService11serviceName(
    QScxmlStateMachinePrivate::InvokedService *self,
    const QString *value) {
  self->serviceName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QScxmlStateMachinePrivate::InvokedService::~InvokedService()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate14InvokedServiceD1Ev(
    QScxmlStateMachinePrivate::InvokedService *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlStateMachinePrivate::InvokedService, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlStateMachinePrivate_InvokedService() {
  return new QMetaType(QMetaType::fromType<QScxmlStateMachinePrivate::InvokedService>());
}
