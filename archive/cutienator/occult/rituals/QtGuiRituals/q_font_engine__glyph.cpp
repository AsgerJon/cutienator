//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFontEngine::Glyph::Glyph()
extern "C" Q_DECL_EXPORT
QFontEngine::Glyph *ritual_ZN11QFontEngine5GlyphC1Ev() {
  return new QFontEngine::Glyph();
}

//  QFontEngine::Glyph::~Glyph()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine5GlyphD1Ev(QFontEngine::Glyph *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member short QFontEngine::Glyph::linearAdvance
extern "C" Q_DECL_EXPORT
short ritual_get_11QFontEngine5Glyph13linearAdvance(
    QFontEngine::Glyph *self) {
  return self->linearAdvance;
}

//  writes the data member short QFontEngine::Glyph::linearAdvance
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine5Glyph13linearAdvance(
    QFontEngine::Glyph *self,
    short value) {
  self->linearAdvance = value;
}

//  reads the data member unsigned short QFontEngine::Glyph::width
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_11QFontEngine5Glyph5width(
    QFontEngine::Glyph *self) {
  return self->width;
}

//  writes the data member unsigned short QFontEngine::Glyph::width
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine5Glyph5width(
    QFontEngine::Glyph *self,
    unsigned short value) {
  self->width = value;
}

//  reads the data member unsigned short QFontEngine::Glyph::height
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_11QFontEngine5Glyph6height(
    QFontEngine::Glyph *self) {
  return self->height;
}

//  writes the data member unsigned short QFontEngine::Glyph::height
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine5Glyph6height(
    QFontEngine::Glyph *self,
    unsigned short value) {
  self->height = value;
}

//  reads the data member short QFontEngine::Glyph::x
extern "C" Q_DECL_EXPORT
short ritual_get_11QFontEngine5Glyph1x(QFontEngine::Glyph *self) {
  return self->x;
}

//  writes the data member short QFontEngine::Glyph::x
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine5Glyph1x(
    QFontEngine::Glyph *self,
    short value) {
  self->x = value;
}

//  reads the data member short QFontEngine::Glyph::y
extern "C" Q_DECL_EXPORT
short ritual_get_11QFontEngine5Glyph1y(QFontEngine::Glyph *self) {
  return self->y;
}

//  writes the data member short QFontEngine::Glyph::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine5Glyph1y(
    QFontEngine::Glyph *self,
    short value) {
  self->y = value;
}

//  reads the data member short QFontEngine::Glyph::advance
extern "C" Q_DECL_EXPORT
short ritual_get_11QFontEngine5Glyph7advance(QFontEngine::Glyph *self) {
  return self->advance;
}

//  writes the data member short QFontEngine::Glyph::advance
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine5Glyph7advance(
    QFontEngine::Glyph *self,
    short value) {
  self->advance = value;
}

//  reads the data member signed char QFontEngine::Glyph::format
extern "C" Q_DECL_EXPORT
signed char ritual_get_11QFontEngine5Glyph6format(QFontEngine::Glyph *self) {
  return self->format;
}

//  writes the data member signed char QFontEngine::Glyph::format
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine5Glyph6format(
    QFontEngine::Glyph *self,
    signed char value) {
  self->format = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontEngine::Glyph, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontEngine_Glyph() {
  return new QMetaType(QMetaType::fromType<QFontEngine::Glyph>());
}
