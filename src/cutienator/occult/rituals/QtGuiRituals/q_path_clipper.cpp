//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpathclipper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpathclipper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>
#include <QtCore/qrect.h>

//  QPathClipper::QPathClipper(const QPainterPath &subject, const
//      QPainterPath &clip)
extern "C" Q_DECL_EXPORT
QPathClipper *ritual_ZN12QPathClipperC1ERK12QPainterPathS2_(
    const QPainterPath *subject,
    const QPainterPath *clip) {
  return new QPathClipper(*subject, *clip);
}

//  QPainterPath QPathClipper::clip(Operation op)
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZN12QPathClipper4clipENS_9OperationE(
    QPathClipper *self,
    QPathClipper::Operation op) {
  return new QPainterPath(self->clip(op));
}

//  bool QPathClipper::intersect()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QPathClipper9intersectEv(QPathClipper *self) {
  return self->intersect();
}

//  bool QPathClipper::contains()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QPathClipper8containsEv(QPathClipper *self) {
  return self->contains();
}

//  bool QPathClipper::pathToRect(const QPainterPath &path, QRectF *rect)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QPathClipper10pathToRectERK12QPainterPathP6QRectF(
    const QPainterPath *path,
    QRectF *rect) {
  return QPathClipper::pathToRect(*path, rect);
}

//  QPainterPath QPathClipper::intersect(const QPainterPath &path, const
//      QRectF &rect)
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZN12QPathClipper9intersectERK12QPainterPathRK6QRectF(
    const QPainterPath *path,
    const QRectF *rect) {
  return new QPainterPath(QPathClipper::intersect(*path, *rect));
}

//  bool QPathClipper::handleCrossingEdges(QWingedEdge &list, qreal y,
//      ClipperMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QPathClipper19handleCrossingEdgesER11QWingedEdgedNS_11ClipperModeE(
    QPathClipper *self,
    QWingedEdge *list,
    qreal y,
    QPathClipper::ClipperMode mode) {
  return self->handleCrossingEdges(*list, y, mode);
}

//  bool QPathClipper::doClip(QWingedEdge &list, ClipperMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QPathClipper6doClipER11QWingedEdgeNS_11ClipperModeE(
    QPathClipper *self,
    QWingedEdge *list,
    QPathClipper::ClipperMode mode) {
  return self->doClip(*list, mode);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPainterPath QPathClipper::subjectPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_12QPathClipper11subjectPath(QPathClipper *self) {
  return &self->subjectPath;
}

//  writes the data member QPainterPath QPathClipper::subjectPath
extern "C" Q_DECL_EXPORT
void ritual_set_12QPathClipper11subjectPath(
    QPathClipper *self,
    const QPainterPath *value) {
  self->subjectPath = *value;
}

//  reads the data member QPainterPath QPathClipper::clipPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_12QPathClipper8clipPath(QPathClipper *self) {
  return &self->clipPath;
}

//  writes the data member QPainterPath QPathClipper::clipPath
extern "C" Q_DECL_EXPORT
void ritual_set_12QPathClipper8clipPath(
    QPathClipper *self,
    const QPainterPath *value) {
  self->clipPath = *value;
}

//  reads the data member Operation QPathClipper::op
extern "C" Q_DECL_EXPORT
QPathClipper::Operation ritual_get_12QPathClipper2op(QPathClipper *self) {
  return self->op;
}

//  writes the data member Operation QPathClipper::op
extern "C" Q_DECL_EXPORT
void ritual_set_12QPathClipper2op(
    QPathClipper *self,
    QPathClipper::Operation value) {
  self->op = value;
}

//  reads the data member int QPathClipper::aMask
extern "C" Q_DECL_EXPORT
int ritual_get_12QPathClipper5aMask(QPathClipper *self) {
  return self->aMask;
}

//  writes the data member int QPathClipper::aMask
extern "C" Q_DECL_EXPORT
void ritual_set_12QPathClipper5aMask(QPathClipper *self, int value) {
  self->aMask = value;
}

//  reads the data member int QPathClipper::bMask
extern "C" Q_DECL_EXPORT
int ritual_get_12QPathClipper5bMask(QPathClipper *self) {
  return self->bMask;
}

//  writes the data member int QPathClipper::bMask
extern "C" Q_DECL_EXPORT
void ritual_set_12QPathClipper5bMask(QPathClipper *self, int value) {
  self->bMask = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPathClipper, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPathClipper() {
  return new QMetaType(QMetaType::fromType<QPathClipper>());
}
