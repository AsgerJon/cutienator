//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeomapitemgeometry_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeomapitemgeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeorectangle.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qdoublevector2d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>

//  A QGeoMapItemGeometry that Python can take functions over in. Every QGeoMapItemGeometry
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQGeoMapItemGeometryCall0)(const void *, const QPointF *, int *);
class CuteQGeoMapItemGeometry : public QGeoMapItemGeometry {
public:
  using QGeoMapItemGeometry::QGeoMapItemGeometry;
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
      CuteQGeoMapItemGeometryCall0 call = reinterpret_cast<CuteQGeoMapItemGeometryCall0>(taken[0]);
      bool given = call(this, &screenPoint, &handled);
      if (handled) return given;
    }
    return QGeoMapItemGeometry::contains(screenPoint);
  }
};

//  QList<QGeoCoordinate> QGeoMapItemGeometry::path(const QGeoRectangle
//      &rect)
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_ZN19QGeoMapItemGeometry4pathERK13QGeoRectangle(
    const QGeoRectangle *rect) {
  return new QList<QGeoCoordinate>(QGeoMapItemGeometry::path(*rect));
}

//  QList<QGeoCoordinate> QGeoMapItemGeometry::perimeter(const QGeoRectangle
//      &rect)
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_ZN19QGeoMapItemGeometry9perimeterERK13QGeoRectangle(
    const QGeoRectangle *rect) {
  return new QList<QGeoCoordinate>(QGeoMapItemGeometry::perimeter(*rect));
}

//  QList<QDoubleVector2D> QGeoMapItemGeometry::pathMercator(const
//      QList<QGeoCoordinate> &p)
extern "C" Q_DECL_EXPORT
QList<QDoubleVector2D> *ritual_ZN19QGeoMapItemGeometry12pathMercatorERK5QListI14QGeoCoordinateE(
    const QList<QGeoCoordinate> *p) {
  return new QList<QDoubleVector2D>(QGeoMapItemGeometry::pathMercator(*p));
}

//  QGeoMapItemGeometry::QGeoMapItemGeometry()
extern "C" Q_DECL_EXPORT
QGeoMapItemGeometry *ritual_ZN19QGeoMapItemGeometryC1Ev() {
  return new CuteQGeoMapItemGeometry();
}

//  QGeoMapItemGeometry::~QGeoMapItemGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoMapItemGeometryD1Ev(QGeoMapItemGeometry *self) {
  delete self;
}

//  bool QGeoMapItemGeometry::isSourceDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QGeoMapItemGeometry13isSourceDirtyEv(
    const QGeoMapItemGeometry *self) {
  return self->isSourceDirty();
}

//  bool QGeoMapItemGeometry::isScreenDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QGeoMapItemGeometry13isScreenDirtyEv(
    const QGeoMapItemGeometry *self) {
  return self->isScreenDirty();
}

//  void QGeoMapItemGeometry::markSourceDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoMapItemGeometry15markSourceDirtyEv(
    QGeoMapItemGeometry *self) {
  self->markSourceDirty();
}

//  void QGeoMapItemGeometry::markScreenDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoMapItemGeometry15markScreenDirtyEv(
    QGeoMapItemGeometry *self) {
  self->markScreenDirty();
}

//  void QGeoMapItemGeometry::markFullScreenDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoMapItemGeometry19markFullScreenDirtyEv(
    QGeoMapItemGeometry *self) {
  self->markFullScreenDirty();
}

//  void QGeoMapItemGeometry::markClean()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoMapItemGeometry9markCleanEv(QGeoMapItemGeometry *self) {
  self->markClean();
}

//  void QGeoMapItemGeometry::clearScreen()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoMapItemGeometry11clearScreenEv(
    QGeoMapItemGeometry *self) {
  self->clearScreen();
}

//  QGeoCoordinate QGeoMapItemGeometry::geoLeftBound()
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZN19QGeoMapItemGeometry12geoLeftBoundEv(
    QGeoMapItemGeometry *self) {
  return new QGeoCoordinate(self->geoLeftBound());
}

//  QRectF QGeoMapItemGeometry::sourceBoundingBox() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK19QGeoMapItemGeometry17sourceBoundingBoxEv(
    const QGeoMapItemGeometry *self) {
  return new QRectF(self->sourceBoundingBox());
}

//  QRectF QGeoMapItemGeometry::screenBoundingBox() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK19QGeoMapItemGeometry17screenBoundingBoxEv(
    const QGeoMapItemGeometry *self) {
  return new QRectF(self->screenBoundingBox());
}

//  void QGeoMapItemGeometry::clearBounds()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoMapItemGeometry11clearBoundsEv(
    QGeoMapItemGeometry *self) {
  self->clearBounds();
}

//  QPointF QGeoMapItemGeometry::firstPointOffset() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK19QGeoMapItemGeometry16firstPointOffsetEv(
    const QGeoMapItemGeometry *self) {
  return new QPointF(self->firstPointOffset());
}

//  const QGeoCoordinate &QGeoMapItemGeometry::origin() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK19QGeoMapItemGeometry6originEv(
    const QGeoMapItemGeometry *self) {
  return new QGeoCoordinate(self->origin());
}

//  QPainterPath QGeoMapItemGeometry::screenOutline() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK19QGeoMapItemGeometry13screenOutlineEv(
    const QGeoMapItemGeometry *self) {
  return new QPainterPath(self->screenOutline());
}

//  bool QGeoMapItemGeometry::contains(const QPointF &screenPoint) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QGeoMapItemGeometry8containsERK7QPointF(
    const QGeoMapItemGeometry *self,
    const QPointF *screenPoint) {
  return self->contains(*screenPoint);
}

//  QVector2D QGeoMapItemGeometry::vertex(quint32 index) const
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZNK19QGeoMapItemGeometry6vertexEj(
    const QGeoMapItemGeometry *self,
    quint32 index) {
  return new QVector2D(self->vertex(index));
}

//  QList<QPointF> QGeoMapItemGeometry::vertices() const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_ZNK19QGeoMapItemGeometry8verticesEv(
    const QGeoMapItemGeometry *self) {
  return new QList<QPointF>(self->vertices());
}

//  QList<quint32> QGeoMapItemGeometry::indices() const
extern "C" Q_DECL_EXPORT
QList<quint32> *ritual_ZNK19QGeoMapItemGeometry7indicesEv(
    const QGeoMapItemGeometry *self) {
  return new QList<quint32>(self->indices());
}

//  bool QGeoMapItemGeometry::isIndexed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QGeoMapItemGeometry9isIndexedEv(
    const QGeoMapItemGeometry *self) {
  return self->isIndexed();
}

//  quint32 QGeoMapItemGeometry::size() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK19QGeoMapItemGeometry4sizeEv(
    const QGeoMapItemGeometry *self) {
  return self->size();
}

//  void QGeoMapItemGeometry::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoMapItemGeometry5clearEv(QGeoMapItemGeometry *self) {
  self->clear();
}

//  a Python function taken by a CuteQGeoMapItemGeometry, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoMapItemGeometry(
    QGeoMapItemGeometry *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoMapItemGeometry *>(self)->take(key, call);
}

//  bool QGeoMapItemGeometry::contains(const QPointF &screenPoint) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK19QGeoMapItemGeometry8containsERK7QPointF(
    const QGeoMapItemGeometry *self,
    const QPointF *screenPoint) {
  return self->QGeoMapItemGeometry::contains(*screenPoint);
}

//  a QList<quint32> a ritual of QGeoMapItemGeometry gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoMapItemGeometry__QList_quint32(QList<quint32> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QGeoMapItemGeometry::m_dataChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGeoMapItemGeometry13m_dataChanged(
    QGeoMapItemGeometry *self) {
  return self->m_dataChanged;
}

//  writes the data member bool QGeoMapItemGeometry::m_dataChanged
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry13m_dataChanged(
    QGeoMapItemGeometry *self,
    bool value) {
  self->m_dataChanged = value;
}

//  reads the data member bool QGeoMapItemGeometry::sourceDirty_
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGeoMapItemGeometry12sourceDirty_(
    QGeoMapItemGeometry *self) {
  return self->sourceDirty_;
}

//  writes the data member bool QGeoMapItemGeometry::sourceDirty_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry12sourceDirty_(
    QGeoMapItemGeometry *self,
    bool value) {
  self->sourceDirty_ = value;
}

//  reads the data member bool QGeoMapItemGeometry::screenDirty_
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGeoMapItemGeometry12screenDirty_(
    QGeoMapItemGeometry *self) {
  return self->screenDirty_;
}

//  writes the data member bool QGeoMapItemGeometry::screenDirty_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry12screenDirty_(
    QGeoMapItemGeometry *self,
    bool value) {
  self->screenDirty_ = value;
}

//  reads the data member bool QGeoMapItemGeometry::clipToViewport_
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGeoMapItemGeometry15clipToViewport_(
    QGeoMapItemGeometry *self) {
  return self->clipToViewport_;
}

//  writes the data member bool QGeoMapItemGeometry::clipToViewport_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry15clipToViewport_(
    QGeoMapItemGeometry *self,
    bool value) {
  self->clipToViewport_ = value;
}

//  reads the data member bool QGeoMapItemGeometry::preserveGeometry_
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGeoMapItemGeometry17preserveGeometry_(
    QGeoMapItemGeometry *self) {
  return self->preserveGeometry_;
}

//  writes the data member bool QGeoMapItemGeometry::preserveGeometry_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry17preserveGeometry_(
    QGeoMapItemGeometry *self,
    bool value) {
  self->preserveGeometry_ = value;
}

//  reads the data member QGeoCoordinate QGeoMapItemGeometry::geoLeftBound_
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_get_19QGeoMapItemGeometry13geoLeftBound_(
    QGeoMapItemGeometry *self) {
  return &self->geoLeftBound_;
}

//  writes the data member QGeoCoordinate QGeoMapItemGeometry::geoLeftBound_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry13geoLeftBound_(
    QGeoMapItemGeometry *self,
    const QGeoCoordinate *value) {
  self->geoLeftBound_ = *value;
}

//  reads the data member QPointF QGeoMapItemGeometry::firstPointOffset_
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_19QGeoMapItemGeometry17firstPointOffset_(
    QGeoMapItemGeometry *self) {
  return &self->firstPointOffset_;
}

//  writes the data member QPointF QGeoMapItemGeometry::firstPointOffset_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry17firstPointOffset_(
    QGeoMapItemGeometry *self,
    const QPointF *value) {
  self->firstPointOffset_ = *value;
}

//  reads the data member QPainterPath QGeoMapItemGeometry::screenOutline_
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_19QGeoMapItemGeometry14screenOutline_(
    QGeoMapItemGeometry *self) {
  return &self->screenOutline_;
}

//  writes the data member QPainterPath QGeoMapItemGeometry::screenOutline_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry14screenOutline_(
    QGeoMapItemGeometry *self,
    const QPainterPath *value) {
  self->screenOutline_ = *value;
}

//  reads the data member QRectF QGeoMapItemGeometry::sourceBounds_
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_19QGeoMapItemGeometry13sourceBounds_(
    QGeoMapItemGeometry *self) {
  return &self->sourceBounds_;
}

//  writes the data member QRectF QGeoMapItemGeometry::sourceBounds_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry13sourceBounds_(
    QGeoMapItemGeometry *self,
    const QRectF *value) {
  self->sourceBounds_ = *value;
}

//  reads the data member QRectF QGeoMapItemGeometry::screenBounds_
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_19QGeoMapItemGeometry13screenBounds_(
    QGeoMapItemGeometry *self) {
  return &self->screenBounds_;
}

//  writes the data member QRectF QGeoMapItemGeometry::screenBounds_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry13screenBounds_(
    QGeoMapItemGeometry *self,
    const QRectF *value) {
  self->screenBounds_ = *value;
}

//  reads the data member QGeoCoordinate QGeoMapItemGeometry::srcOrigin_
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_get_19QGeoMapItemGeometry10srcOrigin_(
    QGeoMapItemGeometry *self) {
  return &self->srcOrigin_;
}

//  writes the data member QGeoCoordinate QGeoMapItemGeometry::srcOrigin_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry10srcOrigin_(
    QGeoMapItemGeometry *self,
    const QGeoCoordinate *value) {
  self->srcOrigin_ = *value;
}

//  reads the data member QList<QPointF> QGeoMapItemGeometry::screenVertices_
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_get_19QGeoMapItemGeometry15screenVertices_(
    QGeoMapItemGeometry *self) {
  return &self->screenVertices_;
}

//  writes the data member QList<QPointF>
//      QGeoMapItemGeometry::screenVertices_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry15screenVertices_(
    QGeoMapItemGeometry *self,
    const QList<QPointF> *value) {
  self->screenVertices_ = *value;
}

//  reads the data member QList<quint32> QGeoMapItemGeometry::screenIndices_
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_19QGeoMapItemGeometry14screenIndices_(
    QGeoMapItemGeometry *self) {
  return &self->screenIndices_;
}

//  writes the data member QList<quint32> QGeoMapItemGeometry::screenIndices_
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoMapItemGeometry14screenIndices_(
    QGeoMapItemGeometry *self,
    const QList<unsigned int> *value) {
  self->screenIndices_ = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoMapItemGeometry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoMapItemGeometry() {
  return new QMetaType(QMetaType::fromType<QGeoMapItemGeometry>());
}
