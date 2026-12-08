//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/qgeocircle.h, Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/qgeocircle.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeoshape.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>

//  QGeoCircle::QGeoCircle()
extern "C" Q_DECL_EXPORT
QGeoCircle *ritual_ZN10QGeoCircleC1Ev() {
  return new QGeoCircle();
}

//  QGeoCircle::QGeoCircle(const QGeoCoordinate &center, qreal radius)
extern "C" Q_DECL_EXPORT
QGeoCircle *ritual_ZN10QGeoCircleC1ERK14QGeoCoordinated(
    const QGeoCoordinate *center,
    qreal radius) {
  return new QGeoCircle(*center, radius);
}

//  QGeoCircle::QGeoCircle(const QGeoCircle &other)
extern "C" Q_DECL_EXPORT
QGeoCircle *ritual_ZN10QGeoCircleC1ERKS_(const QGeoCircle *other) {
  return new QGeoCircle(*other);
}

//  QGeoCircle::QGeoCircle(const QGeoShape &other)
extern "C" Q_DECL_EXPORT
QGeoCircle *ritual_ZN10QGeoCircleC1ERK9QGeoShape(const QGeoShape *other) {
  return new QGeoCircle(*other);
}

//  QGeoCircle::~QGeoCircle()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QGeoCircleD1Ev(QGeoCircle *self) {
  delete self;
}

//  QGeoCircle &QGeoCircle::operator=(const QGeoCircle &other)
extern "C" Q_DECL_EXPORT
QGeoCircle *ritual_ZN10QGeoCircleaSERKS_(
    QGeoCircle *self,
    const QGeoCircle *other) {
  return &(self->operator=(*other));
}

//  void QGeoCircle::setCenter(const QGeoCoordinate &center)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QGeoCircle9setCenterERK14QGeoCoordinate(
    QGeoCircle *self,
    const QGeoCoordinate *center) {
  self->setCenter(*center);
}

//  QGeoCoordinate QGeoCircle::center() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK10QGeoCircle6centerEv(const QGeoCircle *self) {
  return new QGeoCoordinate(self->center());
}

//  void QGeoCircle::setRadius(qreal radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QGeoCircle9setRadiusEd(QGeoCircle *self, qreal radius) {
  self->setRadius(radius);
}

//  qreal QGeoCircle::radius() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QGeoCircle6radiusEv(const QGeoCircle *self) {
  return self->radius();
}

//  void QGeoCircle::translate(double degreesLatitude, double
//      degreesLongitude)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QGeoCircle9translateEdd(
    QGeoCircle *self,
    double degreesLatitude,
    double degreesLongitude) {
  self->translate(degreesLatitude, degreesLongitude);
}

//  QGeoCircle QGeoCircle::translated(double degreesLatitude, double
//      degreesLongitude) const
extern "C" Q_DECL_EXPORT
QGeoCircle *ritual_ZNK10QGeoCircle10translatedEdd(
    const QGeoCircle *self,
    double degreesLatitude,
    double degreesLongitude) {
  return new QGeoCircle(self->translated(degreesLatitude, degreesLongitude));
}

//  void QGeoCircle::extendCircle(const QGeoCoordinate &coordinate)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QGeoCircle12extendCircleERK14QGeoCoordinate(
    QGeoCircle *self,
    const QGeoCoordinate *coordinate) {
  self->extendCircle(*coordinate);
}

//  QString QGeoCircle::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QGeoCircle8toStringEv(const QGeoCircle *self) {
  return new QString(self->toString());
}

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &stream, const QGeoCircle &circle)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK10QGeoCircle(
    QDataStream *stream,
    const QGeoCircle *circle) {
  return &(operator<<(*stream, *circle));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &stream, QGeoCircle &circle)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR10QGeoCircle(
    QDataStream *stream,
    QGeoCircle *circle) {
  return &(operator>>(*stream, *circle));
}
#endif  // !defined(QT_NO_DATASTREAM)

//  the QMetaType of QGeoCircle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoCircle() {
  return new QMetaType(QMetaType::fromType<QGeoCircle>());
}

//  the meta-object moc wrote for QGeoCircle, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoCircle() {
  return &QGeoCircle::staticMetaObject;
}
