//  Written by dev_tooling.RitualGenerator from the records of QtCanvasPainte
//  r/6.12.0/QtCanvasPainter/private/qcdistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcdistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h>
#include <QtGui/private/qrawfont_p.h>
#include <QtCanvasPainter/private/qcareaallocator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcanvaspainter/src/canvaspainter/engine/qcrhidistancefieldglyphcache.cpp, line 28, as _ZN28QCRhiDistanceFieldGlyphCacheD1Ev
inline QCRhiDistanceFieldGlyphCache::~QCRhiDistanceFieldGlyphCache()
{
    if (m_batch)
        m_batch->release();

    for (auto i = 0; i < m_textures.size(); ++i) {
        if (auto *texture = m_textures[i].texture)
            texture->deleteLater();
    }

    if (m_areaAllocator != nullptr)
        delete m_areaAllocator;
}

//  from ../qtcanvaspainter/src/canvaspainter/engine/qcareaallocator.cpp, line 48, as _ZN15QCAreaAllocatorD1Ev
inline QCAreaAllocator::~QCAreaAllocator()
{
    delete m_root;
}
//  -----------------------------------------------------------------------

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRhiTexture *
//      QCDistanceFieldGlyphCache::FontKeyData::prevTextureState
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_25QCDistanceFieldGlyphCache11FontKeyData16prevTextureState(
    QCDistanceFieldGlyphCache::FontKeyData *self) {
  return self->prevTextureState;
}

//  writes the data member QRhiTexture *
//      QCDistanceFieldGlyphCache::FontKeyData::prevTextureState
extern "C" Q_DECL_EXPORT
void ritual_set_25QCDistanceFieldGlyphCache11FontKeyData16prevTextureState(
    QCDistanceFieldGlyphCache::FontKeyData *self,
    QRhiTexture *value) {
  self->prevTextureState = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCDistanceFieldGlyphCache::FontKeyData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCDistanceFieldGlyphCache_FontKeyData() {
  return new QMetaType(QMetaType::fromType<QCDistanceFieldGlyphCache::FontKeyData>());
}
