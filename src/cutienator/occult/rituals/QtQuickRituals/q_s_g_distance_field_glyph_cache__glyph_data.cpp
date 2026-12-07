//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtGui/qpainterpath.h>

//  QSGDistanceFieldGlyphCache::GlyphData::GlyphData()
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::GlyphData *ritual_ZN26QSGDistanceFieldGlyphCache9GlyphDataC1Ev() {
  return new QSGDistanceFieldGlyphCache::GlyphData();
}

//  reads the data member Texture *
//      QSGDistanceFieldGlyphCache::GlyphData::texture
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::Texture *ritual_get_26QSGDistanceFieldGlyphCache9GlyphData7texture(
    QSGDistanceFieldGlyphCache::GlyphData *self) {
  return self->texture;
}

//  writes the data member Texture *
//      QSGDistanceFieldGlyphCache::GlyphData::texture
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache9GlyphData7texture(
    QSGDistanceFieldGlyphCache::GlyphData *self,
    QSGDistanceFieldGlyphCache::Texture *value) {
  self->texture = value;
}

//  reads the data member TexCoord
//      QSGDistanceFieldGlyphCache::GlyphData::texCoord
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::TexCoord *ritual_get_26QSGDistanceFieldGlyphCache9GlyphData8texCoord(
    QSGDistanceFieldGlyphCache::GlyphData *self) {
  return &self->texCoord;
}

//  writes the data member TexCoord
//      QSGDistanceFieldGlyphCache::GlyphData::texCoord
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache9GlyphData8texCoord(
    QSGDistanceFieldGlyphCache::GlyphData *self,
    const QSGDistanceFieldGlyphCache::TexCoord *value) {
  self->texCoord = *value;
}

//  reads the data member QRectF
//      QSGDistanceFieldGlyphCache::GlyphData::boundingRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_26QSGDistanceFieldGlyphCache9GlyphData12boundingRect(
    QSGDistanceFieldGlyphCache::GlyphData *self) {
  return &self->boundingRect;
}

//  writes the data member QRectF
//      QSGDistanceFieldGlyphCache::GlyphData::boundingRect
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache9GlyphData12boundingRect(
    QSGDistanceFieldGlyphCache::GlyphData *self,
    const QRectF *value) {
  self->boundingRect = *value;
}

//  reads the data member QPainterPath
//      QSGDistanceFieldGlyphCache::GlyphData::path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_26QSGDistanceFieldGlyphCache9GlyphData4path(
    QSGDistanceFieldGlyphCache::GlyphData *self) {
  return &self->path;
}

//  writes the data member QPainterPath
//      QSGDistanceFieldGlyphCache::GlyphData::path
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache9GlyphData4path(
    QSGDistanceFieldGlyphCache::GlyphData *self,
    const QPainterPath *value) {
  self->path = *value;
}

//  reads the data member quint32 QSGDistanceFieldGlyphCache::GlyphData::ref
extern "C" Q_DECL_EXPORT
quint32 ritual_get_26QSGDistanceFieldGlyphCache9GlyphData3ref(
    QSGDistanceFieldGlyphCache::GlyphData *self) {
  return self->ref;
}

//  writes the data member quint32 QSGDistanceFieldGlyphCache::GlyphData::ref
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache9GlyphData3ref(
    QSGDistanceFieldGlyphCache::GlyphData *self,
    quint32 value) {
  self->ref = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGDistanceFieldGlyphCache::GlyphData::~GlyphData()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache9GlyphDataD1Ev(
    QSGDistanceFieldGlyphCache::GlyphData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGDistanceFieldGlyphCache::GlyphData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGDistanceFieldGlyphCache_GlyphData() {
  return new QMetaType(QMetaType::fromType<QSGDistanceFieldGlyphCache::GlyphData>());
}
