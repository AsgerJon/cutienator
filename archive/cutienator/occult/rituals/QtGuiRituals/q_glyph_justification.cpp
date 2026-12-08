//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGlyphJustification::QGlyphJustification()
extern "C" Q_DECL_EXPORT
QGlyphJustification *ritual_ZN19QGlyphJustificationC1Ev() {
  return new QGlyphJustification();
}

//  QGlyphJustification::~QGlyphJustification()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGlyphJustificationD1Ev(QGlyphJustification *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGlyphJustification::QGlyphJustification(const QGlyphJustification
//      &other)
extern "C" Q_DECL_EXPORT
QGlyphJustification *ritual_ZN19QGlyphJustificationC1ERKS_(
    const QGlyphJustification *other) {
  return new QGlyphJustification(*other);
}

//  reads the data member uint QGlyphJustification::type
extern "C" Q_DECL_EXPORT
uint ritual_get_19QGlyphJustification4type(QGlyphJustification *self) {
  return self->type;
}

//  writes the data member uint QGlyphJustification::type
extern "C" Q_DECL_EXPORT
void ritual_set_19QGlyphJustification4type(
    QGlyphJustification *self,
    uint value) {
  self->type = value;
}

//  reads the data member uint QGlyphJustification::nKashidas
extern "C" Q_DECL_EXPORT
uint ritual_get_19QGlyphJustification9nKashidas(QGlyphJustification *self) {
  return self->nKashidas;
}

//  writes the data member uint QGlyphJustification::nKashidas
extern "C" Q_DECL_EXPORT
void ritual_set_19QGlyphJustification9nKashidas(
    QGlyphJustification *self,
    uint value) {
  self->nKashidas = value;
}

//  reads the data member uint QGlyphJustification::space_18d6
extern "C" Q_DECL_EXPORT
uint ritual_get_19QGlyphJustification10space_18d6(
    QGlyphJustification *self) {
  return self->space_18d6;
}

//  writes the data member uint QGlyphJustification::space_18d6
extern "C" Q_DECL_EXPORT
void ritual_set_19QGlyphJustification10space_18d6(
    QGlyphJustification *self,
    uint value) {
  self->space_18d6 = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGlyphJustification, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGlyphJustification() {
  return new QMetaType(QMetaType::fromType<QGlyphJustification>());
}
