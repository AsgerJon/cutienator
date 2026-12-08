//  Written by dev_tooling.RitualGenerator from the records of QtCanvasPainte
//  r/6.12.0/QtCanvasPainter/private/qcdistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcdistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qrawfont.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcdistancefieldglyphcache_p.h>
#include <QtCanvasPainter/private/qcanvaspainter_p.h>
#include <QtGui/private/qrawfont_p.h>
#include <cmath>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcanvaspainter/src/canvaspainter/engine/qcdistancefieldglyphcache.cpp, line 425, as _ZN25QCDistanceFieldGlyphCache7FontKeyC1ERK8QRawFont
inline QCDistanceFieldGlyphCache::FontKey::FontKey(const QRawFont &font)
{
    QFontEngine *fe = QRawFontPrivate::get(font)->fontEngine;
    if (fe != nullptr)
        faceId = fe->faceId();
    style = font.style();
    weight = font.weight();
    if (faceId.filename.isEmpty()) {
        familyName = font.familyName();
        styleName = font.styleName();
    }
}
//  -----------------------------------------------------------------------

//  QCDistanceFieldGlyphCache::FontKey::FontKey(const QRawFont &font)
extern "C" Q_DECL_EXPORT
QCDistanceFieldGlyphCache::FontKey *ritual_ZN25QCDistanceFieldGlyphCache7FontKeyC1ERK8QRawFont(
    const QRawFont *font) {
  return new QCDistanceFieldGlyphCache::FontKey(*font);
}

//  QCDistanceFieldGlyphCache::FontKey::~FontKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCDistanceFieldGlyphCache7FontKeyD1Ev(
    QCDistanceFieldGlyphCache::FontKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/private/qfontengine_p.h>
#include <QtCore/qstring.h>

//  QCDistanceFieldGlyphCache::FontKey::FontKey(const
//      QCDistanceFieldGlyphCache::FontKey &other)
extern "C" Q_DECL_EXPORT
QCDistanceFieldGlyphCache::FontKey *ritual_ZN25QCDistanceFieldGlyphCache7FontKeyC1ERKS0_(
    const QCDistanceFieldGlyphCache::FontKey *other) {
  return new QCDistanceFieldGlyphCache::FontKey(*other);
}

//  reads the data member QFontEngine::FaceId
//      QCDistanceFieldGlyphCache::FontKey::faceId
extern "C" Q_DECL_EXPORT
QFontEngine::FaceId *ritual_get_25QCDistanceFieldGlyphCache7FontKey6faceId(
    QCDistanceFieldGlyphCache::FontKey *self) {
  return &self->faceId;
}

//  writes the data member QFontEngine::FaceId
//      QCDistanceFieldGlyphCache::FontKey::faceId
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache7FontKey6faceId(
    QCDistanceFieldGlyphCache::FontKey *self,
    const QFontEngine::FaceId *value) {
  self->faceId = *value;
}

//  reads the data member QFont::Style
//      QCDistanceFieldGlyphCache::FontKey::style
extern "C" Q_DECL_EXPORT
QFont::Style ritual_get_25QCDistanceFieldGlyphCache7FontKey5style(
    QCDistanceFieldGlyphCache::FontKey *self) {
  return self->style;
}

//  writes the data member QFont::Style
//      QCDistanceFieldGlyphCache::FontKey::style
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache7FontKey5style(
    QCDistanceFieldGlyphCache::FontKey *self,
    QFont::Style value) {
  self->style = value;
}

//  reads the data member int QCDistanceFieldGlyphCache::FontKey::weight
extern "C" Q_DECL_EXPORT
int ritual_get_25QCDistanceFieldGlyphCache7FontKey6weight(
    QCDistanceFieldGlyphCache::FontKey *self) {
  return self->weight;
}

//  writes the data member int QCDistanceFieldGlyphCache::FontKey::weight
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache7FontKey6weight(
    QCDistanceFieldGlyphCache::FontKey *self,
    int value) {
  self->weight = value;
}

//  reads the data member QString
//      QCDistanceFieldGlyphCache::FontKey::familyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QCDistanceFieldGlyphCache7FontKey10familyName(
    QCDistanceFieldGlyphCache::FontKey *self) {
  return new QString(self->familyName);
}

//  writes the data member QString
//      QCDistanceFieldGlyphCache::FontKey::familyName
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache7FontKey10familyName(
    QCDistanceFieldGlyphCache::FontKey *self,
    const QString *value) {
  self->familyName = *value;
}

//  reads the data member QString
//      QCDistanceFieldGlyphCache::FontKey::styleName
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QCDistanceFieldGlyphCache7FontKey9styleName(
    QCDistanceFieldGlyphCache::FontKey *self) {
  return new QString(self->styleName);
}

//  writes the data member QString
//      QCDistanceFieldGlyphCache::FontKey::styleName
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache7FontKey9styleName(
    QCDistanceFieldGlyphCache::FontKey *self,
    const QString *value) {
  self->styleName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCDistanceFieldGlyphCache::FontKey, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCDistanceFieldGlyphCache_FontKey() {
  return new QMetaType(QMetaType::fromType<QCDistanceFieldGlyphCache::FontKey>());
}
