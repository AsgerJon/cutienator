//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/private/qfixed_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from src/gui/text/qtextengine.cpp, line 2959, as _ZN12QGlyphLayout4copyEPS_
inline void QGlyphLayout::copy(QGlyphLayout *oldLayout)
{
    Q_ASSERT(offsets != oldLayout->offsets);

    int n = std::min(numGlyphs, oldLayout->numGlyphs);

    memcpy(offsets, oldLayout->offsets, n * sizeof(QFixedPoint));
    memcpy(attributes, oldLayout->attributes, n * sizeof(QGlyphAttributes));
    memcpy(justifications, oldLayout->justifications, n * sizeof(QGlyphJustification));
    memcpy(advances, oldLayout->advances, n * sizeof(QFixed));
    memcpy(glyphs, oldLayout->glyphs, n * sizeof(glyph_t));

    numGlyphs = n;
}

//  from src/gui/text/qtextengine.cpp, line 2975, as _ZN12QGlyphLayout4growEPci
inline void QGlyphLayout::grow(char *address, int totalGlyphs)
{
    QGlyphLayout oldLayout(address, numGlyphs);
    QGlyphLayout newLayout(address, totalGlyphs);

    if (numGlyphs) {
        // move the existing data
        memmove(newLayout.attributes, oldLayout.attributes, numGlyphs * sizeof(QGlyphAttributes));
        memmove(newLayout.justifications, oldLayout.justifications, numGlyphs * sizeof(QGlyphJustification));
        memmove(newLayout.advances, oldLayout.advances, numGlyphs * sizeof(QFixed));
        memmove(newLayout.glyphs, oldLayout.glyphs, numGlyphs * sizeof(glyph_t));
    }

    // clear the new data
    newLayout.clear(numGlyphs);

    *this = newLayout;
}
//  -----------------------------------------------------------------------

//  QGlyphLayout::QGlyphLayout()
extern "C" Q_DECL_EXPORT
QGlyphLayout *ritual_ZN12QGlyphLayoutC1Ev() {
  return new QGlyphLayout();
}

//  QGlyphLayout::QGlyphLayout(char *address, int totalGlyphs)
extern "C" Q_DECL_EXPORT
QGlyphLayout *ritual_ZN12QGlyphLayoutC1EPci(char *address, int totalGlyphs) {
  return new QGlyphLayout(address, totalGlyphs);
}

//  QGlyphLayout QGlyphLayout::mid(int position, int n) const
extern "C" Q_DECL_EXPORT
QGlyphLayout *ritual_ZNK12QGlyphLayout3midEii(
    const QGlyphLayout *self,
    int position,
    int n) {
  return new QGlyphLayout(self->mid(position, n));
}

//  QFixed QGlyphLayout::effectiveAdvance(int item) const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK12QGlyphLayout16effectiveAdvanceEi(
    const QGlyphLayout *self,
    int item) {
  return new QFixed(self->effectiveAdvance(item));
}

//  void QGlyphLayout::clear(int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGlyphLayout5clearEii(
    QGlyphLayout *self,
    int first,
    int last) {
  self->clear(first, last);
}

//  char *QGlyphLayout::data()
extern "C" Q_DECL_EXPORT
char *ritual_ZN12QGlyphLayout4dataEv(QGlyphLayout *self) {
  return self->data();
}

//  void QGlyphLayout::copy(QGlyphLayout *other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGlyphLayout4copyEPS_(
    QGlyphLayout *self,
    QGlyphLayout *other) {
  self->copy(other);
}

//  void QGlyphLayout::grow(char *address, int totalGlyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGlyphLayout4growEPci(
    QGlyphLayout *self,
    char *address,
    int totalGlyphs) {
  self->grow(address, totalGlyphs);
}

//  QGlyphLayout::~QGlyphLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGlyphLayoutD1Ev(QGlyphLayout *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGlyphLayout::QGlyphLayout(const QGlyphLayout &other)
extern "C" Q_DECL_EXPORT
QGlyphLayout *ritual_ZN12QGlyphLayoutC1ERKS_(const QGlyphLayout *other) {
  return new QGlyphLayout(*other);
}

//  reads the data member QFixedPoint * QGlyphLayout::offsets
extern "C" Q_DECL_EXPORT
QFixedPoint *ritual_get_12QGlyphLayout7offsets(QGlyphLayout *self) {
  return self->offsets;
}

//  writes the data member QFixedPoint * QGlyphLayout::offsets
extern "C" Q_DECL_EXPORT
void ritual_set_12QGlyphLayout7offsets(
    QGlyphLayout *self,
    QFixedPoint *value) {
  self->offsets = value;
}

//  reads the data member QFixed * QGlyphLayout::advances
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_12QGlyphLayout8advances(QGlyphLayout *self) {
  return self->advances;
}

//  writes the data member QFixed * QGlyphLayout::advances
extern "C" Q_DECL_EXPORT
void ritual_set_12QGlyphLayout8advances(QGlyphLayout *self, QFixed *value) {
  self->advances = value;
}

//  reads the data member QGlyphJustification * QGlyphLayout::justifications
extern "C" Q_DECL_EXPORT
QGlyphJustification *ritual_get_12QGlyphLayout14justifications(
    QGlyphLayout *self) {
  return self->justifications;
}

//  writes the data member QGlyphJustification * QGlyphLayout::justifications
extern "C" Q_DECL_EXPORT
void ritual_set_12QGlyphLayout14justifications(
    QGlyphLayout *self,
    QGlyphJustification *value) {
  self->justifications = value;
}

//  reads the data member QGlyphAttributes * QGlyphLayout::attributes
extern "C" Q_DECL_EXPORT
QGlyphAttributes *ritual_get_12QGlyphLayout10attributes(QGlyphLayout *self) {
  return self->attributes;
}

//  writes the data member QGlyphAttributes * QGlyphLayout::attributes
extern "C" Q_DECL_EXPORT
void ritual_set_12QGlyphLayout10attributes(
    QGlyphLayout *self,
    QGlyphAttributes *value) {
  self->attributes = value;
}

//  reads the data member int QGlyphLayout::numGlyphs
extern "C" Q_DECL_EXPORT
int ritual_get_12QGlyphLayout9numGlyphs(QGlyphLayout *self) {
  return self->numGlyphs;
}

//  writes the data member int QGlyphLayout::numGlyphs
extern "C" Q_DECL_EXPORT
void ritual_set_12QGlyphLayout9numGlyphs(QGlyphLayout *self, int value) {
  self->numGlyphs = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGlyphLayout, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGlyphLayout() {
  return new QMetaType(QMetaType::fromType<QGlyphLayout>());
}
