//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtriangulatingstroker_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtriangulatingstroker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpen.h>
#include <QtCore/qrect.h>

//  QTriangulatingStroker::QTriangulatingStroker()
extern "C" Q_DECL_EXPORT
QTriangulatingStroker *ritual_ZN21QTriangulatingStrokerC1Ev() {
  return new QTriangulatingStroker();
}

//  void QTriangulatingStroker::process(const QVectorPath &path, const QPen
//      &pen, const QRectF &clip, QPainter::RenderHints hints)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTriangulatingStroker7processERK11QVectorPathRK4QPenRK6QRectF6QFlagsIN8QPainter10RenderHintEE(
    QTriangulatingStroker *self,
    const QVectorPath *path,
    const QPen *pen,
    const QRectF *clip,
    int hints) {
  self->process(
      *path,
      *pen,
      *clip,
      QFlags<QPainter::RenderHint>::fromInt(hints));
}

//  int QTriangulatingStroker::vertexCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QTriangulatingStroker11vertexCountEv(
    const QTriangulatingStroker *self) {
  return self->vertexCount();
}

//  const float *QTriangulatingStroker::vertices() const
extern "C" Q_DECL_EXPORT
const float *ritual_ZNK21QTriangulatingStroker8verticesEv(
    const QTriangulatingStroker *self) {
  return self->vertices();
}

//  void QTriangulatingStroker::setInvScale(qreal invScale)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTriangulatingStroker11setInvScaleEd(
    QTriangulatingStroker *self,
    qreal invScale) {
  self->setInvScale(invScale);
}

//  void QTriangulatingStroker::emitLineSegment(float x, float y, float nx,
//      float ny)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTriangulatingStroker15emitLineSegmentEffff(
    QTriangulatingStroker *self,
    float x,
    float y,
    float nx,
    float ny) {
  self->emitLineSegment(x, y, nx, ny);
}

//  void QTriangulatingStroker::moveTo(const qreal *pts)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTriangulatingStroker6moveToEPKd(
    QTriangulatingStroker *self,
    const qreal *pts) {
  self->moveTo(pts);
}

//  void QTriangulatingStroker::lineTo(const qreal *pts)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTriangulatingStroker6lineToEPKd(
    QTriangulatingStroker *self,
    const qreal *pts) {
  self->lineTo(pts);
}

//  void QTriangulatingStroker::cubicTo(const qreal *pts)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTriangulatingStroker7cubicToEPKd(
    QTriangulatingStroker *self,
    const qreal *pts) {
  self->cubicTo(pts);
}

//  void QTriangulatingStroker::join(const qreal *pts)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTriangulatingStroker4joinEPKd(
    QTriangulatingStroker *self,
    const qreal *pts) {
  self->join(pts);
}

//  void QTriangulatingStroker::normalVector(float x1, float y1, float x2,
//      float y2, float *nx, float *ny)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTriangulatingStroker12normalVectorEffffPfS0_(
    QTriangulatingStroker *self,
    float x1,
    float y1,
    float x2,
    float y2,
    float *nx,
    float *ny) {
  self->normalVector(x1, y1, x2, y2, nx, ny);
}

//  void QTriangulatingStroker::endCap(const qreal *pts)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTriangulatingStroker6endCapEPKd(
    QTriangulatingStroker *self,
    const qreal *pts) {
  self->endCap(pts);
}

//  void QTriangulatingStroker::arcPoints(float cx, float cy, float fromX,
//      float fromY, float toX, float toY, QVarLengthArray<float> &points)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTriangulatingStroker9arcPointsEffffffR15QVarLengthArrayIfLx256EE(
    QTriangulatingStroker *self,
    float cx,
    float cy,
    float fromX,
    float fromY,
    float toX,
    float toY,
    QVarLengthArray<float> *points) {
  self->arcPoints(cx, cy, fromX, fromY, toX, toY, *points);
}

//  void QTriangulatingStroker::endCapOrJoinClosed(const qreal *start, const
//      qreal *cur, bool implicitClose, bool endsAtStart)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTriangulatingStroker18endCapOrJoinClosedEPKdS1_bb(
    QTriangulatingStroker *self,
    const qreal *start,
    const qreal *cur,
    bool implicitClose,
    bool endsAtStart) {
  self->endCapOrJoinClosed(start, cur, implicitClose, endsAtStart);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member float QTriangulatingStroker::m_cx
extern "C" Q_DECL_EXPORT
float ritual_get_21QTriangulatingStroker4m_cx(QTriangulatingStroker *self) {
  return self->m_cx;
}

//  writes the data member float QTriangulatingStroker::m_cx
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker4m_cx(
    QTriangulatingStroker *self,
    float value) {
  self->m_cx = value;
}

//  reads the data member float QTriangulatingStroker::m_cy
extern "C" Q_DECL_EXPORT
float ritual_get_21QTriangulatingStroker4m_cy(QTriangulatingStroker *self) {
  return self->m_cy;
}

//  writes the data member float QTriangulatingStroker::m_cy
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker4m_cy(
    QTriangulatingStroker *self,
    float value) {
  self->m_cy = value;
}

//  reads the data member float QTriangulatingStroker::m_nvx
extern "C" Q_DECL_EXPORT
float ritual_get_21QTriangulatingStroker5m_nvx(QTriangulatingStroker *self) {
  return self->m_nvx;
}

//  writes the data member float QTriangulatingStroker::m_nvx
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker5m_nvx(
    QTriangulatingStroker *self,
    float value) {
  self->m_nvx = value;
}

//  reads the data member float QTriangulatingStroker::m_nvy
extern "C" Q_DECL_EXPORT
float ritual_get_21QTriangulatingStroker5m_nvy(QTriangulatingStroker *self) {
  return self->m_nvy;
}

//  writes the data member float QTriangulatingStroker::m_nvy
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker5m_nvy(
    QTriangulatingStroker *self,
    float value) {
  self->m_nvy = value;
}

//  reads the data member float QTriangulatingStroker::m_width
extern "C" Q_DECL_EXPORT
float ritual_get_21QTriangulatingStroker7m_width(
    QTriangulatingStroker *self) {
  return self->m_width;
}

//  writes the data member float QTriangulatingStroker::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker7m_width(
    QTriangulatingStroker *self,
    float value) {
  self->m_width = value;
}

//  reads the data member qreal QTriangulatingStroker::m_miter_limit
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QTriangulatingStroker13m_miter_limit(
    QTriangulatingStroker *self) {
  return self->m_miter_limit;
}

//  writes the data member qreal QTriangulatingStroker::m_miter_limit
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker13m_miter_limit(
    QTriangulatingStroker *self,
    qreal value) {
  self->m_miter_limit = value;
}

//  reads the data member int QTriangulatingStroker::m_roundness
extern "C" Q_DECL_EXPORT
int ritual_get_21QTriangulatingStroker11m_roundness(
    QTriangulatingStroker *self) {
  return self->m_roundness;
}

//  writes the data member int QTriangulatingStroker::m_roundness
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker11m_roundness(
    QTriangulatingStroker *self,
    int value) {
  self->m_roundness = value;
}

//  reads the data member qreal QTriangulatingStroker::m_sin_theta
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QTriangulatingStroker11m_sin_theta(
    QTriangulatingStroker *self) {
  return self->m_sin_theta;
}

//  writes the data member qreal QTriangulatingStroker::m_sin_theta
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker11m_sin_theta(
    QTriangulatingStroker *self,
    qreal value) {
  self->m_sin_theta = value;
}

//  reads the data member qreal QTriangulatingStroker::m_cos_theta
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QTriangulatingStroker11m_cos_theta(
    QTriangulatingStroker *self) {
  return self->m_cos_theta;
}

//  writes the data member qreal QTriangulatingStroker::m_cos_theta
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker11m_cos_theta(
    QTriangulatingStroker *self,
    qreal value) {
  self->m_cos_theta = value;
}

//  reads the data member qreal QTriangulatingStroker::m_inv_scale
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QTriangulatingStroker11m_inv_scale(
    QTriangulatingStroker *self) {
  return self->m_inv_scale;
}

//  writes the data member qreal QTriangulatingStroker::m_inv_scale
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker11m_inv_scale(
    QTriangulatingStroker *self,
    qreal value) {
  self->m_inv_scale = value;
}

//  reads the data member float QTriangulatingStroker::m_curvyness_mul
extern "C" Q_DECL_EXPORT
float ritual_get_21QTriangulatingStroker15m_curvyness_mul(
    QTriangulatingStroker *self) {
  return self->m_curvyness_mul;
}

//  writes the data member float QTriangulatingStroker::m_curvyness_mul
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker15m_curvyness_mul(
    QTriangulatingStroker *self,
    float value) {
  self->m_curvyness_mul = value;
}

//  reads the data member float QTriangulatingStroker::m_curvyness_add
extern "C" Q_DECL_EXPORT
float ritual_get_21QTriangulatingStroker15m_curvyness_add(
    QTriangulatingStroker *self) {
  return self->m_curvyness_add;
}

//  writes the data member float QTriangulatingStroker::m_curvyness_add
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker15m_curvyness_add(
    QTriangulatingStroker *self,
    float value) {
  self->m_curvyness_add = value;
}

//  reads the data member Qt::PenJoinStyle
//      QTriangulatingStroker::m_join_style
extern "C" Q_DECL_EXPORT
Qt::PenJoinStyle ritual_get_21QTriangulatingStroker12m_join_style(
    QTriangulatingStroker *self) {
  return self->m_join_style;
}

//  writes the data member Qt::PenJoinStyle
//      QTriangulatingStroker::m_join_style
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker12m_join_style(
    QTriangulatingStroker *self,
    Qt::PenJoinStyle value) {
  self->m_join_style = value;
}

//  reads the data member Qt::PenCapStyle QTriangulatingStroker::m_cap_style
extern "C" Q_DECL_EXPORT
Qt::PenCapStyle ritual_get_21QTriangulatingStroker11m_cap_style(
    QTriangulatingStroker *self) {
  return self->m_cap_style;
}

//  writes the data member Qt::PenCapStyle QTriangulatingStroker::m_cap_style
extern "C" Q_DECL_EXPORT
void ritual_set_21QTriangulatingStroker11m_cap_style(
    QTriangulatingStroker *self,
    Qt::PenCapStyle value) {
  self->m_cap_style = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTriangulatingStroker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTriangulatingStroker() {
  return new QMetaType(QMetaType::fromType<QTriangulatingStroker>());
}
