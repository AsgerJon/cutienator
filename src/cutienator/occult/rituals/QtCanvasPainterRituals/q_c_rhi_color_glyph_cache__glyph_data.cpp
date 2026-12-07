//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcrhicolorglyphcache_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcrhicolorglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>

//  QCRhiColorGlyphCache::GlyphData::GlyphData()
extern "C" Q_DECL_EXPORT
QCRhiColorGlyphCache::GlyphData *ritual_ZN20QCRhiColorGlyphCache9GlyphDataC1Ev() {
  return new QCRhiColorGlyphCache::GlyphData();
}

//  reads the data member QRect QCRhiColorGlyphCache::GlyphData::atlasRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_20QCRhiColorGlyphCache9GlyphData9atlasRect(
    QCRhiColorGlyphCache::GlyphData *self) {
  return &self->atlasRect;
}

//  writes the data member QRect QCRhiColorGlyphCache::GlyphData::atlasRect
extern "C" Q_DECL_EXPORT
void ritual_set_20QCRhiColorGlyphCache9GlyphData9atlasRect(
    QCRhiColorGlyphCache::GlyphData *self,
    const QRect *value) {
  self->atlasRect = *value;
}

//  reads the data member QPointF QCRhiColorGlyphCache::GlyphData::bearing
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_20QCRhiColorGlyphCache9GlyphData7bearing(
    QCRhiColorGlyphCache::GlyphData *self) {
  return &self->bearing;
}

//  writes the data member QPointF QCRhiColorGlyphCache::GlyphData::bearing
extern "C" Q_DECL_EXPORT
void ritual_set_20QCRhiColorGlyphCache9GlyphData7bearing(
    QCRhiColorGlyphCache::GlyphData *self,
    const QPointF *value) {
  self->bearing = *value;
}

//  reads the data member bool QCRhiColorGlyphCache::GlyphData::valid
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCRhiColorGlyphCache9GlyphData5valid(
    QCRhiColorGlyphCache::GlyphData *self) {
  return self->valid;
}

//  writes the data member bool QCRhiColorGlyphCache::GlyphData::valid
extern "C" Q_DECL_EXPORT
void ritual_set_20QCRhiColorGlyphCache9GlyphData5valid(
    QCRhiColorGlyphCache::GlyphData *self,
    bool value) {
  self->valid = value;
}

//  reads the data member quint32 QCRhiColorGlyphCache::GlyphData::ref
extern "C" Q_DECL_EXPORT
quint32 ritual_get_20QCRhiColorGlyphCache9GlyphData3ref(
    QCRhiColorGlyphCache::GlyphData *self) {
  return self->ref;
}

//  writes the data member quint32 QCRhiColorGlyphCache::GlyphData::ref
extern "C" Q_DECL_EXPORT
void ritual_set_20QCRhiColorGlyphCache9GlyphData3ref(
    QCRhiColorGlyphCache::GlyphData *self,
    quint32 value) {
  self->ref = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QCRhiColorGlyphCache::GlyphData::~GlyphData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCRhiColorGlyphCache9GlyphDataD1Ev(
    QCRhiColorGlyphCache::GlyphData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCRhiColorGlyphCache::GlyphData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCRhiColorGlyphCache_GlyphData() {
  return new QMetaType(QMetaType::fromType<QCRhiColorGlyphCache::GlyphData>());
}
