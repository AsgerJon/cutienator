//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtPrivate::CompatPropertySafePoint::CompatPropertySafePoint(QBindingStatu
//      s *status, QUntypedPropertyData *property)
extern "C" Q_DECL_EXPORT
QtPrivate::CompatPropertySafePoint *ritual_ZN9QtPrivate23CompatPropertySafePointC1EP14QBindingStatusP20QUntypedPropertyData(
    QBindingStatus *status,
    QUntypedPropertyData *property) {
  return new QtPrivate::CompatPropertySafePoint(status, property);
}

//  QtPrivate::CompatPropertySafePoint::~CompatPropertySafePoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate23CompatPropertySafePointD1Ev(
    QtPrivate::CompatPropertySafePoint *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::CompatPropertySafePoint::CompatPropertySafePoint(const
//      QtPrivate::CompatPropertySafePoint &other)
extern "C" Q_DECL_EXPORT
QtPrivate::CompatPropertySafePoint *ritual_ZN9QtPrivate23CompatPropertySafePointC1ERKS0_(
    const QtPrivate::CompatPropertySafePoint *other) {
  return new QtPrivate::CompatPropertySafePoint(*other);
}

//  reads the data member QUntypedPropertyData *
//      QtPrivate::CompatPropertySafePoint::property
extern "C" Q_DECL_EXPORT
QUntypedPropertyData *ritual_get_9QtPrivate23CompatPropertySafePoint8property(
    QtPrivate::CompatPropertySafePoint *self) {
  return self->property;
}

//  writes the data member QUntypedPropertyData *
//      QtPrivate::CompatPropertySafePoint::property
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate23CompatPropertySafePoint8property(
    QtPrivate::CompatPropertySafePoint *self,
    QUntypedPropertyData *value) {
  self->property = value;
}

//  reads the data member CompatPropertySafePoint *
//      QtPrivate::CompatPropertySafePoint::previousState
extern "C" Q_DECL_EXPORT
QtPrivate::CompatPropertySafePoint *ritual_get_9QtPrivate23CompatPropertySafePoint13previousState(
    QtPrivate::CompatPropertySafePoint *self) {
  return self->previousState;
}

//  writes the data member CompatPropertySafePoint *
//      QtPrivate::CompatPropertySafePoint::previousState
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate23CompatPropertySafePoint13previousState(
    QtPrivate::CompatPropertySafePoint *self,
    QtPrivate::CompatPropertySafePoint *value) {
  self->previousState = value;
}

//  reads the data member CompatPropertySafePoint **
//      QtPrivate::CompatPropertySafePoint::currentState
extern "C" Q_DECL_EXPORT
QtPrivate::CompatPropertySafePoint **ritual_get_9QtPrivate23CompatPropertySafePoint12currentState(
    QtPrivate::CompatPropertySafePoint *self) {
  return self->currentState;
}

//  writes the data member CompatPropertySafePoint **
//      QtPrivate::CompatPropertySafePoint::currentState
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate23CompatPropertySafePoint12currentState(
    QtPrivate::CompatPropertySafePoint *self,
    QtPrivate::CompatPropertySafePoint **value) {
  self->currentState = value;
}

//  reads the data member QtPrivate::BindingEvaluationState **
//      QtPrivate::CompatPropertySafePoint::currentlyEvaluatingBindingList
extern "C" Q_DECL_EXPORT
QtPrivate::BindingEvaluationState **ritual_get_9QtPrivate23CompatPropertySafePoint30currentlyEvaluatingBindingList(
    QtPrivate::CompatPropertySafePoint *self) {
  return self->currentlyEvaluatingBindingList;
}

//  writes the data member QtPrivate::BindingEvaluationState **
//      QtPrivate::CompatPropertySafePoint::currentlyEvaluatingBindingList
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate23CompatPropertySafePoint30currentlyEvaluatingBindingList(
    QtPrivate::CompatPropertySafePoint *self,
    QtPrivate::BindingEvaluationState **value) {
  self->currentlyEvaluatingBindingList = value;
}

//  reads the data member QtPrivate::BindingEvaluationState *
//      QtPrivate::CompatPropertySafePoint::bindingState
extern "C" Q_DECL_EXPORT
QtPrivate::BindingEvaluationState *ritual_get_9QtPrivate23CompatPropertySafePoint12bindingState(
    QtPrivate::CompatPropertySafePoint *self) {
  return self->bindingState;
}

//  writes the data member QtPrivate::BindingEvaluationState *
//      QtPrivate::CompatPropertySafePoint::bindingState
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate23CompatPropertySafePoint12bindingState(
    QtPrivate::CompatPropertySafePoint *self,
    QtPrivate::BindingEvaluationState *value) {
  self->bindingState = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::CompatPropertySafePoint, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_CompatPropertySafePoint() {
  return new QMetaType(QMetaType::fromType<QtPrivate::CompatPropertySafePoint>());
}
