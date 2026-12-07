//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbindingstorage.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qbindingstorage.h>

//  QBindingStatus::~QBindingStatus()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBindingStatusD1Ev(QBindingStatus *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBindingStatus::QBindingStatus()
extern "C" Q_DECL_EXPORT
QBindingStatus *ritual_ZN14QBindingStatusC1Ev() {
  return new QBindingStatus();
}

//  QBindingStatus::QBindingStatus(const QBindingStatus &other)
extern "C" Q_DECL_EXPORT
QBindingStatus *ritual_ZN14QBindingStatusC1ERKS_(
    const QBindingStatus *other) {
  return new QBindingStatus(*other);
}

//  reads the data member QtPrivate::BindingEvaluationState *
//      QBindingStatus::currentlyEvaluatingBinding
extern "C" Q_DECL_EXPORT
QtPrivate::BindingEvaluationState *ritual_get_14QBindingStatus26currentlyEvaluatingBinding(
    QBindingStatus *self) {
  return self->currentlyEvaluatingBinding;
}

//  writes the data member QtPrivate::BindingEvaluationState *
//      QBindingStatus::currentlyEvaluatingBinding
extern "C" Q_DECL_EXPORT
void ritual_set_14QBindingStatus26currentlyEvaluatingBinding(
    QBindingStatus *self,
    QtPrivate::BindingEvaluationState *value) {
  self->currentlyEvaluatingBinding = value;
}

//  reads the data member QtPrivate::CompatPropertySafePoint *
//      QBindingStatus::currentCompatProperty
extern "C" Q_DECL_EXPORT
QtPrivate::CompatPropertySafePoint *ritual_get_14QBindingStatus21currentCompatProperty(
    QBindingStatus *self) {
  return self->currentCompatProperty;
}

//  writes the data member QtPrivate::CompatPropertySafePoint *
//      QBindingStatus::currentCompatProperty
extern "C" Q_DECL_EXPORT
void ritual_set_14QBindingStatus21currentCompatProperty(
    QBindingStatus *self,
    QtPrivate::CompatPropertySafePoint *value) {
  self->currentCompatProperty = value;
}

//  reads the data member Qt::HANDLE QBindingStatus::threadId
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_get_14QBindingStatus8threadId(QBindingStatus *self) {
  return self->threadId;
}

//  writes the data member Qt::HANDLE QBindingStatus::threadId
extern "C" Q_DECL_EXPORT
void ritual_set_14QBindingStatus8threadId(
    QBindingStatus *self,
    Qt::HANDLE value) {
  self->threadId = value;
}

//  reads the data member QPropertyDelayedNotifications *
//      QBindingStatus::groupUpdateData
extern "C" Q_DECL_EXPORT
QPropertyDelayedNotifications *ritual_get_14QBindingStatus15groupUpdateData(
    QBindingStatus *self) {
  return self->groupUpdateData;
}

//  writes the data member QPropertyDelayedNotifications *
//      QBindingStatus::groupUpdateData
extern "C" Q_DECL_EXPORT
void ritual_set_14QBindingStatus15groupUpdateData(
    QBindingStatus *self,
    QPropertyDelayedNotifications *value) {
  self->groupUpdateData = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBindingStatus, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBindingStatus() {
  return new QMetaType(QMetaType::fromType<QBindingStatus>());
}
