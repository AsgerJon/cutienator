//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickmultipointtoucharea_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickmultipointtoucharea_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qpointingdevice.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qrect.h>

//  const QMetaObject *QQuickTouchPoint::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QQuickTouchPoint10metaObjectEv(
    const QQuickTouchPoint *self) {
  return self->metaObject();
}

//  void *QQuickTouchPoint::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QQuickTouchPoint11qt_metacastEPKc(
    QQuickTouchPoint *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickTouchPoint::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QQuickTouchPoint11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickTouchPoint *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickTouchPoint::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QQuickTouchPoint2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickTouchPoint::tr(s, c, n));
}

//  QQuickTouchPoint::QQuickTouchPoint(bool qmlDefined)
extern "C" Q_DECL_EXPORT
QQuickTouchPoint *ritual_ZN16QQuickTouchPointC1Eb(bool qmlDefined) {
  return new QQuickTouchPoint(qmlDefined);
}

//  int QQuickTouchPoint::pointId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickTouchPoint7pointIdEv(const QQuickTouchPoint *self) {
  return self->pointId();
}

//  void QQuickTouchPoint::setPointId(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint10setPointIdEi(
    QQuickTouchPoint *self,
    int id) {
  self->setPointId(id);
}

//  QPointingDeviceUniqueId QQuickTouchPoint::uniqueId() const
extern "C" Q_DECL_EXPORT
QPointingDeviceUniqueId *ritual_ZNK16QQuickTouchPoint8uniqueIdEv(
    const QQuickTouchPoint *self) {
  return new QPointingDeviceUniqueId(self->uniqueId());
}

//  void QQuickTouchPoint::setUniqueId(const QPointingDeviceUniqueId &id)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint11setUniqueIdERK23QPointingDeviceUniqueId(
    QQuickTouchPoint *self,
    const QPointingDeviceUniqueId *id) {
  self->setUniqueId(*id);
}

//  qreal QQuickTouchPoint::x() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickTouchPoint1xEv(const QQuickTouchPoint *self) {
  return self->x();
}

//  qreal QQuickTouchPoint::y() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickTouchPoint1yEv(const QQuickTouchPoint *self) {
  return self->y();
}

//  void QQuickTouchPoint::setPosition(QPointF pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint11setPositionE7QPointF(
    QQuickTouchPoint *self,
    const QPointF *pos) {
  self->setPosition(*pos);
}

//  QSizeF QQuickTouchPoint::ellipseDiameters() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK16QQuickTouchPoint16ellipseDiametersEv(
    const QQuickTouchPoint *self) {
  return new QSizeF(self->ellipseDiameters());
}

//  void QQuickTouchPoint::setEllipseDiameters(const QSizeF &d)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint19setEllipseDiametersERK6QSizeF(
    QQuickTouchPoint *self,
    const QSizeF *d) {
  self->setEllipseDiameters(*d);
}

//  qreal QQuickTouchPoint::pressure() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickTouchPoint8pressureEv(const QQuickTouchPoint *self) {
  return self->pressure();
}

//  void QQuickTouchPoint::setPressure(qreal pressure)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint11setPressureEd(
    QQuickTouchPoint *self,
    qreal pressure) {
  self->setPressure(pressure);
}

//  qreal QQuickTouchPoint::rotation() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickTouchPoint8rotationEv(const QQuickTouchPoint *self) {
  return self->rotation();
}

//  void QQuickTouchPoint::setRotation(qreal r)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint11setRotationEd(
    QQuickTouchPoint *self,
    qreal r) {
  self->setRotation(r);
}

//  QVector2D QQuickTouchPoint::velocity() const
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZNK16QQuickTouchPoint8velocityEv(
    const QQuickTouchPoint *self) {
  return new QVector2D(self->velocity());
}

//  void QQuickTouchPoint::setVelocity(const QVector2D &velocity)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint11setVelocityERK9QVector2D(
    QQuickTouchPoint *self,
    const QVector2D *velocity) {
  self->setVelocity(*velocity);
}

//  QRectF QQuickTouchPoint::area() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK16QQuickTouchPoint4areaEv(const QQuickTouchPoint *self) {
  return new QRectF(self->area());
}

//  void QQuickTouchPoint::setArea(const QRectF &area)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint7setAreaERK6QRectF(
    QQuickTouchPoint *self,
    const QRectF *area) {
  self->setArea(*area);
}

//  bool QQuickTouchPoint::isQmlDefined() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQuickTouchPoint12isQmlDefinedEv(
    const QQuickTouchPoint *self) {
  return self->isQmlDefined();
}

//  bool QQuickTouchPoint::inUse() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQuickTouchPoint5inUseEv(const QQuickTouchPoint *self) {
  return self->inUse();
}

//  void QQuickTouchPoint::setInUse(bool inUse)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint8setInUseEb(
    QQuickTouchPoint *self,
    bool inUse) {
  self->setInUse(inUse);
}

//  bool QQuickTouchPoint::pressed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQuickTouchPoint7pressedEv(const QQuickTouchPoint *self) {
  return self->pressed();
}

//  void QQuickTouchPoint::setPressed(bool pressed)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint10setPressedEb(
    QQuickTouchPoint *self,
    bool pressed) {
  self->setPressed(pressed);
}

//  qreal QQuickTouchPoint::startX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickTouchPoint6startXEv(const QQuickTouchPoint *self) {
  return self->startX();
}

//  void QQuickTouchPoint::setStartX(qreal startX)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint9setStartXEd(
    QQuickTouchPoint *self,
    qreal startX) {
  self->setStartX(startX);
}

//  qreal QQuickTouchPoint::startY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickTouchPoint6startYEv(const QQuickTouchPoint *self) {
  return self->startY();
}

//  void QQuickTouchPoint::setStartY(qreal startY)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint9setStartYEd(
    QQuickTouchPoint *self,
    qreal startY) {
  self->setStartY(startY);
}

//  qreal QQuickTouchPoint::previousX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickTouchPoint9previousXEv(
    const QQuickTouchPoint *self) {
  return self->previousX();
}

//  void QQuickTouchPoint::setPreviousX(qreal previousX)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint12setPreviousXEd(
    QQuickTouchPoint *self,
    qreal previousX) {
  self->setPreviousX(previousX);
}

//  qreal QQuickTouchPoint::previousY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickTouchPoint9previousYEv(
    const QQuickTouchPoint *self) {
  return self->previousY();
}

//  void QQuickTouchPoint::setPreviousY(qreal previousY)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint12setPreviousYEd(
    QQuickTouchPoint *self,
    qreal previousY) {
  self->setPreviousY(previousY);
}

//  qreal QQuickTouchPoint::sceneX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickTouchPoint6sceneXEv(const QQuickTouchPoint *self) {
  return self->sceneX();
}

//  void QQuickTouchPoint::setSceneX(qreal sceneX)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint9setSceneXEd(
    QQuickTouchPoint *self,
    qreal sceneX) {
  self->setSceneX(sceneX);
}

//  qreal QQuickTouchPoint::sceneY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickTouchPoint6sceneYEv(const QQuickTouchPoint *self) {
  return self->sceneY();
}

//  void QQuickTouchPoint::setSceneY(qreal sceneY)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint9setSceneYEd(
    QQuickTouchPoint *self,
    qreal sceneY) {
  self->setSceneY(sceneY);
}

//  void QQuickTouchPoint::pressedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint14pressedChangedEv(QQuickTouchPoint *self) {
  self->pressedChanged();
}

//  void QQuickTouchPoint::pointIdChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint14pointIdChangedEv(QQuickTouchPoint *self) {
  self->pointIdChanged();
}

//  void QQuickTouchPoint::uniqueIdChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint15uniqueIdChangedEv(QQuickTouchPoint *self) {
  self->uniqueIdChanged();
}

//  void QQuickTouchPoint::xChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint8xChangedEv(QQuickTouchPoint *self) {
  self->xChanged();
}

//  void QQuickTouchPoint::yChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint8yChangedEv(QQuickTouchPoint *self) {
  self->yChanged();
}

//  void QQuickTouchPoint::ellipseDiametersChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint23ellipseDiametersChangedEv(
    QQuickTouchPoint *self) {
  self->ellipseDiametersChanged();
}

//  void QQuickTouchPoint::pressureChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint15pressureChangedEv(QQuickTouchPoint *self) {
  self->pressureChanged();
}

//  void QQuickTouchPoint::rotationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint15rotationChangedEv(QQuickTouchPoint *self) {
  self->rotationChanged();
}

//  void QQuickTouchPoint::velocityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint15velocityChangedEv(QQuickTouchPoint *self) {
  self->velocityChanged();
}

//  void QQuickTouchPoint::areaChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint11areaChangedEv(QQuickTouchPoint *self) {
  self->areaChanged();
}

//  void QQuickTouchPoint::startXChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint13startXChangedEv(QQuickTouchPoint *self) {
  self->startXChanged();
}

//  void QQuickTouchPoint::startYChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint13startYChangedEv(QQuickTouchPoint *self) {
  self->startYChanged();
}

//  void QQuickTouchPoint::previousXChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint16previousXChangedEv(
    QQuickTouchPoint *self) {
  self->previousXChanged();
}

//  void QQuickTouchPoint::previousYChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint16previousYChangedEv(
    QQuickTouchPoint *self) {
  self->previousYChanged();
}

//  void QQuickTouchPoint::sceneXChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint13sceneXChangedEv(QQuickTouchPoint *self) {
  self->sceneXChanged();
}

//  void QQuickTouchPoint::sceneYChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickTouchPoint13sceneYChangedEv(QQuickTouchPoint *self) {
  self->sceneYChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QQuickTouchPoint::_id
extern "C" Q_DECL_EXPORT
int ritual_get_16QQuickTouchPoint3_id(QQuickTouchPoint *self) {
  return self->_id;
}

//  writes the data member int QQuickTouchPoint::_id
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint3_id(QQuickTouchPoint *self, int value) {
  self->_id = value;
}

//  reads the data member qreal QQuickTouchPoint::_x
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickTouchPoint2_x(QQuickTouchPoint *self) {
  return self->_x;
}

//  writes the data member qreal QQuickTouchPoint::_x
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint2_x(QQuickTouchPoint *self, qreal value) {
  self->_x = value;
}

//  reads the data member qreal QQuickTouchPoint::_y
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickTouchPoint2_y(QQuickTouchPoint *self) {
  return self->_y;
}

//  writes the data member qreal QQuickTouchPoint::_y
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint2_y(QQuickTouchPoint *self, qreal value) {
  self->_y = value;
}

//  reads the data member qreal QQuickTouchPoint::_pressure
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickTouchPoint9_pressure(QQuickTouchPoint *self) {
  return self->_pressure;
}

//  writes the data member qreal QQuickTouchPoint::_pressure
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint9_pressure(
    QQuickTouchPoint *self,
    qreal value) {
  self->_pressure = value;
}

//  reads the data member qreal QQuickTouchPoint::_rotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickTouchPoint9_rotation(QQuickTouchPoint *self) {
  return self->_rotation;
}

//  writes the data member qreal QQuickTouchPoint::_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint9_rotation(
    QQuickTouchPoint *self,
    qreal value) {
  self->_rotation = value;
}

//  reads the data member QSizeF QQuickTouchPoint::_ellipseDiameters
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_16QQuickTouchPoint17_ellipseDiameters(
    QQuickTouchPoint *self) {
  return &self->_ellipseDiameters;
}

//  writes the data member QSizeF QQuickTouchPoint::_ellipseDiameters
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint17_ellipseDiameters(
    QQuickTouchPoint *self,
    const QSizeF *value) {
  self->_ellipseDiameters = *value;
}

//  reads the data member QVector2D QQuickTouchPoint::_velocity
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_16QQuickTouchPoint9_velocity(QQuickTouchPoint *self) {
  return &self->_velocity;
}

//  writes the data member QVector2D QQuickTouchPoint::_velocity
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint9_velocity(
    QQuickTouchPoint *self,
    const QVector2D *value) {
  self->_velocity = *value;
}

//  reads the data member QRectF QQuickTouchPoint::_area
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_16QQuickTouchPoint5_area(QQuickTouchPoint *self) {
  return &self->_area;
}

//  writes the data member QRectF QQuickTouchPoint::_area
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint5_area(
    QQuickTouchPoint *self,
    const QRectF *value) {
  self->_area = *value;
}

//  reads the data member bool QQuickTouchPoint::_qmlDefined
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickTouchPoint11_qmlDefined(QQuickTouchPoint *self) {
  return self->_qmlDefined;
}

//  writes the data member bool QQuickTouchPoint::_qmlDefined
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint11_qmlDefined(
    QQuickTouchPoint *self,
    bool value) {
  self->_qmlDefined = value;
}

//  reads the data member bool QQuickTouchPoint::_inUse
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickTouchPoint6_inUse(QQuickTouchPoint *self) {
  return self->_inUse;
}

//  writes the data member bool QQuickTouchPoint::_inUse
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint6_inUse(
    QQuickTouchPoint *self,
    bool value) {
  self->_inUse = value;
}

//  reads the data member bool QQuickTouchPoint::_pressed
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickTouchPoint8_pressed(QQuickTouchPoint *self) {
  return self->_pressed;
}

//  writes the data member bool QQuickTouchPoint::_pressed
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint8_pressed(
    QQuickTouchPoint *self,
    bool value) {
  self->_pressed = value;
}

//  reads the data member qreal QQuickTouchPoint::_startX
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickTouchPoint7_startX(QQuickTouchPoint *self) {
  return self->_startX;
}

//  writes the data member qreal QQuickTouchPoint::_startX
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint7_startX(
    QQuickTouchPoint *self,
    qreal value) {
  self->_startX = value;
}

//  reads the data member qreal QQuickTouchPoint::_startY
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickTouchPoint7_startY(QQuickTouchPoint *self) {
  return self->_startY;
}

//  writes the data member qreal QQuickTouchPoint::_startY
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint7_startY(
    QQuickTouchPoint *self,
    qreal value) {
  self->_startY = value;
}

//  reads the data member qreal QQuickTouchPoint::_previousX
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickTouchPoint10_previousX(QQuickTouchPoint *self) {
  return self->_previousX;
}

//  writes the data member qreal QQuickTouchPoint::_previousX
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint10_previousX(
    QQuickTouchPoint *self,
    qreal value) {
  self->_previousX = value;
}

//  reads the data member qreal QQuickTouchPoint::_previousY
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickTouchPoint10_previousY(QQuickTouchPoint *self) {
  return self->_previousY;
}

//  writes the data member qreal QQuickTouchPoint::_previousY
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint10_previousY(
    QQuickTouchPoint *self,
    qreal value) {
  self->_previousY = value;
}

//  reads the data member qreal QQuickTouchPoint::_sceneX
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickTouchPoint7_sceneX(QQuickTouchPoint *self) {
  return self->_sceneX;
}

//  writes the data member qreal QQuickTouchPoint::_sceneX
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint7_sceneX(
    QQuickTouchPoint *self,
    qreal value) {
  self->_sceneX = value;
}

//  reads the data member qreal QQuickTouchPoint::_sceneY
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickTouchPoint7_sceneY(QQuickTouchPoint *self) {
  return self->_sceneY;
}

//  writes the data member qreal QQuickTouchPoint::_sceneY
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint7_sceneY(
    QQuickTouchPoint *self,
    qreal value) {
  self->_sceneY = value;
}

//  reads the data member QPointingDeviceUniqueId QQuickTouchPoint::_uniqueId
extern "C" Q_DECL_EXPORT
QPointingDeviceUniqueId *ritual_get_16QQuickTouchPoint9_uniqueId(
    QQuickTouchPoint *self) {
  return &self->_uniqueId;
}

//  writes the data member QPointingDeviceUniqueId
//      QQuickTouchPoint::_uniqueId
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickTouchPoint9_uniqueId(
    QQuickTouchPoint *self,
    const QPointingDeviceUniqueId *value) {
  self->_uniqueId = *value;
}

//  Added by hand on 2026-11-30: the rituals of QMap<int, QQuickTouchPoint
//  *>, which the cute class calls; written as the generator writes those of
//  other maps.
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<int, QQuickTouchPoint *>: QMap<int, QQuickTouchPoint *>()
extern "C" Q_DECL_EXPORT
QMap<int, QQuickTouchPoint *> *ritual_map_make_QMap_int_QQuickTouchPoint_ptr() {
  return new QMap<int, QQuickTouchPoint *>();
}

//  QMap<int, QQuickTouchPoint *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_int_QQuickTouchPoint_ptr(
    QMap<int, QQuickTouchPoint *> *self,
    int key,
    QQuickTouchPoint *value) {
  self->insert(key, value);
}

//  QMap<int, QQuickTouchPoint *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_int_QQuickTouchPoint_ptr(
    const QMap<int, QQuickTouchPoint *> *self) {
  return self->size();
}

//  QMap<int, QQuickTouchPoint *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QMap_int_QQuickTouchPoint_ptr(
    const QMap<int, QQuickTouchPoint *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<int, QQuickTouchPoint *>: the value at a place
extern "C" Q_DECL_EXPORT
QQuickTouchPoint *ritual_map_value_QMap_int_QQuickTouchPoint_ptr(
    const QMap<int, QQuickTouchPoint *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<int, QQuickTouchPoint *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_int_QQuickTouchPoint_ptr(
    const QMap<int, QQuickTouchPoint *> *self,
    int key) {
  return self->contains(key);
}

//  QMap<int, QQuickTouchPoint *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QQuickTouchPoint *ritual_map_get_QMap_int_QQuickTouchPoint_ptr(
    const QMap<int, QQuickTouchPoint *> *self,
    int key) {
  return self->value(key);
}

//  QMap<int, QQuickTouchPoint *>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_int_QQuickTouchPoint_ptr(QMap<int, QQuickTouchPoint *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMap<int, QQuickTouchPoint *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_int_QQuickTouchPoint_ptr() {
  return new QMetaType(QMetaType::fromType<QMap<int, QQuickTouchPoint *>>());
}

//  the QMetaAssociation of QMap<int, QQuickTouchPoint *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_int_QQuickTouchPoint_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<int, QQuickTouchPoint *>>());
}
