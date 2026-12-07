//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpointingdevice_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpointingdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPointingDevicePrivate::EventPointData::~EventPointData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPointingDevicePrivate14EventPointDataD1Ev(
    QPointingDevicePrivate::EventPointData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qeventpoint.h>

//  QPointingDevicePrivate::EventPointData::EventPointData()
extern "C" Q_DECL_EXPORT
QPointingDevicePrivate::EventPointData *ritual_ZN22QPointingDevicePrivate14EventPointDataC1Ev() {
  return new QPointingDevicePrivate::EventPointData();
}

//  QPointingDevicePrivate::EventPointData::EventPointData(const
//      QPointingDevicePrivate::EventPointData &other)
extern "C" Q_DECL_EXPORT
QPointingDevicePrivate::EventPointData *ritual_ZN22QPointingDevicePrivate14EventPointDataC1ERKS0_(
    const QPointingDevicePrivate::EventPointData *other) {
  return new QPointingDevicePrivate::EventPointData(*other);
}

//  reads the data member QEventPoint
//      QPointingDevicePrivate::EventPointData::eventPoint
extern "C" Q_DECL_EXPORT
QEventPoint *ritual_get_22QPointingDevicePrivate14EventPointData10eventPoint(
    QPointingDevicePrivate::EventPointData *self) {
  return &self->eventPoint;
}

//  writes the data member QEventPoint
//      QPointingDevicePrivate::EventPointData::eventPoint
extern "C" Q_DECL_EXPORT
void ritual_set_22QPointingDevicePrivate14EventPointData10eventPoint(
    QPointingDevicePrivate::EventPointData *self,
    const QEventPoint *value) {
  self->eventPoint = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>

//  reads the data member QPointer<QObject>
//      QPointingDevicePrivate::EventPointData::exclusiveGrabber
extern "C" Q_DECL_EXPORT
QObject *ritual_get_22QPointingDevicePrivate14EventPointData16exclusiveGrabber(
    QPointingDevicePrivate::EventPointData *self) {
  return (self->exclusiveGrabber).data();
}

//  writes the data member QPointer<QObject>
//      QPointingDevicePrivate::EventPointData::exclusiveGrabber
extern "C" Q_DECL_EXPORT
void ritual_set_22QPointingDevicePrivate14EventPointData16exclusiveGrabber(
    QPointingDevicePrivate::EventPointData *self,
    QObject *value) {
  self->exclusiveGrabber = QPointer<QObject>(value);
}

//  reads the data member QPointer<QObject>
//      QPointingDevicePrivate::EventPointData::exclusiveGrabberContext
extern "C" Q_DECL_EXPORT
QObject *ritual_get_22QPointingDevicePrivate14EventPointData23exclusiveGrabberContext(
    QPointingDevicePrivate::EventPointData *self) {
  return (self->exclusiveGrabberContext).data();
}

//  writes the data member QPointer<QObject>
//      QPointingDevicePrivate::EventPointData::exclusiveGrabberContext
extern "C" Q_DECL_EXPORT
void ritual_set_22QPointingDevicePrivate14EventPointData23exclusiveGrabberContext(
    QPointingDevicePrivate::EventPointData *self,
    QObject *value) {
  self->exclusiveGrabberContext = QPointer<QObject>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPointingDevicePrivate::EventPointData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPointingDevicePrivate_EventPointData() {
  return new QMetaType(QMetaType::fromType<QPointingDevicePrivate::EventPointData>());
}
