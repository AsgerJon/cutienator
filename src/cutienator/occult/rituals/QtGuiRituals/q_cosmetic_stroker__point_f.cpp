//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcosmeticstroker_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qcosmeticstroker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCosmeticStroker::PointF::~PointF()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCosmeticStroker6PointFD1Ev(QCosmeticStroker::PointF *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCosmeticStroker::PointF::PointF()
extern "C" Q_DECL_EXPORT
QCosmeticStroker::PointF *ritual_ZN16QCosmeticStroker6PointFC1Ev() {
  return new QCosmeticStroker::PointF();
}

//  QCosmeticStroker::PointF::PointF(const QCosmeticStroker::PointF &other)
extern "C" Q_DECL_EXPORT
QCosmeticStroker::PointF *ritual_ZN16QCosmeticStroker6PointFC1ERKS0_(
    const QCosmeticStroker::PointF *other) {
  return new QCosmeticStroker::PointF(*other);
}

//  reads the data member qreal QCosmeticStroker::PointF::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QCosmeticStroker6PointF1x(
    QCosmeticStroker::PointF *self) {
  return self->x;
}

//  writes the data member qreal QCosmeticStroker::PointF::x
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker6PointF1x(
    QCosmeticStroker::PointF *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal QCosmeticStroker::PointF::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QCosmeticStroker6PointF1y(
    QCosmeticStroker::PointF *self) {
  return self->y;
}

//  writes the data member qreal QCosmeticStroker::PointF::y
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker6PointF1y(
    QCosmeticStroker::PointF *self,
    qreal value) {
  self->y = value;
}
