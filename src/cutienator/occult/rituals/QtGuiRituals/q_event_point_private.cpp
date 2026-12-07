//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qeventpoint_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qeventpoint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QEventPointPrivate::QEventPointPrivate(int id, const QPointingDevice
//      *device)
extern "C" Q_DECL_EXPORT
QEventPointPrivate *ritual_ZN18QEventPointPrivateC1EiPK15QPointingDevice(
    int id,
    const QPointingDevice *device) {
  return new QEventPointPrivate(id, device);
}

//  QEventPointPrivate::QEventPointPrivate(int pointId, QEventPoint::State
//      state, const QPointF &scenePosition, const QPointF &globalPosition)
extern "C" Q_DECL_EXPORT
QEventPointPrivate *ritual_ZN18QEventPointPrivateC1EiN11QEventPoint5StateERK7QPointFS4_(
    int pointId,
    QEventPoint::State state,
    const QPointF *scenePosition,
    const QPointF *globalPosition) {
  return new QEventPointPrivate(
      pointId,
      state,
      *scenePosition,
      *globalPosition);
}

//  bool QEventPointPrivate::operator==(const QEventPointPrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QEventPointPrivateeqERKS_(
    const QEventPointPrivate *self,
    const QEventPointPrivate *other) {
  return self->operator==(*other);
}

//  QEventPointPrivate::~QEventPointPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QEventPointPrivateD1Ev(QEventPointPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qpointingdevice.h>

//  QEventPointPrivate::QEventPointPrivate(const QEventPointPrivate &other)
extern "C" Q_DECL_EXPORT
QEventPointPrivate *ritual_ZN18QEventPointPrivateC1ERKS_(
    const QEventPointPrivate *other) {
  return new QEventPointPrivate(*other);
}

//  reads the data member const QPointingDevice * QEventPointPrivate::device
extern "C" Q_DECL_EXPORT
const QPointingDevice *ritual_get_18QEventPointPrivate6device(
    QEventPointPrivate *self) {
  return self->device;
}

//  writes the data member const QPointingDevice * QEventPointPrivate::device
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate6device(
    QEventPointPrivate *self,
    const QPointingDevice *value) {
  self->device = value;
}

//  reads the data member QPointF QEventPointPrivate::pos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QEventPointPrivate3pos(QEventPointPrivate *self) {
  return &self->pos;
}

//  writes the data member QPointF QEventPointPrivate::pos
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate3pos(
    QEventPointPrivate *self,
    const QPointF *value) {
  self->pos = *value;
}

//  reads the data member QPointF QEventPointPrivate::scenePos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QEventPointPrivate8scenePos(QEventPointPrivate *self) {
  return &self->scenePos;
}

//  writes the data member QPointF QEventPointPrivate::scenePos
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate8scenePos(
    QEventPointPrivate *self,
    const QPointF *value) {
  self->scenePos = *value;
}

//  reads the data member QPointF QEventPointPrivate::globalPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QEventPointPrivate9globalPos(
    QEventPointPrivate *self) {
  return &self->globalPos;
}

//  writes the data member QPointF QEventPointPrivate::globalPos
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate9globalPos(
    QEventPointPrivate *self,
    const QPointF *value) {
  self->globalPos = *value;
}

//  reads the data member QPointF QEventPointPrivate::globalPressPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QEventPointPrivate14globalPressPos(
    QEventPointPrivate *self) {
  return &self->globalPressPos;
}

//  writes the data member QPointF QEventPointPrivate::globalPressPos
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate14globalPressPos(
    QEventPointPrivate *self,
    const QPointF *value) {
  self->globalPressPos = *value;
}

//  reads the data member QPointF QEventPointPrivate::globalGrabPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QEventPointPrivate13globalGrabPos(
    QEventPointPrivate *self) {
  return &self->globalGrabPos;
}

//  writes the data member QPointF QEventPointPrivate::globalGrabPos
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate13globalGrabPos(
    QEventPointPrivate *self,
    const QPointF *value) {
  self->globalGrabPos = *value;
}

//  reads the data member QPointF QEventPointPrivate::globalLastPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QEventPointPrivate13globalLastPos(
    QEventPointPrivate *self) {
  return &self->globalLastPos;
}

//  writes the data member QPointF QEventPointPrivate::globalLastPos
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate13globalLastPos(
    QEventPointPrivate *self,
    const QPointF *value) {
  self->globalLastPos = *value;
}

//  reads the data member qreal QEventPointPrivate::pressure
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QEventPointPrivate8pressure(QEventPointPrivate *self) {
  return self->pressure;
}

//  writes the data member qreal QEventPointPrivate::pressure
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate8pressure(
    QEventPointPrivate *self,
    qreal value) {
  self->pressure = value;
}

//  reads the data member qreal QEventPointPrivate::rotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QEventPointPrivate8rotation(QEventPointPrivate *self) {
  return self->rotation;
}

//  writes the data member qreal QEventPointPrivate::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate8rotation(
    QEventPointPrivate *self,
    qreal value) {
  self->rotation = value;
}

//  reads the data member QSizeF QEventPointPrivate::ellipseDiameters
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_18QEventPointPrivate16ellipseDiameters(
    QEventPointPrivate *self) {
  return &self->ellipseDiameters;
}

//  writes the data member QSizeF QEventPointPrivate::ellipseDiameters
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate16ellipseDiameters(
    QEventPointPrivate *self,
    const QSizeF *value) {
  self->ellipseDiameters = *value;
}

//  reads the data member QVector2D QEventPointPrivate::velocity
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_18QEventPointPrivate8velocity(
    QEventPointPrivate *self) {
  return &self->velocity;
}

//  writes the data member QVector2D QEventPointPrivate::velocity
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate8velocity(
    QEventPointPrivate *self,
    const QVector2D *value) {
  self->velocity = *value;
}

//  reads the data member ulong QEventPointPrivate::timestamp
extern "C" Q_DECL_EXPORT
ulong ritual_get_18QEventPointPrivate9timestamp(QEventPointPrivate *self) {
  return self->timestamp;
}

//  writes the data member ulong QEventPointPrivate::timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate9timestamp(
    QEventPointPrivate *self,
    ulong value) {
  self->timestamp = value;
}

//  reads the data member ulong QEventPointPrivate::lastTimestamp
extern "C" Q_DECL_EXPORT
ulong ritual_get_18QEventPointPrivate13lastTimestamp(
    QEventPointPrivate *self) {
  return self->lastTimestamp;
}

//  writes the data member ulong QEventPointPrivate::lastTimestamp
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate13lastTimestamp(
    QEventPointPrivate *self,
    ulong value) {
  self->lastTimestamp = value;
}

//  reads the data member ulong QEventPointPrivate::pressTimestamp
extern "C" Q_DECL_EXPORT
ulong ritual_get_18QEventPointPrivate14pressTimestamp(
    QEventPointPrivate *self) {
  return self->pressTimestamp;
}

//  writes the data member ulong QEventPointPrivate::pressTimestamp
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate14pressTimestamp(
    QEventPointPrivate *self,
    ulong value) {
  self->pressTimestamp = value;
}

//  reads the data member QPointingDeviceUniqueId
//      QEventPointPrivate::uniqueId
extern "C" Q_DECL_EXPORT
QPointingDeviceUniqueId *ritual_get_18QEventPointPrivate8uniqueId(
    QEventPointPrivate *self) {
  return &self->uniqueId;
}

//  writes the data member QPointingDeviceUniqueId
//      QEventPointPrivate::uniqueId
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate8uniqueId(
    QEventPointPrivate *self,
    const QPointingDeviceUniqueId *value) {
  self->uniqueId = *value;
}

//  reads the data member int QEventPointPrivate::pointId
extern "C" Q_DECL_EXPORT
int ritual_get_18QEventPointPrivate7pointId(QEventPointPrivate *self) {
  return self->pointId;
}

//  writes the data member int QEventPointPrivate::pointId
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate7pointId(
    QEventPointPrivate *self,
    int value) {
  self->pointId = value;
}

//  reads the data member QEventPoint::State QEventPointPrivate::state
extern "C" Q_DECL_EXPORT
QEventPoint::State ritual_get_18QEventPointPrivate5state(
    QEventPointPrivate *self) {
  return self->state;
}

//  writes the data member QEventPoint::State QEventPointPrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate5state(
    QEventPointPrivate *self,
    QEventPoint::State value) {
  self->state = value;
}

//  reads the data member bool QEventPointPrivate::accept
extern "C" Q_DECL_EXPORT
bool ritual_get_18QEventPointPrivate6accept(QEventPointPrivate *self) {
  return self->accept;
}

//  writes the data member bool QEventPointPrivate::accept
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate6accept(
    QEventPointPrivate *self,
    bool value) {
  self->accept = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>
#include <QtCore/qobject.h>

//  reads the data member QPointer<QWindow> QEventPointPrivate::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_18QEventPointPrivate6window(QEventPointPrivate *self) {
  return (self->window).data();
}

//  writes the data member QPointer<QWindow> QEventPointPrivate::window
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate6window(
    QEventPointPrivate *self,
    QWindow *value) {
  self->window = QPointer<QWindow>(value);
}

//  reads the data member QPointer<QObject> QEventPointPrivate::target
extern "C" Q_DECL_EXPORT
QObject *ritual_get_18QEventPointPrivate6target(QEventPointPrivate *self) {
  return (self->target).data();
}

//  writes the data member QPointer<QObject> QEventPointPrivate::target
extern "C" Q_DECL_EXPORT
void ritual_set_18QEventPointPrivate6target(
    QEventPointPrivate *self,
    QObject *value) {
  self->target = QPointer<QObject>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QEventPointPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEventPointPrivate() {
  return new QMetaType(QMetaType::fromType<QEventPointPrivate>());
}
