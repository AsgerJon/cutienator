//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbindingstorage.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qbindingstorage.h>
#include <QtCore/qmetatype.h>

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

//  QBindingStatus::~QBindingStatus()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBindingStatusD1Ev(QBindingStatus *self) {
  delete self;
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

//  the QMetaType of QBindingStatus, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBindingStatus() {
  return new QMetaType(QMetaType::fromType<QBindingStatus>());
}
