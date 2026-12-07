//  Written by dev_tooling.RitualGenerator from the records of QtCanvasPainte
//  r/6.12.0/QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  bool QCRhiDistanceFieldGlyphCache::TextureInfo::operator==(const
//      TextureInfo &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QCRhiDistanceFieldGlyphCache11TextureInfoeqERKS0_(
    const QCRhiDistanceFieldGlyphCache::TextureInfo *self,
    const QCRhiDistanceFieldGlyphCache::TextureInfo *other) {
  return self->operator==(*other);
}

//  QCRhiDistanceFieldGlyphCache::TextureInfo::TextureInfo(const QRect
//      &preallocRect)
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::TextureInfo *ritual_ZN28QCRhiDistanceFieldGlyphCache11TextureInfoC1ERK5QRect(
    const QRect *preallocRect) {
  return new QCRhiDistanceFieldGlyphCache::TextureInfo(*preallocRect);
}

//  QCRhiDistanceFieldGlyphCache::TextureInfo::~TextureInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QCRhiDistanceFieldGlyphCache11TextureInfoD1Ev(
    QCRhiDistanceFieldGlyphCache::TextureInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtGui/QtGui>
#include <QtGui/private/qdistancefield_p.h>
#include <QtCore/qlist.h>

//  QCRhiDistanceFieldGlyphCache::TextureInfo::TextureInfo(const
//      QCRhiDistanceFieldGlyphCache::TextureInfo &other)
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::TextureInfo *ritual_ZN28QCRhiDistanceFieldGlyphCache11TextureInfoC1ERKS0_(
    const QCRhiDistanceFieldGlyphCache::TextureInfo *other) {
  return new QCRhiDistanceFieldGlyphCache::TextureInfo(*other);
}

//  reads the data member QRhiTexture *
//      QCRhiDistanceFieldGlyphCache::TextureInfo::texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_28QCRhiDistanceFieldGlyphCache11TextureInfo7texture(
    QCRhiDistanceFieldGlyphCache::TextureInfo *self) {
  return self->texture;
}

//  writes the data member QRhiTexture *
//      QCRhiDistanceFieldGlyphCache::TextureInfo::texture
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache11TextureInfo7texture(
    QCRhiDistanceFieldGlyphCache::TextureInfo *self,
    QRhiTexture *value) {
  self->texture = value;
}

//  reads the data member QSize
//      QCRhiDistanceFieldGlyphCache::TextureInfo::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_28QCRhiDistanceFieldGlyphCache11TextureInfo4size(
    QCRhiDistanceFieldGlyphCache::TextureInfo *self) {
  return &self->size;
}

//  writes the data member QSize
//      QCRhiDistanceFieldGlyphCache::TextureInfo::size
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache11TextureInfo4size(
    QCRhiDistanceFieldGlyphCache::TextureInfo *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member QRect
//      QCRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea
extern "C" Q_DECL_EXPORT
QRect *ritual_get_28QCRhiDistanceFieldGlyphCache11TextureInfo13allocatedArea(
    QCRhiDistanceFieldGlyphCache::TextureInfo *self) {
  return &self->allocatedArea;
}

//  writes the data member QRect
//      QCRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache11TextureInfo13allocatedArea(
    QCRhiDistanceFieldGlyphCache::TextureInfo *self,
    const QRect *value) {
  self->allocatedArea = *value;
}

//  reads the data member QDistanceField
//      QCRhiDistanceFieldGlyphCache::TextureInfo::image
extern "C" Q_DECL_EXPORT
QDistanceField *ritual_get_28QCRhiDistanceFieldGlyphCache11TextureInfo5image(
    QCRhiDistanceFieldGlyphCache::TextureInfo *self) {
  return &self->image;
}

//  writes the data member QDistanceField
//      QCRhiDistanceFieldGlyphCache::TextureInfo::image
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache11TextureInfo5image(
    QCRhiDistanceFieldGlyphCache::TextureInfo *self,
    const QDistanceField *value) {
  self->image = *value;
}

//  reads the data member int
//      QCRhiDistanceFieldGlyphCache::TextureInfo::padding
extern "C" Q_DECL_EXPORT
int ritual_get_28QCRhiDistanceFieldGlyphCache11TextureInfo7padding(
    QCRhiDistanceFieldGlyphCache::TextureInfo *self) {
  return self->padding;
}

//  writes the data member int
//      QCRhiDistanceFieldGlyphCache::TextureInfo::padding
extern "C" Q_DECL_EXPORT
void ritual_set_28QCRhiDistanceFieldGlyphCache11TextureInfo7padding(
    QCRhiDistanceFieldGlyphCache::TextureInfo *self,
    int value) {
  self->padding = value;
}

//  QList<QCRhiDistanceFieldGlyphCache::TextureInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QCRhiDistanceFieldGlyphCache::TextureInfo> *ritual_list_make_QCRhiDistanceFieldGlyphCache__TextureInfo() {
  return new QList<QCRhiDistanceFieldGlyphCache::TextureInfo>();
}

//  void QList<QCRhiDistanceFieldGlyphCache::TextureInfo>::append(const
//      QCRhiDistanceFieldGlyphCache::TextureInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCRhiDistanceFieldGlyphCache__TextureInfo(
    QList<QCRhiDistanceFieldGlyphCache::TextureInfo> *self,
    const QCRhiDistanceFieldGlyphCache::TextureInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QCRhiDistanceFieldGlyphCache::TextureInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCRhiDistanceFieldGlyphCache__TextureInfo(
    const QList<QCRhiDistanceFieldGlyphCache::TextureInfo> *self) {
  return self->size();
}

//  const QCRhiDistanceFieldGlyphCache::TextureInfo
//      &QList<QCRhiDistanceFieldGlyphCache::TextureInfo>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QCRhiDistanceFieldGlyphCache::TextureInfo *ritual_list_at_QCRhiDistanceFieldGlyphCache__TextureInfo(
    const QList<QCRhiDistanceFieldGlyphCache::TextureInfo> *self,
    long long index) {
  return new QCRhiDistanceFieldGlyphCache::TextureInfo(self->at(index));
}

//  QList<QCRhiDistanceFieldGlyphCache::TextureInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCRhiDistanceFieldGlyphCache__TextureInfo(
    QList<QCRhiDistanceFieldGlyphCache::TextureInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCRhiDistanceFieldGlyphCache::TextureInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCRhiDistanceFieldGlyphCache_TextureInfo() {
  return new QMetaType(QMetaType::fromType<QCRhiDistanceFieldGlyphCache::TextureInfo>());
}

//  the QMetaType of QList<QCRhiDistanceFieldGlyphCache::TextureInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCRhiDistanceFieldGlyphCache__TextureInfo() {
  return new QMetaType(QMetaType::fromType<QList<QCRhiDistanceFieldGlyphCache::TextureInfo>>());
}

//  the QMetaSequence of QList<QCRhiDistanceFieldGlyphCache::TextureInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCRhiDistanceFieldGlyphCache__TextureInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCRhiDistanceFieldGlyphCache::TextureInfo>>());
}
