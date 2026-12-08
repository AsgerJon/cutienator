//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qbezier_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qbezier_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtGui/qpolygon.h>
#include <QtCore/qrect.h>
#include <QtGui/qtransform.h>
#include <QtCore/qline.h>
#include <utility>

//  QBezier QBezier::fromPoints(const QPointF &p1, const QPointF &p2, const
//      QPointF &p3, const QPointF &p4)
extern "C" Q_DECL_EXPORT
QBezier *ritual_ZN7QBezier10fromPointsERK7QPointFS2_S2_S2_(
    const QPointF *p1,
    const QPointF *p2,
    const QPointF *p3,
    const QPointF *p4) {
  return new QBezier(QBezier::fromPoints(*p1, *p2, *p3, *p4));
}

//  void QBezier::coefficients(qreal t, qreal &a, qreal &b, qreal &c, qreal
//      &d)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBezier12coefficientsEdRdS0_S0_S0_(
    qreal t,
    qreal *a,
    qreal *b,
    qreal *c,
    qreal *d) {
  QBezier::coefficients(t, *a, *b, *c, *d);
}

//  QPointF QBezier::pointAt(qreal t) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QBezier7pointAtEd(const QBezier *self, qreal t) {
  return new QPointF(self->pointAt(t));
}

//  QPointF QBezier::normalVector(qreal t) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QBezier12normalVectorEd(const QBezier *self, qreal t) {
  return new QPointF(self->normalVector(t));
}

//  QPointF QBezier::derivedAt(qreal t) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QBezier9derivedAtEd(const QBezier *self, qreal t) {
  return new QPointF(self->derivedAt(t));
}

//  QPointF QBezier::secondDerivedAt(qreal t) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QBezier15secondDerivedAtEd(
    const QBezier *self,
    qreal t) {
  return new QPointF(self->secondDerivedAt(t));
}

//  QPolygonF QBezier::toPolygon(qreal bezier_flattening_threshold) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK7QBezier9toPolygonEd(
    const QBezier *self,
    qreal bezier_flattening_threshold) {
  return new QPolygonF(self->toPolygon(bezier_flattening_threshold));
}

//  void QBezier::addToPolygon(QPolygonF *p, qreal
//      bezier_flattening_threshold) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7QBezier12addToPolygonEP9QPolygonFd(
    const QBezier *self,
    QPolygonF *p,
    qreal bezier_flattening_threshold) {
  self->addToPolygon(p, bezier_flattening_threshold);
}

//  void QBezier::addToPolygon(QDataBuffer<QPointF> &polygon, qreal
//      bezier_flattening_threshold) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7QBezier12addToPolygonER11QDataBufferI7QPointFEd(
    const QBezier *self,
    QDataBuffer<QPointF> *polygon,
    qreal bezier_flattening_threshold) {
  self->addToPolygon(*polygon, bezier_flattening_threshold);
}

//  QRectF QBezier::bounds() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK7QBezier6boundsEv(const QBezier *self) {
  return new QRectF(self->bounds());
}

//  qreal QBezier::length(qreal error) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK7QBezier6lengthEd(const QBezier *self, qreal error) {
  return self->length(error);
}

//  void QBezier::addIfClose(qreal *length, qreal error) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7QBezier10addIfCloseEPdd(
    const QBezier *self,
    qreal *length,
    qreal error) {
  self->addIfClose(length, error);
}

//  qreal QBezier::tAtLength(qreal len) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK7QBezier9tAtLengthEd(const QBezier *self, qreal len) {
  return self->tAtLength(len);
}

//  int QBezier::stationaryYPoints(qreal &t0, qreal &t1) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QBezier17stationaryYPointsERdS0_(
    const QBezier *self,
    qreal *t0,
    qreal *t1) {
  return self->stationaryYPoints(*t0, *t1);
}

//  qreal QBezier::tForY(qreal t0, qreal t1, qreal y) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK7QBezier5tForYEddd(
    const QBezier *self,
    qreal t0,
    qreal t1,
    qreal y) {
  return self->tForY(t0, t1, y);
}

//  QPointF QBezier::pt1() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QBezier3pt1Ev(const QBezier *self) {
  return new QPointF(self->pt1());
}

//  QPointF QBezier::pt2() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QBezier3pt2Ev(const QBezier *self) {
  return new QPointF(self->pt2());
}

//  QPointF QBezier::pt3() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QBezier3pt3Ev(const QBezier *self) {
  return new QPointF(self->pt3());
}

//  QPointF QBezier::pt4() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QBezier3pt4Ev(const QBezier *self) {
  return new QPointF(self->pt4());
}

//  QBezier QBezier::mapBy(const QTransform &transform) const
extern "C" Q_DECL_EXPORT
QBezier *ritual_ZNK7QBezier5mapByERK10QTransform(
    const QBezier *self,
    const QTransform *transform) {
  return new QBezier(self->mapBy(*transform));
}

//  QPointF QBezier::midPoint() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QBezier8midPointEv(const QBezier *self) {
  return new QPointF(self->midPoint());
}

//  QLineF QBezier::midTangent() const
extern "C" Q_DECL_EXPORT
QLineF *ritual_ZNK7QBezier10midTangentEv(const QBezier *self) {
  return new QLineF(self->midTangent());
}

//  QLineF QBezier::startTangent() const
extern "C" Q_DECL_EXPORT
QLineF *ritual_ZNK7QBezier12startTangentEv(const QBezier *self) {
  return new QLineF(self->startTangent());
}

//  QLineF QBezier::endTangent() const
extern "C" Q_DECL_EXPORT
QLineF *ritual_ZNK7QBezier10endTangentEv(const QBezier *self) {
  return new QLineF(self->endTangent());
}

//  void QBezier::parameterSplitLeft(qreal t, QBezier *left)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBezier18parameterSplitLeftEdPS_(
    QBezier *self,
    qreal t,
    QBezier *left) {
  self->parameterSplitLeft(t, left);
}

//  std::pair<QBezier, QBezier> QBezier::split() const
extern "C" Q_DECL_EXPORT
std::pair<QBezier, QBezier> *ritual_ZNK7QBezier5splitEv(
    const QBezier *self) {
  return new std::pair<QBezier, QBezier>(self->split());
}

//  int QBezier::shifted(QBezier *curveSegments, int maxSegmets, qreal
//      offset, float threshold) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QBezier7shiftedEPS_idf(
    const QBezier *self,
    QBezier *curveSegments,
    int maxSegmets,
    qreal offset,
    float threshold) {
  return self->shifted(curveSegments, maxSegmets, offset, threshold);
}

//  QBezier QBezier::bezierOnInterval(qreal t0, qreal t1) const
extern "C" Q_DECL_EXPORT
QBezier *ritual_ZNK7QBezier16bezierOnIntervalEdd(
    const QBezier *self,
    qreal t0,
    qreal t1) {
  return new QBezier(self->bezierOnInterval(t0, t1));
}

//  QBezier QBezier::getSubRange(qreal t0, qreal t1) const
extern "C" Q_DECL_EXPORT
QBezier *ritual_ZNK7QBezier11getSubRangeEdd(
    const QBezier *self,
    qreal t0,
    qreal t1) {
  return new QBezier(self->getSubRange(t0, t1));
}

//  QBezier::~QBezier()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBezierD1Ev(QBezier *self) {
  delete self;
}

//  a std::pair<QBezier, QBezier> a ritual of QBezier gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QBezier__std_pair_QBezier_QBezier(
    std::pair<QBezier, QBezier> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBezier::QBezier()
extern "C" Q_DECL_EXPORT
QBezier *ritual_ZN7QBezierC1Ev() {
  return new QBezier();
}

//  QBezier::QBezier(const QBezier &other)
extern "C" Q_DECL_EXPORT
QBezier *ritual_ZN7QBezierC1ERKS_(const QBezier *other) {
  return new QBezier(*other);
}

//  reads the data member qreal QBezier::x1
extern "C" Q_DECL_EXPORT
qreal ritual_get_7QBezier2x1(QBezier *self) {
  return self->x1;
}

//  writes the data member qreal QBezier::x1
extern "C" Q_DECL_EXPORT
void ritual_set_7QBezier2x1(QBezier *self, qreal value) {
  self->x1 = value;
}

//  reads the data member qreal QBezier::y1
extern "C" Q_DECL_EXPORT
qreal ritual_get_7QBezier2y1(QBezier *self) {
  return self->y1;
}

//  writes the data member qreal QBezier::y1
extern "C" Q_DECL_EXPORT
void ritual_set_7QBezier2y1(QBezier *self, qreal value) {
  self->y1 = value;
}

//  reads the data member qreal QBezier::x2
extern "C" Q_DECL_EXPORT
qreal ritual_get_7QBezier2x2(QBezier *self) {
  return self->x2;
}

//  writes the data member qreal QBezier::x2
extern "C" Q_DECL_EXPORT
void ritual_set_7QBezier2x2(QBezier *self, qreal value) {
  self->x2 = value;
}

//  reads the data member qreal QBezier::y2
extern "C" Q_DECL_EXPORT
qreal ritual_get_7QBezier2y2(QBezier *self) {
  return self->y2;
}

//  writes the data member qreal QBezier::y2
extern "C" Q_DECL_EXPORT
void ritual_set_7QBezier2y2(QBezier *self, qreal value) {
  self->y2 = value;
}

//  reads the data member qreal QBezier::x3
extern "C" Q_DECL_EXPORT
qreal ritual_get_7QBezier2x3(QBezier *self) {
  return self->x3;
}

//  writes the data member qreal QBezier::x3
extern "C" Q_DECL_EXPORT
void ritual_set_7QBezier2x3(QBezier *self, qreal value) {
  self->x3 = value;
}

//  reads the data member qreal QBezier::y3
extern "C" Q_DECL_EXPORT
qreal ritual_get_7QBezier2y3(QBezier *self) {
  return self->y3;
}

//  writes the data member qreal QBezier::y3
extern "C" Q_DECL_EXPORT
void ritual_set_7QBezier2y3(QBezier *self, qreal value) {
  self->y3 = value;
}

//  reads the data member qreal QBezier::x4
extern "C" Q_DECL_EXPORT
qreal ritual_get_7QBezier2x4(QBezier *self) {
  return self->x4;
}

//  writes the data member qreal QBezier::x4
extern "C" Q_DECL_EXPORT
void ritual_set_7QBezier2x4(QBezier *self, qreal value) {
  self->x4 = value;
}

//  reads the data member qreal QBezier::y4
extern "C" Q_DECL_EXPORT
qreal ritual_get_7QBezier2y4(QBezier *self) {
  return self->y4;
}

//  writes the data member qreal QBezier::y4
extern "C" Q_DECL_EXPORT
void ritual_set_7QBezier2y4(QBezier *self, qreal value) {
  self->y4 = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBezier, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBezier() {
  return new QMetaType(QMetaType::fromType<QBezier>());
}
