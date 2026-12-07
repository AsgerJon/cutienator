//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qgeoroutesegment.h, Qt 6.12.0. Changes made here are lost.
#include <QtLocation/qgeoroutesegment.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtLocation/qgeomaneuver.h>
#include <QtCore/qlist.h>

//  QGeoRouteSegment::QGeoRouteSegment()
extern "C" Q_DECL_EXPORT
QGeoRouteSegment *ritual_ZN16QGeoRouteSegmentC1Ev() {
  return new QGeoRouteSegment();
}

//  QGeoRouteSegment::QGeoRouteSegment(const QGeoRouteSegment &other)
extern "C" Q_DECL_EXPORT
QGeoRouteSegment *ritual_ZN16QGeoRouteSegmentC1ERKS_(
    const QGeoRouteSegment *other) {
  return new QGeoRouteSegment(*other);
}

//  QGeoRouteSegment::QGeoRouteSegment(QGeoRouteSegment &&other)
extern "C" Q_DECL_EXPORT
QGeoRouteSegment *ritual_ZN16QGeoRouteSegmentC1EOS_(
    QGeoRouteSegment *other) {
  return new QGeoRouteSegment(std::move(*other));
}

//  QGeoRouteSegment::~QGeoRouteSegment()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteSegmentD1Ev(QGeoRouteSegment *self) {
  delete self;
}

//  QGeoRouteSegment &QGeoRouteSegment::operator=(const QGeoRouteSegment
//      &other)
extern "C" Q_DECL_EXPORT
QGeoRouteSegment *ritual_ZN16QGeoRouteSegmentaSERKS_(
    QGeoRouteSegment *self,
    const QGeoRouteSegment *other) {
  return &(self->operator=(*other));
}

//  QGeoRouteSegment &QGeoRouteSegment::operator=(QGeoRouteSegment &&other)
extern "C" Q_DECL_EXPORT
QGeoRouteSegment *ritual_ZN16QGeoRouteSegmentaSEOS_(
    QGeoRouteSegment *self,
    QGeoRouteSegment *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QGeoRouteSegment::swap(QGeoRouteSegment &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteSegment4swapERS_(
    QGeoRouteSegment *self,
    QGeoRouteSegment *other) {
  self->swap(*other);
}

//  bool operator==(const QGeoRouteSegment &lhs, const QGeoRouteSegment &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK16QGeoRouteSegmentS1_(
    const QGeoRouteSegment *lhs,
    const QGeoRouteSegment *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QGeoRouteSegment &lhs, const QGeoRouteSegment &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK16QGeoRouteSegmentS1_(
    const QGeoRouteSegment *lhs,
    const QGeoRouteSegment *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool QGeoRouteSegment::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QGeoRouteSegment7isValidEv(const QGeoRouteSegment *self) {
  return self->isValid();
}

//  bool QGeoRouteSegment::isLegLastSegment() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QGeoRouteSegment16isLegLastSegmentEv(
    const QGeoRouteSegment *self) {
  return self->isLegLastSegment();
}

//  void QGeoRouteSegment::setNextRouteSegment(const QGeoRouteSegment
//      &routeSegment)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteSegment19setNextRouteSegmentERKS_(
    QGeoRouteSegment *self,
    const QGeoRouteSegment *routeSegment) {
  self->setNextRouteSegment(*routeSegment);
}

//  QGeoRouteSegment QGeoRouteSegment::nextRouteSegment() const
extern "C" Q_DECL_EXPORT
QGeoRouteSegment *ritual_ZNK16QGeoRouteSegment16nextRouteSegmentEv(
    const QGeoRouteSegment *self) {
  return new QGeoRouteSegment(self->nextRouteSegment());
}

//  void QGeoRouteSegment::setTravelTime(int secs)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteSegment13setTravelTimeEi(
    QGeoRouteSegment *self,
    int secs) {
  self->setTravelTime(secs);
}

//  int QGeoRouteSegment::travelTime() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QGeoRouteSegment10travelTimeEv(
    const QGeoRouteSegment *self) {
  return self->travelTime();
}

//  void QGeoRouteSegment::setDistance(qreal distance)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteSegment11setDistanceEd(
    QGeoRouteSegment *self,
    qreal distance) {
  self->setDistance(distance);
}

//  qreal QGeoRouteSegment::distance() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QGeoRouteSegment8distanceEv(const QGeoRouteSegment *self) {
  return self->distance();
}

//  void QGeoRouteSegment::setPath(const QList<QGeoCoordinate> &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteSegment7setPathERK5QListI14QGeoCoordinateE(
    QGeoRouteSegment *self,
    const QList<QGeoCoordinate> *path) {
  self->setPath(*path);
}

//  QList<QGeoCoordinate> QGeoRouteSegment::path() const
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_ZNK16QGeoRouteSegment4pathEv(
    const QGeoRouteSegment *self) {
  return new QList<QGeoCoordinate>(self->path());
}

//  void QGeoRouteSegment::setManeuver(const QGeoManeuver &maneuver)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteSegment11setManeuverERK12QGeoManeuver(
    QGeoRouteSegment *self,
    const QGeoManeuver *maneuver) {
  self->setManeuver(*maneuver);
}

//  QGeoManeuver QGeoRouteSegment::maneuver() const
extern "C" Q_DECL_EXPORT
QGeoManeuver *ritual_ZNK16QGeoRouteSegment8maneuverEv(
    const QGeoRouteSegment *self) {
  return new QGeoManeuver(self->maneuver());
}

//  QGeoRouteSegment::QGeoRouteSegment(QExplicitlySharedDataPointer<QGeoRoute
//      SegmentPrivate> &&dd)
extern "C" Q_DECL_EXPORT
QGeoRouteSegment *ritual_ZN16QGeoRouteSegmentC1EO28QExplicitlySharedDataPointerI23QGeoRouteSegmentPrivateE(
    QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate> *dd) {
  return new QGeoRouteSegment(std::move(*dd));
}

//  bool QGeoRouteSegment::isEqual(const QGeoRouteSegment &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QGeoRouteSegment7isEqualERKS_(
    const QGeoRouteSegment *self,
    const QGeoRouteSegment *other) {
  return self->isEqual(*other);
}

//  QList<QGeoRouteSegment>::QList()
extern "C" Q_DECL_EXPORT
QList<QGeoRouteSegment> *ritual_list_make_QGeoRouteSegment() {
  return new QList<QGeoRouteSegment>();
}

//  void QList<QGeoRouteSegment>::append(const QGeoRouteSegment &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGeoRouteSegment(
    QList<QGeoRouteSegment> *self,
    const QGeoRouteSegment *element) {
  self->append(*element);
}

//  qsizetype QList<QGeoRouteSegment>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGeoRouteSegment(
    const QList<QGeoRouteSegment> *self) {
  return self->size();
}

//  const QGeoRouteSegment &QList<QGeoRouteSegment>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGeoRouteSegment *ritual_list_at_QGeoRouteSegment(
    const QList<QGeoRouteSegment> *self,
    long long index) {
  return new QGeoRouteSegment(self->at(index));
}

//  QList<QGeoRouteSegment>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGeoRouteSegment(QList<QGeoRouteSegment> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoRouteSegment, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoRouteSegment() {
  return new QMetaType(QMetaType::fromType<QGeoRouteSegment>());
}

//  the meta-object moc wrote for QGeoRouteSegment, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoRouteSegment() {
  return &QGeoRouteSegment::staticMetaObject;
}

//  the QMetaType of QList<QGeoRouteSegment>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QGeoRouteSegment() {
  return new QMetaType(QMetaType::fromType<QList<QGeoRouteSegment>>());
}

//  the QMetaSequence of QList<QGeoRouteSegment>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QGeoRouteSegment() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QGeoRouteSegment>>());
}
