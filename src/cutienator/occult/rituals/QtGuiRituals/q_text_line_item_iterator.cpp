//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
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

//  from src/gui/text/qtextengine.cpp, line 4069, as _ZN21QTextLineItemIteratorC1EP11QTextEngineiRK7QPointFPKN11QTextLayout11FormatRangeE
inline QTextLineItemIterator::QTextLineItemIterator(QTextEngine *_eng, int _lineNum, const QPointF &pos,
                                             const QTextLayout::FormatRange *_selection)
    : eng(_eng),
      line(eng->lines[_lineNum]),
      si(nullptr),
      lineNum(_lineNum),
      lineEnd(line.from + line.length),
      firstItem(eng->findItem(line.from)),
      lastItem(eng->findItem(lineEnd - 1, firstItem)),
      nItems((firstItem >= 0 && lastItem >= firstItem)? (lastItem-firstItem+1) : 0),
      logicalItem(-1),
      item(-1),
      visualOrder(nItems),
      selection(_selection)
{
    x = QFixed::fromReal(pos.x());

    x += line.x;

    x += eng->alignLine(line);

    if (nItems > 0) {
        QVarLengthArray<uchar> levels(nItems);
        for (int i = 0; i < nItems; ++i)
            levels[i] = eng->layoutData->items.at(i + firstItem).analysis.bidiLevel;
        QTextEngine::bidiReorder(nItems, levels.data(), visualOrder.data());
    }

    eng->shapeLine(line);
}

//  from src/gui/text/qtextengine.cpp, line 4100, as _ZN21QTextLineItemIterator4nextEv
inline QScriptItem &QTextLineItemIterator::next()
{
    x += itemWidth;

    ++logicalItem;
    item = visualOrder[logicalItem] + firstItem;
    itemLength = eng->length(item);
    si = &eng->layoutData->items[item];
    if (!si->num_glyphs)
        eng->shape(item);

    itemStart = qMax(line.from, si->position);
    itemEnd = qMin(lineEnd, si->position + itemLength);

    if (si->analysis.flags >= QScriptAnalysis::TabOrObject) {
        glyphsStart = 0;
        glyphsEnd = 1;
        itemWidth = si->width;
        return *si;
    }

    unsigned short *logClusters = eng->logClusters(si);
    QGlyphLayout glyphs = eng->shapedGlyphs(si);

    glyphsStart = logClusters[itemStart - si->position];
    glyphsEnd = (itemEnd == si->position + itemLength) ? si->num_glyphs : logClusters[itemEnd - si->position];

    // show soft-hyphen at line-break
    if (si->position + itemLength >= lineEnd
        && eng->layoutData->string.at(lineEnd - 1).unicode() == QChar::SoftHyphen)
        glyphs.attributes[glyphsEnd - 1].dontPrint = false;

    itemWidth = 0;
    for (int g = glyphsStart; g < glyphsEnd; ++g)
        itemWidth += glyphs.effectiveAdvance(g);

    return *si;
}

//  from src/gui/text/qtextengine.cpp, line 4139, as _ZNK21QTextLineItemIterator18getSelectionBoundsEP6QFixedS1_
inline bool QTextLineItemIterator::getSelectionBounds(QFixed *selectionX, QFixed *selectionWidth) const
{
    *selectionX = *selectionWidth = 0;

    if (!selection)
        return false;

    if (si->analysis.flags >= QScriptAnalysis::TabOrObject) {
        if (si->position >= selection->start + selection->length
            || si->position + itemLength <= selection->start)
            return false;

        *selectionX = x;
        *selectionWidth = itemWidth;
    } else {
        unsigned short *logClusters = eng->logClusters(si);
        QGlyphLayout glyphs = eng->shapedGlyphs(si);

        int from = qMax(itemStart, selection->start) - si->position;
        int to = qMin(itemEnd, selection->start + selection->length) - si->position;
        if (from >= to)
            return false;

        int start_glyph = logClusters[from];
        int end_glyph = (to == itemLength) ? si->num_glyphs : logClusters[to];
        QFixed soff;
        QFixed swidth;
        if (si->analysis.bidiLevel %2) {
            for (int g = glyphsEnd - 1; g >= end_glyph; --g)
                soff += glyphs.effectiveAdvance(g);
            for (int g = end_glyph - 1; g >= start_glyph; --g)
                swidth += glyphs.effectiveAdvance(g);
        } else {
            for (int g = glyphsStart; g < start_glyph; ++g)
                soff += glyphs.effectiveAdvance(g);
            for (int g = start_glyph; g < end_glyph; ++g)
                swidth += glyphs.effectiveAdvance(g);
        }

        // If the starting character is in the middle of a ligature,
        // selection should only contain the right part of that ligature
        // glyph, so we need to get the width of the left part here and
        // add it to *selectionX
        QFixed leftOffsetInLigature = eng->offsetInLigature(si, from, to, start_glyph);
        *selectionX = x + soff + leftOffsetInLigature;
        *selectionWidth = swidth - leftOffsetInLigature;
        // If the ending character is also part of a ligature, swidth does
        // not contain that part yet, we also need to find out the width of
        // that left part
        *selectionWidth += eng->offsetInLigature(si, to, itemLength, end_glyph);
    }
    return true;
}
//  -----------------------------------------------------------------------

//  QTextLineItemIterator::QTextLineItemIterator(QTextEngine *eng, int
//      lineNum, const QPointF &pos, const QTextLayout::FormatRange
//      *_selection)
extern "C" Q_DECL_EXPORT
QTextLineItemIterator *ritual_ZN21QTextLineItemIteratorC1EP11QTextEngineiRK7QPointFPKN11QTextLayout11FormatRangeE(
    QTextEngine *eng,
    int lineNum,
    const QPointF *pos,
    const QTextLayout::FormatRange *_selection) {
  return new QTextLineItemIterator(eng, lineNum, *pos, _selection);
}

//  bool QTextLineItemIterator::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QTextLineItemIterator5atEndEv(
    const QTextLineItemIterator *self) {
  return self->atEnd();
}

//  bool QTextLineItemIterator::atBeginning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QTextLineItemIterator11atBeginningEv(
    const QTextLineItemIterator *self) {
  return self->atBeginning();
}

//  QScriptItem &QTextLineItemIterator::next()
extern "C" Q_DECL_EXPORT
QScriptItem *ritual_ZN21QTextLineItemIterator4nextEv(
    QTextLineItemIterator *self) {
  return &(self->next());
}

//  bool QTextLineItemIterator::getSelectionBounds(QFixed *selectionX, QFixed
//      *selectionWidth) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QTextLineItemIterator18getSelectionBoundsEP6QFixedS1_(
    const QTextLineItemIterator *self,
    QFixed *selectionX,
    QFixed *selectionWidth) {
  return self->getSelectionBounds(selectionX, selectionWidth);
}

//  bool QTextLineItemIterator::isOutsideSelection() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QTextLineItemIterator18isOutsideSelectionEv(
    const QTextLineItemIterator *self) {
  return self->isOutsideSelection();
}

//  QTextLineItemIterator::~QTextLineItemIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextLineItemIteratorD1Ev(QTextLineItemIterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/private/qfixed_p.h>

//  QTextLineItemIterator::QTextLineItemIterator(const QTextLineItemIterator
//      &other)
extern "C" Q_DECL_EXPORT
QTextLineItemIterator *ritual_ZN21QTextLineItemIteratorC1ERKS_(
    const QTextLineItemIterator *other) {
  return new QTextLineItemIterator(*other);
}

//  reads the data member QTextEngine * QTextLineItemIterator::eng
extern "C" Q_DECL_EXPORT
QTextEngine *ritual_get_21QTextLineItemIterator3eng(
    QTextLineItemIterator *self) {
  return self->eng;
}

//  writes the data member QTextEngine * QTextLineItemIterator::eng
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator3eng(
    QTextLineItemIterator *self,
    QTextEngine *value) {
  self->eng = value;
}

//  reads the data member QFixed QTextLineItemIterator::x
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_21QTextLineItemIterator1x(QTextLineItemIterator *self) {
  return &self->x;
}

//  writes the data member QFixed QTextLineItemIterator::x
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator1x(
    QTextLineItemIterator *self,
    const QFixed *value) {
  self->x = *value;
}

//  reads the data member const QScriptLine & QTextLineItemIterator::line
extern "C" Q_DECL_EXPORT
QScriptLine *ritual_get_21QTextLineItemIterator4line(
    QTextLineItemIterator *self) {
  return new QScriptLine(self->line);
}

//  reads the data member QScriptItem * QTextLineItemIterator::si
extern "C" Q_DECL_EXPORT
QScriptItem *ritual_get_21QTextLineItemIterator2si(
    QTextLineItemIterator *self) {
  return self->si;
}

//  writes the data member QScriptItem * QTextLineItemIterator::si
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator2si(
    QTextLineItemIterator *self,
    QScriptItem *value) {
  self->si = value;
}

//  reads the data member const int QTextLineItemIterator::lineNum
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator7lineNum(QTextLineItemIterator *self) {
  return self->lineNum;
}

//  reads the data member const int QTextLineItemIterator::lineEnd
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator7lineEnd(QTextLineItemIterator *self) {
  return self->lineEnd;
}

//  reads the data member const int QTextLineItemIterator::firstItem
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator9firstItem(
    QTextLineItemIterator *self) {
  return self->firstItem;
}

//  reads the data member const int QTextLineItemIterator::lastItem
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator8lastItem(
    QTextLineItemIterator *self) {
  return self->lastItem;
}

//  reads the data member const int QTextLineItemIterator::nItems
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator6nItems(QTextLineItemIterator *self) {
  return self->nItems;
}

//  reads the data member int QTextLineItemIterator::logicalItem
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator11logicalItem(
    QTextLineItemIterator *self) {
  return self->logicalItem;
}

//  writes the data member int QTextLineItemIterator::logicalItem
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator11logicalItem(
    QTextLineItemIterator *self,
    int value) {
  self->logicalItem = value;
}

//  reads the data member int QTextLineItemIterator::item
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator4item(QTextLineItemIterator *self) {
  return self->item;
}

//  writes the data member int QTextLineItemIterator::item
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator4item(
    QTextLineItemIterator *self,
    int value) {
  self->item = value;
}

//  reads the data member int QTextLineItemIterator::itemLength
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator10itemLength(
    QTextLineItemIterator *self) {
  return self->itemLength;
}

//  writes the data member int QTextLineItemIterator::itemLength
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator10itemLength(
    QTextLineItemIterator *self,
    int value) {
  self->itemLength = value;
}

//  reads the data member int QTextLineItemIterator::glyphsStart
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator11glyphsStart(
    QTextLineItemIterator *self) {
  return self->glyphsStart;
}

//  writes the data member int QTextLineItemIterator::glyphsStart
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator11glyphsStart(
    QTextLineItemIterator *self,
    int value) {
  self->glyphsStart = value;
}

//  reads the data member int QTextLineItemIterator::glyphsEnd
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator9glyphsEnd(
    QTextLineItemIterator *self) {
  return self->glyphsEnd;
}

//  writes the data member int QTextLineItemIterator::glyphsEnd
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator9glyphsEnd(
    QTextLineItemIterator *self,
    int value) {
  self->glyphsEnd = value;
}

//  reads the data member int QTextLineItemIterator::itemStart
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator9itemStart(
    QTextLineItemIterator *self) {
  return self->itemStart;
}

//  writes the data member int QTextLineItemIterator::itemStart
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator9itemStart(
    QTextLineItemIterator *self,
    int value) {
  self->itemStart = value;
}

//  reads the data member int QTextLineItemIterator::itemEnd
extern "C" Q_DECL_EXPORT
int ritual_get_21QTextLineItemIterator7itemEnd(QTextLineItemIterator *self) {
  return self->itemEnd;
}

//  writes the data member int QTextLineItemIterator::itemEnd
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator7itemEnd(
    QTextLineItemIterator *self,
    int value) {
  self->itemEnd = value;
}

//  reads the data member QFixed QTextLineItemIterator::itemWidth
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_21QTextLineItemIterator9itemWidth(
    QTextLineItemIterator *self) {
  return &self->itemWidth;
}

//  writes the data member QFixed QTextLineItemIterator::itemWidth
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator9itemWidth(
    QTextLineItemIterator *self,
    const QFixed *value) {
  self->itemWidth = *value;
}

//  reads the data member const QTextLayout::FormatRange *
//      QTextLineItemIterator::selection
extern "C" Q_DECL_EXPORT
const QTextLayout::FormatRange *ritual_get_21QTextLineItemIterator9selection(
    QTextLineItemIterator *self) {
  return self->selection;
}

//  writes the data member const QTextLayout::FormatRange *
//      QTextLineItemIterator::selection
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextLineItemIterator9selection(
    QTextLineItemIterator *self,
    const QTextLayout::FormatRange *value) {
  self->selection = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextLineItemIterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextLineItemIterator() {
  return new QMetaType(QMetaType::fromType<QTextLineItemIterator>());
}
