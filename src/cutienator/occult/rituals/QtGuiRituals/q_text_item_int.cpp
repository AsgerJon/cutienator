//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtextformat.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qflatmap_p.h>
#include <QtGui/private/qtguiglobal_p.h>
#include <QtCore/qdebug.h>
#include <QtGui/qtextformat.h>
#include <QtGui/private/qtextformat_p.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtGui/private/qabstracttextdocumentlayout_p.h>
#include <QtGui/qtextlayout.h>
#include <QtCore/qtextboundaryfinder.h>
#include <QtCore/private/qunicodetables_p.h>
#include <QtCore/qvarlengtharray.h>
#include <QtGui/qfont.h>
#include <QtGui/private/qfont_p.h>
#include <QtGui/private/qfontengine_p.h>
#include <QtCore/qstring.h>
#include <QtGui/private/qtextdocument_p.h>
#include <QtGui/qrawfont.h>
#include <QtGui/private/qrawfont_p.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qinputmethod.h>
#include <QtCore/qlocale.h>
#include <algorithm>
#include <stdlib.h>
#if QT_CONFIG(harfbuzz)
#include <QtGui/private/qharfbuzzng_p.h>
#endif
#if !defined(QT_NO_EMOJISEGMENTER)
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/text/qtextengine.cpp, line 3963, as _ZN12QTextItemIntC1ERK11QScriptItemP5QFontRK15QTextCharFormat
inline QTextItemInt::QTextItemInt(const QScriptItem &si, QFont *font, const QTextCharFormat &format)
    : charFormat(format),
      f(font),
      fontEngine(font->d->engineForScript(si.analysis.script))
{
    Q_ASSERT(fontEngine);

    initWithScriptItem(si);
}

//  from src/gui/text/qtextengine.cpp, line 3973, as _ZN12QTextItemIntC1ERK12QGlyphLayoutP5QFontPK5QChariP11QFontEngineRK15QTextCharFormat
inline QTextItemInt::QTextItemInt(const QGlyphLayout &g, QFont *font, const QChar *chars_, int numChars, QFontEngine *fe, const QTextCharFormat &format)
    : charFormat(format),
      num_chars(numChars),
      chars(chars_),
      f(font),
      glyphs(g),
      fontEngine(fe)
{
}

//  from src/gui/text/qtextengine.cpp, line 4011, as _ZNK12QTextItemInt7midItemEP11QFontEngineii
inline QTextItemInt QTextItemInt::midItem(QFontEngine *fontEngine, int firstGlyphIndex, int numGlyphs) const
{
    QTextItemInt ti = *this;
    const int end = firstGlyphIndex + numGlyphs;
    ti.glyphs = glyphs.mid(firstGlyphIndex, numGlyphs);
    ti.fontEngine = fontEngine;

    if (logClusters && chars) {
        const int logClusterOffset = logClusters[0];
        while (logClusters[ti.chars - chars] - logClusterOffset < firstGlyphIndex)
            ++ti.chars;

        ti.logClusters += (ti.chars - chars);

        ti.num_chars = 0;
        int char_start = ti.chars - chars;
        while (char_start + ti.num_chars < num_chars && ti.logClusters[ti.num_chars] - logClusterOffset < end)
            ++ti.num_chars;
    }
    return ti;
}

//  from src/gui/text/qtextengine.cpp, line 3984, as _ZN12QTextItemInt18initWithScriptItemERK11QScriptItem
inline void QTextItemInt::initWithScriptItem(const QScriptItem &si)
{
    // explicitly initialize flags so that initFontAttributes can be called
    // multiple times on the same TextItem
    flags = { };
    if (si.analysis.bidiLevel %2)
        flags |= QTextItem::RightToLeft;
    ascent = si.ascent;
    descent = si.descent;

    if (charFormat.hasProperty(QTextFormat::TextUnderlineStyle)) {
        underlineStyle = charFormat.underlineStyle();
    } else if (charFormat.boolProperty(QTextFormat::FontUnderline)
               || f->d->underline) {
        underlineStyle = QTextCharFormat::SingleUnderline;
    }

    // compat
    if (underlineStyle == QTextCharFormat::SingleUnderline)
        flags |= QTextItem::Underline;

    if (f->d->overline || charFormat.fontOverline())
        flags |= QTextItem::Overline;
    if (f->d->strikeOut || charFormat.fontStrikeOut())
        flags |= QTextItem::StrikeOut;
}
//  -----------------------------------------------------------------------

//  QTextItemInt::QTextItemInt()
extern "C" Q_DECL_EXPORT
QTextItemInt *ritual_ZN12QTextItemIntC1Ev() {
  return new QTextItemInt();
}

//  QTextItemInt::QTextItemInt(const QScriptItem &si, QFont *font, const
//      QTextCharFormat &format)
extern "C" Q_DECL_EXPORT
QTextItemInt *ritual_ZN12QTextItemIntC1ERK11QScriptItemP5QFontRK15QTextCharFormat(
    const QScriptItem *si,
    QFont *font,
    const QTextCharFormat *format) {
  return new QTextItemInt(*si, font, *format);
}

//  QTextItemInt::QTextItemInt(const QGlyphLayout &g, QFont *font, const
//      QChar *chars, int numChars, QFontEngine *fe, const QTextCharFormat
//      &format)
extern "C" Q_DECL_EXPORT
QTextItemInt *ritual_ZN12QTextItemIntC1ERK12QGlyphLayoutP5QFontPK5QChariP11QFontEngineRK15QTextCharFormat(
    const QGlyphLayout *g,
    QFont *font,
    const QChar *chars,
    int numChars,
    QFontEngine *fe,
    const QTextCharFormat *format) {
  return new QTextItemInt(*g, font, chars, numChars, fe, *format);
}

//  QTextItemInt QTextItemInt::midItem(QFontEngine *fontEngine, int
//      firstGlyphIndex, int numGlyphs) const
extern "C" Q_DECL_EXPORT
QTextItemInt *ritual_ZNK12QTextItemInt7midItemEP11QFontEngineii(
    const QTextItemInt *self,
    QFontEngine *fontEngine,
    int firstGlyphIndex,
    int numGlyphs) {
  return new QTextItemInt(
      self->midItem(
          fontEngine,
          firstGlyphIndex,
          numGlyphs));
}

//  void QTextItemInt::initWithScriptItem(const QScriptItem &si)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTextItemInt18initWithScriptItemERK11QScriptItem(
    QTextItemInt *self,
    const QScriptItem *si) {
  self->initWithScriptItem(*si);
}

//  QTextItemInt::~QTextItemInt()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTextItemIntD1Ev(QTextItemInt *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/private/qfixed_p.h>

//  QTextItemInt::QTextItemInt(const QTextItemInt &other)
extern "C" Q_DECL_EXPORT
QTextItemInt *ritual_ZN12QTextItemIntC1ERKS_(const QTextItemInt *other) {
  return new QTextItemInt(*other);
}

//  reads the data member QFixed QTextItemInt::descent
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_12QTextItemInt7descent(QTextItemInt *self) {
  return &self->descent;
}

//  writes the data member QFixed QTextItemInt::descent
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt7descent(
    QTextItemInt *self,
    const QFixed *value) {
  self->descent = *value;
}

//  reads the data member QFixed QTextItemInt::ascent
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_12QTextItemInt6ascent(QTextItemInt *self) {
  return &self->ascent;
}

//  writes the data member QFixed QTextItemInt::ascent
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt6ascent(
    QTextItemInt *self,
    const QFixed *value) {
  self->ascent = *value;
}

//  reads the data member QFixed QTextItemInt::width
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_12QTextItemInt5width(QTextItemInt *self) {
  return &self->width;
}

//  writes the data member QFixed QTextItemInt::width
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt5width(
    QTextItemInt *self,
    const QFixed *value) {
  self->width = *value;
}

//  reads the data member RenderFlags QTextItemInt::flags
extern "C" Q_DECL_EXPORT
int ritual_get_12QTextItemInt5flags(QTextItemInt *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member RenderFlags QTextItemInt::flags
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt5flags(QTextItemInt *self, int value) {
  self->flags = QFlags<QTextItem::RenderFlag>::fromInt(value);
}

//  reads the data member bool QTextItemInt::justified
extern "C" Q_DECL_EXPORT
bool ritual_get_12QTextItemInt9justified(QTextItemInt *self) {
  return self->justified;
}

//  writes the data member bool QTextItemInt::justified
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt9justified(QTextItemInt *self, bool value) {
  self->justified = value;
}

//  reads the data member QTextCharFormat::UnderlineStyle
//      QTextItemInt::underlineStyle
extern "C" Q_DECL_EXPORT
QTextCharFormat::UnderlineStyle ritual_get_12QTextItemInt14underlineStyle(
    QTextItemInt *self) {
  return self->underlineStyle;
}

//  writes the data member QTextCharFormat::UnderlineStyle
//      QTextItemInt::underlineStyle
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt14underlineStyle(
    QTextItemInt *self,
    QTextCharFormat::UnderlineStyle value) {
  self->underlineStyle = value;
}

//  reads the data member const QTextCharFormat QTextItemInt::charFormat
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_get_12QTextItemInt10charFormat(QTextItemInt *self) {
  return new QTextCharFormat(self->charFormat);
}

//  reads the data member int QTextItemInt::num_chars
extern "C" Q_DECL_EXPORT
int ritual_get_12QTextItemInt9num_chars(QTextItemInt *self) {
  return self->num_chars;
}

//  writes the data member int QTextItemInt::num_chars
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt9num_chars(QTextItemInt *self, int value) {
  self->num_chars = value;
}

//  reads the data member const QChar * QTextItemInt::chars
extern "C" Q_DECL_EXPORT
const QChar *ritual_get_12QTextItemInt5chars(QTextItemInt *self) {
  return self->chars;
}

//  writes the data member const QChar * QTextItemInt::chars
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt5chars(
    QTextItemInt *self,
    const QChar *value) {
  self->chars = value;
}

//  reads the data member const unsigned short * QTextItemInt::logClusters
extern "C" Q_DECL_EXPORT
const unsigned short *ritual_get_12QTextItemInt11logClusters(
    QTextItemInt *self) {
  return self->logClusters;
}

//  writes the data member const unsigned short * QTextItemInt::logClusters
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt11logClusters(
    QTextItemInt *self,
    const unsigned short *value) {
  self->logClusters = value;
}

//  reads the data member const QFont * QTextItemInt::f
extern "C" Q_DECL_EXPORT
const QFont *ritual_get_12QTextItemInt1f(QTextItemInt *self) {
  return self->f;
}

//  writes the data member const QFont * QTextItemInt::f
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt1f(QTextItemInt *self, const QFont *value) {
  self->f = value;
}

//  reads the data member QGlyphLayout QTextItemInt::glyphs
extern "C" Q_DECL_EXPORT
QGlyphLayout *ritual_get_12QTextItemInt6glyphs(QTextItemInt *self) {
  return &self->glyphs;
}

//  writes the data member QGlyphLayout QTextItemInt::glyphs
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt6glyphs(
    QTextItemInt *self,
    const QGlyphLayout *value) {
  self->glyphs = *value;
}

//  reads the data member QFontEngine * QTextItemInt::fontEngine
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_get_12QTextItemInt10fontEngine(QTextItemInt *self) {
  return self->fontEngine;
}

//  writes the data member QFontEngine * QTextItemInt::fontEngine
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextItemInt10fontEngine(
    QTextItemInt *self,
    QFontEngine *value) {
  self->fontEngine = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextItemInt, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextItemInt() {
  return new QMetaType(QMetaType::fromType<QTextItemInt>());
}
