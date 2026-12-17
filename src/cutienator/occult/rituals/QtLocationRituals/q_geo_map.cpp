//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QGeoMap in
//  QtLocation/private/qgeomap_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtLocation/qgeoserviceprovider.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeomap_p.h>
#include <QtLocation/private/qgeocameracapabilities_p.h>
#include <QtLocation/private/qgeocameradata_p.h>
#include <QtLocation/private/qgeomaptype_p.h>
#include <QtLocation/private/qgeoprojection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qcoreevent.h>
#include <QtCore/qmargins.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtGui/qimage.h>
#include <QtGui/qtransform.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeorectangle.h>
#include <QtPositioning/qgeoshape.h>

//  void QGeoMap::setViewportSize(const QSize &viewportSize)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_set_viewport_size(
    QGeoMap *self,
    const QSize *viewportSize) {
  self->setViewportSize(*viewportSize);
}

//  QSize QGeoMap::viewportSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_geo_map_viewport_size(const QGeoMap *self) {
  return new QSize(self->viewportSize());
}

//  int QGeoMap::viewportWidth() const
extern "C" Q_DECL_EXPORT
int ritual_cute_geo_map_viewport_width(const QGeoMap *self) {
  return self->viewportWidth();
}

//  int QGeoMap::viewportHeight() const
extern "C" Q_DECL_EXPORT
int ritual_cute_geo_map_viewport_height(const QGeoMap *self) {
  return self->viewportHeight();
}

//  const QGeoCameraData &QGeoMap::cameraData() const
extern "C" Q_DECL_EXPORT
QGeoCameraData *ritual_cute_geo_map_camera_data(const QGeoMap *self) {
  return new QGeoCameraData(self->cameraData());
}

//  QGeoCameraCapabilities QGeoMap::cameraCapabilities() const
extern "C" Q_DECL_EXPORT
QGeoCameraCapabilities *ritual_cute_geo_map_camera_capabilities(
    const QGeoMap *self) {
  return new QGeoCameraCapabilities(self->cameraCapabilities());
}

//  QGeoMap::Capabilities QGeoMap::capabilities() const
extern "C" Q_DECL_EXPORT
int ritual_cute_geo_map_capabilities(const QGeoMap *self) {
  return static_cast<int>(self->capabilities());
}

//  void QGeoMap::setActiveMapType(const QGeoMapType &mapType)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_set_active_map_type(
    QGeoMap *self,
    const QGeoMapType *mapType) {
  self->setActiveMapType(*mapType);
}

//  QGeoMapType QGeoMap::activeMapType() const
extern "C" Q_DECL_EXPORT
QGeoMapType *ritual_cute_geo_map_active_map_type(const QGeoMap *self) {
  return new QGeoMapType(self->activeMapType());
}

//  double QGeoMap::minimumZoom() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_map_minimum_zoom(const QGeoMap *self) {
  return self->minimumZoom();
}

//  double QGeoMap::maximumCenterLatitudeAtZoom(const QGeoCameraData
//      &cameraData) const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_map_maximum_center_latitude_at_zoom(
    const QGeoMap *self,
    const QGeoCameraData *cameraData) {
  return self->maximumCenterLatitudeAtZoom(*cameraData);
}

//  double QGeoMap::minimumCenterLatitudeAtZoom(const QGeoCameraData
//      &cameraData) const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_map_minimum_center_latitude_at_zoom(
    const QGeoMap *self,
    const QGeoCameraData *cameraData) {
  return self->minimumCenterLatitudeAtZoom(*cameraData);
}

//  double QGeoMap::mapWidth() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_map_map_width(const QGeoMap *self) {
  return self->mapWidth();
}

//  double QGeoMap::mapHeight() const
extern "C" Q_DECL_EXPORT
double ritual_cute_geo_map_map_height(const QGeoMap *self) {
  return self->mapHeight();
}

//  void QGeoMap::prefetchData()
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_prefetch_data(QGeoMap *self) {
  self->prefetchData();
}

//  void QGeoMap::clearData()
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_clear_data(QGeoMap *self) {
  self->clearData();
}

//  QGeoMap::ItemTypes QGeoMap::supportedMapItemTypes() const
extern "C" Q_DECL_EXPORT
int ritual_cute_geo_map_supported_map_item_types(const QGeoMap *self) {
  return static_cast<int>(self->supportedMapItemTypes());
}

//  QString QGeoMap::copyrightsStyleSheet() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_geo_map_copyrights_style_sheet(const QGeoMap *self) {
  return new QString(self->copyrightsStyleSheet());
}

//  void QGeoMap::setAcceptedGestures(bool pan, bool flick, bool pinch, bool
//      rotate, bool tilt)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_set_accepted_gestures(
    QGeoMap *self,
    bool pan,
    bool flick,
    bool pinch,
    bool rotate,
    bool tilt) {
  self->setAcceptedGestures(pan, flick, pinch, rotate, tilt);
}

//  bool QGeoMap::handleEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_map_handle_event(QGeoMap *self, QEvent *event) {
  return self->handleEvent(event);
}

//  bool QGeoMap::setBearing(qreal bearing, const QGeoCoordinate &coordinate)
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_map_set_bearing(
    QGeoMap *self,
    qreal bearing,
    const QGeoCoordinate *coordinate) {
  return self->setBearing(bearing, *coordinate);
}

//  QGeoShape QGeoMap::visibleRegion() const
extern "C" Q_DECL_EXPORT
QGeoShape *ritual_cute_geo_map_visible_region(const QGeoMap *self) {
  return new QGeoShape(self->visibleRegion());
}

//  bool QGeoMap::anchorCoordinateToPoint(const QGeoCoordinate &coordinate,
//      const QPointF &anchorPoint)
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_map_anchor_coordinate_to_point(
    QGeoMap *self,
    const QGeoCoordinate *coordinate,
    const QPointF *anchorPoint) {
  return self->anchorCoordinateToPoint(*coordinate, *anchorPoint);
}

//  bool QGeoMap::fitViewportToGeoRectangle(const QGeoRectangle &rectangle,
//      const QMargins &borders)
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_map_fit_viewport_to_geo_rectangle(
    QGeoMap *self,
    const QGeoRectangle *rectangle,
    const QMargins *borders) {
  return self->fitViewportToGeoRectangle(*rectangle, *borders);
}

//  void QGeoMap::setCopyrightVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_set_copyright_visible(QGeoMap *self, bool visible) {
  self->setCopyrightVisible(visible);
}

//  void QGeoMap::setItemToWindowTransform(const QTransform
//      &itemToWindowTransform)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_set_item_to_window_transform(
    QGeoMap *self,
    const QTransform *itemToWindowTransform) {
  self->setItemToWindowTransform(*itemToWindowTransform);
}

//  void QGeoMap::setVisibleArea(const QRectF &visibleArea)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_set_visible_area(
    QGeoMap *self,
    const QRectF *visibleArea) {
  self->setVisibleArea(*visibleArea);
}

//  QRectF QGeoMap::visibleArea() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_cute_geo_map_visible_area(const QGeoMap *self) {
  return new QRectF(self->visibleArea());
}

//  void QGeoMap::cameraDataChanged(const QGeoCameraData &cameraData)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_camera_data_changed(
    QGeoMap *self,
    const QGeoCameraData *cameraData) {
  self->cameraDataChanged(*cameraData);
}

//  void QGeoMap::sgNodeChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_sg_node_changed(QGeoMap *self) {
  self->sgNodeChanged();
}

//  void QGeoMap::activeMapTypeChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_active_map_type_changed(QGeoMap *self) {
  self->activeMapTypeChanged();
}

//  void QGeoMap::cameraCapabilitiesChanged(const QGeoCameraCapabilities
//      &oldCameraCapabilities)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_camera_capabilities_changed(
    QGeoMap *self,
    const QGeoCameraCapabilities *oldCameraCapabilities) {
  self->cameraCapabilitiesChanged(*oldCameraCapabilities);
}

//  void QGeoMap::copyrightsImageChanged(const QImage &copyrightsImage)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_copyrights_image_changed(
    QGeoMap *self,
    const QImage *copyrightsImage) {
  self->copyrightsImageChanged(*copyrightsImage);
}

//  void QGeoMap::copyrightsChanged(const QString &copyrightsHtml)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_copyrights_changed(
    QGeoMap *self,
    const QString *copyrightsHtml) {
  self->copyrightsChanged(*copyrightsHtml);
}

//  void QGeoMap::copyrightsStyleSheetChanged(const QString &styleSheet)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_copyrights_style_sheet_changed(
    QGeoMap *self,
    const QString *styleSheet) {
  self->copyrightsStyleSheetChanged(*styleSheet);
}

//  void QGeoMap::visibleAreaChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_visible_area_changed(QGeoMap *self) {
  self->visibleAreaChanged();
}

//  const QGeoProjection &QGeoMap::geoProjection() const
//  Gives the address: the projection is the map's own and goes with it.
extern "C" Q_DECL_EXPORT
const QGeoProjection *ritual_cute_geo_map_geo_projection(
    const QGeoMap *self) {
  return &self->geoProjection();
}
