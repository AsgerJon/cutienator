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

//  from src/gui/text/qtextengine.cpp, line 2833, as _ZN11QScriptLine16setDefaultHeightEP11QTextEngine
inline void QScriptLine::setDefaultHeight(QTextEngine *eng)
{
    QFont f;
    QFontEngine *e;

    if (QTextDocumentPrivate::get(eng->block) != nullptr && QTextDocumentPrivate::get(eng->block)->layout() != nullptr) {
        f = eng->block.charFormat().font();
        // Make sure we get the right dpi on printers
        QPaintDevice *pdev = QTextDocumentPrivate::get(eng->block)->layout()->paintDevice();
        if (pdev)
            f = QFont(f, pdev);
        e = f.d->engineForScript(QChar::Script_Common);
    } else {
        e = eng->fnt.d->engineForScript(QChar::Script_Common);
    }

    QFixed other_ascent = e->ascent();
    QFixed other_descent = e->descent();
    QFixed other_leading = e->leading();
    leading = qMax(leading + ascent, other_leading + other_ascent) - qMax(ascent, other_ascent);
    ascent = qMax(ascent, other_ascent);
    descent = qMax(descent, other_descent);
}
//  -----------------------------------------------------------------------

//  QScriptLine::QScriptLine()
extern "C" Q_DECL_EXPORT
QScriptLine *ritual_ZN11QScriptLineC1Ev() {
  return new QScriptLine();
}

//  QFixed QScriptLine::height() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QScriptLine6heightEv(const QScriptLine *self) {
  return new QFixed(self->height());
}

//  QFixed QScriptLine::base() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QScriptLine4baseEv(const QScriptLine *self) {
  return new QFixed(self->base());
}

//  void QScriptLine::setDefaultHeight(QTextEngine *eng)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QScriptLine16setDefaultHeightEP11QTextEngine(
    QScriptLine *self,
    QTextEngine *eng) {
  self->setDefaultHeight(eng);
}

//  void QScriptLine::operator+=(const QScriptLine &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QScriptLinepLERKS_(
    QScriptLine *self,
    const QScriptLine *other) {
  self->operator+=(*other);
}

//  QScriptLine::~QScriptLine()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QScriptLineD1Ev(QScriptLine *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QScriptLine::QScriptLine(const QScriptLine &other)
extern "C" Q_DECL_EXPORT
QScriptLine *ritual_ZN11QScriptLineC1ERKS_(const QScriptLine *other) {
  return new QScriptLine(*other);
}

//  reads the data member QFixed QScriptLine::descent
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptLine7descent(QScriptLine *self) {
  return &self->descent;
}

//  writes the data member QFixed QScriptLine::descent
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine7descent(
    QScriptLine *self,
    const QFixed *value) {
  self->descent = *value;
}

//  reads the data member QFixed QScriptLine::ascent
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptLine6ascent(QScriptLine *self) {
  return &self->ascent;
}

//  writes the data member QFixed QScriptLine::ascent
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine6ascent(
    QScriptLine *self,
    const QFixed *value) {
  self->ascent = *value;
}

//  reads the data member QFixed QScriptLine::leading
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptLine7leading(QScriptLine *self) {
  return &self->leading;
}

//  writes the data member QFixed QScriptLine::leading
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine7leading(
    QScriptLine *self,
    const QFixed *value) {
  self->leading = *value;
}

//  reads the data member QFixed QScriptLine::x
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptLine1x(QScriptLine *self) {
  return &self->x;
}

//  writes the data member QFixed QScriptLine::x
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine1x(QScriptLine *self, const QFixed *value) {
  self->x = *value;
}

//  reads the data member QFixed QScriptLine::y
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptLine1y(QScriptLine *self) {
  return &self->y;
}

//  writes the data member QFixed QScriptLine::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine1y(QScriptLine *self, const QFixed *value) {
  self->y = *value;
}

//  reads the data member QFixed QScriptLine::width
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptLine5width(QScriptLine *self) {
  return &self->width;
}

//  writes the data member QFixed QScriptLine::width
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine5width(QScriptLine *self, const QFixed *value) {
  self->width = *value;
}

//  reads the data member QFixed QScriptLine::textWidth
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptLine9textWidth(QScriptLine *self) {
  return &self->textWidth;
}

//  writes the data member QFixed QScriptLine::textWidth
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine9textWidth(
    QScriptLine *self,
    const QFixed *value) {
  self->textWidth = *value;
}

//  reads the data member QFixed QScriptLine::textAdvance
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QScriptLine11textAdvance(QScriptLine *self) {
  return &self->textAdvance;
}

//  writes the data member QFixed QScriptLine::textAdvance
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine11textAdvance(
    QScriptLine *self,
    const QFixed *value) {
  self->textAdvance = *value;
}

//  reads the data member int QScriptLine::from
extern "C" Q_DECL_EXPORT
int ritual_get_11QScriptLine4from(QScriptLine *self) {
  return self->from;
}

//  writes the data member int QScriptLine::from
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine4from(QScriptLine *self, int value) {
  self->from = value;
}

//  reads the data member unsigned short QScriptLine::trailingSpaces
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_11QScriptLine14trailingSpaces(QScriptLine *self) {
  return self->trailingSpaces;
}

//  writes the data member unsigned short QScriptLine::trailingSpaces
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine14trailingSpaces(
    QScriptLine *self,
    unsigned short value) {
  self->trailingSpaces = value;
}

//  reads the data member int QScriptLine::length
extern "C" Q_DECL_EXPORT
int ritual_get_11QScriptLine6length(QScriptLine *self) {
  return self->length;
}

//  writes the data member int QScriptLine::length
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine6length(QScriptLine *self, int value) {
  self->length = value;
}

//  reads the data member uint QScriptLine::justified
extern "C" Q_DECL_EXPORT
uint ritual_get_11QScriptLine9justified(QScriptLine *self) {
  return self->justified;
}

//  writes the data member uint QScriptLine::justified
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine9justified(QScriptLine *self, uint value) {
  self->justified = value;
}

//  reads the data member uint QScriptLine::gridfitted
extern "C" Q_DECL_EXPORT
uint ritual_get_11QScriptLine10gridfitted(QScriptLine *self) {
  return self->gridfitted;
}

//  writes the data member uint QScriptLine::gridfitted
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine10gridfitted(QScriptLine *self, uint value) {
  self->gridfitted = value;
}

//  reads the data member uint QScriptLine::hasTrailingSpaces
extern "C" Q_DECL_EXPORT
uint ritual_get_11QScriptLine17hasTrailingSpaces(QScriptLine *self) {
  return self->hasTrailingSpaces;
}

//  writes the data member uint QScriptLine::hasTrailingSpaces
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine17hasTrailingSpaces(
    QScriptLine *self,
    uint value) {
  self->hasTrailingSpaces = value;
}

//  reads the data member uint QScriptLine::leadingIncluded
extern "C" Q_DECL_EXPORT
uint ritual_get_11QScriptLine15leadingIncluded(QScriptLine *self) {
  return self->leadingIncluded;
}

//  writes the data member uint QScriptLine::leadingIncluded
extern "C" Q_DECL_EXPORT
void ritual_set_11QScriptLine15leadingIncluded(
    QScriptLine *self,
    uint value) {
  self->leadingIncluded = value;
}

//  QList<QScriptLine>::QList()
extern "C" Q_DECL_EXPORT
QList<QScriptLine> *ritual_list_make_QScriptLine() {
  return new QList<QScriptLine>();
}

//  void QList<QScriptLine>::append(const QScriptLine &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScriptLine(
    QList<QScriptLine> *self,
    const QScriptLine *element) {
  self->append(*element);
}

//  qsizetype QList<QScriptLine>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScriptLine(const QList<QScriptLine> *self) {
  return self->size();
}

//  const QScriptLine &QList<QScriptLine>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QScriptLine *ritual_list_at_QScriptLine(
    const QList<QScriptLine> *self,
    long long index) {
  return new QScriptLine(self->at(index));
}

//  QList<QScriptLine>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScriptLine(QList<QScriptLine> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScriptLine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScriptLine() {
  return new QMetaType(QMetaType::fromType<QScriptLine>());
}

//  the QMetaType of QList<QScriptLine>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QScriptLine() {
  return new QMetaType(QMetaType::fromType<QList<QScriptLine>>());
}

//  the QMetaSequence of QList<QScriptLine>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QScriptLine() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QScriptLine>>());
}
