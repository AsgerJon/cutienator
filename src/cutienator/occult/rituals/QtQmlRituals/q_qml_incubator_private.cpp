//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlincubator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlincubator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlIncubatorPrivate::QQmlIncubatorPrivate(QQmlIncubator *q,
//      QQmlIncubator::IncubationMode m)
extern "C" Q_DECL_EXPORT
QQmlIncubatorPrivate *ritual_ZN20QQmlIncubatorPrivateC1EP13QQmlIncubatorNS0_14IncubationModeE(
    QQmlIncubator *q,
    QQmlIncubator::IncubationMode m) {
  return new QQmlIncubatorPrivate(q, m);
}

//  QQmlIncubatorPrivate::~QQmlIncubatorPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlIncubatorPrivateD1Ev(QQmlIncubatorPrivate *self) {
  delete self;
}

//  QQmlIncubatorPrivate *QQmlIncubatorPrivate::get(QQmlIncubator *incubator)
extern "C" Q_DECL_EXPORT
QQmlIncubatorPrivate *ritual_ZN20QQmlIncubatorPrivate3getEP13QQmlIncubator(
    QQmlIncubator *incubator) {
  return QQmlIncubatorPrivate::get(incubator);
}

//  QQmlIncubator::Status QQmlIncubatorPrivate::calculateStatus() const
extern "C" Q_DECL_EXPORT
QQmlIncubator::Status ritual_ZNK20QQmlIncubatorPrivate15calculateStatusEv(
    const QQmlIncubatorPrivate *self) {
  return self->calculateStatus();
}

//  void QQmlIncubatorPrivate::changeStatus(QQmlIncubator::Status a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlIncubatorPrivate12changeStatusEN13QQmlIncubator6StatusE(
    QQmlIncubatorPrivate *self,
    QQmlIncubator::Status a0) {
  self->changeStatus(a0);
}

//  void QQmlIncubatorPrivate::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlIncubatorPrivate5clearEv(QQmlIncubatorPrivate *self) {
  self->clear();
}

//  void QQmlIncubatorPrivate::forceCompletion(QQmlInstantiationInterrupt &i)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlIncubatorPrivate15forceCompletionER26QQmlInstantiationInterrupt(
    QQmlIncubatorPrivate *self,
    QQmlInstantiationInterrupt *i) {
  self->forceCompletion(*i);
}

//  void QQmlIncubatorPrivate::incubate(QQmlInstantiationInterrupt &i)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlIncubatorPrivate8incubateER26QQmlInstantiationInterrupt(
    QQmlIncubatorPrivate *self,
    QQmlInstantiationInterrupt *i) {
  self->incubate(*i);
}

//  void QQmlIncubatorPrivate::incubateCppBasedComponent(QQmlComponent
//      *component, QQmlContext *context)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlIncubatorPrivate25incubateCppBasedComponentEP13QQmlComponentP11QQmlContext(
    QQmlIncubatorPrivate *self,
    QQmlComponent *component,
    QQmlContext *context) {
  self->incubateCppBasedComponent(component, context);
}

//  RequiredProperties *QQmlIncubatorPrivate::requiredProperties()
extern "C" Q_DECL_EXPORT
RequiredProperties *ritual_ZN20QQmlIncubatorPrivate18requiredPropertiesEv(
    QQmlIncubatorPrivate *self) {
  return self->requiredProperties();
}

//  bool QQmlIncubatorPrivate::hadTopLevelRequiredProperties() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQmlIncubatorPrivate29hadTopLevelRequiredPropertiesEv(
    const QQmlIncubatorPrivate *self) {
  return self->hadTopLevelRequiredProperties();
}

//  QQmlIncubatorPrivate as the QSharedData it is built on
extern "C" Q_DECL_EXPORT
QSharedData *ritual_cast_QQmlIncubatorPrivate_QSharedData(
    QQmlIncubatorPrivate *self) {
  return static_cast<QSharedData *>(self);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/qqmlerror.h>
#include <QtQml/private/qqmlvme_p.h>
#include <QtQml/private/qintrusivelist_p.h>
#include <QtQml/private/qrecursionwatcher_p.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member int QQmlIncubatorPrivate::subComponentToCreate
extern "C" Q_DECL_EXPORT
int ritual_get_20QQmlIncubatorPrivate20subComponentToCreate(
    QQmlIncubatorPrivate *self) {
  return self->subComponentToCreate;
}

//  writes the data member int QQmlIncubatorPrivate::subComponentToCreate
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate20subComponentToCreate(
    QQmlIncubatorPrivate *self,
    int value) {
  self->subComponentToCreate = value;
}

//  reads the data member QQmlIncubator * QQmlIncubatorPrivate::q
extern "C" Q_DECL_EXPORT
QQmlIncubator *ritual_get_20QQmlIncubatorPrivate1q(
    QQmlIncubatorPrivate *self) {
  return self->q;
}

//  writes the data member QQmlIncubator * QQmlIncubatorPrivate::q
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate1q(
    QQmlIncubatorPrivate *self,
    QQmlIncubator *value) {
  self->q = value;
}

//  reads the data member QQmlIncubator::Status QQmlIncubatorPrivate::status
extern "C" Q_DECL_EXPORT
QQmlIncubator::Status ritual_get_20QQmlIncubatorPrivate6status(
    QQmlIncubatorPrivate *self) {
  return self->status;
}

//  writes the data member QQmlIncubator::Status QQmlIncubatorPrivate::status
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate6status(
    QQmlIncubatorPrivate *self,
    QQmlIncubator::Status value) {
  self->status = value;
}

//  reads the data member QQmlIncubator::IncubationMode
//      QQmlIncubatorPrivate::mode
extern "C" Q_DECL_EXPORT
QQmlIncubator::IncubationMode ritual_get_20QQmlIncubatorPrivate4mode(
    QQmlIncubatorPrivate *self) {
  return self->mode;
}

//  writes the data member QQmlIncubator::IncubationMode
//      QQmlIncubatorPrivate::mode
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate4mode(
    QQmlIncubatorPrivate *self,
    QQmlIncubator::IncubationMode value) {
  self->mode = value;
}

//  reads the data member bool QQmlIncubatorPrivate::isAsynchronous
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQmlIncubatorPrivate14isAsynchronous(
    QQmlIncubatorPrivate *self) {
  return self->isAsynchronous;
}

//  writes the data member bool QQmlIncubatorPrivate::isAsynchronous
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate14isAsynchronous(
    QQmlIncubatorPrivate *self,
    bool value) {
  self->isAsynchronous = value;
}

//  reads the data member Progress QQmlIncubatorPrivate::progress
extern "C" Q_DECL_EXPORT
QQmlIncubatorPrivate::Progress ritual_get_20QQmlIncubatorPrivate8progress(
    QQmlIncubatorPrivate *self) {
  return self->progress;
}

//  writes the data member Progress QQmlIncubatorPrivate::progress
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate8progress(
    QQmlIncubatorPrivate *self,
    QQmlIncubatorPrivate::Progress value) {
  self->progress = value;
}

//  reads the data member QList<QQmlError> QQmlIncubatorPrivate::errors
extern "C" Q_DECL_EXPORT
QList<QQmlError> *ritual_get_20QQmlIncubatorPrivate6errors(
    QQmlIncubatorPrivate *self) {
  return &self->errors;
}

//  writes the data member QList<QQmlError> QQmlIncubatorPrivate::errors
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate6errors(
    QQmlIncubatorPrivate *self,
    const QList<QQmlError> *value) {
  self->errors = *value;
}

//  reads the data member QQmlEnginePrivate *
//      QQmlIncubatorPrivate::enginePriv
extern "C" Q_DECL_EXPORT
QQmlEnginePrivate *ritual_get_20QQmlIncubatorPrivate10enginePriv(
    QQmlIncubatorPrivate *self) {
  return self->enginePriv;
}

//  writes the data member QQmlEnginePrivate *
//      QQmlIncubatorPrivate::enginePriv
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate10enginePriv(
    QQmlIncubatorPrivate *self,
    QQmlEnginePrivate *value) {
  self->enginePriv = value;
}

//  reads the data member QQmlVMEGuard QQmlIncubatorPrivate::vmeGuard
extern "C" Q_DECL_EXPORT
QQmlVMEGuard *ritual_get_20QQmlIncubatorPrivate8vmeGuard(
    QQmlIncubatorPrivate *self) {
  return &self->vmeGuard;
}

//  writes the data member QQmlVMEGuard QQmlIncubatorPrivate::vmeGuard
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate8vmeGuard(
    QQmlIncubatorPrivate *self,
    const QQmlVMEGuard *value) {
  self->vmeGuard = *value;
}

//  reads the data member QIntrusiveListNode
//      QQmlIncubatorPrivate::nextWaitingFor
extern "C" Q_DECL_EXPORT
QIntrusiveListNode *ritual_get_20QQmlIncubatorPrivate14nextWaitingFor(
    QQmlIncubatorPrivate *self) {
  return &self->nextWaitingFor;
}

//  writes the data member QIntrusiveListNode
//      QQmlIncubatorPrivate::nextWaitingFor
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate14nextWaitingFor(
    QQmlIncubatorPrivate *self,
    const QIntrusiveListNode *value) {
  self->nextWaitingFor = *value;
}

//  reads the data member QRecursionNode QQmlIncubatorPrivate::recursion
extern "C" Q_DECL_EXPORT
QRecursionNode *ritual_get_20QQmlIncubatorPrivate9recursion(
    QQmlIncubatorPrivate *self) {
  return &self->recursion;
}

//  writes the data member QRecursionNode QQmlIncubatorPrivate::recursion
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate9recursion(
    QQmlIncubatorPrivate *self,
    const QRecursionNode *value) {
  self->recursion = *value;
}

//  reads the data member QVariantMap QQmlIncubatorPrivate::initialProperties
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_20QQmlIncubatorPrivate17initialProperties(
    QQmlIncubatorPrivate *self) {
  return &self->initialProperties;
}

//  writes the data member QVariantMap
//      QQmlIncubatorPrivate::initialProperties
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate17initialProperties(
    QQmlIncubatorPrivate *self,
    const QMap<QString, QVariant> *value) {
  self->initialProperties = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>

//  reads the data member QPointer<QObject> QQmlIncubatorPrivate::result
extern "C" Q_DECL_EXPORT
QObject *ritual_get_20QQmlIncubatorPrivate6result(
    QQmlIncubatorPrivate *self) {
  return (self->result).data();
}

//  writes the data member QPointer<QObject> QQmlIncubatorPrivate::result
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlIncubatorPrivate6result(
    QQmlIncubatorPrivate *self,
    QObject *value) {
  self->result = QPointer<QObject>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlIncubatorPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlIncubatorPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlIncubatorPrivate>());
}
