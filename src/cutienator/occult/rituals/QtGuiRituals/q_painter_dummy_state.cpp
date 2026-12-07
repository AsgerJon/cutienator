//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpainter_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpainter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPainterDummyState::~QPainterDummyState()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPainterDummyStateD1Ev(QPainterDummyState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qfont.h>
#include <QtGui/qpen.h>
#include <QtGui/qbrush.h>
#include <QtGui/qtransform.h>

//  QPainterDummyState::QPainterDummyState()
extern "C" Q_DECL_EXPORT
QPainterDummyState *ritual_ZN18QPainterDummyStateC1Ev() {
  return new QPainterDummyState();
}

//  QPainterDummyState::QPainterDummyState(const QPainterDummyState &other)
extern "C" Q_DECL_EXPORT
QPainterDummyState *ritual_ZN18QPainterDummyStateC1ERKS_(
    const QPainterDummyState *other) {
  return new QPainterDummyState(*other);
}

//  reads the data member QFont QPainterDummyState::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_18QPainterDummyState4font(QPainterDummyState *self) {
  return &self->font;
}

//  writes the data member QFont QPainterDummyState::font
extern "C" Q_DECL_EXPORT
void ritual_set_18QPainterDummyState4font(
    QPainterDummyState *self,
    const QFont *value) {
  self->font = *value;
}

//  reads the data member QPen QPainterDummyState::pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_18QPainterDummyState3pen(QPainterDummyState *self) {
  return &self->pen;
}

//  writes the data member QPen QPainterDummyState::pen
extern "C" Q_DECL_EXPORT
void ritual_set_18QPainterDummyState3pen(
    QPainterDummyState *self,
    const QPen *value) {
  self->pen = *value;
}

//  reads the data member QBrush QPainterDummyState::brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_18QPainterDummyState5brush(QPainterDummyState *self) {
  return &self->brush;
}

//  writes the data member QBrush QPainterDummyState::brush
extern "C" Q_DECL_EXPORT
void ritual_set_18QPainterDummyState5brush(
    QPainterDummyState *self,
    const QBrush *value) {
  self->brush = *value;
}

//  reads the data member QTransform QPainterDummyState::transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_18QPainterDummyState9transform(
    QPainterDummyState *self) {
  return &self->transform;
}

//  writes the data member QTransform QPainterDummyState::transform
extern "C" Q_DECL_EXPORT
void ritual_set_18QPainterDummyState9transform(
    QPainterDummyState *self,
    const QTransform *value) {
  self->transform = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPainterDummyState, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPainterDummyState() {
  return new QMetaType(QMetaType::fromType<QPainterDummyState>());
}
