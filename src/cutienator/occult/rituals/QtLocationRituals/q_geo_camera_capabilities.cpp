//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QGeoCameraCapabilities in
//  QtLocation/private/qgeocameracapabilities_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtLocation/qgeoserviceprovider.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeocameracapabilities_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qglobal.h>

//  QGeoCameraCapabilities::QGeoCameraCapabilities()
extern "C" Q_DECL_EXPORT
QGeoCameraCapabilities *ritual_cute_geo_camera_capabilities_new() {
  return new QGeoCameraCapabilities();
}

//  QGeoCameraCapabilities::QGeoCameraCapabilities(const
//      QGeoCameraCapabilities &other)
extern "C" Q_DECL_EXPORT
QGeoCameraCapabilities *ritual_cute_geo_camera_capabilities_copy(
    const QGeoCameraCapabilities *other) {
  return new QGeoCameraCapabilities(*other);
}

//  QGeoCameraCapabilities::~QGeoCameraCapabilities()
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_drop(QGeoCameraCapabilities *self) {
  delete self;
}

//  bool operator==(const QGeoCameraCapabilities &lhs,
//      const QGeoCameraCapabilities &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_camera_capabilities_equal(
    const QGeoCameraCapabilities *lhs,
    const QGeoCameraCapabilities *rhs) {
  return *lhs == *rhs;
}

//  void QGeoCameraCapabilities::setTileSize(int tileSize)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_set_tile_size(
    QGeoCameraCapabilities *self,
    int tileSize) {
  self->setTileSize(tileSize);
}

//  int QGeoCameraCapabilities::tileSize() const
extern "C" Q_DECL_EXPORT
int ritual_cute_geo_camera_capabilities_tile_size(
    const QGeoCameraCapabilities *self) {
  return self->tileSize();
}

//  void QGeoCameraCapabilities::setMinimumZoomLevel(double minimumZoomLevel)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_set_minimum_zoom_level(
    QGeoCameraCapabilities *self,
    double minimumZoomLevel) {
  self->setMinimumZoomLevel(minimumZoomLevel);
}

//  double QGeoCameraCapabilities::minimumZoomLevel() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_capabilities_minimum_zoom_level(
    const QGeoCameraCapabilities *self) {
  return self->minimumZoomLevel();
}

//  double QGeoCameraCapabilities::minimumZoomLevelAt256() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_capabilities_minimum_zoom_level_at256(
    const QGeoCameraCapabilities *self) {
  return self->minimumZoomLevelAt256();
}

//  void QGeoCameraCapabilities::setMaximumZoomLevel(double maximumZoomLevel)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_set_maximum_zoom_level(
    QGeoCameraCapabilities *self,
    double maximumZoomLevel) {
  self->setMaximumZoomLevel(maximumZoomLevel);
}

//  double QGeoCameraCapabilities::maximumZoomLevel() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_capabilities_maximum_zoom_level(
    const QGeoCameraCapabilities *self) {
  return self->maximumZoomLevel();
}

//  double QGeoCameraCapabilities::maximumZoomLevelAt256() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_capabilities_maximum_zoom_level_at256(
    const QGeoCameraCapabilities *self) {
  return self->maximumZoomLevelAt256();
}

//  void QGeoCameraCapabilities::setSupportsBearing(bool supportsBearing)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_set_supports_bearing(
    QGeoCameraCapabilities *self,
    bool supportsBearing) {
  self->setSupportsBearing(supportsBearing);
}

//  bool QGeoCameraCapabilities::supportsBearing() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_camera_capabilities_supports_bearing(
    const QGeoCameraCapabilities *self) {
  return self->supportsBearing();
}

//  void QGeoCameraCapabilities::setSupportsRolling(bool supportsRolling)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_set_supports_rolling(
    QGeoCameraCapabilities *self,
    bool supportsRolling) {
  self->setSupportsRolling(supportsRolling);
}

//  bool QGeoCameraCapabilities::supportsRolling() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_camera_capabilities_supports_rolling(
    const QGeoCameraCapabilities *self) {
  return self->supportsRolling();
}

//  void QGeoCameraCapabilities::setSupportsTilting(bool supportsTilting)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_set_supports_tilting(
    QGeoCameraCapabilities *self,
    bool supportsTilting) {
  self->setSupportsTilting(supportsTilting);
}

//  bool QGeoCameraCapabilities::supportsTilting() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_camera_capabilities_supports_tilting(
    const QGeoCameraCapabilities *self) {
  return self->supportsTilting();
}

//  void QGeoCameraCapabilities::setMinimumTilt(double minimumTilt)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_set_minimum_tilt(
    QGeoCameraCapabilities *self,
    double minimumTilt) {
  self->setMinimumTilt(minimumTilt);
}

//  double QGeoCameraCapabilities::minimumTilt() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_capabilities_minimum_tilt(
    const QGeoCameraCapabilities *self) {
  return self->minimumTilt();
}

//  void QGeoCameraCapabilities::setMaximumTilt(double maximumTilt)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_set_maximum_tilt(
    QGeoCameraCapabilities *self,
    double maximumTilt) {
  self->setMaximumTilt(maximumTilt);
}

//  double QGeoCameraCapabilities::maximumTilt() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_capabilities_maximum_tilt(
    const QGeoCameraCapabilities *self) {
  return self->maximumTilt();
}

//  void QGeoCameraCapabilities::setMinimumFieldOfView(double
//      minimumFieldOfView)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_set_minimum_field_of_view(
    QGeoCameraCapabilities *self,
    double minimumFieldOfView) {
  self->setMinimumFieldOfView(minimumFieldOfView);
}

//  double QGeoCameraCapabilities::minimumFieldOfView() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_capabilities_minimum_field_of_view(
    const QGeoCameraCapabilities *self) {
  return self->minimumFieldOfView();
}

//  void QGeoCameraCapabilities::setMaximumFieldOfView(double
//      maximumFieldOfView)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_set_maximum_field_of_view(
    QGeoCameraCapabilities *self,
    double maximumFieldOfView) {
  self->setMaximumFieldOfView(maximumFieldOfView);
}

//  double QGeoCameraCapabilities::maximumFieldOfView() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_camera_capabilities_maximum_field_of_view(
    const QGeoCameraCapabilities *self) {
  return self->maximumFieldOfView();
}

//  void QGeoCameraCapabilities::setOverzoomEnabled(bool overzoomEnabled)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_camera_capabilities_set_overzoom_enabled(
    QGeoCameraCapabilities *self,
    bool overzoomEnabled) {
  self->setOverzoomEnabled(overzoomEnabled);
}

//  bool QGeoCameraCapabilities::overzoomEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_camera_capabilities_overzoom_enabled(
    const QGeoCameraCapabilities *self) {
  return self->overzoomEnabled();
}

//  bool QGeoCameraCapabilities::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_camera_capabilities_is_valid(
    const QGeoCameraCapabilities *self) {
  return self->isValid();
}
