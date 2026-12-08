//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickhandlerpoint_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickhandlerpoint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qsize.h>
#include <QtGui/qpointingdevice.h>
#include <QtGui/qeventpoint.h>
#include <QtCore/qlist.h>

//  void QQuickHandlerPoint::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHandlerPoint22qt_qmlMarker_anonymousEv(
    QQuickHandlerPoint *self) {
  self->qt_qmlMarker_anonymous();
}

//  QQuickHandlerPoint::QQuickHandlerPoint()
extern "C" Q_DECL_EXPORT
QQuickHandlerPoint *ritual_ZN18QQuickHandlerPointC1Ev() {
  return new QQuickHandlerPoint();
}

//  int QQuickHandlerPoint::id() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQuickHandlerPoint2idEv(const QQuickHandlerPoint *self) {
  return self->id();
}

//  Qt::MouseButtons QQuickHandlerPoint::pressedButtons() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQuickHandlerPoint14pressedButtonsEv(
    const QQuickHandlerPoint *self) {
  return static_cast<int>(self->pressedButtons().toInt());
}

//  Qt::KeyboardModifiers QQuickHandlerPoint::modifiers() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQuickHandlerPoint9modifiersEv(
    const QQuickHandlerPoint *self) {
  return static_cast<int>(self->modifiers().toInt());
}

//  QPointF QQuickHandlerPoint::pressPosition() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK18QQuickHandlerPoint13pressPositionEv(
    const QQuickHandlerPoint *self) {
  return new QPointF(self->pressPosition());
}

//  QPointF QQuickHandlerPoint::scenePressPosition() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK18QQuickHandlerPoint18scenePressPositionEv(
    const QQuickHandlerPoint *self) {
  return new QPointF(self->scenePressPosition());
}

//  QPointF QQuickHandlerPoint::sceneGrabPosition() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK18QQuickHandlerPoint17sceneGrabPositionEv(
    const QQuickHandlerPoint *self) {
  return new QPointF(self->sceneGrabPosition());
}

//  QPointF QQuickHandlerPoint::position() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK18QQuickHandlerPoint8positionEv(
    const QQuickHandlerPoint *self) {
  return new QPointF(self->position());
}

//  QPointF QQuickHandlerPoint::scenePosition() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK18QQuickHandlerPoint13scenePositionEv(
    const QQuickHandlerPoint *self) {
  return new QPointF(self->scenePosition());
}

//  QVector2D QQuickHandlerPoint::velocity() const
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZNK18QQuickHandlerPoint8velocityEv(
    const QQuickHandlerPoint *self) {
  return new QVector2D(self->velocity());
}

//  qreal QQuickHandlerPoint::rotation() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQuickHandlerPoint8rotationEv(
    const QQuickHandlerPoint *self) {
  return self->rotation();
}

//  qreal QQuickHandlerPoint::pressure() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQuickHandlerPoint8pressureEv(
    const QQuickHandlerPoint *self) {
  return self->pressure();
}

//  QSizeF QQuickHandlerPoint::ellipseDiameters() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK18QQuickHandlerPoint16ellipseDiametersEv(
    const QQuickHandlerPoint *self) {
  return new QSizeF(self->ellipseDiameters());
}

//  QPointingDeviceUniqueId QQuickHandlerPoint::uniqueId() const
extern "C" Q_DECL_EXPORT
QPointingDeviceUniqueId *ritual_ZNK18QQuickHandlerPoint8uniqueIdEv(
    const QQuickHandlerPoint *self) {
  return new QPointingDeviceUniqueId(self->uniqueId());
}

//  QPointingDevice *QQuickHandlerPoint::device() const
extern "C" Q_DECL_EXPORT
QPointingDevice *ritual_ZNK18QQuickHandlerPoint6deviceEv(
    const QQuickHandlerPoint *self) {
  return self->device();
}

//  void QQuickHandlerPoint::localize(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHandlerPoint8localizeEP10QQuickItem(
    QQuickHandlerPoint *self,
    QQuickItem *item) {
  self->localize(item);
}

//  void QQuickHandlerPoint::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHandlerPoint5resetEv(QQuickHandlerPoint *self) {
  self->reset();
}

//  void QQuickHandlerPoint::reset(const QPointerEvent *event, const
//      QEventPoint &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHandlerPoint5resetEPK13QPointerEventRK11QEventPoint(
    QQuickHandlerPoint *self,
    const QPointerEvent *event,
    const QEventPoint *point) {
  self->reset(event, *point);
}

//  void QQuickHandlerPoint::reset(const QList<QQuickHandlerPoint> &points)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHandlerPoint5resetERK5QListIS_E(
    QQuickHandlerPoint *self,
    const QList<QQuickHandlerPoint> *points) {
  self->reset(*points);
}

//  QQuickHandlerPoint::~QQuickHandlerPoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHandlerPointD1Ev(QQuickHandlerPoint *self) {
  delete self;
}

//  QList<QQuickHandlerPoint>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickHandlerPoint> *ritual_list_make_QQuickHandlerPoint() {
  return new QList<QQuickHandlerPoint>();
}

//  void QList<QQuickHandlerPoint>::append(const QQuickHandlerPoint &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickHandlerPoint(
    QList<QQuickHandlerPoint> *self,
    const QQuickHandlerPoint *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickHandlerPoint>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickHandlerPoint(
    const QList<QQuickHandlerPoint> *self) {
  return self->size();
}

//  const QQuickHandlerPoint &QList<QQuickHandlerPoint>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuickHandlerPoint *ritual_list_at_QQuickHandlerPoint(
    const QList<QQuickHandlerPoint> *self,
    long long index) {
  return new QQuickHandlerPoint(self->at(index));
}

//  QList<QQuickHandlerPoint>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickHandlerPoint(QList<QQuickHandlerPoint> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickHandlerPoint::QQuickHandlerPoint(const QQuickHandlerPoint &other)
extern "C" Q_DECL_EXPORT
QQuickHandlerPoint *ritual_ZN18QQuickHandlerPointC1ERKS_(
    const QQuickHandlerPoint *other) {
  return new QQuickHandlerPoint(*other);
}

//  reads the data member int QQuickHandlerPoint::m_id
extern "C" Q_DECL_EXPORT
int ritual_get_18QQuickHandlerPoint4m_id(QQuickHandlerPoint *self) {
  return self->m_id;
}

//  writes the data member int QQuickHandlerPoint::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint4m_id(
    QQuickHandlerPoint *self,
    int value) {
  self->m_id = value;
}

//  reads the data member const QPointingDevice *
//      QQuickHandlerPoint::m_device
extern "C" Q_DECL_EXPORT
const QPointingDevice *ritual_get_18QQuickHandlerPoint8m_device(
    QQuickHandlerPoint *self) {
  return self->m_device;
}

//  writes the data member const QPointingDevice *
//      QQuickHandlerPoint::m_device
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint8m_device(
    QQuickHandlerPoint *self,
    const QPointingDevice *value) {
  self->m_device = value;
}

//  reads the data member QPointingDeviceUniqueId
//      QQuickHandlerPoint::m_uniqueId
extern "C" Q_DECL_EXPORT
QPointingDeviceUniqueId *ritual_get_18QQuickHandlerPoint10m_uniqueId(
    QQuickHandlerPoint *self) {
  return &self->m_uniqueId;
}

//  writes the data member QPointingDeviceUniqueId
//      QQuickHandlerPoint::m_uniqueId
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint10m_uniqueId(
    QQuickHandlerPoint *self,
    const QPointingDeviceUniqueId *value) {
  self->m_uniqueId = *value;
}

//  reads the data member Qt::MouseButtons
//      QQuickHandlerPoint::m_pressedButtons
extern "C" Q_DECL_EXPORT
int ritual_get_18QQuickHandlerPoint16m_pressedButtons(
    QQuickHandlerPoint *self) {
  return static_cast<int>(self->m_pressedButtons.toInt());
}

//  writes the data member Qt::MouseButtons
//      QQuickHandlerPoint::m_pressedButtons
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint16m_pressedButtons(
    QQuickHandlerPoint *self,
    int value) {
  self->m_pressedButtons = QFlags<Qt::MouseButton>::fromInt(value);
}

//  reads the data member Qt::KeyboardModifiers
//      QQuickHandlerPoint::m_pressedModifiers
extern "C" Q_DECL_EXPORT
int ritual_get_18QQuickHandlerPoint18m_pressedModifiers(
    QQuickHandlerPoint *self) {
  return static_cast<int>(self->m_pressedModifiers.toInt());
}

//  writes the data member Qt::KeyboardModifiers
//      QQuickHandlerPoint::m_pressedModifiers
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint18m_pressedModifiers(
    QQuickHandlerPoint *self,
    int value) {
  self->m_pressedModifiers = QFlags<Qt::KeyboardModifier>::fromInt(value);
}

//  reads the data member QPointF QQuickHandlerPoint::m_position
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QQuickHandlerPoint10m_position(
    QQuickHandlerPoint *self) {
  return &self->m_position;
}

//  writes the data member QPointF QQuickHandlerPoint::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint10m_position(
    QQuickHandlerPoint *self,
    const QPointF *value) {
  self->m_position = *value;
}

//  reads the data member QPointF QQuickHandlerPoint::m_scenePosition
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QQuickHandlerPoint15m_scenePosition(
    QQuickHandlerPoint *self) {
  return &self->m_scenePosition;
}

//  writes the data member QPointF QQuickHandlerPoint::m_scenePosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint15m_scenePosition(
    QQuickHandlerPoint *self,
    const QPointF *value) {
  self->m_scenePosition = *value;
}

//  reads the data member QPointF QQuickHandlerPoint::m_pressPosition
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QQuickHandlerPoint15m_pressPosition(
    QQuickHandlerPoint *self) {
  return &self->m_pressPosition;
}

//  writes the data member QPointF QQuickHandlerPoint::m_pressPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint15m_pressPosition(
    QQuickHandlerPoint *self,
    const QPointF *value) {
  self->m_pressPosition = *value;
}

//  reads the data member QPointF QQuickHandlerPoint::m_scenePressPosition
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QQuickHandlerPoint20m_scenePressPosition(
    QQuickHandlerPoint *self) {
  return &self->m_scenePressPosition;
}

//  writes the data member QPointF QQuickHandlerPoint::m_scenePressPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint20m_scenePressPosition(
    QQuickHandlerPoint *self,
    const QPointF *value) {
  self->m_scenePressPosition = *value;
}

//  reads the data member QPointF QQuickHandlerPoint::m_sceneGrabPosition
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QQuickHandlerPoint19m_sceneGrabPosition(
    QQuickHandlerPoint *self) {
  return &self->m_sceneGrabPosition;
}

//  writes the data member QPointF QQuickHandlerPoint::m_sceneGrabPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint19m_sceneGrabPosition(
    QQuickHandlerPoint *self,
    const QPointF *value) {
  self->m_sceneGrabPosition = *value;
}

//  reads the data member QVector2D QQuickHandlerPoint::m_velocity
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_18QQuickHandlerPoint10m_velocity(
    QQuickHandlerPoint *self) {
  return &self->m_velocity;
}

//  writes the data member QVector2D QQuickHandlerPoint::m_velocity
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint10m_velocity(
    QQuickHandlerPoint *self,
    const QVector2D *value) {
  self->m_velocity = *value;
}

//  reads the data member qreal QQuickHandlerPoint::m_rotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QQuickHandlerPoint10m_rotation(QQuickHandlerPoint *self) {
  return self->m_rotation;
}

//  writes the data member qreal QQuickHandlerPoint::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint10m_rotation(
    QQuickHandlerPoint *self,
    qreal value) {
  self->m_rotation = value;
}

//  reads the data member qreal QQuickHandlerPoint::m_pressure
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QQuickHandlerPoint10m_pressure(QQuickHandlerPoint *self) {
  return self->m_pressure;
}

//  writes the data member qreal QQuickHandlerPoint::m_pressure
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint10m_pressure(
    QQuickHandlerPoint *self,
    qreal value) {
  self->m_pressure = value;
}

//  reads the data member QSizeF QQuickHandlerPoint::m_ellipseDiameters
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_18QQuickHandlerPoint18m_ellipseDiameters(
    QQuickHandlerPoint *self) {
  return &self->m_ellipseDiameters;
}

//  writes the data member QSizeF QQuickHandlerPoint::m_ellipseDiameters
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHandlerPoint18m_ellipseDiameters(
    QQuickHandlerPoint *self,
    const QSizeF *value) {
  self->m_ellipseDiameters = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickHandlerPoint, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickHandlerPoint() {
  return new QMetaType(QMetaType::fromType<QQuickHandlerPoint>());
}

//  the meta-object moc wrote for QQuickHandlerPoint, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickHandlerPoint() {
  return &QQuickHandlerPoint::staticMetaObject;
}

//  the QMetaType of QList<QQuickHandlerPoint>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickHandlerPoint() {
  return new QMetaType(QMetaType::fromType<QList<QQuickHandlerPoint>>());
}

//  the QMetaSequence of QList<QQuickHandlerPoint>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickHandlerPoint() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickHandlerPoint>>());
}
