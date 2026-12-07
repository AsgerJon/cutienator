//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpaint_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpaint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCPaint::~QCPaint()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QCPaintD1Ev(QCPaint *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qtransform.h>

//  QCPaint::QCPaint()
extern "C" Q_DECL_EXPORT
QCPaint *ritual_ZN7QCPaintC1Ev() {
  return new QCPaint();
}

//  QCPaint::QCPaint(const QCPaint &other)
extern "C" Q_DECL_EXPORT
QCPaint *ritual_ZN7QCPaintC1ERKS_(const QCPaint *other) {
  return new QCPaint(*other);
}

//  reads the data member QTransform QCPaint::transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_7QCPaint9transform(QCPaint *self) {
  return &self->transform;
}

//  writes the data member QTransform QCPaint::transform
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPaint9transform(QCPaint *self, const QTransform *value) {
  self->transform = *value;
}

//  reads the data member QCColor QCPaint::innerColor
extern "C" Q_DECL_EXPORT
QCColor *ritual_get_7QCPaint10innerColor(QCPaint *self) {
  return &self->innerColor;
}

//  writes the data member QCColor QCPaint::innerColor
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPaint10innerColor(QCPaint *self, const QCColor *value) {
  self->innerColor = *value;
}

//  reads the data member QCColor QCPaint::outerColor
extern "C" Q_DECL_EXPORT
QCColor *ritual_get_7QCPaint10outerColor(QCPaint *self) {
  return &self->outerColor;
}

//  writes the data member QCColor QCPaint::outerColor
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPaint10outerColor(QCPaint *self, const QCColor *value) {
  self->outerColor = *value;
}

//  reads the data member QCanvasBrushType QCPaint::brushType
extern "C" Q_DECL_EXPORT
QCanvasBrushType ritual_get_7QCPaint9brushType(QCPaint *self) {
  return self->brushType;
}

//  writes the data member QCanvasBrushType QCPaint::brushType
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPaint9brushType(QCPaint *self, QCanvasBrushType value) {
  self->brushType = value;
}

//  reads the data member int QCPaint::imageId
extern "C" Q_DECL_EXPORT
int ritual_get_7QCPaint7imageId(QCPaint *self) {
  return self->imageId;
}

//  writes the data member int QCPaint::imageId
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPaint7imageId(QCPaint *self, int value) {
  self->imageId = value;
}

//  reads the data member float QCPaint::radius
extern "C" Q_DECL_EXPORT
float ritual_get_7QCPaint6radius(QCPaint *self) {
  return self->radius;
}

//  writes the data member float QCPaint::radius
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPaint6radius(QCPaint *self, float value) {
  self->radius = value;
}

//  reads the data member float QCPaint::feather
extern "C" Q_DECL_EXPORT
float ritual_get_7QCPaint7feather(QCPaint *self) {
  return self->feather;
}

//  writes the data member float QCPaint::feather
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPaint7feather(QCPaint *self, float value) {
  self->feather = value;
}

//  reads the data member float QCPaint::alpha
extern "C" Q_DECL_EXPORT
float ritual_get_7QCPaint5alpha(QCPaint *self) {
  return self->alpha;
}

//  writes the data member float QCPaint::alpha
extern "C" Q_DECL_EXPORT
void ritual_set_7QCPaint5alpha(QCPaint *self, float value) {
  self->alpha = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCPaint, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCPaint() {
  return new QMetaType(QMetaType::fromType<QCPaint>());
}
