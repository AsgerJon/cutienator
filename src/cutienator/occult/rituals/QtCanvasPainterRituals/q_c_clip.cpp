//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengineutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCClip::~QCClip()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QCClipD1Ev(QCClip *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qtransform.h>
#include <QtCore/qrect.h>

//  QCClip::QCClip()
extern "C" Q_DECL_EXPORT
QCClip *ritual_ZN6QCClipC1Ev() {
  return new QCClip();
}

//  QCClip::QCClip(const QCClip &other)
extern "C" Q_DECL_EXPORT
QCClip *ritual_ZN6QCClipC1ERKS_(const QCClip *other) {
  return new QCClip(*other);
}

//  reads the data member QTransform QCClip::transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_6QCClip9transform(QCClip *self) {
  return &self->transform;
}

//  writes the data member QTransform QCClip::transform
extern "C" Q_DECL_EXPORT
void ritual_set_6QCClip9transform(QCClip *self, const QTransform *value) {
  self->transform = *value;
}

//  reads the data member QRectF QCClip::rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_6QCClip4rect(QCClip *self) {
  return &self->rect;
}

//  writes the data member QRectF QCClip::rect
extern "C" Q_DECL_EXPORT
void ritual_set_6QCClip4rect(QCClip *self, const QRectF *value) {
  self->rect = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCClip, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCClip() {
  return new QMetaType(QMetaType::fromType<QCClip>());
}
