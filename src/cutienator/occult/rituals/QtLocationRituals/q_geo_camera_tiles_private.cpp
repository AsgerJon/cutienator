//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeocameratiles_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeocameratiles_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qdoublevector3d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <QtCore/QPair>
#include <QtCore/QList>
#include <QtCore/QSet>

//  void QGeoCameraTilesPrivate::updateMetadata()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGeoCameraTilesPrivate14updateMetadataEv(
    QGeoCameraTilesPrivate *self) {
  self->updateMetadata();
}

//  void QGeoCameraTilesPrivate::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGeoCameraTilesPrivate14updateGeometryEv(
    QGeoCameraTilesPrivate *self) {
  self->updateGeometry();
}

//  Frustum QGeoCameraTilesPrivate::createFrustum(double viewExpansion) const
extern "C" Q_DECL_EXPORT
Frustum *ritual_ZNK22QGeoCameraTilesPrivate13createFrustumEd(
    const QGeoCameraTilesPrivate *self,
    double viewExpansion) {
  return new Frustum(self->createFrustum(viewExpansion));
}

//  PolygonVector QGeoCameraTilesPrivate::frustumFootprint(const Frustum
//      &frustum) const
extern "C" Q_DECL_EXPORT
QList<QDoubleVector3D> *ritual_ZNK22QGeoCameraTilesPrivate16frustumFootprintERK7Frustum(
    const QGeoCameraTilesPrivate *self,
    const Frustum *frustum) {
  return new QList<QDoubleVector3D>(self->frustumFootprint(*frustum));
}

//  QPair<PolygonVector, PolygonVector>
//      QGeoCameraTilesPrivate::splitPolygonAtAxisValue(const PolygonVector
//      &polygon, int axis, double value) const
extern "C" Q_DECL_EXPORT
QPair<PolygonVector, PolygonVector> *ritual_ZNK22QGeoCameraTilesPrivate23splitPolygonAtAxisValueERK5QListI15QDoubleVector3DEid(
    const QGeoCameraTilesPrivate *self,
    const QList<QDoubleVector3D> *polygon,
    int axis,
    double value) {
  return new QPair<PolygonVector, PolygonVector>(
      self->splitPolygonAtAxisValue(
          *polygon,
          axis,
          value));
}

//  ClippedFootprint QGeoCameraTilesPrivate::clipFootprintToMap(const
//      PolygonVector &footprint) const
extern "C" Q_DECL_EXPORT
QGeoCameraTilesPrivate::ClippedFootprint *ritual_ZNK22QGeoCameraTilesPrivate18clipFootprintToMapERK5QListI15QDoubleVector3DE(
    const QGeoCameraTilesPrivate *self,
    const QList<QDoubleVector3D> *footprint) {
  return new QGeoCameraTilesPrivate::ClippedFootprint(
      self->clipFootprintToMap(
          *footprint));
}

//  QList<QPair<double, int>>
//      QGeoCameraTilesPrivate::tileIntersections(double p1, int t1, double
//      p2, int t2) const
extern "C" Q_DECL_EXPORT
QList<QPair<double, int>> *ritual_ZNK22QGeoCameraTilesPrivate17tileIntersectionsEdidi(
    const QGeoCameraTilesPrivate *self,
    double p1,
    int t1,
    double p2,
    int t2) {
  return new QList<QPair<double, int>>(
      self->tileIntersections(
          p1,
          t1,
          p2,
          t2));
}

//  QSet<QGeoTileSpec> QGeoCameraTilesPrivate::tilesFromPolygon(const
//      PolygonVector &polygon) const
extern "C" Q_DECL_EXPORT
QSet<QGeoTileSpec> *ritual_ZNK22QGeoCameraTilesPrivate16tilesFromPolygonERK5QListI15QDoubleVector3DE(
    const QGeoCameraTilesPrivate *self,
    const QList<QDoubleVector3D> *polygon) {
  return new QSet<QGeoTileSpec>(self->tilesFromPolygon(*polygon));
}

//  QGeoCameraTilesPrivate *QGeoCameraTilesPrivate::get(QGeoCameraTiles *o)
extern "C" Q_DECL_EXPORT
QGeoCameraTilesPrivate *ritual_ZN22QGeoCameraTilesPrivate3getEP15QGeoCameraTiles(
    QGeoCameraTiles *o) {
  return QGeoCameraTilesPrivate::get(o);
}

//  QGeoCameraTilesPrivate::~QGeoCameraTilesPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGeoCameraTilesPrivateD1Ev(QGeoCameraTilesPrivate *self) {
  delete self;
}

//  a QPair<PolygonVector, PolygonVector> a ritual of QGeoCameraTilesPrivate
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoCameraTilesPrivate__QPair_PolygonVector_PolygonVector(
    QPair<PolygonVector, PolygonVector> *self) {
  delete self;
}

//  a QList<QPair<double, int>> a ritual of QGeoCameraTilesPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoCameraTilesPrivate__QList_QPair_double_int(
    QList<QPair<double, int>> *self) {
  delete self;
}

//  a QSet<QGeoTileSpec> a ritual of QGeoCameraTilesPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoCameraTilesPrivate__QSet_QGeoTileSpec(
    QSet<QGeoTileSpec> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtLocation/private/qgeomaptype_p.h>
#include <QtLocation/private/qgeocameradata_p.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>

//  QGeoCameraTilesPrivate::QGeoCameraTilesPrivate()
extern "C" Q_DECL_EXPORT
QGeoCameraTilesPrivate *ritual_ZN22QGeoCameraTilesPrivateC1Ev() {
  return new QGeoCameraTilesPrivate();
}

//  QGeoCameraTilesPrivate::QGeoCameraTilesPrivate(const
//      QGeoCameraTilesPrivate &other)
extern "C" Q_DECL_EXPORT
QGeoCameraTilesPrivate *ritual_ZN22QGeoCameraTilesPrivateC1ERKS_(
    const QGeoCameraTilesPrivate *other) {
  return new QGeoCameraTilesPrivate(*other);
}

//  reads the data member QString QGeoCameraTilesPrivate::m_pluginString
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QGeoCameraTilesPrivate14m_pluginString(
    QGeoCameraTilesPrivate *self) {
  return new QString(self->m_pluginString);
}

//  writes the data member QString QGeoCameraTilesPrivate::m_pluginString
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate14m_pluginString(
    QGeoCameraTilesPrivate *self,
    const QString *value) {
  self->m_pluginString = *value;
}

//  reads the data member QGeoMapType QGeoCameraTilesPrivate::m_mapType
extern "C" Q_DECL_EXPORT
QGeoMapType *ritual_get_22QGeoCameraTilesPrivate9m_mapType(
    QGeoCameraTilesPrivate *self) {
  return &self->m_mapType;
}

//  writes the data member QGeoMapType QGeoCameraTilesPrivate::m_mapType
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate9m_mapType(
    QGeoCameraTilesPrivate *self,
    const QGeoMapType *value) {
  self->m_mapType = *value;
}

//  reads the data member int QGeoCameraTilesPrivate::m_mapVersion
extern "C" Q_DECL_EXPORT
int ritual_get_22QGeoCameraTilesPrivate12m_mapVersion(
    QGeoCameraTilesPrivate *self) {
  return self->m_mapVersion;
}

//  writes the data member int QGeoCameraTilesPrivate::m_mapVersion
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate12m_mapVersion(
    QGeoCameraTilesPrivate *self,
    int value) {
  self->m_mapVersion = value;
}

//  reads the data member QGeoCameraData QGeoCameraTilesPrivate::m_camera
extern "C" Q_DECL_EXPORT
QGeoCameraData *ritual_get_22QGeoCameraTilesPrivate8m_camera(
    QGeoCameraTilesPrivate *self) {
  return &self->m_camera;
}

//  writes the data member QGeoCameraData QGeoCameraTilesPrivate::m_camera
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate8m_camera(
    QGeoCameraTilesPrivate *self,
    const QGeoCameraData *value) {
  self->m_camera = *value;
}

//  reads the data member QSize QGeoCameraTilesPrivate::m_screenSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_22QGeoCameraTilesPrivate12m_screenSize(
    QGeoCameraTilesPrivate *self) {
  return &self->m_screenSize;
}

//  writes the data member QSize QGeoCameraTilesPrivate::m_screenSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate12m_screenSize(
    QGeoCameraTilesPrivate *self,
    const QSize *value) {
  self->m_screenSize = *value;
}

//  reads the data member QRectF QGeoCameraTilesPrivate::m_visibleArea
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_22QGeoCameraTilesPrivate13m_visibleArea(
    QGeoCameraTilesPrivate *self) {
  return &self->m_visibleArea;
}

//  writes the data member QRectF QGeoCameraTilesPrivate::m_visibleArea
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate13m_visibleArea(
    QGeoCameraTilesPrivate *self,
    const QRectF *value) {
  self->m_visibleArea = *value;
}

//  reads the data member int QGeoCameraTilesPrivate::m_tileSize
extern "C" Q_DECL_EXPORT
int ritual_get_22QGeoCameraTilesPrivate10m_tileSize(
    QGeoCameraTilesPrivate *self) {
  return self->m_tileSize;
}

//  writes the data member int QGeoCameraTilesPrivate::m_tileSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate10m_tileSize(
    QGeoCameraTilesPrivate *self,
    int value) {
  self->m_tileSize = value;
}

//  reads the data member int QGeoCameraTilesPrivate::m_intZoomLevel
extern "C" Q_DECL_EXPORT
int ritual_get_22QGeoCameraTilesPrivate14m_intZoomLevel(
    QGeoCameraTilesPrivate *self) {
  return self->m_intZoomLevel;
}

//  writes the data member int QGeoCameraTilesPrivate::m_intZoomLevel
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate14m_intZoomLevel(
    QGeoCameraTilesPrivate *self,
    int value) {
  self->m_intZoomLevel = value;
}

//  reads the data member int QGeoCameraTilesPrivate::m_sideLength
extern "C" Q_DECL_EXPORT
int ritual_get_22QGeoCameraTilesPrivate12m_sideLength(
    QGeoCameraTilesPrivate *self) {
  return self->m_sideLength;
}

//  writes the data member int QGeoCameraTilesPrivate::m_sideLength
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate12m_sideLength(
    QGeoCameraTilesPrivate *self,
    int value) {
  self->m_sideLength = value;
}

//  reads the data member bool QGeoCameraTilesPrivate::m_dirtyGeometry
extern "C" Q_DECL_EXPORT
bool ritual_get_22QGeoCameraTilesPrivate15m_dirtyGeometry(
    QGeoCameraTilesPrivate *self) {
  return self->m_dirtyGeometry;
}

//  writes the data member bool QGeoCameraTilesPrivate::m_dirtyGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate15m_dirtyGeometry(
    QGeoCameraTilesPrivate *self,
    bool value) {
  self->m_dirtyGeometry = value;
}

//  reads the data member bool QGeoCameraTilesPrivate::m_dirtyMetadata
extern "C" Q_DECL_EXPORT
bool ritual_get_22QGeoCameraTilesPrivate15m_dirtyMetadata(
    QGeoCameraTilesPrivate *self) {
  return self->m_dirtyMetadata;
}

//  writes the data member bool QGeoCameraTilesPrivate::m_dirtyMetadata
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate15m_dirtyMetadata(
    QGeoCameraTilesPrivate *self,
    bool value) {
  self->m_dirtyMetadata = value;
}

//  reads the data member double QGeoCameraTilesPrivate::m_viewExpansion
extern "C" Q_DECL_EXPORT
double ritual_get_22QGeoCameraTilesPrivate15m_viewExpansion(
    QGeoCameraTilesPrivate *self) {
  return self->m_viewExpansion;
}

//  writes the data member double QGeoCameraTilesPrivate::m_viewExpansion
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate15m_viewExpansion(
    QGeoCameraTilesPrivate *self,
    double value) {
  self->m_viewExpansion = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtLocation/private/qgeotilespec_p.h>

//  reads the data member QSet<QGeoTileSpec> QGeoCameraTilesPrivate::m_tiles
extern "C" Q_DECL_EXPORT
QSet<QGeoTileSpec> *ritual_get_22QGeoCameraTilesPrivate7m_tiles(
    QGeoCameraTilesPrivate *self) {
  return &self->m_tiles;
}

//  writes the data member QSet<QGeoTileSpec> QGeoCameraTilesPrivate::m_tiles
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoCameraTilesPrivate7m_tiles(
    QGeoCameraTilesPrivate *self,
    const QSet<QGeoTileSpec> *value) {
  self->m_tiles = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoCameraTilesPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoCameraTilesPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoCameraTilesPrivate>());
}
