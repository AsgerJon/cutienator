//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/qgeoshape.h, Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/qgeoshape.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeorectangle.h>
#include <QtCore/qstring.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QGeoShape::QGeoShape()
extern "C" Q_DECL_EXPORT
QGeoShape *ritual_ZN9QGeoShapeC1Ev() {
  return new QGeoShape();
}

//  QGeoShape::QGeoShape(const QGeoShape &other)
extern "C" Q_DECL_EXPORT
QGeoShape *ritual_ZN9QGeoShapeC1ERKS_(const QGeoShape *other) {
  return new QGeoShape(*other);
}

//  QGeoShape::~QGeoShape()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QGeoShapeD1Ev(QGeoShape *self) {
  delete self;
}

//  ShapeType QGeoShape::type() const
extern "C" Q_DECL_EXPORT
QGeoShape::ShapeType ritual_ZNK9QGeoShape4typeEv(const QGeoShape *self) {
  return self->type();
}

//  bool QGeoShape::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QGeoShape7isValidEv(const QGeoShape *self) {
  return self->isValid();
}

//  bool QGeoShape::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QGeoShape7isEmptyEv(const QGeoShape *self) {
  return self->isEmpty();
}

//  bool QGeoShape::contains(const QGeoCoordinate &coordinate) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QGeoShape8containsERK14QGeoCoordinate(
    const QGeoShape *self,
    const QGeoCoordinate *coordinate) {
  return self->contains(*coordinate);
}

//  QGeoRectangle QGeoShape::boundingGeoRectangle() const
extern "C" Q_DECL_EXPORT
QGeoRectangle *ritual_ZNK9QGeoShape20boundingGeoRectangleEv(
    const QGeoShape *self) {
  return new QGeoRectangle(self->boundingGeoRectangle());
}

//  QGeoCoordinate QGeoShape::center() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK9QGeoShape6centerEv(const QGeoShape *self) {
  return new QGeoCoordinate(self->center());
}

//  bool operator==(const QGeoShape &lhs, const QGeoShape &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK9QGeoShapeS1_(const QGeoShape *lhs, const QGeoShape *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QGeoShape &lhs, const QGeoShape &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK9QGeoShapeS1_(const QGeoShape *lhs, const QGeoShape *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QGeoShape &QGeoShape::operator=(const QGeoShape &other)
extern "C" Q_DECL_EXPORT
QGeoShape *ritual_ZN9QGeoShapeaSERKS_(
    QGeoShape *self,
    const QGeoShape *other) {
  return &(self->operator=(*other));
}

//  QString QGeoShape::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QGeoShape8toStringEv(const QGeoShape *self) {
  return new QString(self->toString());
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug dbg, const QGeoShape &shape)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK9QGeoShape(
    const QDebug *dbg,
    const QGeoShape *shape) {
  return new QDebug(operator<<(*dbg, *shape));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &stream, const QGeoShape &shape)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK9QGeoShape(
    QDataStream *stream,
    const QGeoShape *shape) {
  return &(operator<<(*stream, *shape));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &stream, QGeoShape &shape)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR9QGeoShape(
    QDataStream *stream,
    QGeoShape *shape) {
  return &(operator>>(*stream, *shape));
}
#endif  // !defined(QT_NO_DATASTREAM)

//  the QMetaType of QGeoShape, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoShape() {
  return new QMetaType(QMetaType::fromType<QGeoShape>());
}

//  the meta-object moc wrote for QGeoShape, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoShape() {
  return &QGeoShape::staticMetaObject;
}
