//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qvectorpath_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qvectorpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRealRect::~QRealRect()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRealRectD1Ev(QRealRect *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRealRect::QRealRect()
extern "C" Q_DECL_EXPORT
QRealRect *ritual_ZN9QRealRectC1Ev() {
  return new QRealRect();
}

//  QRealRect::QRealRect(const QRealRect &other)
extern "C" Q_DECL_EXPORT
QRealRect *ritual_ZN9QRealRectC1ERKS_(const QRealRect *other) {
  return new QRealRect(*other);
}

//  reads the data member qreal QRealRect::x1
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QRealRect2x1(QRealRect *self) {
  return self->x1;
}

//  writes the data member qreal QRealRect::x1
extern "C" Q_DECL_EXPORT
void ritual_set_9QRealRect2x1(QRealRect *self, qreal value) {
  self->x1 = value;
}

//  reads the data member qreal QRealRect::y1
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QRealRect2y1(QRealRect *self) {
  return self->y1;
}

//  writes the data member qreal QRealRect::y1
extern "C" Q_DECL_EXPORT
void ritual_set_9QRealRect2y1(QRealRect *self, qreal value) {
  self->y1 = value;
}

//  reads the data member qreal QRealRect::x2
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QRealRect2x2(QRealRect *self) {
  return self->x2;
}

//  writes the data member qreal QRealRect::x2
extern "C" Q_DECL_EXPORT
void ritual_set_9QRealRect2x2(QRealRect *self, qreal value) {
  self->x2 = value;
}

//  reads the data member qreal QRealRect::y2
extern "C" Q_DECL_EXPORT
qreal ritual_get_9QRealRect2y2(QRealRect *self) {
  return self->y2;
}

//  writes the data member qreal QRealRect::y2
extern "C" Q_DECL_EXPORT
void ritual_set_9QRealRect2y2(QRealRect *self, qreal value) {
  self->y2 = value;
}
