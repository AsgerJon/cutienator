//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qvectorpath_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: added by hand, instances of templates of the class: 2. Kept
//  as it is when the generator runs again.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qvectorpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtGui/qpainterpath.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpainterpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVectorPath::QVectorPath(const qreal *points, int count, const
//      QPainterPath::ElementType *elements, uint hints)
extern "C" Q_DECL_EXPORT
QVectorPath *ritual_ZN11QVectorPathC1EPKdiPKN12QPainterPath11ElementTypeEj(
    const qreal *points,
    int count,
    const QPainterPath::ElementType *elements,
    uint hints) {
  return new QVectorPath(points, count, elements, hints);
}

//  QVectorPath::~QVectorPath()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QVectorPathD1Ev(QVectorPath *self) {
  delete self;
}

//  QRectF QVectorPath::controlPointRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11QVectorPath16controlPointRectEv(
    const QVectorPath *self) {
  return new QRectF(self->controlPointRect());
}

//  Hint QVectorPath::shape() const
extern "C" Q_DECL_EXPORT
QVectorPath::Hint ritual_ZNK11QVectorPath5shapeEv(const QVectorPath *self) {
  return self->shape();
}

//  bool QVectorPath::isConvex() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QVectorPath8isConvexEv(const QVectorPath *self) {
  return self->isConvex();
}

//  bool QVectorPath::isCurved() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QVectorPath8isCurvedEv(const QVectorPath *self) {
  return self->isCurved();
}

//  bool QVectorPath::isCacheable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QVectorPath11isCacheableEv(const QVectorPath *self) {
  return self->isCacheable();
}

//  bool QVectorPath::hasImplicitClose() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QVectorPath16hasImplicitCloseEv(const QVectorPath *self) {
  return self->hasImplicitClose();
}

//  bool QVectorPath::hasExplicitOpen() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QVectorPath15hasExplicitOpenEv(const QVectorPath *self) {
  return self->hasExplicitOpen();
}

//  bool QVectorPath::hasWindingFill() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QVectorPath14hasWindingFillEv(const QVectorPath *self) {
  return self->hasWindingFill();
}

//  void QVectorPath::makeCacheable() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11QVectorPath13makeCacheableEv(const QVectorPath *self) {
  self->makeCacheable();
}

//  uint QVectorPath::hints() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK11QVectorPath5hintsEv(const QVectorPath *self) {
  return self->hints();
}

//  const QPainterPath::ElementType *QVectorPath::elements() const
extern "C" Q_DECL_EXPORT
const QPainterPath::ElementType *ritual_ZNK11QVectorPath8elementsEv(
    const QVectorPath *self) {
  return self->elements();
}

//  const qreal *QVectorPath::points() const
extern "C" Q_DECL_EXPORT
const qreal *ritual_ZNK11QVectorPath6pointsEv(const QVectorPath *self) {
  return self->points();
}

//  bool QVectorPath::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QVectorPath7isEmptyEv(const QVectorPath *self) {
  return self->isEmpty();
}

//  int QVectorPath::elementCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QVectorPath12elementCountEv(const QVectorPath *self) {
  return self->elementCount();
}

//  const QPainterPath QVectorPath::convertToPainterPath() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK11QVectorPath20convertToPainterPathEv(
    const QVectorPath *self) {
  return new QPainterPath(self->convertToPainterPath());
}

//  uint QVectorPath::polygonFlags(QPaintEngine::PolygonDrawMode mode)
extern "C" Q_DECL_EXPORT
uint ritual_ZN11QVectorPath12polygonFlagsEN12QPaintEngine15PolygonDrawModeE(
    QPaintEngine::PolygonDrawMode mode) {
  return QVectorPath::polygonFlags(mode);
}

//  CacheEntry *QVectorPath::addCacheData(QPaintEngineEx *engine, void *data,
//      qvectorpath_cache_cleanup cleanup) const
extern "C" Q_DECL_EXPORT
QVectorPath::CacheEntry *ritual_ZNK11QVectorPath12addCacheDataEP14QPaintEngineExPvPFvS1_S2_E(
    const QVectorPath *self,
    QPaintEngineEx *engine,
    void *data,
    void *cleanup) {
  return self->addCacheData(
      engine,
      data,
      reinterpret_cast<qvectorpath_cache_cleanup>(cleanup));
}

//  CacheEntry *QVectorPath::lookupCacheData(QPaintEngineEx *engine) const
extern "C" Q_DECL_EXPORT
QVectorPath::CacheEntry *ritual_ZNK11QVectorPath15lookupCacheDataEP14QPaintEngineEx(
    const QVectorPath *self,
    QPaintEngineEx *engine) {
  return self->lookupCacheData(engine);
}

//  bool QVectorPath::isRect() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QVectorPath6isRectEv(const QVectorPath *self) {
  return self->isRect();
}

//  static bool QVectorPath::isRect<double>(const double *pts, int
//      elementCount)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QVectorPath6isRectIdEEbPKT_i(
    const double *pts,
    int elementCount) {
  return QVectorPath::isRect<double>(pts, elementCount);
}

//  static bool QVectorPath::isRect<float>(const float *pts, int
//      elementCount)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QVectorPath6isRectIfEEbPKT_i(
    const float *pts,
    int elementCount) {
  return QVectorPath::isRect<float>(pts, elementCount);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const QPainterPath::ElementType *
//      QVectorPath::m_elements
extern "C" Q_DECL_EXPORT
const QPainterPath::ElementType *ritual_get_11QVectorPath10m_elements(
    QVectorPath *self) {
  return self->m_elements;
}

//  writes the data member const QPainterPath::ElementType *
//      QVectorPath::m_elements
extern "C" Q_DECL_EXPORT
void ritual_set_11QVectorPath10m_elements(
    QVectorPath *self,
    const QPainterPath::ElementType *value) {
  self->m_elements = value;
}

//  reads the data member const qreal * QVectorPath::m_points
extern "C" Q_DECL_EXPORT
const qreal *ritual_get_11QVectorPath8m_points(QVectorPath *self) {
  return self->m_points;
}

//  writes the data member const qreal * QVectorPath::m_points
extern "C" Q_DECL_EXPORT
void ritual_set_11QVectorPath8m_points(
    QVectorPath *self,
    const qreal *value) {
  self->m_points = value;
}

//  reads the data member const int QVectorPath::m_count
extern "C" Q_DECL_EXPORT
int ritual_get_11QVectorPath7m_count(QVectorPath *self) {
  return self->m_count;
}

//  reads the data member uint QVectorPath::m_hints
extern "C" Q_DECL_EXPORT
uint ritual_get_11QVectorPath7m_hints(QVectorPath *self) {
  return self->m_hints;
}

//  writes the data member uint QVectorPath::m_hints
extern "C" Q_DECL_EXPORT
void ritual_set_11QVectorPath7m_hints(QVectorPath *self, uint value) {
  self->m_hints = value;
}

//  reads the data member QRealRect QVectorPath::m_cp_rect
extern "C" Q_DECL_EXPORT
QRealRect *ritual_get_11QVectorPath9m_cp_rect(QVectorPath *self) {
  return &self->m_cp_rect;
}

//  writes the data member QRealRect QVectorPath::m_cp_rect
extern "C" Q_DECL_EXPORT
void ritual_set_11QVectorPath9m_cp_rect(
    QVectorPath *self,
    const QRealRect *value) {
  self->m_cp_rect = *value;
}

//  reads the data member CacheEntry * QVectorPath::m_cache
extern "C" Q_DECL_EXPORT
QVectorPath::CacheEntry *ritual_get_11QVectorPath7m_cache(
    QVectorPath *self) {
  return self->m_cache;
}

//  writes the data member CacheEntry * QVectorPath::m_cache
extern "C" Q_DECL_EXPORT
void ritual_set_11QVectorPath7m_cache(
    QVectorPath *self,
    QVectorPath::CacheEntry *value) {
  self->m_cache = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVectorPath, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVectorPath() {
  return new QMetaType(QMetaType::fromType<QVectorPath>());
}
