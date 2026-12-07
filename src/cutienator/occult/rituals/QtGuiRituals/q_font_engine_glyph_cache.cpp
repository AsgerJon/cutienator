//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontengineglyphcache_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengineglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtransform.h>
#include <QtGui/qcolor.h>

//  QFontEngineGlyphCache::QFontEngineGlyphCache(QFontEngine::GlyphFormat
//      format, const QTransform &matrix, const QColor &color)
extern "C" Q_DECL_EXPORT
QFontEngineGlyphCache *ritual_ZN21QFontEngineGlyphCacheC1EN11QFontEngine11GlyphFormatERK10QTransformRK6QColor(
    QFontEngine::GlyphFormat format,
    const QTransform *matrix,
    const QColor *color) {
  return new QFontEngineGlyphCache(format, *matrix, *color);
}

//  QFontEngineGlyphCache::~QFontEngineGlyphCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QFontEngineGlyphCacheD1Ev(QFontEngineGlyphCache *self) {
  delete self;
}

//  QFontEngine::GlyphFormat QFontEngineGlyphCache::glyphFormat() const
extern "C" Q_DECL_EXPORT
QFontEngine::GlyphFormat ritual_ZNK21QFontEngineGlyphCache11glyphFormatEv(
    const QFontEngineGlyphCache *self) {
  return self->glyphFormat();
}

//  const QTransform &QFontEngineGlyphCache::transform() const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK21QFontEngineGlyphCache9transformEv(
    const QFontEngineGlyphCache *self) {
  return new QTransform(self->transform());
}

//  const QColor &QFontEngineGlyphCache::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK21QFontEngineGlyphCache5colorEv(
    const QFontEngineGlyphCache *self) {
  return new QColor(self->color());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QFontEngineGlyphCache::QFontEngineGlyphCache(const QFontEngineGlyphCache
//      &other)
extern "C" Q_DECL_EXPORT
QFontEngineGlyphCache *ritual_ZN21QFontEngineGlyphCacheC1ERKS_(
    const QFontEngineGlyphCache *other) {
  return new QFontEngineGlyphCache(*other);
}

//  reads the data member QFontEngine::GlyphFormat
//      QFontEngineGlyphCache::m_format
extern "C" Q_DECL_EXPORT
QFontEngine::GlyphFormat ritual_get_21QFontEngineGlyphCache8m_format(
    QFontEngineGlyphCache *self) {
  return self->m_format;
}

//  writes the data member QFontEngine::GlyphFormat
//      QFontEngineGlyphCache::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_21QFontEngineGlyphCache8m_format(
    QFontEngineGlyphCache *self,
    QFontEngine::GlyphFormat value) {
  self->m_format = value;
}

//  reads the data member QTransform QFontEngineGlyphCache::m_transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_21QFontEngineGlyphCache11m_transform(
    QFontEngineGlyphCache *self) {
  return &self->m_transform;
}

//  writes the data member QTransform QFontEngineGlyphCache::m_transform
extern "C" Q_DECL_EXPORT
void ritual_set_21QFontEngineGlyphCache11m_transform(
    QFontEngineGlyphCache *self,
    const QTransform *value) {
  self->m_transform = *value;
}

//  reads the data member QColor QFontEngineGlyphCache::m_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QFontEngineGlyphCache7m_color(
    QFontEngineGlyphCache *self) {
  return &self->m_color;
}

//  writes the data member QColor QFontEngineGlyphCache::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_21QFontEngineGlyphCache7m_color(
    QFontEngineGlyphCache *self,
    const QColor *value) {
  self->m_color = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontEngineGlyphCache, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontEngineGlyphCache() {
  return new QMetaType(QMetaType::fromType<QFontEngineGlyphCache>());
}
