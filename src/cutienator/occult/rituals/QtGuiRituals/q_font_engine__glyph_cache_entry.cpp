//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <QtGui/private/qfontengine_p.h>
#include <QtGui/private/qfontengineglyphcache_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/qpa/qplatformfontdatabase.h>
#include <QtGui/qpa/qplatformintegration.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qvarlengtharray.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtCore/qmath.h>
#include <QtCore/qendian.h>
#include <QtCore/private/qstringiterator_p.h>
#if QT_CONFIG(harfbuzz)
#  include <QtGui/private/qharfbuzzng_p.h>
#endif
#include <algorithm>
#include <limits.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/gui/text/qfontengine.cpp, line 1760, as _ZN11QFontEngine15GlyphCacheEntryC1Ev
inline QFontEngine::GlyphCacheEntry::GlyphCacheEntry()
{
}

//  from src/gui/text/qfontengine.cpp, line 1764, as _ZN11QFontEngine15GlyphCacheEntryC1ERKS0_
inline QFontEngine::GlyphCacheEntry::GlyphCacheEntry(const GlyphCacheEntry &o)
    : cache(o.cache)
{
}

//  from src/gui/text/qfontengine.cpp, line 1769, as _ZN11QFontEngine15GlyphCacheEntryD1Ev
inline QFontEngine::GlyphCacheEntry::~GlyphCacheEntry()
{
}

//  from src/gui/text/qfontengine.cpp, line 1773, as _ZN11QFontEngine15GlyphCacheEntryaSERKS0_
inline QFontEngine::GlyphCacheEntry &QFontEngine::GlyphCacheEntry::operator=(const GlyphCacheEntry &o)
{
    cache = o.cache;
    return *this;
}
//  -----------------------------------------------------------------------

//  QFontEngine::GlyphCacheEntry::GlyphCacheEntry()
extern "C" Q_DECL_EXPORT
QFontEngine::GlyphCacheEntry *ritual_ZN11QFontEngine15GlyphCacheEntryC1Ev() {
  return new QFontEngine::GlyphCacheEntry();
}

//  QFontEngine::GlyphCacheEntry::GlyphCacheEntry(const GlyphCacheEntry &a0)
extern "C" Q_DECL_EXPORT
QFontEngine::GlyphCacheEntry *ritual_ZN11QFontEngine15GlyphCacheEntryC1ERKS0_(
    const QFontEngine::GlyphCacheEntry *a0) {
  return new QFontEngine::GlyphCacheEntry(*a0);
}

//  QFontEngine::GlyphCacheEntry::~GlyphCacheEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine15GlyphCacheEntryD1Ev(
    QFontEngine::GlyphCacheEntry *self) {
  delete self;
}

//  GlyphCacheEntry &QFontEngine::GlyphCacheEntry::operator=(const
//      GlyphCacheEntry &a0)
extern "C" Q_DECL_EXPORT
QFontEngine::GlyphCacheEntry *ritual_ZN11QFontEngine15GlyphCacheEntryaSERKS0_(
    QFontEngine::GlyphCacheEntry *self,
    const QFontEngine::GlyphCacheEntry *a0) {
  return &(self->operator=(*a0));
}

//  bool QFontEngine::GlyphCacheEntry::operator==(const GlyphCacheEntry
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine15GlyphCacheEntryeqERKS0_(
    const QFontEngine::GlyphCacheEntry *self,
    const QFontEngine::GlyphCacheEntry *other) {
  return self->operator==(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontEngine::GlyphCacheEntry, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontEngine_GlyphCacheEntry() {
  return new QMetaType(QMetaType::fromType<QFontEngine::GlyphCacheEntry>());
}
