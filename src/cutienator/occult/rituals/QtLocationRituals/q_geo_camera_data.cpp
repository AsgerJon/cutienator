//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QGeoCameraData in
//  QtLocation/private/qgeocameradata_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtLocation/qgeoserviceprovider.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeocameradata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeocoordinate.h>

//  QGeoCameraData::QGeoCameraData()
extern "C" Q_DECL_EXPORT
QGeoCameraData *ritual_cute_geo_camera_data_new() {
  return new QGeoCameraData();
}

//  QGeoCameraData::QGeoCameraData(const QGeoCameraData &other)
extern "C" Q_DECL_EXPORT
QGeoCameraData *ritual_cute_geo_camera_data_copy(
    const QGeoCameraData *other) {
  return new QGeoCameraData(*other);
}

//  QGeoCameraData::~QGeoCameraData()
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_data_drop(QGeoCameraData *self) {
  delete self;
}

//  bool operator==(const QGeoCameraData &lhs,
//      const QGeoCameraData &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_camera_data_equal(
    const QGeoCameraData *lhs,
    const QGeoCameraData *rhs) {
  return *lhs == *rhs;
}

//  void QGeoCameraData::setCenter(const QGeoCoordinate &coordinate)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_data_set_center(
    QGeoCameraData *self,
    const QGeoCoordinate *coordinate) {
  self->setCenter(*coordinate);
}

//  QGeoCoordinate QGeoCameraData::center() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_cute_geo_camera_data_center(
    const QGeoCameraData *self) {
  return new QGeoCoordinate(self->center());
}

//  void QGeoCameraData::setBearing(double bearing)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_data_set_bearing(
    QGeoCameraData *self,
    double bearing) {
  self->setBearing(bearing);
}

//  double QGeoCameraData::bearing() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_data_bearing(const QGeoCameraData *self) {
  return self->bearing();
}

//  void QGeoCameraData::setTilt(double tilt)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_data_set_tilt(
    QGeoCameraData *self,
    double tilt) {
  self->setTilt(tilt);
}

//  double QGeoCameraData::tilt() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_data_tilt(const QGeoCameraData *self) {
  return self->tilt();
}

//  void QGeoCameraData::setRoll(double roll)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_data_set_roll(
    QGeoCameraData *self,
    double roll) {
  self->setRoll(roll);
}

//  double QGeoCameraData::roll() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_data_roll(const QGeoCameraData *self) {
  return self->roll();
}

//  void QGeoCameraData::setFieldOfView(double fieldOfView)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_data_set_field_of_view(
    QGeoCameraData *self,
    double fieldOfView) {
  self->setFieldOfView(fieldOfView);
}

//  double QGeoCameraData::fieldOfView() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_data_field_of_view(
    const QGeoCameraData *self) {
  return self->fieldOfView();
}

//  void QGeoCameraData::setZoomLevel(double zoomLevel)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_data_set_zoom_level(
    QGeoCameraData *self,
    double zoomLevel) {
  self->setZoomLevel(zoomLevel);
}

//  double QGeoCameraData::zoomLevel() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_data_zoom_level(const QGeoCameraData *self) {
  return self->zoomLevel();
}
