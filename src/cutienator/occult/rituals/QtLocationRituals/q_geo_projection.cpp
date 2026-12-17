//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QGeoProjection in
//  QtLocation/private/qgeoprojection_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtLocation/qgeoserviceprovider.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeoprojection_p.h>
#include <QtLocation/private/qgeocameradata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtGui/qmatrix4x4.h>
#include <QtGui/qtransform.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeoshape.h>

//  QGeoCameraData QGeoProjection::cameraData() const
extern "C" Q_DECL_EXPORT
QGeoCameraData *ritual_cute_geo_projection_camera_data(
    const QGeoProjection *self) {
  return new QGeoCameraData(self->cameraData());
}

//  double QGeoProjection::minimumZoom() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_projection_minimum_zoom(const QGeoProjection *self) {
  return self->minimumZoom();
}

//  double QGeoProjection::maximumCenterLatitudeAtZoom(const QGeoCameraData
//      &cameraData) const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_projection_maximum_center_latitude_at_zoom(
    const QGeoProjection *self,
    const QGeoCameraData *cameraData) {
  return self->maximumCenterLatitudeAtZoom(*cameraData);
}

//  double QGeoProjection::minimumCenterLatitudeAtZoom(const QGeoCameraData
//      &cameraData) const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_projection_minimum_center_latitude_at_zoom(
    const QGeoProjection *self,
    const QGeoCameraData *cameraData) {
  return self->minimumCenterLatitudeAtZoom(*cameraData);
}

//  QGeoCoordinate QGeoProjection::itemPositionToCoordinate(const
//      QDoubleVector2D &pos, bool clipToViewport) const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_cute_geo_projection_item_position_to_coordinate(
    const QGeoProjection *self,
    const QPointF *pos,
    bool clipToViewport) {
  return new QGeoCoordinate(
      self->itemPositionToCoordinate(QDoubleVector2D(*pos), clipToViewport));
}

//  QDoubleVector2D QGeoProjection::coordinateToItemPosition(const
//      QGeoCoordinate &coordinate, bool clipToViewport) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_cute_geo_projection_coordinate_to_item_position(
    const QGeoProjection *self,
    const QGeoCoordinate *coordinate,
    bool clipToViewport) {
  const QDoubleVector2D place =
      self->coordinateToItemPosition(*coordinate, clipToViewport);
  return new QPointF(place.toPointF());
}

//  QGeoProjection::ProjectionGroup QGeoProjection::projectionGroup() const
extern "C" Q_DECL_EXPORT
int ritual_cute_geo_projection_projection_group(const QGeoProjection *self) {
  return static_cast<int>(self->projectionGroup());
}

//  QGeoProjection::Datum QGeoProjection::datum() const
extern "C" Q_DECL_EXPORT
int ritual_cute_geo_projection_datum(const QGeoProjection *self) {
  return static_cast<int>(self->datum());
}

//  QGeoProjection::ProjectionType QGeoProjection::projectionType() const
extern "C" Q_DECL_EXPORT
int ritual_cute_geo_projection_projection_type(const QGeoProjection *self) {
  return static_cast<int>(self->projectionType());
}

//  QGeoCoordinate QGeoProjection::anchorCoordinateToPoint(const
//      QGeoCoordinate &coordinate, const QPointF &anchorPoint) const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_cute_geo_projection_anchor_coordinate_to_point(
    const QGeoProjection *self,
    const QGeoCoordinate *coordinate,
    const QPointF *anchorPoint) {
  return new QGeoCoordinate(
      self->anchorCoordinateToPoint(*coordinate, *anchorPoint));
}

//  QGeoShape QGeoProjection::visibleRegion() const
extern "C" Q_DECL_EXPORT
QGeoShape *ritual_cute_geo_projection_visible_region(
    const QGeoProjection *self) {
  return new QGeoShape(self->visibleRegion());
}

//  QMatrix4x4 QGeoProjection::projectionTransformation() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_cute_geo_projection_projection_transformation(
    const QGeoProjection *self) {
  return new QMatrix4x4(self->projectionTransformation());
}

//  QMatrix4x4 QGeoProjection::projectionTransformation_centered() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_cute_geo_projection_projection_transformation_centered(
    const QGeoProjection *self) {
  return new QMatrix4x4(self->projectionTransformation_centered());
}

//  const QMatrix4x4 &QGeoProjection::qsgTransform() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_cute_geo_projection_qsg_transform(
    const QGeoProjection *self) {
  return new QMatrix4x4(self->qsgTransform());
}

//  QTransform QGeoProjection::itemToWindowTransform() const
extern "C" Q_DECL_EXPORT
QTransform *ritual_cute_geo_projection_item_to_window_transform(
    const QGeoProjection *self) {
  return new QTransform(self->itemToWindowTransform());
}

//  QDoubleVector3D QGeoProjection::centerMercator() const
//  The three numbers are left in 'out', which Python made for them.
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_projection_center_mercator(
    const QGeoProjection *self,
    double *out) {
  const QDoubleVector3D center = self->centerMercator();
  out[0] = center.x();
  out[1] = center.y();
  out[2] = center.z();
}
