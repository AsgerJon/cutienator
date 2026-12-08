//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/csshighlighter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/csshighlighter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::CssHighlightColors::~CssHighlightColors()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18CssHighlightColorsD1Ev(
    qdesigner_internal::CssHighlightColors *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>

//  qdesigner_internal::CssHighlightColors::CssHighlightColors()
extern "C" Q_DECL_EXPORT
qdesigner_internal::CssHighlightColors *ritual_ZN18qdesigner_internal18CssHighlightColorsC1Ev() {
  return new qdesigner_internal::CssHighlightColors();
}

//  qdesigner_internal::CssHighlightColors::CssHighlightColors(const
//      qdesigner_internal::CssHighlightColors &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::CssHighlightColors *ritual_ZN18qdesigner_internal18CssHighlightColorsC1ERKS0_(
    const qdesigner_internal::CssHighlightColors *other) {
  return new qdesigner_internal::CssHighlightColors(*other);
}

//  reads the data member QColor
//      qdesigner_internal::CssHighlightColors::selector
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18qdesigner_internal18CssHighlightColors8selector(
    qdesigner_internal::CssHighlightColors *self) {
  return &self->selector;
}

//  writes the data member QColor
//      qdesigner_internal::CssHighlightColors::selector
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18CssHighlightColors8selector(
    qdesigner_internal::CssHighlightColors *self,
    const QColor *value) {
  self->selector = *value;
}

//  reads the data member QColor
//      qdesigner_internal::CssHighlightColors::property
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18qdesigner_internal18CssHighlightColors8property(
    qdesigner_internal::CssHighlightColors *self) {
  return &self->property;
}

//  writes the data member QColor
//      qdesigner_internal::CssHighlightColors::property
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18CssHighlightColors8property(
    qdesigner_internal::CssHighlightColors *self,
    const QColor *value) {
  self->property = *value;
}

//  reads the data member QColor
//      qdesigner_internal::CssHighlightColors::value
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18qdesigner_internal18CssHighlightColors5value(
    qdesigner_internal::CssHighlightColors *self) {
  return &self->value;
}

//  writes the data member QColor
//      qdesigner_internal::CssHighlightColors::value
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18CssHighlightColors5value(
    qdesigner_internal::CssHighlightColors *self,
    const QColor *value) {
  self->value = *value;
}

//  reads the data member QColor
//      qdesigner_internal::CssHighlightColors::pseudo1
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18qdesigner_internal18CssHighlightColors7pseudo1(
    qdesigner_internal::CssHighlightColors *self) {
  return &self->pseudo1;
}

//  writes the data member QColor
//      qdesigner_internal::CssHighlightColors::pseudo1
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18CssHighlightColors7pseudo1(
    qdesigner_internal::CssHighlightColors *self,
    const QColor *value) {
  self->pseudo1 = *value;
}

//  reads the data member QColor
//      qdesigner_internal::CssHighlightColors::pseudo2
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18qdesigner_internal18CssHighlightColors7pseudo2(
    qdesigner_internal::CssHighlightColors *self) {
  return &self->pseudo2;
}

//  writes the data member QColor
//      qdesigner_internal::CssHighlightColors::pseudo2
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18CssHighlightColors7pseudo2(
    qdesigner_internal::CssHighlightColors *self,
    const QColor *value) {
  self->pseudo2 = *value;
}

//  reads the data member QColor
//      qdesigner_internal::CssHighlightColors::quote
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18qdesigner_internal18CssHighlightColors5quote(
    qdesigner_internal::CssHighlightColors *self) {
  return &self->quote;
}

//  writes the data member QColor
//      qdesigner_internal::CssHighlightColors::quote
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18CssHighlightColors5quote(
    qdesigner_internal::CssHighlightColors *self,
    const QColor *value) {
  self->quote = *value;
}

//  reads the data member QColor
//      qdesigner_internal::CssHighlightColors::comment
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18qdesigner_internal18CssHighlightColors7comment(
    qdesigner_internal::CssHighlightColors *self) {
  return &self->comment;
}

//  writes the data member QColor
//      qdesigner_internal::CssHighlightColors::comment
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18CssHighlightColors7comment(
    qdesigner_internal::CssHighlightColors *self,
    const QColor *value) {
  self->comment = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::CssHighlightColors, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_CssHighlightColors() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::CssHighlightColors>());
}
