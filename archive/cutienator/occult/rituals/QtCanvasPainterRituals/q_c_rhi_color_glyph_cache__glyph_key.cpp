//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcrhicolorglyphcache_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcrhicolorglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QCRhiColorGlyphCache::GlyphKey::operator==(const GlyphKey &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QCRhiColorGlyphCache8GlyphKeyeqERKS0_(
    const QCRhiColorGlyphCache::GlyphKey *self,
    const QCRhiColorGlyphCache::GlyphKey *o) {
  return self->operator==(*o);
}

//  QCRhiColorGlyphCache::GlyphKey::GlyphKey()
extern "C" Q_DECL_EXPORT
QCRhiColorGlyphCache::GlyphKey *ritual_ZN20QCRhiColorGlyphCache8GlyphKeyC1Ev() {
  return new QCRhiColorGlyphCache::GlyphKey();
}

//  reads the data member QFontEngine::FaceId
//      QCRhiColorGlyphCache::GlyphKey::faceId
extern "C" Q_DECL_EXPORT
QFontEngine::FaceId *ritual_get_20QCRhiColorGlyphCache8GlyphKey6faceId(
    QCRhiColorGlyphCache::GlyphKey *self) {
  return &self->faceId;
}

//  writes the data member QFontEngine::FaceId
//      QCRhiColorGlyphCache::GlyphKey::faceId
extern "C" Q_DECL_EXPORT
void ritual_set_20QCRhiColorGlyphCache8GlyphKey6faceId(
    QCRhiColorGlyphCache::GlyphKey *self,
    const QFontEngine::FaceId *value) {
  self->faceId = *value;
}

//  reads the data member quint32 QCRhiColorGlyphCache::GlyphKey::glyph
extern "C" Q_DECL_EXPORT
quint32 ritual_get_20QCRhiColorGlyphCache8GlyphKey5glyph(
    QCRhiColorGlyphCache::GlyphKey *self) {
  return self->glyph;
}

//  writes the data member quint32 QCRhiColorGlyphCache::GlyphKey::glyph
extern "C" Q_DECL_EXPORT
void ritual_set_20QCRhiColorGlyphCache8GlyphKey5glyph(
    QCRhiColorGlyphCache::GlyphKey *self,
    quint32 value) {
  self->glyph = value;
}

//  reads the data member int QCRhiColorGlyphCache::GlyphKey::pixelSize
extern "C" Q_DECL_EXPORT
int ritual_get_20QCRhiColorGlyphCache8GlyphKey9pixelSize(
    QCRhiColorGlyphCache::GlyphKey *self) {
  return self->pixelSize;
}

//  writes the data member int QCRhiColorGlyphCache::GlyphKey::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QCRhiColorGlyphCache8GlyphKey9pixelSize(
    QCRhiColorGlyphCache::GlyphKey *self,
    int value) {
  self->pixelSize = value;
}

//  reads the data member float QCRhiColorGlyphCache::GlyphKey::scale
extern "C" Q_DECL_EXPORT
float ritual_get_20QCRhiColorGlyphCache8GlyphKey5scale(
    QCRhiColorGlyphCache::GlyphKey *self) {
  return self->scale;
}

//  writes the data member float QCRhiColorGlyphCache::GlyphKey::scale
extern "C" Q_DECL_EXPORT
void ritual_set_20QCRhiColorGlyphCache8GlyphKey5scale(
    QCRhiColorGlyphCache::GlyphKey *self,
    float value) {
  self->scale = value;
}

//  reads the data member QRgb QCRhiColorGlyphCache::GlyphKey::color
extern "C" Q_DECL_EXPORT
QRgb ritual_get_20QCRhiColorGlyphCache8GlyphKey5color(
    QCRhiColorGlyphCache::GlyphKey *self) {
  return self->color;
}

//  writes the data member QRgb QCRhiColorGlyphCache::GlyphKey::color
extern "C" Q_DECL_EXPORT
void ritual_set_20QCRhiColorGlyphCache8GlyphKey5color(
    QCRhiColorGlyphCache::GlyphKey *self,
    QRgb value) {
  self->color = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QCRhiColorGlyphCache::GlyphKey>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QCRhiColorGlyphCache::GlyphKey> *ritual_qset_make_QCRhiColorGlyphCache__GlyphKey() {
  return new QSet<QCRhiColorGlyphCache::GlyphKey>();
}

//  void QSet<QCRhiColorGlyphCache::GlyphKey>::insert(const
//      QCRhiColorGlyphCache::GlyphKey &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QCRhiColorGlyphCache__GlyphKey(
    QSet<QCRhiColorGlyphCache::GlyphKey> *self,
    const QCRhiColorGlyphCache::GlyphKey *element) {
  self->insert(*element);
}

//  qsizetype QSet<QCRhiColorGlyphCache::GlyphKey>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QCRhiColorGlyphCache__GlyphKey(
    const QSet<QCRhiColorGlyphCache::GlyphKey> *self) {
  return self->size();
}

//  const QCRhiColorGlyphCache::GlyphKey
//      &QSet<QCRhiColorGlyphCache::GlyphKey>::const_iterator::operator*()
//      const
extern "C" Q_DECL_EXPORT
QCRhiColorGlyphCache::GlyphKey *ritual_qset_at_QCRhiColorGlyphCache__GlyphKey(
    const QSet<QCRhiColorGlyphCache::GlyphKey> *self,
    long long index) {
  return new QCRhiColorGlyphCache::GlyphKey(*std::next(self->cbegin(), index));
}

//  QSet<QCRhiColorGlyphCache::GlyphKey>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QCRhiColorGlyphCache__GlyphKey(
    QSet<QCRhiColorGlyphCache::GlyphKey> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QCRhiColorGlyphCache::GlyphKey::~GlyphKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCRhiColorGlyphCache8GlyphKeyD1Ev(
    QCRhiColorGlyphCache::GlyphKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCRhiColorGlyphCache::GlyphKey, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCRhiColorGlyphCache_GlyphKey() {
  return new QMetaType(QMetaType::fromType<QCRhiColorGlyphCache::GlyphKey>());
}

//  the QMetaType of QSet<QCRhiColorGlyphCache::GlyphKey>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QCRhiColorGlyphCache__GlyphKey() {
  return new QMetaType(QMetaType::fromType<QSet<QCRhiColorGlyphCache::GlyphKey>>());
}

//  the QMetaSequence of QSet<QCRhiColorGlyphCache::GlyphKey>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QCRhiColorGlyphCache__GlyphKey() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QCRhiColorGlyphCache::GlyphKey>>());
}
