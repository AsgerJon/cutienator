//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeoprojection_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeoprojection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qdoublevector3d_p.h>
#include <QtLocation/private/qgeocameradata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qdoublevector2d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeocoordinate.h>
#include <QtCore/qpoint.h>
#include <QtPositioning/qgeoshape.h>
#include <QtPositioning/qgeorectangle.h>
#include <QtCore/qmargins.h>
#include <QtGui/qtransform.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QPair>
#include <QtPositioning/QGeoCoordinate>
#include <QtPositioning/QGeoRectangle>
#include <QtCore/QMargins>

//  A QGeoProjectionWebMercator that Python can take functions over in. Every QGeoProjectionWebMercator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef double (*CuteQGeoProjectionWebMercatorCall0)(const void *, int *);
typedef const QMatrix4x4 * (*CuteQGeoProjectionWebMercatorCall1)(const void *, int *);
typedef const QMatrix4x4 * (*CuteQGeoProjectionWebMercatorCall2)(const void *, int *);
typedef const QMatrix4x4 * (*CuteQGeoProjectionWebMercatorCall3)(const void *, int *);
typedef const QDoubleVector3D * (*CuteQGeoProjectionWebMercatorCall4)(const void *, int *);
typedef double (*CuteQGeoProjectionWebMercatorCall5)(const void *, const QGeoCameraData *, int *);
typedef double (*CuteQGeoProjectionWebMercatorCall6)(const void *, const QGeoCameraData *, int *);
typedef void (*CuteQGeoProjectionWebMercatorCall7)(const void *, const QRectF *, int *);
typedef void (*CuteQGeoProjectionWebMercatorCall8)(const void *, const QSize *, int *);
typedef void (*CuteQGeoProjectionWebMercatorCall9)(const void *, const QGeoCameraData *, bool, int *);
typedef const QGeoCameraData * (*CuteQGeoProjectionWebMercatorCall10)(const void *, int *);
typedef const QGeoCoordinate * (*CuteQGeoProjectionWebMercatorCall11)(const void *, const QDoubleVector2D *, bool, int *);
typedef const QDoubleVector2D * (*CuteQGeoProjectionWebMercatorCall12)(const void *, const QGeoCoordinate *, bool, int *);
typedef int (*CuteQGeoProjectionWebMercatorCall13)(const void *, int *);
typedef int (*CuteQGeoProjectionWebMercatorCall14)(const void *, int *);
typedef int (*CuteQGeoProjectionWebMercatorCall15)(const void *, int *);
typedef const QGeoCoordinate * (*CuteQGeoProjectionWebMercatorCall16)(const void *, const QGeoCoordinate *, const QPointF *, int *);
typedef bool (*CuteQGeoProjectionWebMercatorCall17)(const void *, qreal, const QGeoCoordinate *, int *);
typedef const QGeoShape * (*CuteQGeoProjectionWebMercatorCall18)(const void *, int *);
typedef const QTransform * (*CuteQGeoProjectionWebMercatorCall19)(const void *, int *);
class CuteQGeoProjectionWebMercator : public QGeoProjectionWebMercator {
public:
  using QGeoProjectionWebMercator::QGeoProjectionWebMercator;
  void *taken[20] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK14QGeoProjection11minimumZoomEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection24projectionTransformationEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection33projectionTransformation_centeredEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection12qsgTransformEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection14centerMercatorEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection27maximumCenterLatitudeAtZoomERK14QGeoCameraData")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection27minimumCenterLatitudeAtZoomERK14QGeoCameraData")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QGeoProjection14setVisibleAreaERK6QRectF")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QGeoProjection15setViewportSizeERK5QSize")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QGeoProjection13setCameraDataERK14QGeoCameraDatab")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection10cameraDataEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection24itemPositionToCoordinateERK15QDoubleVector2Db")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection24coordinateToItemPositionERK14QGeoCoordinateb")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection15projectionGroupEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection5datumEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection14projectionTypeEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection23anchorCoordinateToPointERK14QGeoCoordinateRK7QPointF")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QGeoProjection10setBearingEdRK14QGeoCoordinate")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection13visibleRegionEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QGeoProjection21itemToWindowTransformEv")) {
      taken[19] = call;
      return true;
    }
    return false;
  }

  //  double QGeoProjectionWebMercator::minimumZoom() const
  double minimumZoom() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall0 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall0>(taken[0]);
      double given = call(this, &handled);
      if (handled) return given;
    }
    return QGeoProjectionWebMercator::minimumZoom();
  }

  //  QMatrix4x4 QGeoProjectionWebMercator::projectionTransformation()
  //      const
  QMatrix4x4 projectionTransformation() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall1 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall1>(taken[1]);
      const QMatrix4x4 * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGeoProjectionWebMercator::projectionTransformation();
  }

  //  QMatrix4x4
  //      QGeoProjectionWebMercator::projectionTransformation_centered()
  //      const
  QMatrix4x4 projectionTransformation_centered() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall2 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall2>(taken[2]);
      const QMatrix4x4 * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGeoProjectionWebMercator::projectionTransformation_centered();
  }

  //  const QMatrix4x4 &QGeoProjectionWebMercator::qsgTransform() const
  const QMatrix4x4 &qsgTransform() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall3 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall3>(taken[3]);
      const QMatrix4x4 * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGeoProjectionWebMercator::qsgTransform();
  }

  //  QDoubleVector3D QGeoProjectionWebMercator::centerMercator() const
  QDoubleVector3D centerMercator() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall4 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall4>(taken[4]);
      const QDoubleVector3D * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGeoProjectionWebMercator::centerMercator();
  }

  //  double QGeoProjectionWebMercator::maximumCenterLatitudeAtZoom(const
  //      QGeoCameraData &cameraData) const
  double maximumCenterLatitudeAtZoom(
      const QGeoCameraData &cameraData) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall5 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall5>(taken[5]);
      double given = call(this, &cameraData, &handled);
      if (handled) return given;
    }
    return QGeoProjectionWebMercator::maximumCenterLatitudeAtZoom(cameraData);
  }

  //  double QGeoProjectionWebMercator::minimumCenterLatitudeAtZoom(const
  //      QGeoCameraData &cameraData) const
  double minimumCenterLatitudeAtZoom(
      const QGeoCameraData &cameraData) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall6 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall6>(taken[6]);
      double given = call(this, &cameraData, &handled);
      if (handled) return given;
    }
    return QGeoProjectionWebMercator::minimumCenterLatitudeAtZoom(cameraData);
  }

  //  void QGeoProjectionWebMercator::setVisibleArea(const QRectF
  //      &visibleArea)
  void setVisibleArea(const QRectF &visibleArea) override {
    if (taken[7]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall7 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall7>(taken[7]);
      call(this, &visibleArea, &handled);
      if (handled) return;
    }
    QGeoProjectionWebMercator::setVisibleArea(visibleArea);
  }

  //  void QGeoProjectionWebMercator::setViewportSize(const QSize &size)
  void setViewportSize(const QSize &size) override {
    if (taken[8]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall8 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall8>(taken[8]);
      call(this, &size, &handled);
      if (handled) return;
    }
    QGeoProjectionWebMercator::setViewportSize(size);
  }

  //  void QGeoProjectionWebMercator::setCameraData(const QGeoCameraData
  //      &cameraData, bool force)
  void setCameraData(const QGeoCameraData &cameraData, bool force) override {
    if (taken[9]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall9 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall9>(taken[9]);
      call(this, &cameraData, force, &handled);
      if (handled) return;
    }
    QGeoProjectionWebMercator::setCameraData(cameraData, force);
  }

  //  QGeoCameraData QGeoProjectionWebMercator::cameraData() const
  QGeoCameraData cameraData() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall10 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall10>(taken[10]);
      const QGeoCameraData * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGeoProjectionWebMercator::cameraData();
  }

  //  QGeoCoordinate
  //      QGeoProjectionWebMercator::itemPositionToCoordinate(const
  //      QDoubleVector2D &pos, bool clipToViewport) const
  QGeoCoordinate itemPositionToCoordinate(
      const QDoubleVector2D &pos,
      bool clipToViewport) const override {
    if (taken[11]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall11 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall11>(taken[11]);
      const QGeoCoordinate * given = call(this, &pos, clipToViewport, &handled);
      if (handled && given) return *given;
    }
    return QGeoProjectionWebMercator::itemPositionToCoordinate(pos, clipToViewport);
  }

  //  QDoubleVector2D
  //      QGeoProjectionWebMercator::coordinateToItemPosition(const
  //      QGeoCoordinate &coordinate, bool clipToViewport) const
  QDoubleVector2D coordinateToItemPosition(
      const QGeoCoordinate &coordinate,
      bool clipToViewport) const override {
    if (taken[12]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall12 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall12>(taken[12]);
      const QDoubleVector2D * given = call(this, &coordinate, clipToViewport, &handled);
      if (handled && given) return *given;
    }
    return QGeoProjectionWebMercator::coordinateToItemPosition(coordinate, clipToViewport);
  }

  //  QGeoProjection::ProjectionGroup
  //      QGeoProjectionWebMercator::projectionGroup() const
  QGeoProjection::ProjectionGroup projectionGroup() const override {
    if (taken[13]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall13 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall13>(taken[13]);
      int given = call(this, &handled);
      if (handled) return static_cast<QGeoProjection::ProjectionGroup>(given);
    }
    return QGeoProjectionWebMercator::projectionGroup();
  }

  //  QGeoProjection::Datum QGeoProjectionWebMercator::datum() const
  QGeoProjection::Datum datum() const override {
    if (taken[14]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall14 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall14>(taken[14]);
      int given = call(this, &handled);
      if (handled) return static_cast<QGeoProjection::Datum>(given);
    }
    return QGeoProjectionWebMercator::datum();
  }

  //  QGeoProjection::ProjectionType
  //      QGeoProjectionWebMercator::projectionType() const
  QGeoProjection::ProjectionType projectionType() const override {
    if (taken[15]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall15 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall15>(taken[15]);
      int given = call(this, &handled);
      if (handled) return static_cast<QGeoProjection::ProjectionType>(given);
    }
    return QGeoProjectionWebMercator::projectionType();
  }

  //  QGeoCoordinate
  //      QGeoProjectionWebMercator::anchorCoordinateToPoint(const
  //      QGeoCoordinate &coordinate, const QPointF &anchorPoint) const
  QGeoCoordinate anchorCoordinateToPoint(
      const QGeoCoordinate &coordinate,
      const QPointF &anchorPoint) const override {
    if (taken[16]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall16 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall16>(taken[16]);
      const QGeoCoordinate * given = call(this, &coordinate, &anchorPoint, &handled);
      if (handled && given) return *given;
    }
    return QGeoProjectionWebMercator::anchorCoordinateToPoint(coordinate, anchorPoint);
  }

  //  bool QGeoProjectionWebMercator::setBearing(qreal bearing, const
  //      QGeoCoordinate &coordinate)
  bool setBearing(qreal bearing, const QGeoCoordinate &coordinate) override {
    if (taken[17]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall17 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall17>(taken[17]);
      bool given = call(this, bearing, &coordinate, &handled);
      if (handled) return given;
    }
    return QGeoProjectionWebMercator::setBearing(bearing, coordinate);
  }

  //  QGeoShape QGeoProjectionWebMercator::visibleRegion() const
  QGeoShape visibleRegion() const override {
    if (taken[18]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall18 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall18>(taken[18]);
      const QGeoShape * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGeoProjectionWebMercator::visibleRegion();
  }

  //  QTransform QGeoProjection::itemToWindowTransform() const
  QTransform itemToWindowTransform() const override {
    if (taken[19]) {
      int handled = 0;
      CuteQGeoProjectionWebMercatorCall19 call = reinterpret_cast<CuteQGeoProjectionWebMercatorCall19>(taken[19]);
      const QTransform * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGeoProjection::itemToWindowTransform();
  }
};

//  QGeoProjectionWebMercator::QGeoProjectionWebMercator()
extern "C" Q_DECL_EXPORT
QGeoProjectionWebMercator *ritual_ZN25QGeoProjectionWebMercatorC1Ev() {
  return new CuteQGeoProjectionWebMercator();
}

//  QGeoProjectionWebMercator::~QGeoProjectionWebMercator()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGeoProjectionWebMercatorD1Ev(
    QGeoProjectionWebMercator *self) {
  delete self;
}

//  double QGeoProjectionWebMercator::minimumZoom() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK25QGeoProjectionWebMercator11minimumZoomEv(
    const QGeoProjectionWebMercator *self) {
  return self->minimumZoom();
}

//  QMatrix4x4 QGeoProjectionWebMercator::projectionTransformation() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK25QGeoProjectionWebMercator24projectionTransformationEv(
    const QGeoProjectionWebMercator *self) {
  return new QMatrix4x4(self->projectionTransformation());
}

//  QMatrix4x4 QGeoProjectionWebMercator::projectionTransformation_centered()
//      const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK25QGeoProjectionWebMercator33projectionTransformation_centeredEv(
    const QGeoProjectionWebMercator *self) {
  return new QMatrix4x4(self->projectionTransformation_centered());
}

//  const QMatrix4x4 &QGeoProjectionWebMercator::qsgTransform() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK25QGeoProjectionWebMercator12qsgTransformEv(
    const QGeoProjectionWebMercator *self) {
  return new QMatrix4x4(self->qsgTransform());
}

//  QDoubleVector3D QGeoProjectionWebMercator::centerMercator() const
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_ZNK25QGeoProjectionWebMercator14centerMercatorEv(
    const QGeoProjectionWebMercator *self) {
  return new QDoubleVector3D(self->centerMercator());
}

//  double QGeoProjectionWebMercator::maximumCenterLatitudeAtZoom(const
//      QGeoCameraData &cameraData) const
extern "C" Q_DECL_EXPORT
double ritual_ZNK25QGeoProjectionWebMercator27maximumCenterLatitudeAtZoomERK14QGeoCameraData(
    const QGeoProjectionWebMercator *self,
    const QGeoCameraData *cameraData) {
  return self->maximumCenterLatitudeAtZoom(*cameraData);
}

//  double QGeoProjectionWebMercator::minimumCenterLatitudeAtZoom(const
//      QGeoCameraData &cameraData) const
extern "C" Q_DECL_EXPORT
double ritual_ZNK25QGeoProjectionWebMercator27minimumCenterLatitudeAtZoomERK14QGeoCameraData(
    const QGeoProjectionWebMercator *self,
    const QGeoCameraData *cameraData) {
  return self->minimumCenterLatitudeAtZoom(*cameraData);
}

//  void QGeoProjectionWebMercator::setVisibleArea(const QRectF &visibleArea)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGeoProjectionWebMercator14setVisibleAreaERK6QRectF(
    QGeoProjectionWebMercator *self,
    const QRectF *visibleArea) {
  self->setVisibleArea(*visibleArea);
}

//  void QGeoProjectionWebMercator::setViewportSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGeoProjectionWebMercator15setViewportSizeERK5QSize(
    QGeoProjectionWebMercator *self,
    const QSize *size) {
  self->setViewportSize(*size);
}

//  void QGeoProjectionWebMercator::setCameraData(const QGeoCameraData
//      &cameraData, bool force)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGeoProjectionWebMercator13setCameraDataERK14QGeoCameraDatab(
    QGeoProjectionWebMercator *self,
    const QGeoCameraData *cameraData,
    bool force) {
  self->setCameraData(*cameraData, force);
}

//  QGeoCameraData QGeoProjectionWebMercator::cameraData() const
extern "C" Q_DECL_EXPORT
QGeoCameraData *ritual_ZNK25QGeoProjectionWebMercator10cameraDataEv(
    const QGeoProjectionWebMercator *self) {
  return new QGeoCameraData(self->cameraData());
}

//  QGeoCoordinate QGeoProjectionWebMercator::itemPositionToCoordinate(const
//      QDoubleVector2D &pos, bool clipToViewport) const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK25QGeoProjectionWebMercator24itemPositionToCoordinateERK15QDoubleVector2Db(
    const QGeoProjectionWebMercator *self,
    const QDoubleVector2D *pos,
    bool clipToViewport) {
  return new QGeoCoordinate(
      self->itemPositionToCoordinate(
          *pos,
          clipToViewport));
}

//  QDoubleVector2D QGeoProjectionWebMercator::coordinateToItemPosition(const
//      QGeoCoordinate &coordinate, bool clipToViewport) const
extern "C" Q_DECL_EXPORT
QDoubleVector2D *ritual_ZNK25QGeoProjectionWebMercator24coordinateToItemPositionERK14QGeoCoordinateb(
    const QGeoProjectionWebMercator *self,
    const QGeoCoordinate *coordinate,
    bool clipToViewport) {
  return new QDoubleVector2D(
      self->coordinateToItemPosition(
          *coordinate,
          clipToViewport));
}

//  QGeoProjection::ProjectionGroup
//      QGeoProjectionWebMercator::projectionGroup() const
extern "C" Q_DECL_EXPORT
QGeoProjection::ProjectionGroup ritual_ZNK25QGeoProjectionWebMercator15projectionGroupEv(
    const QGeoProjectionWebMercator *self) {
  return self->projectionGroup();
}

//  QGeoProjection::Datum QGeoProjectionWebMercator::datum() const
extern "C" Q_DECL_EXPORT
QGeoProjection::Datum ritual_ZNK25QGeoProjectionWebMercator5datumEv(
    const QGeoProjectionWebMercator *self) {
  return self->datum();
}

//  QGeoProjection::ProjectionType
//      QGeoProjectionWebMercator::projectionType() const
extern "C" Q_DECL_EXPORT
QGeoProjection::ProjectionType ritual_ZNK25QGeoProjectionWebMercator14projectionTypeEv(
    const QGeoProjectionWebMercator *self) {
  return self->projectionType();
}

//  QGeoCoordinate QGeoProjectionWebMercator::anchorCoordinateToPoint(const
//      QGeoCoordinate &coordinate, const QPointF &anchorPoint) const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK25QGeoProjectionWebMercator23anchorCoordinateToPointERK14QGeoCoordinateRK7QPointF(
    const QGeoProjectionWebMercator *self,
    const QGeoCoordinate *coordinate,
    const QPointF *anchorPoint) {
  return new QGeoCoordinate(
      self->anchorCoordinateToPoint(
          *coordinate,
          *anchorPoint));
}

//  bool QGeoProjectionWebMercator::setBearing(qreal bearing, const
//      QGeoCoordinate &coordinate)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QGeoProjectionWebMercator10setBearingEdRK14QGeoCoordinate(
    QGeoProjectionWebMercator *self,
    qreal bearing,
    const QGeoCoordinate *coordinate) {
  return self->setBearing(bearing, *coordinate);
}

//  QGeoShape QGeoProjectionWebMercator::visibleRegion() const
extern "C" Q_DECL_EXPORT
QGeoShape *ritual_ZNK25QGeoProjectionWebMercator13visibleRegionEv(
    const QGeoProjectionWebMercator *self) {
  return new QGeoShape(self->visibleRegion());
}

//  double QGeoProjectionWebMercator::mapWidth() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK25QGeoProjectionWebMercator8mapWidthEv(
    const QGeoProjectionWebMercator *self) {
  return self->mapWidth();
}

//  double QGeoProjectionWebMercator::mapHeight() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK25QGeoProjectionWebMercator9mapHeightEv(
    const QGeoProjectionWebMercator *self) {
  return self->mapHeight();
}

//  QDoubleVector2D QGeoProjectionWebMercator::geoToMapProjection(const
//      QGeoCoordinate &coordinate) const
extern "C" Q_DECL_EXPORT
QDoubleVector2D *ritual_ZNK25QGeoProjectionWebMercator18geoToMapProjectionERK14QGeoCoordinate(
    const QGeoProjectionWebMercator *self,
    const QGeoCoordinate *coordinate) {
  return new QDoubleVector2D(self->geoToMapProjection(*coordinate));
}

//  QGeoCoordinate QGeoProjectionWebMercator::mapProjectionToGeo(const
//      QDoubleVector2D &projection) const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK25QGeoProjectionWebMercator18mapProjectionToGeoERK15QDoubleVector2D(
    const QGeoProjectionWebMercator *self,
    const QDoubleVector2D *projection) {
  return new QGeoCoordinate(self->mapProjectionToGeo(*projection));
}

//  int QGeoProjectionWebMercator::projectionWrapFactor(const QDoubleVector2D
//      &projection) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QGeoProjectionWebMercator20projectionWrapFactorERK15QDoubleVector2D(
    const QGeoProjectionWebMercator *self,
    const QDoubleVector2D *projection) {
  return self->projectionWrapFactor(*projection);
}

//  QDoubleVector2D QGeoProjectionWebMercator::wrapMapProjection(const
//      QDoubleVector2D &projection) const
extern "C" Q_DECL_EXPORT
QDoubleVector2D *ritual_ZNK25QGeoProjectionWebMercator17wrapMapProjectionERK15QDoubleVector2D(
    const QGeoProjectionWebMercator *self,
    const QDoubleVector2D *projection) {
  return new QDoubleVector2D(self->wrapMapProjection(*projection));
}

//  QDoubleVector2D QGeoProjectionWebMercator::unwrapMapProjection(const
//      QDoubleVector2D &wrappedProjection) const
extern "C" Q_DECL_EXPORT
QDoubleVector2D *ritual_ZNK25QGeoProjectionWebMercator19unwrapMapProjectionERK15QDoubleVector2D(
    const QGeoProjectionWebMercator *self,
    const QDoubleVector2D *wrappedProjection) {
  return new QDoubleVector2D(self->unwrapMapProjection(*wrappedProjection));
}

//  QDoubleVector2D
//      QGeoProjectionWebMercator::wrappedMapProjectionToItemPosition(const
//      QDoubleVector2D &wrappedProjection) const
extern "C" Q_DECL_EXPORT
QDoubleVector2D *ritual_ZNK25QGeoProjectionWebMercator34wrappedMapProjectionToItemPositionERK15QDoubleVector2D(
    const QGeoProjectionWebMercator *self,
    const QDoubleVector2D *wrappedProjection) {
  return new QDoubleVector2D(
      self->wrappedMapProjectionToItemPosition(
          *wrappedProjection));
}

//  QDoubleVector2D
//      QGeoProjectionWebMercator::itemPositionToWrappedMapProjection(const
//      QDoubleVector2D &itemPosition) const
extern "C" Q_DECL_EXPORT
QDoubleVector2D *ritual_ZNK25QGeoProjectionWebMercator34itemPositionToWrappedMapProjectionERK15QDoubleVector2D(
    const QGeoProjectionWebMercator *self,
    const QDoubleVector2D *itemPosition) {
  return new QDoubleVector2D(
      self->itemPositionToWrappedMapProjection(
          *itemPosition));
}

//  QDoubleVector2D
//      QGeoProjectionWebMercator::geoToWrappedMapProjection(const
//      QGeoCoordinate &coordinate) const
extern "C" Q_DECL_EXPORT
QDoubleVector2D *ritual_ZNK25QGeoProjectionWebMercator25geoToWrappedMapProjectionERK14QGeoCoordinate(
    const QGeoProjectionWebMercator *self,
    const QGeoCoordinate *coordinate) {
  return new QDoubleVector2D(self->geoToWrappedMapProjection(*coordinate));
}

//  QGeoCoordinate QGeoProjectionWebMercator::wrappedMapProjectionToGeo(const
//      QDoubleVector2D &wrappedProjection) const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK25QGeoProjectionWebMercator25wrappedMapProjectionToGeoERK15QDoubleVector2D(
    const QGeoProjectionWebMercator *self,
    const QDoubleVector2D *wrappedProjection) {
  return new QGeoCoordinate(
      self->wrappedMapProjectionToGeo(
          *wrappedProjection));
}

//  QMatrix4x4 QGeoProjectionWebMercator::quickItemTransformation(const
//      QGeoCoordinate &coordinate, const QPointF &anchorPoint, qreal
//      zoomLevel) const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK25QGeoProjectionWebMercator23quickItemTransformationERK14QGeoCoordinateRK7QPointFd(
    const QGeoProjectionWebMercator *self,
    const QGeoCoordinate *coordinate,
    const QPointF *anchorPoint,
    qreal zoomLevel) {
  return new QMatrix4x4(
      self->quickItemTransformation(
          *coordinate,
          *anchorPoint,
          zoomLevel));
}

//  bool QGeoProjectionWebMercator::isProjectable(const QDoubleVector2D
//      &wrappedProjection) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QGeoProjectionWebMercator13isProjectableERK15QDoubleVector2D(
    const QGeoProjectionWebMercator *self,
    const QDoubleVector2D *wrappedProjection) {
  return self->isProjectable(*wrappedProjection);
}

//  QList<QDoubleVector2D> QGeoProjectionWebMercator::visibleGeometry() const
extern "C" Q_DECL_EXPORT
QList<QDoubleVector2D> *ritual_ZNK25QGeoProjectionWebMercator15visibleGeometryEv(
    const QGeoProjectionWebMercator *self) {
  return new QList<QDoubleVector2D>(self->visibleGeometry());
}

//  QList<QDoubleVector2D>
//      QGeoProjectionWebMercator::visibleGeometryExpanded() const
extern "C" Q_DECL_EXPORT
QList<QDoubleVector2D> *ritual_ZNK25QGeoProjectionWebMercator23visibleGeometryExpandedEv(
    const QGeoProjectionWebMercator *self) {
  return new QList<QDoubleVector2D>(self->visibleGeometryExpanded());
}

//  QList<QDoubleVector2D> QGeoProjectionWebMercator::projectableGeometry()
//      const
extern "C" Q_DECL_EXPORT
QList<QDoubleVector2D> *ritual_ZNK25QGeoProjectionWebMercator19projectableGeometryEv(
    const QGeoProjectionWebMercator *self) {
  return new QList<QDoubleVector2D>(self->projectableGeometry());
}

//  QPair<QGeoCoordinate, qreal>
//      QGeoProjectionWebMercator::fitViewportToGeoRectangle(const
//      QGeoRectangle &rectangle, const QMargins &margins) const
extern "C" Q_DECL_EXPORT
QPair<QGeoCoordinate, qreal> *ritual_ZNK25QGeoProjectionWebMercator25fitViewportToGeoRectangleERK13QGeoRectangleRK8QMargins(
    const QGeoProjectionWebMercator *self,
    const QGeoRectangle *rectangle,
    const QMargins *margins) {
  return new QPair<QGeoCoordinate, qreal>(
      self->fitViewportToGeoRectangle(
          *rectangle,
          *margins));
}

//  void QGeoProjectionWebMercator::setupCamera()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGeoProjectionWebMercator11setupCameraEv(
    QGeoProjectionWebMercator *self) {
  self->setupCamera();
}

//  void QGeoProjectionWebMercator::updateVisibleRegion()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QGeoProjectionWebMercator19updateVisibleRegionEv(
    QGeoProjectionWebMercator *self) {
  self->updateVisibleRegion();
}

//  a Python function taken by a CuteQGeoProjectionWebMercator, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoProjectionWebMercator(
    QGeoProjectionWebMercator *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoProjectionWebMercator *>(self)->take(key, call);
}

//  double QGeoProjectionWebMercator::minimumZoom() const
extern "C" Q_DECL_EXPORT
double ritual_own_ZNK25QGeoProjectionWebMercator11minimumZoomEv(
    const QGeoProjectionWebMercator *self) {
  return self->QGeoProjectionWebMercator::minimumZoom();
}

//  QMatrix4x4 QGeoProjectionWebMercator::projectionTransformation() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_own_ZNK25QGeoProjectionWebMercator24projectionTransformationEv(
    const QGeoProjectionWebMercator *self) {
  return new QMatrix4x4(
      self->QGeoProjectionWebMercator::projectionTransformation());
}

//  QMatrix4x4 QGeoProjectionWebMercator::projectionTransformation_centered()
//      const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_own_ZNK25QGeoProjectionWebMercator33projectionTransformation_centeredEv(
    const QGeoProjectionWebMercator *self) {
  return new QMatrix4x4(
      self->QGeoProjectionWebMercator::projectionTransformation_centered());
}

//  const QMatrix4x4 &QGeoProjectionWebMercator::qsgTransform() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_own_ZNK25QGeoProjectionWebMercator12qsgTransformEv(
    const QGeoProjectionWebMercator *self) {
  return new QMatrix4x4(self->QGeoProjectionWebMercator::qsgTransform());
}

//  QDoubleVector3D QGeoProjectionWebMercator::centerMercator() const
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_own_ZNK25QGeoProjectionWebMercator14centerMercatorEv(
    const QGeoProjectionWebMercator *self) {
  return new QDoubleVector3D(
      self->QGeoProjectionWebMercator::centerMercator());
}

//  double QGeoProjectionWebMercator::maximumCenterLatitudeAtZoom(const
//      QGeoCameraData &cameraData) const
extern "C" Q_DECL_EXPORT
double ritual_own_ZNK25QGeoProjectionWebMercator27maximumCenterLatitudeAtZoomERK14QGeoCameraData(
    const QGeoProjectionWebMercator *self,
    const QGeoCameraData *cameraData) {
  return self->QGeoProjectionWebMercator::maximumCenterLatitudeAtZoom(
      *cameraData);
}

//  double QGeoProjectionWebMercator::minimumCenterLatitudeAtZoom(const
//      QGeoCameraData &cameraData) const
extern "C" Q_DECL_EXPORT
double ritual_own_ZNK25QGeoProjectionWebMercator27minimumCenterLatitudeAtZoomERK14QGeoCameraData(
    const QGeoProjectionWebMercator *self,
    const QGeoCameraData *cameraData) {
  return self->QGeoProjectionWebMercator::minimumCenterLatitudeAtZoom(
      *cameraData);
}

//  void QGeoProjectionWebMercator::setVisibleArea(const QRectF &visibleArea)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QGeoProjectionWebMercator14setVisibleAreaERK6QRectF(
    QGeoProjectionWebMercator *self,
    const QRectF *visibleArea) {
  self->QGeoProjectionWebMercator::setVisibleArea(*visibleArea);
}

//  void QGeoProjectionWebMercator::setViewportSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QGeoProjectionWebMercator15setViewportSizeERK5QSize(
    QGeoProjectionWebMercator *self,
    const QSize *size) {
  self->QGeoProjectionWebMercator::setViewportSize(*size);
}

//  void QGeoProjectionWebMercator::setCameraData(const QGeoCameraData
//      &cameraData, bool force)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QGeoProjectionWebMercator13setCameraDataERK14QGeoCameraDatab(
    QGeoProjectionWebMercator *self,
    const QGeoCameraData *cameraData,
    bool force) {
  self->QGeoProjectionWebMercator::setCameraData(*cameraData, force);
}

//  QGeoCameraData QGeoProjectionWebMercator::cameraData() const
extern "C" Q_DECL_EXPORT
QGeoCameraData *ritual_own_ZNK25QGeoProjectionWebMercator10cameraDataEv(
    const QGeoProjectionWebMercator *self) {
  return new QGeoCameraData(self->QGeoProjectionWebMercator::cameraData());
}

//  QGeoCoordinate QGeoProjectionWebMercator::itemPositionToCoordinate(const
//      QDoubleVector2D &pos, bool clipToViewport) const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_own_ZNK25QGeoProjectionWebMercator24itemPositionToCoordinateERK15QDoubleVector2Db(
    const QGeoProjectionWebMercator *self,
    const QDoubleVector2D *pos,
    bool clipToViewport) {
  return new QGeoCoordinate(
      self->QGeoProjectionWebMercator::itemPositionToCoordinate(
          *pos,
          clipToViewport));
}

//  QDoubleVector2D QGeoProjectionWebMercator::coordinateToItemPosition(const
//      QGeoCoordinate &coordinate, bool clipToViewport) const
extern "C" Q_DECL_EXPORT
QDoubleVector2D *ritual_own_ZNK25QGeoProjectionWebMercator24coordinateToItemPositionERK14QGeoCoordinateb(
    const QGeoProjectionWebMercator *self,
    const QGeoCoordinate *coordinate,
    bool clipToViewport) {
  return new QDoubleVector2D(
      self->QGeoProjectionWebMercator::coordinateToItemPosition(
          *coordinate,
          clipToViewport));
}

//  QGeoProjection::ProjectionGroup
//      QGeoProjectionWebMercator::projectionGroup() const
extern "C" Q_DECL_EXPORT
QGeoProjection::ProjectionGroup ritual_own_ZNK25QGeoProjectionWebMercator15projectionGroupEv(
    const QGeoProjectionWebMercator *self) {
  return self->QGeoProjectionWebMercator::projectionGroup();
}

//  QGeoProjection::Datum QGeoProjectionWebMercator::datum() const
extern "C" Q_DECL_EXPORT
QGeoProjection::Datum ritual_own_ZNK25QGeoProjectionWebMercator5datumEv(
    const QGeoProjectionWebMercator *self) {
  return self->QGeoProjectionWebMercator::datum();
}

//  QGeoProjection::ProjectionType
//      QGeoProjectionWebMercator::projectionType() const
extern "C" Q_DECL_EXPORT
QGeoProjection::ProjectionType ritual_own_ZNK25QGeoProjectionWebMercator14projectionTypeEv(
    const QGeoProjectionWebMercator *self) {
  return self->QGeoProjectionWebMercator::projectionType();
}

//  QGeoCoordinate QGeoProjectionWebMercator::anchorCoordinateToPoint(const
//      QGeoCoordinate &coordinate, const QPointF &anchorPoint) const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_own_ZNK25QGeoProjectionWebMercator23anchorCoordinateToPointERK14QGeoCoordinateRK7QPointF(
    const QGeoProjectionWebMercator *self,
    const QGeoCoordinate *coordinate,
    const QPointF *anchorPoint) {
  return new QGeoCoordinate(
      self->QGeoProjectionWebMercator::anchorCoordinateToPoint(
          *coordinate,
          *anchorPoint));
}

//  bool QGeoProjectionWebMercator::setBearing(qreal bearing, const
//      QGeoCoordinate &coordinate)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN25QGeoProjectionWebMercator10setBearingEdRK14QGeoCoordinate(
    QGeoProjectionWebMercator *self,
    qreal bearing,
    const QGeoCoordinate *coordinate) {
  return self->QGeoProjectionWebMercator::setBearing(bearing, *coordinate);
}

//  QGeoShape QGeoProjectionWebMercator::visibleRegion() const
extern "C" Q_DECL_EXPORT
QGeoShape *ritual_own_ZNK25QGeoProjectionWebMercator13visibleRegionEv(
    const QGeoProjectionWebMercator *self) {
  return new QGeoShape(self->QGeoProjectionWebMercator::visibleRegion());
}

//  a QPair<QGeoCoordinate, qreal> a ritual of QGeoProjectionWebMercator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoProjectionWebMercator__QPair_QGeoCoordinate_qreal(
    QPair<QGeoCoordinate, qreal> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtPositioning/private/qdoublematrix4x4_p.h>

//  reads the data member QGeoCameraData
//      QGeoProjectionWebMercator::m_cameraData
extern "C" Q_DECL_EXPORT
QGeoCameraData *ritual_get_25QGeoProjectionWebMercator12m_cameraData(
    QGeoProjectionWebMercator *self) {
  return &self->m_cameraData;
}

//  writes the data member QGeoCameraData
//      QGeoProjectionWebMercator::m_cameraData
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator12m_cameraData(
    QGeoProjectionWebMercator *self,
    const QGeoCameraData *value) {
  self->m_cameraData = *value;
}

//  reads the data member double QGeoProjectionWebMercator::m_mapEdgeSize
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator13m_mapEdgeSize(
    QGeoProjectionWebMercator *self) {
  return self->m_mapEdgeSize;
}

//  writes the data member double QGeoProjectionWebMercator::m_mapEdgeSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator13m_mapEdgeSize(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_mapEdgeSize = value;
}

//  reads the data member double QGeoProjectionWebMercator::m_minimumZoom
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator13m_minimumZoom(
    QGeoProjectionWebMercator *self) {
  return self->m_minimumZoom;
}

//  writes the data member double QGeoProjectionWebMercator::m_minimumZoom
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator13m_minimumZoom(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_minimumZoom = value;
}

//  reads the data member double
//      QGeoProjectionWebMercator::m_cameraCenterXMercator
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator23m_cameraCenterXMercator(
    QGeoProjectionWebMercator *self) {
  return self->m_cameraCenterXMercator;
}

//  writes the data member double
//      QGeoProjectionWebMercator::m_cameraCenterXMercator
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator23m_cameraCenterXMercator(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_cameraCenterXMercator = value;
}

//  reads the data member double
//      QGeoProjectionWebMercator::m_cameraCenterYMercator
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator23m_cameraCenterYMercator(
    QGeoProjectionWebMercator *self) {
  return self->m_cameraCenterYMercator;
}

//  writes the data member double
//      QGeoProjectionWebMercator::m_cameraCenterYMercator
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator23m_cameraCenterYMercator(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_cameraCenterYMercator = value;
}

//  reads the data member double QGeoProjectionWebMercator::m_viewportWidth
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator15m_viewportWidth(
    QGeoProjectionWebMercator *self) {
  return self->m_viewportWidth;
}

//  writes the data member double QGeoProjectionWebMercator::m_viewportWidth
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator15m_viewportWidth(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_viewportWidth = value;
}

//  reads the data member double QGeoProjectionWebMercator::m_viewportHeight
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator16m_viewportHeight(
    QGeoProjectionWebMercator *self) {
  return self->m_viewportHeight;
}

//  writes the data member double QGeoProjectionWebMercator::m_viewportHeight
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator16m_viewportHeight(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_viewportHeight = value;
}

//  reads the data member double QGeoProjectionWebMercator::m_1_viewportWidth
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator17m_1_viewportWidth(
    QGeoProjectionWebMercator *self) {
  return self->m_1_viewportWidth;
}

//  writes the data member double
//      QGeoProjectionWebMercator::m_1_viewportWidth
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator17m_1_viewportWidth(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_1_viewportWidth = value;
}

//  reads the data member double
//      QGeoProjectionWebMercator::m_1_viewportHeight
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator18m_1_viewportHeight(
    QGeoProjectionWebMercator *self) {
  return self->m_1_viewportHeight;
}

//  writes the data member double
//      QGeoProjectionWebMercator::m_1_viewportHeight
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator18m_1_viewportHeight(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_1_viewportHeight = value;
}

//  reads the data member QDoubleMatrix4x4
//      QGeoProjectionWebMercator::m_cameraMatrix
extern "C" Q_DECL_EXPORT
QDoubleMatrix4x4 *ritual_get_25QGeoProjectionWebMercator14m_cameraMatrix(
    QGeoProjectionWebMercator *self) {
  return &self->m_cameraMatrix;
}

//  writes the data member QDoubleMatrix4x4
//      QGeoProjectionWebMercator::m_cameraMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator14m_cameraMatrix(
    QGeoProjectionWebMercator *self,
    const QDoubleMatrix4x4 *value) {
  self->m_cameraMatrix = *value;
}

//  reads the data member QDoubleMatrix4x4
//      QGeoProjectionWebMercator::m_cameraMatrix0
extern "C" Q_DECL_EXPORT
QDoubleMatrix4x4 *ritual_get_25QGeoProjectionWebMercator15m_cameraMatrix0(
    QGeoProjectionWebMercator *self) {
  return &self->m_cameraMatrix0;
}

//  writes the data member QDoubleMatrix4x4
//      QGeoProjectionWebMercator::m_cameraMatrix0
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator15m_cameraMatrix0(
    QGeoProjectionWebMercator *self,
    const QDoubleMatrix4x4 *value) {
  self->m_cameraMatrix0 = *value;
}

//  reads the data member QDoubleMatrix4x4
//      QGeoProjectionWebMercator::m_transformation
extern "C" Q_DECL_EXPORT
QDoubleMatrix4x4 *ritual_get_25QGeoProjectionWebMercator16m_transformation(
    QGeoProjectionWebMercator *self) {
  return &self->m_transformation;
}

//  writes the data member QDoubleMatrix4x4
//      QGeoProjectionWebMercator::m_transformation
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator16m_transformation(
    QGeoProjectionWebMercator *self,
    const QDoubleMatrix4x4 *value) {
  self->m_transformation = *value;
}

//  reads the data member QDoubleMatrix4x4
//      QGeoProjectionWebMercator::m_transformation0
extern "C" Q_DECL_EXPORT
QDoubleMatrix4x4 *ritual_get_25QGeoProjectionWebMercator17m_transformation0(
    QGeoProjectionWebMercator *self) {
  return &self->m_transformation0;
}

//  writes the data member QDoubleMatrix4x4
//      QGeoProjectionWebMercator::m_transformation0
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator17m_transformation0(
    QGeoProjectionWebMercator *self,
    const QDoubleMatrix4x4 *value) {
  self->m_transformation0 = *value;
}

//  reads the data member QDoubleMatrix4x4
//      QGeoProjectionWebMercator::m_quickItemTransformation
extern "C" Q_DECL_EXPORT
QDoubleMatrix4x4 *ritual_get_25QGeoProjectionWebMercator25m_quickItemTransformation(
    QGeoProjectionWebMercator *self) {
  return &self->m_quickItemTransformation;
}

//  writes the data member QDoubleMatrix4x4
//      QGeoProjectionWebMercator::m_quickItemTransformation
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator25m_quickItemTransformation(
    QGeoProjectionWebMercator *self,
    const QDoubleMatrix4x4 *value) {
  self->m_quickItemTransformation = *value;
}

//  reads the data member QDoubleVector3D QGeoProjectionWebMercator::m_eye
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator5m_eye(
    QGeoProjectionWebMercator *self) {
  return &self->m_eye;
}

//  writes the data member QDoubleVector3D QGeoProjectionWebMercator::m_eye
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator5m_eye(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_eye = *value;
}

//  reads the data member QDoubleVector3D QGeoProjectionWebMercator::m_up
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator4m_up(
    QGeoProjectionWebMercator *self) {
  return &self->m_up;
}

//  writes the data member QDoubleVector3D QGeoProjectionWebMercator::m_up
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator4m_up(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_up = *value;
}

//  reads the data member QDoubleVector3D QGeoProjectionWebMercator::m_center
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator8m_center(
    QGeoProjectionWebMercator *self) {
  return &self->m_center;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_center
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator8m_center(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_center = *value;
}

//  reads the data member QDoubleVector3D QGeoProjectionWebMercator::m_view
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator6m_view(
    QGeoProjectionWebMercator *self) {
  return &self->m_view;
}

//  writes the data member QDoubleVector3D QGeoProjectionWebMercator::m_view
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator6m_view(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_view = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_viewNormalized
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator16m_viewNormalized(
    QGeoProjectionWebMercator *self) {
  return &self->m_viewNormalized;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_viewNormalized
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator16m_viewNormalized(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_viewNormalized = *value;
}

//  reads the data member QDoubleVector3D QGeoProjectionWebMercator::m_side
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator6m_side(
    QGeoProjectionWebMercator *self) {
  return &self->m_side;
}

//  writes the data member QDoubleVector3D QGeoProjectionWebMercator::m_side
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator6m_side(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_side = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_centerNearPlane
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator17m_centerNearPlane(
    QGeoProjectionWebMercator *self) {
  return &self->m_centerNearPlane;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_centerNearPlane
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator17m_centerNearPlane(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_centerNearPlane = *value;
}

//  reads the data member double
//      QGeoProjectionWebMercator::m_sideLengthPixels
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator18m_sideLengthPixels(
    QGeoProjectionWebMercator *self) {
  return self->m_sideLengthPixels;
}

//  writes the data member double
//      QGeoProjectionWebMercator::m_sideLengthPixels
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator18m_sideLengthPixels(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_sideLengthPixels = value;
}

//  reads the data member double QGeoProjectionWebMercator::m_aperture
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator10m_aperture(
    QGeoProjectionWebMercator *self) {
  return self->m_aperture;
}

//  writes the data member double QGeoProjectionWebMercator::m_aperture
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator10m_aperture(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_aperture = value;
}

//  reads the data member double QGeoProjectionWebMercator::m_nearPlane
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator11m_nearPlane(
    QGeoProjectionWebMercator *self) {
  return self->m_nearPlane;
}

//  writes the data member double QGeoProjectionWebMercator::m_nearPlane
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator11m_nearPlane(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_nearPlane = value;
}

//  reads the data member double QGeoProjectionWebMercator::m_farPlane
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator10m_farPlane(
    QGeoProjectionWebMercator *self) {
  return self->m_farPlane;
}

//  writes the data member double QGeoProjectionWebMercator::m_farPlane
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator10m_farPlane(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_farPlane = value;
}

//  reads the data member double QGeoProjectionWebMercator::m_halfWidth
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator11m_halfWidth(
    QGeoProjectionWebMercator *self) {
  return self->m_halfWidth;
}

//  writes the data member double QGeoProjectionWebMercator::m_halfWidth
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator11m_halfWidth(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_halfWidth = value;
}

//  reads the data member double QGeoProjectionWebMercator::m_halfHeight
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator12m_halfHeight(
    QGeoProjectionWebMercator *self) {
  return self->m_halfHeight;
}

//  writes the data member double QGeoProjectionWebMercator::m_halfHeight
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator12m_halfHeight(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_halfHeight = value;
}

//  reads the data member double
//      QGeoProjectionWebMercator::m_minimumUnprojectableY
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator23m_minimumUnprojectableY(
    QGeoProjectionWebMercator *self) {
  return self->m_minimumUnprojectableY;
}

//  writes the data member double
//      QGeoProjectionWebMercator::m_minimumUnprojectableY
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator23m_minimumUnprojectableY(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_minimumUnprojectableY = value;
}

//  reads the data member double
//      QGeoProjectionWebMercator::m_verticalEstateToSkip
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator22m_verticalEstateToSkip(
    QGeoProjectionWebMercator *self) {
  return self->m_verticalEstateToSkip;
}

//  writes the data member double
//      QGeoProjectionWebMercator::m_verticalEstateToSkip
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator22m_verticalEstateToSkip(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_verticalEstateToSkip = value;
}

//  reads the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_centerMercator
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator16m_centerMercator(
    QGeoProjectionWebMercator *self) {
  return &self->m_centerMercator;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_centerMercator
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator16m_centerMercator(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_centerMercator = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_eyeMercator
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator13m_eyeMercator(
    QGeoProjectionWebMercator *self) {
  return &self->m_eyeMercator;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_eyeMercator
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator13m_eyeMercator(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_eyeMercator = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_eyeMercator0
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator14m_eyeMercator0(
    QGeoProjectionWebMercator *self) {
  return &self->m_eyeMercator0;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_eyeMercator0
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator14m_eyeMercator0(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_eyeMercator0 = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_viewMercator
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator14m_viewMercator(
    QGeoProjectionWebMercator *self) {
  return &self->m_viewMercator;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_viewMercator
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator14m_viewMercator(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_viewMercator = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_upMercator
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator12m_upMercator(
    QGeoProjectionWebMercator *self) {
  return &self->m_upMercator;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_upMercator
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator12m_upMercator(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_upMercator = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_sideMercator
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator14m_sideMercator(
    QGeoProjectionWebMercator *self) {
  return &self->m_sideMercator;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_sideMercator
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator14m_sideMercator(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_sideMercator = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_centerNearPlaneMercator
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_25QGeoProjectionWebMercator25m_centerNearPlaneMercator(
    QGeoProjectionWebMercator *self) {
  return &self->m_centerNearPlaneMercator;
}

//  writes the data member QDoubleVector3D
//      QGeoProjectionWebMercator::m_centerNearPlaneMercator
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator25m_centerNearPlaneMercator(
    QGeoProjectionWebMercator *self,
    const QDoubleVector3D *value) {
  self->m_centerNearPlaneMercator = *value;
}

//  reads the data member double
//      QGeoProjectionWebMercator::m_nearPlaneMercator
extern "C" Q_DECL_EXPORT
double ritual_get_25QGeoProjectionWebMercator19m_nearPlaneMercator(
    QGeoProjectionWebMercator *self) {
  return self->m_nearPlaneMercator;
}

//  writes the data member double
//      QGeoProjectionWebMercator::m_nearPlaneMercator
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator19m_nearPlaneMercator(
    QGeoProjectionWebMercator *self,
    double value) {
  self->m_nearPlaneMercator = value;
}

//  reads the data member Line2D
//      QGeoProjectionWebMercator::m_nearPlaneMapIntersection
extern "C" Q_DECL_EXPORT
QGeoProjectionWebMercator::Line2D *ritual_get_25QGeoProjectionWebMercator26m_nearPlaneMapIntersection(
    QGeoProjectionWebMercator *self) {
  return &self->m_nearPlaneMapIntersection;
}

//  writes the data member Line2D
//      QGeoProjectionWebMercator::m_nearPlaneMapIntersection
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator26m_nearPlaneMapIntersection(
    QGeoProjectionWebMercator *self,
    const QGeoProjectionWebMercator::Line2D *value) {
  self->m_nearPlaneMapIntersection = *value;
}

//  reads the data member QList<QDoubleVector2D>
//      QGeoProjectionWebMercator::m_visibleRegion
extern "C" Q_DECL_EXPORT
QList<QDoubleVector2D> *ritual_get_25QGeoProjectionWebMercator15m_visibleRegion(
    QGeoProjectionWebMercator *self) {
  return &self->m_visibleRegion;
}

//  writes the data member QList<QDoubleVector2D>
//      QGeoProjectionWebMercator::m_visibleRegion
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator15m_visibleRegion(
    QGeoProjectionWebMercator *self,
    const QList<QDoubleVector2D> *value) {
  self->m_visibleRegion = *value;
}

//  reads the data member QList<QDoubleVector2D>
//      QGeoProjectionWebMercator::m_visibleRegionExpanded
extern "C" Q_DECL_EXPORT
QList<QDoubleVector2D> *ritual_get_25QGeoProjectionWebMercator23m_visibleRegionExpanded(
    QGeoProjectionWebMercator *self) {
  return &self->m_visibleRegionExpanded;
}

//  writes the data member QList<QDoubleVector2D>
//      QGeoProjectionWebMercator::m_visibleRegionExpanded
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator23m_visibleRegionExpanded(
    QGeoProjectionWebMercator *self,
    const QList<QDoubleVector2D> *value) {
  self->m_visibleRegionExpanded = *value;
}

//  reads the data member QList<QDoubleVector2D>
//      QGeoProjectionWebMercator::m_projectableRegion
extern "C" Q_DECL_EXPORT
QList<QDoubleVector2D> *ritual_get_25QGeoProjectionWebMercator19m_projectableRegion(
    QGeoProjectionWebMercator *self) {
  return &self->m_projectableRegion;
}

//  writes the data member QList<QDoubleVector2D>
//      QGeoProjectionWebMercator::m_projectableRegion
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator19m_projectableRegion(
    QGeoProjectionWebMercator *self,
    const QList<QDoubleVector2D> *value) {
  self->m_projectableRegion = *value;
}

//  reads the data member bool
//      QGeoProjectionWebMercator::m_visibleRegionDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_25QGeoProjectionWebMercator20m_visibleRegionDirty(
    QGeoProjectionWebMercator *self) {
  return self->m_visibleRegionDirty;
}

//  writes the data member bool
//      QGeoProjectionWebMercator::m_visibleRegionDirty
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator20m_visibleRegionDirty(
    QGeoProjectionWebMercator *self,
    bool value) {
  self->m_visibleRegionDirty = value;
}

//  reads the data member QMatrix4x4
//      QGeoProjectionWebMercator::m_qsgTransform
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_25QGeoProjectionWebMercator14m_qsgTransform(
    QGeoProjectionWebMercator *self) {
  return &self->m_qsgTransform;
}

//  writes the data member QMatrix4x4
//      QGeoProjectionWebMercator::m_qsgTransform
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator14m_qsgTransform(
    QGeoProjectionWebMercator *self,
    const QMatrix4x4 *value) {
  self->m_qsgTransform = *value;
}

//  reads the data member QRectF QGeoProjectionWebMercator::m_visibleArea
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_25QGeoProjectionWebMercator13m_visibleArea(
    QGeoProjectionWebMercator *self) {
  return &self->m_visibleArea;
}

//  writes the data member QRectF QGeoProjectionWebMercator::m_visibleArea
extern "C" Q_DECL_EXPORT
void ritual_set_25QGeoProjectionWebMercator13m_visibleArea(
    QGeoProjectionWebMercator *self,
    const QRectF *value) {
  self->m_visibleArea = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoProjectionWebMercator, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoProjectionWebMercator() {
  return new QMetaType(QMetaType::fromType<QGeoProjectionWebMercator>());
}
