//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhidistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgrhidistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qdistancefield_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGRhiDistanceFieldGlyphCache::TextureInfo::TextureInfo(const QRect
//      &preallocRect)
extern "C" Q_DECL_EXPORT
QSGRhiDistanceFieldGlyphCache::TextureInfo *ritual_ZN29QSGRhiDistanceFieldGlyphCache11TextureInfoC1ERK5QRect(
    const QRect *preallocRect) {
  return new QSGRhiDistanceFieldGlyphCache::TextureInfo(*preallocRect);
}

//  reads the data member QRhiTexture *
//      QSGRhiDistanceFieldGlyphCache::TextureInfo::texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_29QSGRhiDistanceFieldGlyphCache11TextureInfo7texture(
    QSGRhiDistanceFieldGlyphCache::TextureInfo *self) {
  return self->texture;
}

//  writes the data member QRhiTexture *
//      QSGRhiDistanceFieldGlyphCache::TextureInfo::texture
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache11TextureInfo7texture(
    QSGRhiDistanceFieldGlyphCache::TextureInfo *self,
    QRhiTexture *value) {
  self->texture = value;
}

//  reads the data member QSize
//      QSGRhiDistanceFieldGlyphCache::TextureInfo::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_29QSGRhiDistanceFieldGlyphCache11TextureInfo4size(
    QSGRhiDistanceFieldGlyphCache::TextureInfo *self) {
  return &self->size;
}

//  writes the data member QSize
//      QSGRhiDistanceFieldGlyphCache::TextureInfo::size
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache11TextureInfo4size(
    QSGRhiDistanceFieldGlyphCache::TextureInfo *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member QRect
//      QSGRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea
extern "C" Q_DECL_EXPORT
QRect *ritual_get_29QSGRhiDistanceFieldGlyphCache11TextureInfo13allocatedArea(
    QSGRhiDistanceFieldGlyphCache::TextureInfo *self) {
  return &self->allocatedArea;
}

//  writes the data member QRect
//      QSGRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache11TextureInfo13allocatedArea(
    QSGRhiDistanceFieldGlyphCache::TextureInfo *self,
    const QRect *value) {
  self->allocatedArea = *value;
}

//  reads the data member QDistanceField
//      QSGRhiDistanceFieldGlyphCache::TextureInfo::image
extern "C" Q_DECL_EXPORT
QDistanceField *ritual_get_29QSGRhiDistanceFieldGlyphCache11TextureInfo5image(
    QSGRhiDistanceFieldGlyphCache::TextureInfo *self) {
  return &self->image;
}

//  writes the data member QDistanceField
//      QSGRhiDistanceFieldGlyphCache::TextureInfo::image
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache11TextureInfo5image(
    QSGRhiDistanceFieldGlyphCache::TextureInfo *self,
    const QDistanceField *value) {
  self->image = *value;
}

//  reads the data member int
//      QSGRhiDistanceFieldGlyphCache::TextureInfo::padding
extern "C" Q_DECL_EXPORT
int ritual_get_29QSGRhiDistanceFieldGlyphCache11TextureInfo7padding(
    QSGRhiDistanceFieldGlyphCache::TextureInfo *self) {
  return self->padding;
}

//  writes the data member int
//      QSGRhiDistanceFieldGlyphCache::TextureInfo::padding
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache11TextureInfo7padding(
    QSGRhiDistanceFieldGlyphCache::TextureInfo *self,
    int value) {
  self->padding = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QSGRhiDistanceFieldGlyphCache::TextureInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGRhiDistanceFieldGlyphCache::TextureInfo> *ritual_list_make_QSGRhiDistanceFieldGlyphCache__TextureInfo() {
  return new QList<QSGRhiDistanceFieldGlyphCache::TextureInfo>();
}

//  void QList<QSGRhiDistanceFieldGlyphCache::TextureInfo>::append(const
//      QSGRhiDistanceFieldGlyphCache::TextureInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGRhiDistanceFieldGlyphCache__TextureInfo(
    QList<QSGRhiDistanceFieldGlyphCache::TextureInfo> *self,
    const QSGRhiDistanceFieldGlyphCache::TextureInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QSGRhiDistanceFieldGlyphCache::TextureInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGRhiDistanceFieldGlyphCache__TextureInfo(
    const QList<QSGRhiDistanceFieldGlyphCache::TextureInfo> *self) {
  return self->size();
}

//  const QSGRhiDistanceFieldGlyphCache::TextureInfo
//      &QList<QSGRhiDistanceFieldGlyphCache::TextureInfo>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSGRhiDistanceFieldGlyphCache::TextureInfo *ritual_list_at_QSGRhiDistanceFieldGlyphCache__TextureInfo(
    const QList<QSGRhiDistanceFieldGlyphCache::TextureInfo> *self,
    long long index) {
  return new QSGRhiDistanceFieldGlyphCache::TextureInfo(self->at(index));
}

//  QList<QSGRhiDistanceFieldGlyphCache::TextureInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGRhiDistanceFieldGlyphCache__TextureInfo(
    QList<QSGRhiDistanceFieldGlyphCache::TextureInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGRhiDistanceFieldGlyphCache::TextureInfo::~TextureInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGRhiDistanceFieldGlyphCache11TextureInfoD1Ev(
    QSGRhiDistanceFieldGlyphCache::TextureInfo *self) {
  delete self;
}
