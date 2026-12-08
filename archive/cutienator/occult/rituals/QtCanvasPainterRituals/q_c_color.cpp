//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpaint_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpaint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCColor::~QCColor()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QCColorD1Ev(QCColor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCColor::QCColor()
extern "C" Q_DECL_EXPORT
QCColor *ritual_ZN7QCColorC1Ev() {
  return new QCColor();
}

//  QCColor::QCColor(const QCColor &other)
extern "C" Q_DECL_EXPORT
QCColor *ritual_ZN7QCColorC1ERKS_(const QCColor *other) {
  return new QCColor(*other);
}

//  reads the data member float QCColor::r
extern "C" Q_DECL_EXPORT
float ritual_get_7QCColor1r(QCColor *self) {
  return self->r;
}

//  writes the data member float QCColor::r
extern "C" Q_DECL_EXPORT
void ritual_set_7QCColor1r(QCColor *self, float value) {
  self->r = value;
}

//  reads the data member float QCColor::g
extern "C" Q_DECL_EXPORT
float ritual_get_7QCColor1g(QCColor *self) {
  return self->g;
}

//  writes the data member float QCColor::g
extern "C" Q_DECL_EXPORT
void ritual_set_7QCColor1g(QCColor *self, float value) {
  self->g = value;
}

//  reads the data member float QCColor::b
extern "C" Q_DECL_EXPORT
float ritual_get_7QCColor1b(QCColor *self) {
  return self->b;
}

//  writes the data member float QCColor::b
extern "C" Q_DECL_EXPORT
void ritual_set_7QCColor1b(QCColor *self, float value) {
  self->b = value;
}

//  reads the data member float QCColor::a
extern "C" Q_DECL_EXPORT
float ritual_get_7QCColor1a(QCColor *self) {
  return self->a;
}

//  writes the data member float QCColor::a
extern "C" Q_DECL_EXPORT
void ritual_set_7QCColor1a(QCColor *self, float value) {
  self->a = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCColor, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCColor() {
  return new QMetaType(QMetaType::fromType<QCColor>());
}
