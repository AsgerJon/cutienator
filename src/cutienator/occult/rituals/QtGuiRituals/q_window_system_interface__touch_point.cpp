//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterface::TouchPoint::TouchPoint()
extern "C" Q_DECL_EXPORT
QWindowSystemInterface::TouchPoint *ritual_ZN22QWindowSystemInterface10TouchPointC1Ev() {
  return new QWindowSystemInterface::TouchPoint();
}

//  QWindowSystemInterface::TouchPoint::~TouchPoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWindowSystemInterface10TouchPointD1Ev(
    QWindowSystemInterface::TouchPoint *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  QWindowSystemInterface::TouchPoint::TouchPoint(const
//      QWindowSystemInterface::TouchPoint &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterface::TouchPoint *ritual_ZN22QWindowSystemInterface10TouchPointC1ERKS0_(
    const QWindowSystemInterface::TouchPoint *other) {
  return new QWindowSystemInterface::TouchPoint(*other);
}

//  reads the data member int QWindowSystemInterface::TouchPoint::id
extern "C" Q_DECL_EXPORT
int ritual_get_22QWindowSystemInterface10TouchPoint2id(
    QWindowSystemInterface::TouchPoint *self) {
  return self->id;
}

//  writes the data member int QWindowSystemInterface::TouchPoint::id
extern "C" Q_DECL_EXPORT
void ritual_set_22QWindowSystemInterface10TouchPoint2id(
    QWindowSystemInterface::TouchPoint *self,
    int value) {
  self->id = value;
}

//  reads the data member qint64 QWindowSystemInterface::TouchPoint::uniqueId
extern "C" Q_DECL_EXPORT
qint64 ritual_get_22QWindowSystemInterface10TouchPoint8uniqueId(
    QWindowSystemInterface::TouchPoint *self) {
  return self->uniqueId;
}

//  writes the data member qint64
//      QWindowSystemInterface::TouchPoint::uniqueId
extern "C" Q_DECL_EXPORT
void ritual_set_22QWindowSystemInterface10TouchPoint8uniqueId(
    QWindowSystemInterface::TouchPoint *self,
    qint64 value) {
  self->uniqueId = value;
}

//  reads the data member QPointF
//      QWindowSystemInterface::TouchPoint::normalPosition
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_22QWindowSystemInterface10TouchPoint14normalPosition(
    QWindowSystemInterface::TouchPoint *self) {
  return &self->normalPosition;
}

//  writes the data member QPointF
//      QWindowSystemInterface::TouchPoint::normalPosition
extern "C" Q_DECL_EXPORT
void ritual_set_22QWindowSystemInterface10TouchPoint14normalPosition(
    QWindowSystemInterface::TouchPoint *self,
    const QPointF *value) {
  self->normalPosition = *value;
}

//  reads the data member QRectF QWindowSystemInterface::TouchPoint::area
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_22QWindowSystemInterface10TouchPoint4area(
    QWindowSystemInterface::TouchPoint *self) {
  return &self->area;
}

//  writes the data member QRectF QWindowSystemInterface::TouchPoint::area
extern "C" Q_DECL_EXPORT
void ritual_set_22QWindowSystemInterface10TouchPoint4area(
    QWindowSystemInterface::TouchPoint *self,
    const QRectF *value) {
  self->area = *value;
}

//  reads the data member qreal QWindowSystemInterface::TouchPoint::pressure
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QWindowSystemInterface10TouchPoint8pressure(
    QWindowSystemInterface::TouchPoint *self) {
  return self->pressure;
}

//  writes the data member qreal QWindowSystemInterface::TouchPoint::pressure
extern "C" Q_DECL_EXPORT
void ritual_set_22QWindowSystemInterface10TouchPoint8pressure(
    QWindowSystemInterface::TouchPoint *self,
    qreal value) {
  self->pressure = value;
}

//  reads the data member qreal QWindowSystemInterface::TouchPoint::rotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QWindowSystemInterface10TouchPoint8rotation(
    QWindowSystemInterface::TouchPoint *self) {
  return self->rotation;
}

//  writes the data member qreal QWindowSystemInterface::TouchPoint::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_22QWindowSystemInterface10TouchPoint8rotation(
    QWindowSystemInterface::TouchPoint *self,
    qreal value) {
  self->rotation = value;
}

//  reads the data member QEventPoint::State
//      QWindowSystemInterface::TouchPoint::state
extern "C" Q_DECL_EXPORT
QEventPoint::State ritual_get_22QWindowSystemInterface10TouchPoint5state(
    QWindowSystemInterface::TouchPoint *self) {
  return self->state;
}

//  writes the data member QEventPoint::State
//      QWindowSystemInterface::TouchPoint::state
extern "C" Q_DECL_EXPORT
void ritual_set_22QWindowSystemInterface10TouchPoint5state(
    QWindowSystemInterface::TouchPoint *self,
    QEventPoint::State value) {
  self->state = value;
}

//  reads the data member QVector2D
//      QWindowSystemInterface::TouchPoint::velocity
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_22QWindowSystemInterface10TouchPoint8velocity(
    QWindowSystemInterface::TouchPoint *self) {
  return &self->velocity;
}

//  writes the data member QVector2D
//      QWindowSystemInterface::TouchPoint::velocity
extern "C" Q_DECL_EXPORT
void ritual_set_22QWindowSystemInterface10TouchPoint8velocity(
    QWindowSystemInterface::TouchPoint *self,
    const QVector2D *value) {
  self->velocity = *value;
}

//  reads the data member QList<QPointF>
//      QWindowSystemInterface::TouchPoint::rawPositions
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_get_22QWindowSystemInterface10TouchPoint12rawPositions(
    QWindowSystemInterface::TouchPoint *self) {
  return &self->rawPositions;
}

//  writes the data member QList<QPointF>
//      QWindowSystemInterface::TouchPoint::rawPositions
extern "C" Q_DECL_EXPORT
void ritual_set_22QWindowSystemInterface10TouchPoint12rawPositions(
    QWindowSystemInterface::TouchPoint *self,
    const QList<QPointF> *value) {
  self->rawPositions = *value;
}

//  QList<QWindowSystemInterface::TouchPoint>::QList()
extern "C" Q_DECL_EXPORT
QList<QWindowSystemInterface::TouchPoint> *ritual_list_make_QWindowSystemInterface__TouchPoint() {
  return new QList<QWindowSystemInterface::TouchPoint>();
}

//  void QList<QWindowSystemInterface::TouchPoint>::append(const
//      QWindowSystemInterface::TouchPoint &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWindowSystemInterface__TouchPoint(
    QList<QWindowSystemInterface::TouchPoint> *self,
    const QWindowSystemInterface::TouchPoint *element) {
  self->append(*element);
}

//  qsizetype QList<QWindowSystemInterface::TouchPoint>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWindowSystemInterface__TouchPoint(
    const QList<QWindowSystemInterface::TouchPoint> *self) {
  return self->size();
}

//  const QWindowSystemInterface::TouchPoint
//      &QList<QWindowSystemInterface::TouchPoint>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QWindowSystemInterface::TouchPoint *ritual_list_at_QWindowSystemInterface__TouchPoint(
    const QList<QWindowSystemInterface::TouchPoint> *self,
    long long index) {
  return new QWindowSystemInterface::TouchPoint(self->at(index));
}

//  QList<QWindowSystemInterface::TouchPoint>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWindowSystemInterface__TouchPoint(
    QList<QWindowSystemInterface::TouchPoint> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterface::TouchPoint, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterface_TouchPoint() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterface::TouchPoint>());
}

//  the QMetaType of QList<QWindowSystemInterface::TouchPoint>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QWindowSystemInterface__TouchPoint() {
  return new QMetaType(QMetaType::fromType<QList<QWindowSystemInterface::TouchPoint>>());
}

//  the QMetaSequence of QList<QWindowSystemInterface::TouchPoint>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QWindowSystemInterface__TouchPoint() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QWindowSystemInterface::TouchPoint>>());
}
