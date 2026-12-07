//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativepolygonmapitem_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qdeclarativepolygonmapitem_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <cstring>

//  A QGeoMapPolygonGeometry that Python can take functions over in. Every QGeoMapPolygonGeometry
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQGeoMapPolygonGeometryCall0)(const void *, const QPointF *, int *);
class CuteQGeoMapPolygonGeometry : public QGeoMapPolygonGeometry {
public:
  using QGeoMapPolygonGeometry::QGeoMapPolygonGeometry;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK19QGeoMapItemGeometry8containsERK7QPointF")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  bool QGeoMapItemGeometry::contains(const QPointF &screenPoint) const
  bool contains(const QPointF &screenPoint) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQGeoMapPolygonGeometryCall0 call = reinterpret_cast<CuteQGeoMapPolygonGeometryCall0>(taken[0]);
      bool given = call(this, &screenPoint, &handled);
      if (handled) return given;
    }
    return QGeoMapItemGeometry::contains(screenPoint);
  }
};

//  QGeoMapPolygonGeometry::QGeoMapPolygonGeometry()
extern "C" Q_DECL_EXPORT
QGeoMapPolygonGeometry *ritual_ZN22QGeoMapPolygonGeometryC1Ev() {
  return new CuteQGeoMapPolygonGeometry();
}

//  void QGeoMapPolygonGeometry::setAssumeSimple(bool value)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGeoMapPolygonGeometry15setAssumeSimpleEb(
    QGeoMapPolygonGeometry *self,
    bool value) {
  self->setAssumeSimple(value);
}

//  void QGeoMapPolygonGeometry::updateSourcePoints(const QGeoMap &map, const
//      QList<QList<QDoubleVector2D>> &path, MapBorderBehaviour wrapping)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGeoMapPolygonGeometry18updateSourcePointsERK7QGeoMapRK5QListIS3_I15QDoubleVector2DEENS_18MapBorderBehaviourE(
    QGeoMapPolygonGeometry *self,
    const QGeoMap *map,
    const QList<QList<QDoubleVector2D>> *path,
    QGeoMapPolygonGeometry::MapBorderBehaviour wrapping) {
  self->updateSourcePoints(*map, *path, wrapping);
}

//  QPainterPath QGeoMapPolygonGeometry::srcPath() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK22QGeoMapPolygonGeometry7srcPathEv(
    const QGeoMapPolygonGeometry *self) {
  return new QPainterPath(self->srcPath());
}

//  qreal QGeoMapPolygonGeometry::maxCoord() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QGeoMapPolygonGeometry8maxCoordEv(
    const QGeoMapPolygonGeometry *self) {
  return self->maxCoord();
}

//  a Python function taken by a CuteQGeoMapPolygonGeometry, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoMapPolygonGeometry(
    QGeoMapPolygonGeometry *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoMapPolygonGeometry *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPainterPath QGeoMapPolygonGeometry::srcPath_
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_22QGeoMapPolygonGeometry8srcPath_(
    QGeoMapPolygonGeometry *self) {
  return &self->srcPath_;
}

//  writes the data member QPainterPath QGeoMapPolygonGeometry::srcPath_
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoMapPolygonGeometry8srcPath_(
    QGeoMapPolygonGeometry *self,
    const QPainterPath *value) {
  self->srcPath_ = *value;
}

//  reads the data member qreal QGeoMapPolygonGeometry::maxCoord_
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QGeoMapPolygonGeometry9maxCoord_(
    QGeoMapPolygonGeometry *self) {
  return self->maxCoord_;
}

//  writes the data member qreal QGeoMapPolygonGeometry::maxCoord_
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoMapPolygonGeometry9maxCoord_(
    QGeoMapPolygonGeometry *self,
    qreal value) {
  self->maxCoord_ = value;
}

//  reads the data member bool QGeoMapPolygonGeometry::assumeSimple_
extern "C" Q_DECL_EXPORT
bool ritual_get_22QGeoMapPolygonGeometry13assumeSimple_(
    QGeoMapPolygonGeometry *self) {
  return self->assumeSimple_;
}

//  writes the data member bool QGeoMapPolygonGeometry::assumeSimple_
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoMapPolygonGeometry13assumeSimple_(
    QGeoMapPolygonGeometry *self,
    bool value) {
  self->assumeSimple_ = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoMapPolygonGeometry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoMapPolygonGeometry() {
  return new QMetaType(QMetaType::fromType<QGeoMapPolygonGeometry>());
}
