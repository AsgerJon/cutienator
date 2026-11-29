//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcosmeticstroker_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qcosmeticstroker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCosmeticStroker::Point::~Point()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCosmeticStroker5PointD1Ev(QCosmeticStroker::Point *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCosmeticStroker::Point::Point()
extern "C" Q_DECL_EXPORT
QCosmeticStroker::Point *ritual_ZN16QCosmeticStroker5PointC1Ev() {
  return new QCosmeticStroker::Point();
}

//  QCosmeticStroker::Point::Point(const QCosmeticStroker::Point &other)
extern "C" Q_DECL_EXPORT
QCosmeticStroker::Point *ritual_ZN16QCosmeticStroker5PointC1ERKS0_(
    const QCosmeticStroker::Point *other) {
  return new QCosmeticStroker::Point(*other);
}

//  reads the data member int QCosmeticStroker::Point::x
extern "C" Q_DECL_EXPORT
int ritual_get_16QCosmeticStroker5Point1x(QCosmeticStroker::Point *self) {
  return self->x;
}

//  writes the data member int QCosmeticStroker::Point::x
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker5Point1x(
    QCosmeticStroker::Point *self,
    int value) {
  self->x = value;
}

//  reads the data member int QCosmeticStroker::Point::y
extern "C" Q_DECL_EXPORT
int ritual_get_16QCosmeticStroker5Point1y(QCosmeticStroker::Point *self) {
  return self->y;
}

//  writes the data member int QCosmeticStroker::Point::y
extern "C" Q_DECL_EXPORT
void ritual_set_16QCosmeticStroker5Point1y(
    QCosmeticStroker::Point *self,
    int value) {
  self->y = value;
}
