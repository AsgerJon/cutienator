//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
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

//  from src/gui/text/qtextengine.cpp, line 2472, as _ZN11QTextEngine15FontEngineCacheC1Ev
inline QTextEngine::FontEngineCache::FontEngineCache()
{
    reset();
}
//  -----------------------------------------------------------------------

//  QTextEngine::FontEngineCache::FontEngineCache()
extern "C" Q_DECL_EXPORT
QTextEngine::FontEngineCache *ritual_ZN11QTextEngine15FontEngineCacheC1Ev() {
  return new QTextEngine::FontEngineCache();
}

//  void QTextEngine::FontEngineCache::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextEngine15FontEngineCache5resetEv(
    QTextEngine::FontEngineCache *self) {
  self->reset();
}

//  reads the data member QFontEngine *
//      QTextEngine::FontEngineCache::prevFontEngine
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_get_11QTextEngine15FontEngineCache14prevFontEngine(
    QTextEngine::FontEngineCache *self) {
  return self->prevFontEngine;
}

//  writes the data member QFontEngine *
//      QTextEngine::FontEngineCache::prevFontEngine
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine15FontEngineCache14prevFontEngine(
    QTextEngine::FontEngineCache *self,
    QFontEngine *value) {
  self->prevFontEngine = value;
}

//  reads the data member QFontEngine *
//      QTextEngine::FontEngineCache::prevScaledFontEngine
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_get_11QTextEngine15FontEngineCache20prevScaledFontEngine(
    QTextEngine::FontEngineCache *self) {
  return self->prevScaledFontEngine;
}

//  writes the data member QFontEngine *
//      QTextEngine::FontEngineCache::prevScaledFontEngine
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine15FontEngineCache20prevScaledFontEngine(
    QTextEngine::FontEngineCache *self,
    QFontEngine *value) {
  self->prevScaledFontEngine = value;
}

//  reads the data member int QTextEngine::FontEngineCache::prevScript
extern "C" Q_DECL_EXPORT
int ritual_get_11QTextEngine15FontEngineCache10prevScript(
    QTextEngine::FontEngineCache *self) {
  return self->prevScript;
}

//  writes the data member int QTextEngine::FontEngineCache::prevScript
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine15FontEngineCache10prevScript(
    QTextEngine::FontEngineCache *self,
    int value) {
  self->prevScript = value;
}

//  reads the data member int QTextEngine::FontEngineCache::prevPosition
extern "C" Q_DECL_EXPORT
int ritual_get_11QTextEngine15FontEngineCache12prevPosition(
    QTextEngine::FontEngineCache *self) {
  return self->prevPosition;
}

//  writes the data member int QTextEngine::FontEngineCache::prevPosition
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine15FontEngineCache12prevPosition(
    QTextEngine::FontEngineCache *self,
    int value) {
  self->prevPosition = value;
}

//  reads the data member int QTextEngine::FontEngineCache::prevLength
extern "C" Q_DECL_EXPORT
int ritual_get_11QTextEngine15FontEngineCache10prevLength(
    QTextEngine::FontEngineCache *self) {
  return self->prevLength;
}

//  writes the data member int QTextEngine::FontEngineCache::prevLength
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine15FontEngineCache10prevLength(
    QTextEngine::FontEngineCache *self,
    int value) {
  self->prevLength = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QTextEngine::FontEngineCache::~FontEngineCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextEngine15FontEngineCacheD1Ev(
    QTextEngine::FontEngineCache *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextEngine::FontEngineCache, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextEngine_FontEngineCache() {
  return new QMetaType(QMetaType::fromType<QTextEngine::FontEngineCache>());
}
