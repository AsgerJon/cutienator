//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengineutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCPoint::~QCPoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QCPointD1Ev(QCPoint *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCPoint::QCPoint()
extern "C" Q_DECL_EXPORT
QCPoint *ritual_ZN7QCPointC1Ev() {
  return new QCPoint();
}

//  QCPoint::QCPoint(const QCPoint &other)
extern "C" Q_DECL_EXPORT
QCPoint *ritual_ZN7QCPointC1ERKS_(const QCPoint *other) {
  return new QCPoint(*other);
}

//  reads the data member float QCPoint::x
extern "C" Q_DECL_EXPORT
float ritual_get_7QCPoint1x(QCPoint *self) {
  return self->x;
}

//  writes the data member float QCPoint::x
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPoint1x(QCPoint *self, float value) {
  self->x = value;
}

//  reads the data member float QCPoint::y
extern "C" Q_DECL_EXPORT
float ritual_get_7QCPoint1y(QCPoint *self) {
  return self->y;
}

//  writes the data member float QCPoint::y
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPoint1y(QCPoint *self, float value) {
  self->y = value;
}

//  reads the data member float QCPoint::dx
extern "C" Q_DECL_EXPORT
float ritual_get_7QCPoint2dx(QCPoint *self) {
  return self->dx;
}

//  writes the data member float QCPoint::dx
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPoint2dx(QCPoint *self, float value) {
  self->dx = value;
}

//  reads the data member float QCPoint::dy
extern "C" Q_DECL_EXPORT
float ritual_get_7QCPoint2dy(QCPoint *self) {
  return self->dy;
}

//  writes the data member float QCPoint::dy
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPoint2dy(QCPoint *self, float value) {
  self->dy = value;
}

//  reads the data member float QCPoint::len
extern "C" Q_DECL_EXPORT
float ritual_get_7QCPoint3len(QCPoint *self) {
  return self->len;
}

//  writes the data member float QCPoint::len
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPoint3len(QCPoint *self, float value) {
  self->len = value;
}

//  reads the data member float QCPoint::dmx
extern "C" Q_DECL_EXPORT
float ritual_get_7QCPoint3dmx(QCPoint *self) {
  return self->dmx;
}

//  writes the data member float QCPoint::dmx
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPoint3dmx(QCPoint *self, float value) {
  self->dmx = value;
}

//  reads the data member float QCPoint::dmy
extern "C" Q_DECL_EXPORT
float ritual_get_7QCPoint3dmy(QCPoint *self) {
  return self->dmy;
}

//  writes the data member float QCPoint::dmy
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPoint3dmy(QCPoint *self, float value) {
  self->dmy = value;
}

//  reads the data member quint8 QCPoint::flags
extern "C" Q_DECL_EXPORT
quint8 ritual_get_7QCPoint5flags(QCPoint *self) {
  return self->flags;
}

//  writes the data member quint8 QCPoint::flags
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPoint5flags(QCPoint *self, quint8 value) {
  self->flags = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCPoint, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCPoint() {
  return new QMetaType(QMetaType::fromType<QCPoint>());
}
