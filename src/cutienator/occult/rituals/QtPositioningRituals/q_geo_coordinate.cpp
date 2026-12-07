//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/qgeocoordinate.h, Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/qgeocoordinate.h>
#include <QtCore/qstring.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>

//  QGeoCoordinate::QGeoCoordinate()
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZN14QGeoCoordinateC1Ev() {
  return new QGeoCoordinate();
}

//  QGeoCoordinate::QGeoCoordinate(double latitude, double longitude)
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZN14QGeoCoordinateC1Edd(
    double latitude,
    double longitude) {
  return new QGeoCoordinate(latitude, longitude);
}

//  QGeoCoordinate::QGeoCoordinate(double latitude, double longitude, double
//      altitude)
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZN14QGeoCoordinateC1Eddd(
    double latitude,
    double longitude,
    double altitude) {
  return new QGeoCoordinate(latitude, longitude, altitude);
}

//  QGeoCoordinate::QGeoCoordinate(const QGeoCoordinate &other)
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZN14QGeoCoordinateC1ERKS_(
    const QGeoCoordinate *other) {
  return new QGeoCoordinate(*other);
}

//  QGeoCoordinate::QGeoCoordinate(QGeoCoordinate &&other)
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZN14QGeoCoordinateC1EOS_(QGeoCoordinate *other) {
  return new QGeoCoordinate(std::move(*other));
}

//  QGeoCoordinate::~QGeoCoordinate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QGeoCoordinateD1Ev(QGeoCoordinate *self) {
  delete self;
}

//  QGeoCoordinate &QGeoCoordinate::operator=(const QGeoCoordinate &other)
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZN14QGeoCoordinateaSERKS_(
    QGeoCoordinate *self,
    const QGeoCoordinate *other) {
  return &(self->operator=(*other));
}

//  QGeoCoordinate &QGeoCoordinate::operator=(QGeoCoordinate &&other)
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZN14QGeoCoordinateaSEOS_(
    QGeoCoordinate *self,
    QGeoCoordinate *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QGeoCoordinate::swap(QGeoCoordinate &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QGeoCoordinate4swapERS_(
    QGeoCoordinate *self,
    QGeoCoordinate *other) {
  self->swap(*other);
}

//  bool operator==(const QGeoCoordinate &lhs, const QGeoCoordinate &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK14QGeoCoordinateS1_(
    const QGeoCoordinate *lhs,
    const QGeoCoordinate *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QGeoCoordinate &lhs, const QGeoCoordinate &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK14QGeoCoordinateS1_(
    const QGeoCoordinate *lhs,
    const QGeoCoordinate *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool QGeoCoordinate::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QGeoCoordinate7isValidEv(const QGeoCoordinate *self) {
  return self->isValid();
}

//  CoordinateType QGeoCoordinate::type() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate::CoordinateType ritual_ZNK14QGeoCoordinate4typeEv(
    const QGeoCoordinate *self) {
  return self->type();
}

//  void QGeoCoordinate::setLatitude(double latitude)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QGeoCoordinate11setLatitudeEd(
    QGeoCoordinate *self,
    double latitude) {
  self->setLatitude(latitude);
}

//  double QGeoCoordinate::latitude() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK14QGeoCoordinate8latitudeEv(const QGeoCoordinate *self) {
  return self->latitude();
}

//  void QGeoCoordinate::setLongitude(double longitude)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QGeoCoordinate12setLongitudeEd(
    QGeoCoordinate *self,
    double longitude) {
  self->setLongitude(longitude);
}

//  double QGeoCoordinate::longitude() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK14QGeoCoordinate9longitudeEv(const QGeoCoordinate *self) {
  return self->longitude();
}

//  void QGeoCoordinate::setAltitude(double altitude)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QGeoCoordinate11setAltitudeEd(
    QGeoCoordinate *self,
    double altitude) {
  self->setAltitude(altitude);
}

//  double QGeoCoordinate::altitude() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK14QGeoCoordinate8altitudeEv(const QGeoCoordinate *self) {
  return self->altitude();
}

//  qreal QGeoCoordinate::distanceTo(const QGeoCoordinate &other) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QGeoCoordinate10distanceToERKS_(
    const QGeoCoordinate *self,
    const QGeoCoordinate *other) {
  return self->distanceTo(*other);
}

//  qreal QGeoCoordinate::azimuthTo(const QGeoCoordinate &other) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QGeoCoordinate9azimuthToERKS_(
    const QGeoCoordinate *self,
    const QGeoCoordinate *other) {
  return self->azimuthTo(*other);
}

//  QGeoCoordinate QGeoCoordinate::atDistanceAndAzimuth(qreal distance, qreal
//      azimuth, qreal distanceUp) const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK14QGeoCoordinate20atDistanceAndAzimuthEddd(
    const QGeoCoordinate *self,
    qreal distance,
    qreal azimuth,
    qreal distanceUp) {
  return new QGeoCoordinate(
      self->atDistanceAndAzimuth(
          distance,
          azimuth,
          distanceUp));
}

//  QString QGeoCoordinate::toString(CoordinateFormat format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QGeoCoordinate8toStringENS_16CoordinateFormatE(
    const QGeoCoordinate *self,
    QGeoCoordinate::CoordinateFormat format) {
  return new QString(self->toString(format));
}

//  bool QGeoCoordinate::equals(const QGeoCoordinate &lhs, const
//      QGeoCoordinate &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QGeoCoordinate6equalsERKS_S1_(
    const QGeoCoordinate *lhs,
    const QGeoCoordinate *rhs) {
  return QGeoCoordinate::equals(*lhs, *rhs);
}

//  QGeoCoordinate::QGeoCoordinate(QGeoCoordinatePrivate &dd)
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZN14QGeoCoordinateC1ER21QGeoCoordinatePrivate(
    QGeoCoordinatePrivate *dd) {
  return new QGeoCoordinate(*dd);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug dbg, const QGeoCoordinate &coord)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK14QGeoCoordinate(
    const QDebug *dbg,
    const QGeoCoordinate *coord) {
  return new QDebug(operator<<(*dbg, *coord));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug QGeoCoordinate::debugStreaming(QDebug dbg, const QGeoCoordinate
//      &coord)
extern "C" Q_DECL_EXPORT
QDebug *ritual_ZN14QGeoCoordinate14debugStreamingE6QDebugRKS_(
    const QDebug *dbg,
    const QGeoCoordinate *coord) {
  return new QDebug(QGeoCoordinate::debugStreaming(*dbg, *coord));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &stream, const QGeoCoordinate
//      &coordinate)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK14QGeoCoordinate(
    QDataStream *stream,
    const QGeoCoordinate *coordinate) {
  return &(operator<<(*stream, *coordinate));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &stream, QGeoCoordinate &coordinate)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR14QGeoCoordinate(
    QDataStream *stream,
    QGeoCoordinate *coordinate) {
  return &(operator>>(*stream, *coordinate));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &QGeoCoordinate::dataStreamOut(QDataStream &stream, const
//      QGeoCoordinate &coordinate)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN14QGeoCoordinate13dataStreamOutER11QDataStreamRKS_(
    QDataStream *stream,
    const QGeoCoordinate *coordinate) {
  return &(QGeoCoordinate::dataStreamOut(*stream, *coordinate));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &QGeoCoordinate::dataStreamIn(QDataStream &stream,
//      QGeoCoordinate &coordinate)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN14QGeoCoordinate12dataStreamInER11QDataStreamRS_(
    QDataStream *stream,
    QGeoCoordinate *coordinate) {
  return &(QGeoCoordinate::dataStreamIn(*stream, *coordinate));
}
#endif  // !defined(QT_NO_DATASTREAM)

//  QList<QGeoCoordinate>::QList()
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_list_make_QGeoCoordinate() {
  return new QList<QGeoCoordinate>();
}

//  void QList<QGeoCoordinate>::append(const QGeoCoordinate &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGeoCoordinate(
    QList<QGeoCoordinate> *self,
    const QGeoCoordinate *element) {
  self->append(*element);
}

//  qsizetype QList<QGeoCoordinate>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGeoCoordinate(
    const QList<QGeoCoordinate> *self) {
  return self->size();
}

//  const QGeoCoordinate &QList<QGeoCoordinate>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_list_at_QGeoCoordinate(
    const QList<QGeoCoordinate> *self,
    long long index) {
  return new QGeoCoordinate(self->at(index));
}

//  QList<QGeoCoordinate>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGeoCoordinate(QList<QGeoCoordinate> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QList<QGeoCoordinate>>::QList()
extern "C" Q_DECL_EXPORT
QList<QList<QGeoCoordinate>> *ritual_list_make_QList_QGeoCoordinate() {
  return new QList<QList<QGeoCoordinate>>();
}

//  void QList<QList<QGeoCoordinate>>::append(const QList<QGeoCoordinate>
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QList_QGeoCoordinate(
    QList<QList<QGeoCoordinate>> *self,
    const QList<QGeoCoordinate> *element) {
  self->append(*element);
}

//  qsizetype QList<QList<QGeoCoordinate>>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QList_QGeoCoordinate(
    const QList<QList<QGeoCoordinate>> *self) {
  return self->size();
}

//  const QList<QGeoCoordinate> &QList<QList<QGeoCoordinate>>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_list_at_QList_QGeoCoordinate(
    const QList<QList<QGeoCoordinate>> *self,
    long long index) {
  return new QList<QGeoCoordinate>(self->at(index));
}

//  QList<QList<QGeoCoordinate>>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QList_QGeoCoordinate(
    QList<QList<QGeoCoordinate>> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoCoordinate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoCoordinate() {
  return new QMetaType(QMetaType::fromType<QGeoCoordinate>());
}

//  the meta-object moc wrote for QGeoCoordinate, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoCoordinate() {
  return &QGeoCoordinate::staticMetaObject;
}

//  the QMetaType of QList<QGeoCoordinate>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QGeoCoordinate() {
  return new QMetaType(QMetaType::fromType<QList<QGeoCoordinate>>());
}

//  the QMetaSequence of QList<QGeoCoordinate>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QGeoCoordinate() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QGeoCoordinate>>());
}

//  the QMetaType of QList<QList<QGeoCoordinate>>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QList_QGeoCoordinate() {
  return new QMetaType(QMetaType::fromType<QList<QList<QGeoCoordinate>>>());
}

//  the QMetaSequence of QList<QList<QGeoCoordinate>>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QList_QGeoCoordinate() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QList<QGeoCoordinate>>>());
}
