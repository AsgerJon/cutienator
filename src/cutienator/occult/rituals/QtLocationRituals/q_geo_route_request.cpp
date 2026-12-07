//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qgeorouterequest.h, Qt 6.12.0. Changes made here are lost.
#include <QtLocation/qgeorouterequest.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeorectangle.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <QtLocation/QGeoRouteRequest>

//  QGeoRouteRequest::QGeoRouteRequest(const QList<QGeoCoordinate>
//      &waypoints)
extern "C" Q_DECL_EXPORT
QGeoRouteRequest *ritual_ZN16QGeoRouteRequestC1ERK5QListI14QGeoCoordinateE(
    const QList<QGeoCoordinate> *waypoints) {
  return new QGeoRouteRequest(*waypoints);
}

//  QGeoRouteRequest::QGeoRouteRequest(const QGeoCoordinate &origin, const
//      QGeoCoordinate &destination)
extern "C" Q_DECL_EXPORT
QGeoRouteRequest *ritual_ZN16QGeoRouteRequestC1ERK14QGeoCoordinateS2_(
    const QGeoCoordinate *origin,
    const QGeoCoordinate *destination) {
  return new QGeoRouteRequest(*origin, *destination);
}

//  QGeoRouteRequest::QGeoRouteRequest(const QGeoRouteRequest &other)
extern "C" Q_DECL_EXPORT
QGeoRouteRequest *ritual_ZN16QGeoRouteRequestC1ERKS_(
    const QGeoRouteRequest *other) {
  return new QGeoRouteRequest(*other);
}

//  QGeoRouteRequest::QGeoRouteRequest(QGeoRouteRequest &&other)
extern "C" Q_DECL_EXPORT
QGeoRouteRequest *ritual_ZN16QGeoRouteRequestC1EOS_(
    QGeoRouteRequest *other) {
  return new QGeoRouteRequest(std::move(*other));
}

//  QGeoRouteRequest::~QGeoRouteRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteRequestD1Ev(QGeoRouteRequest *self) {
  delete self;
}

//  QGeoRouteRequest &QGeoRouteRequest::operator=(const QGeoRouteRequest
//      &other)
extern "C" Q_DECL_EXPORT
QGeoRouteRequest *ritual_ZN16QGeoRouteRequestaSERKS_(
    QGeoRouteRequest *self,
    const QGeoRouteRequest *other) {
  return &(self->operator=(*other));
}

//  QGeoRouteRequest &QGeoRouteRequest::operator=(QGeoRouteRequest &&other)
extern "C" Q_DECL_EXPORT
QGeoRouteRequest *ritual_ZN16QGeoRouteRequestaSEOS_(
    QGeoRouteRequest *self,
    QGeoRouteRequest *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QGeoRouteRequest::swap(QGeoRouteRequest &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteRequest4swapERS_(
    QGeoRouteRequest *self,
    QGeoRouteRequest *other) {
  self->swap(*other);
}

//  bool operator==(const QGeoRouteRequest &lhs, const QGeoRouteRequest &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK16QGeoRouteRequestS1_(
    const QGeoRouteRequest *lhs,
    const QGeoRouteRequest *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QGeoRouteRequest &lhs, const QGeoRouteRequest &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK16QGeoRouteRequestS1_(
    const QGeoRouteRequest *lhs,
    const QGeoRouteRequest *rhs) {
  return operator!=(*lhs, *rhs);
}

//  void QGeoRouteRequest::setWaypoints(const QList<QGeoCoordinate>
//      &waypoints)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteRequest12setWaypointsERK5QListI14QGeoCoordinateE(
    QGeoRouteRequest *self,
    const QList<QGeoCoordinate> *waypoints) {
  self->setWaypoints(*waypoints);
}

//  QList<QGeoCoordinate> QGeoRouteRequest::waypoints() const
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_ZNK16QGeoRouteRequest9waypointsEv(
    const QGeoRouteRequest *self) {
  return new QList<QGeoCoordinate>(self->waypoints());
}

//  void QGeoRouteRequest::setExcludeAreas(const QList<QGeoRectangle> &areas)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteRequest15setExcludeAreasERK5QListI13QGeoRectangleE(
    QGeoRouteRequest *self,
    const QList<QGeoRectangle> *areas) {
  self->setExcludeAreas(*areas);
}

//  QList<QGeoRectangle> QGeoRouteRequest::excludeAreas() const
extern "C" Q_DECL_EXPORT
QList<QGeoRectangle> *ritual_ZNK16QGeoRouteRequest12excludeAreasEv(
    const QGeoRouteRequest *self) {
  return new QList<QGeoRectangle>(self->excludeAreas());
}

//  void QGeoRouteRequest::setNumberAlternativeRoutes(int alternatives)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteRequest26setNumberAlternativeRoutesEi(
    QGeoRouteRequest *self,
    int alternatives) {
  self->setNumberAlternativeRoutes(alternatives);
}

//  int QGeoRouteRequest::numberAlternativeRoutes() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QGeoRouteRequest23numberAlternativeRoutesEv(
    const QGeoRouteRequest *self) {
  return self->numberAlternativeRoutes();
}

//  void QGeoRouteRequest::setTravelModes(TravelModes travelModes)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteRequest14setTravelModesE6QFlagsINS_10TravelModeEE(
    QGeoRouteRequest *self,
    int travelModes) {
  self->setTravelModes(
      QFlags<QGeoRouteRequest::TravelMode>::fromInt(travelModes));
}

//  TravelModes QGeoRouteRequest::travelModes() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QGeoRouteRequest11travelModesEv(
    const QGeoRouteRequest *self) {
  return static_cast<int>(self->travelModes().toInt());
}

//  void QGeoRouteRequest::setFeatureWeight(FeatureType featureType,
//      FeatureWeight featureWeight)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteRequest16setFeatureWeightENS_11FeatureTypeENS_13FeatureWeightE(
    QGeoRouteRequest *self,
    QGeoRouteRequest::FeatureType featureType,
    QGeoRouteRequest::FeatureWeight featureWeight) {
  self->setFeatureWeight(featureType, featureWeight);
}

//  FeatureWeight QGeoRouteRequest::featureWeight(FeatureType featureType)
//      const
extern "C" Q_DECL_EXPORT
QGeoRouteRequest::FeatureWeight ritual_ZNK16QGeoRouteRequest13featureWeightENS_11FeatureTypeE(
    const QGeoRouteRequest *self,
    QGeoRouteRequest::FeatureType featureType) {
  return self->featureWeight(featureType);
}

//  QList<FeatureType> QGeoRouteRequest::featureTypes() const
extern "C" Q_DECL_EXPORT
QList<QGeoRouteRequest::FeatureType> *ritual_ZNK16QGeoRouteRequest12featureTypesEv(
    const QGeoRouteRequest *self) {
  return new QList<QGeoRouteRequest::FeatureType>(self->featureTypes());
}

//  void QGeoRouteRequest::setRouteOptimization(RouteOptimizations
//      optimization)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteRequest20setRouteOptimizationE6QFlagsINS_17RouteOptimizationEE(
    QGeoRouteRequest *self,
    int optimization) {
  self->setRouteOptimization(
      QFlags<QGeoRouteRequest::RouteOptimization>::fromInt(optimization));
}

//  RouteOptimizations QGeoRouteRequest::routeOptimization() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QGeoRouteRequest17routeOptimizationEv(
    const QGeoRouteRequest *self) {
  return static_cast<int>(self->routeOptimization().toInt());
}

//  void QGeoRouteRequest::setSegmentDetail(SegmentDetail segmentDetail)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteRequest16setSegmentDetailENS_13SegmentDetailE(
    QGeoRouteRequest *self,
    QGeoRouteRequest::SegmentDetail segmentDetail) {
  self->setSegmentDetail(segmentDetail);
}

//  SegmentDetail QGeoRouteRequest::segmentDetail() const
extern "C" Q_DECL_EXPORT
QGeoRouteRequest::SegmentDetail ritual_ZNK16QGeoRouteRequest13segmentDetailEv(
    const QGeoRouteRequest *self) {
  return self->segmentDetail();
}

//  void QGeoRouteRequest::setManeuverDetail(ManeuverDetail maneuverDetail)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteRequest17setManeuverDetailENS_14ManeuverDetailE(
    QGeoRouteRequest *self,
    QGeoRouteRequest::ManeuverDetail maneuverDetail) {
  self->setManeuverDetail(maneuverDetail);
}

//  ManeuverDetail QGeoRouteRequest::maneuverDetail() const
extern "C" Q_DECL_EXPORT
QGeoRouteRequest::ManeuverDetail ritual_ZNK16QGeoRouteRequest14maneuverDetailEv(
    const QGeoRouteRequest *self) {
  return self->maneuverDetail();
}

//  void QGeoRouteRequest::setDepartureTime(const QDateTime &departureTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoRouteRequest16setDepartureTimeERK9QDateTime(
    QGeoRouteRequest *self,
    const QDateTime *departureTime) {
  self->setDepartureTime(*departureTime);
}

//  QDateTime QGeoRouteRequest::departureTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK16QGeoRouteRequest13departureTimeEv(
    const QGeoRouteRequest *self) {
  return new QDateTime(self->departureTime());
}

//  bool QGeoRouteRequest::isEqual(const QGeoRouteRequest &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QGeoRouteRequest7isEqualERKS_(
    const QGeoRouteRequest *self,
    const QGeoRouteRequest *other) {
  return self->isEqual(*other);
}

//  a QList<QGeoRouteRequest::FeatureType> a ritual of QGeoRouteRequest gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoRouteRequest__QList_QGeoRouteRequest_FeatureType(
    QList<QGeoRouteRequest::FeatureType> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<QGeoRouteRequest::FeatureType>::QList()
extern "C" Q_DECL_EXPORT
QList<QGeoRouteRequest::FeatureType> *ritual_list_make_QGeoRouteRequest__FeatureType() {
  return new QList<QGeoRouteRequest::FeatureType>();
}

//  void QList<QGeoRouteRequest::FeatureType>::append(const
//      QGeoRouteRequest::FeatureType &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGeoRouteRequest__FeatureType(
    QList<QGeoRouteRequest::FeatureType> *self,
    QGeoRouteRequest::FeatureType element) {
  self->append(element);
}

//  qsizetype QList<QGeoRouteRequest::FeatureType>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGeoRouteRequest__FeatureType(
    const QList<QGeoRouteRequest::FeatureType> *self) {
  return self->size();
}

//  const QGeoRouteRequest::FeatureType
//      &QList<QGeoRouteRequest::FeatureType>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGeoRouteRequest::FeatureType ritual_list_at_QGeoRouteRequest__FeatureType(
    const QList<QGeoRouteRequest::FeatureType> *self,
    long long index) {
  return self->at(index);
}

//  QList<QGeoRouteRequest::FeatureType>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGeoRouteRequest__FeatureType(
    QList<QGeoRouteRequest::FeatureType> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight>:
//      QMap<QGeoRouteRequest::FeatureType,
//      QGeoRouteRequest::FeatureWeight>()
extern "C" Q_DECL_EXPORT
QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight> *ritual_map_make_QMap_QGeoRouteRequest__FeatureType_QGeoRouteRequest__FeatureWeight() {
  return new QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight>();
}

//  QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight>:
//      insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QGeoRouteRequest__FeatureType_QGeoRouteRequest__FeatureWeight(
    QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight> *self,
    QGeoRouteRequest::FeatureType key,
    QGeoRouteRequest::FeatureWeight value) {
  self->insert(key, value);
}

//  QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight>:
//      size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QGeoRouteRequest__FeatureType_QGeoRouteRequest__FeatureWeight(
    const QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight> *self) {
  return self->size();
}

//  QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight>: the
//      key at a place
extern "C" Q_DECL_EXPORT
QGeoRouteRequest::FeatureType ritual_map_key_QMap_QGeoRouteRequest__FeatureType_QGeoRouteRequest__FeatureWeight(
    const QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight>: the
//      value at a place
extern "C" Q_DECL_EXPORT
QGeoRouteRequest::FeatureWeight ritual_map_value_QMap_QGeoRouteRequest__FeatureType_QGeoRouteRequest__FeatureWeight(
    const QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight>:
//      contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QGeoRouteRequest__FeatureType_QGeoRouteRequest__FeatureWeight(
    const QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight> *self,
    QGeoRouteRequest::FeatureType key) {
  return self->contains(key);
}

//  QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight>:
//      value(const Key &key) const
extern "C" Q_DECL_EXPORT
QGeoRouteRequest::FeatureWeight ritual_map_get_QMap_QGeoRouteRequest__FeatureType_QGeoRouteRequest__FeatureWeight(
    const QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight> *self,
    QGeoRouteRequest::FeatureType key) {
  return self->value(key);
}

//  QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight>:
//      ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QGeoRouteRequest__FeatureType_QGeoRouteRequest__FeatureWeight(
    QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoRouteRequest, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoRouteRequest() {
  return new QMetaType(QMetaType::fromType<QGeoRouteRequest>());
}

//  the QMetaType of QList<QGeoRouteRequest::FeatureType>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QGeoRouteRequest__FeatureType() {
  return new QMetaType(QMetaType::fromType<QList<QGeoRouteRequest::FeatureType>>());
}

//  the QMetaSequence of QList<QGeoRouteRequest::FeatureType>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QGeoRouteRequest__FeatureType() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QGeoRouteRequest::FeatureType>>());
}

//  the QMetaType of QMap<QGeoRouteRequest::FeatureType,
//      QGeoRouteRequest::FeatureWeight>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QGeoRouteRequest__FeatureType_QGeoRouteRequest__FeatureWeight() {
  return new QMetaType(QMetaType::fromType<QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight>>());
}

//  the QMetaAssociation of QMap<QGeoRouteRequest::FeatureType,
//      QGeoRouteRequest::FeatureWeight>, as QMetaAssociation::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QGeoRouteRequest__FeatureType_QGeoRouteRequest__FeatureWeight() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QGeoRouteRequest::FeatureType, QGeoRouteRequest::FeatureWeight>>());
}
