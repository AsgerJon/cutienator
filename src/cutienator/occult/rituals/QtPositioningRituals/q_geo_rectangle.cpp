//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/qgeorectangle.h, Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/qgeorectangle.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeoshape.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

//  QGeoRectangle::QGeoRectangle()
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZN13QGeoRectangleC1Ev() {
  return new QGeoRectangle();
}

//  QGeoRectangle::QGeoRectangle(const QGeoCoordinate &center, double
//      degreesWidth, double degreesHeight)
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZN13QGeoRectangleC1ERK14QGeoCoordinatedd(
    const QGeoCoordinate *center,
    double degreesWidth,
    double degreesHeight) {
  return new QGeoRectangle(*center, degreesWidth, degreesHeight);
}

//  QGeoRectangle::QGeoRectangle(const QGeoCoordinate &topLeft, const
//      QGeoCoordinate &bottomRight)
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZN13QGeoRectangleC1ERK14QGeoCoordinateS2_(
    const QGeoCoordinate *topLeft,
    const QGeoCoordinate *bottomRight) {
  return new QGeoRectangle(*topLeft, *bottomRight);
}

//  QGeoRectangle::QGeoRectangle(const QList<QGeoCoordinate> &coordinates)
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZN13QGeoRectangleC1ERK5QListI14QGeoCoordinateE(
    const QList<QGeoCoordinate> *coordinates) {
  return new QGeoRectangle(*coordinates);
}

//  QGeoRectangle::QGeoRectangle(const QGeoRectangle &other)
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZN13QGeoRectangleC1ERKS_(const QGeoRectangle *other) {
  return new QGeoRectangle(*other);
}

//  QGeoRectangle::QGeoRectangle(const QGeoShape &other)
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZN13QGeoRectangleC1ERK9QGeoShape(
    const QGeoShape *other) {
  return new QGeoRectangle(*other);
}

//  QGeoRectangle::~QGeoRectangle()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGeoRectangleD1Ev(QGeoRectangle *self) {
  delete self;
}

//  QGeoRectangle &QGeoRectangle::operator=(const QGeoRectangle &other)
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZN13QGeoRectangleaSERKS_(
    QGeoRectangle *self,
    const QGeoRectangle *other) {
  return &(self->operator=(*other));
}

//  void QGeoRectangle::setTopLeft(const QGeoCoordinate &topLeft)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGeoRectangle10setTopLeftERK14QGeoCoordinate(
    QGeoRectangle *self,
    const QGeoCoordinate *topLeft) {
  self->setTopLeft(*topLeft);
}

//  QGeoCoordinate QGeoRectangle::topLeft() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK13QGeoRectangle7topLeftEv(
    const QGeoRectangle *self) {
  return new QGeoCoordinate(self->topLeft());
}

//  void QGeoRectangle::setTopRight(const QGeoCoordinate &topRight)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGeoRectangle11setTopRightERK14QGeoCoordinate(
    QGeoRectangle *self,
    const QGeoCoordinate *topRight) {
  self->setTopRight(*topRight);
}

//  QGeoCoordinate QGeoRectangle::topRight() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK13QGeoRectangle8topRightEv(
    const QGeoRectangle *self) {
  return new QGeoCoordinate(self->topRight());
}

//  void QGeoRectangle::setBottomLeft(const QGeoCoordinate &bottomLeft)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGeoRectangle13setBottomLeftERK14QGeoCoordinate(
    QGeoRectangle *self,
    const QGeoCoordinate *bottomLeft) {
  self->setBottomLeft(*bottomLeft);
}

//  QGeoCoordinate QGeoRectangle::bottomLeft() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK13QGeoRectangle10bottomLeftEv(
    const QGeoRectangle *self) {
  return new QGeoCoordinate(self->bottomLeft());
}

//  void QGeoRectangle::setBottomRight(const QGeoCoordinate &bottomRight)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGeoRectangle14setBottomRightERK14QGeoCoordinate(
    QGeoRectangle *self,
    const QGeoCoordinate *bottomRight) {
  self->setBottomRight(*bottomRight);
}

//  QGeoCoordinate QGeoRectangle::bottomRight() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK13QGeoRectangle11bottomRightEv(
    const QGeoRectangle *self) {
  return new QGeoCoordinate(self->bottomRight());
}

//  void QGeoRectangle::setCenter(const QGeoCoordinate &center)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGeoRectangle9setCenterERK14QGeoCoordinate(
    QGeoRectangle *self,
    const QGeoCoordinate *center) {
  self->setCenter(*center);
}

//  QGeoCoordinate QGeoRectangle::center() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK13QGeoRectangle6centerEv(
    const QGeoRectangle *self) {
  return new QGeoCoordinate(self->center());
}

//  void QGeoRectangle::setWidth(double degreesWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGeoRectangle8setWidthEd(
    QGeoRectangle *self,
    double degreesWidth) {
  self->setWidth(degreesWidth);
}

//  double QGeoRectangle::width() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK13QGeoRectangle5widthEv(const QGeoRectangle *self) {
  return self->width();
}

//  void QGeoRectangle::setHeight(double degreesHeight)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGeoRectangle9setHeightEd(
    QGeoRectangle *self,
    double degreesHeight) {
  self->setHeight(degreesHeight);
}

//  double QGeoRectangle::height() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK13QGeoRectangle6heightEv(const QGeoRectangle *self) {
  return self->height();
}

//  bool QGeoRectangle::contains(const QGeoRectangle &rectangle) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGeoRectangle8containsERKS_(
    const QGeoRectangle *self,
    const QGeoRectangle *rectangle) {
  return self->contains(*rectangle);
}

//  bool QGeoRectangle::intersects(const QGeoRectangle &rectangle) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGeoRectangle10intersectsERKS_(
    const QGeoRectangle *self,
    const QGeoRectangle *rectangle) {
  return self->intersects(*rectangle);
}

//  void QGeoRectangle::translate(double degreesLatitude, double
//      degreesLongitude)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGeoRectangle9translateEdd(
    QGeoRectangle *self,
    double degreesLatitude,
    double degreesLongitude) {
  self->translate(degreesLatitude, degreesLongitude);
}

//  QGeoRectangle QGeoRectangle::translated(double degreesLatitude, double
//      degreesLongitude) const
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZNK13QGeoRectangle10translatedEdd(
    const QGeoRectangle *self,
    double degreesLatitude,
    double degreesLongitude) {
  return new QGeoRectangle(
      self->translated(
          degreesLatitude,
          degreesLongitude));
}

//  void QGeoRectangle::extendRectangle(const QGeoCoordinate &coordinate)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGeoRectangle15extendRectangleERK14QGeoCoordinate(
    QGeoRectangle *self,
    const QGeoCoordinate *coordinate) {
  self->extendRectangle(*coordinate);
}

//  QGeoRectangle QGeoRectangle::united(const QGeoRectangle &rectangle) const
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZNK13QGeoRectangle6unitedERKS_(
    const QGeoRectangle *self,
    const QGeoRectangle *rectangle) {
  return new QGeoRectangle(self->united(*rectangle));
}

//  QGeoRectangle QGeoRectangle::operator|(const QGeoRectangle &rectangle)
//      const
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZNK13QGeoRectangleorERKS_(
    const QGeoRectangle *self,
    const QGeoRectangle *rectangle) {
  return new QGeoRectangle(self->operator|(*rectangle));
}

//  QGeoRectangle &QGeoRectangle::operator|=(const QGeoRectangle &rectangle)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGeoRectangleoRERKS_(
    QGeoRectangle *self,
    const QGeoRectangle *rectangle) {
  self->operator|=(*rectangle);
}

//  QString QGeoRectangle::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QGeoRectangle8toStringEv(const QGeoRectangle *self) {
  return new QString(self->toString());
}

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &stream, const QGeoRectangle
//      &rectangle)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK13QGeoRectangle(
    QDataStream *stream,
    const QGeoRectangle *rectangle) {
  return &(operator<<(*stream, *rectangle));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &stream, QGeoRectangle &rectangle)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR13QGeoRectangle(
    QDataStream *stream,
    QGeoRectangle *rectangle) {
  return &(operator>>(*stream, *rectangle));
}
#endif  // !defined(QT_NO_DATASTREAM)

//  the QMetaType of QGeoRectangle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoRectangle() {
  return new QMetaType(QMetaType::fromType<QGeoRectangle>());
}

//  the meta-object moc wrote for QGeoRectangle, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoRectangle() {
  return &QGeoRectangle::staticMetaObject;
}

//  QList<QGeoRectangle>::QList()
extern "C" Q_DECL_EXPORT
QList<QGeoRectangle> *ritual_list_make_QGeoRectangle() {
  return new QList<QGeoRectangle>();
}

//  void QList<QGeoRectangle>::append(const QGeoRectangle &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGeoRectangle(
    QList<QGeoRectangle> *self,
    const QGeoRectangle *element) {
  self->append(*element);
}

//  qsizetype QList<QGeoRectangle>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGeoRectangle(const QList<QGeoRectangle> *self) {
  return self->size();
}

//  const QGeoRectangle &QList<QGeoRectangle>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_list_at_QGeoRectangle(
    const QList<QGeoRectangle> *self,
    long long index) {
  return new QGeoRectangle(self->at(index));
}

//  QList<QGeoRectangle>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGeoRectangle(QList<QGeoRectangle> *self) {
  delete self;
}

//  the QMetaType of QList<QGeoRectangle>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QGeoRectangle() {
  return new QMetaType(QMetaType::fromType<QList<QGeoRectangle>>());
}

//  the QMetaSequence of QList<QGeoRectangle>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QGeoRectangle() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QGeoRectangle>>());
}
