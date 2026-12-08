//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSGDistanceFieldGlyphCache::Texture::operator==(const Texture
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QSGDistanceFieldGlyphCache7TextureeqERKS0_(
    const QSGDistanceFieldGlyphCache::Texture *self,
    const QSGDistanceFieldGlyphCache::Texture *other) {
  return self->operator==(*other);
}

//  QSGDistanceFieldGlyphCache::Texture::~Texture()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache7TextureD1Ev(
    QSGDistanceFieldGlyphCache::Texture *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  QSGDistanceFieldGlyphCache::Texture::Texture()
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::Texture *ritual_ZN26QSGDistanceFieldGlyphCache7TextureC1Ev() {
  return new QSGDistanceFieldGlyphCache::Texture();
}

//  QSGDistanceFieldGlyphCache::Texture::Texture(const
//      QSGDistanceFieldGlyphCache::Texture &other)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::Texture *ritual_ZN26QSGDistanceFieldGlyphCache7TextureC1ERKS0_(
    const QSGDistanceFieldGlyphCache::Texture *other) {
  return new QSGDistanceFieldGlyphCache::Texture(*other);
}

//  reads the data member QRhiTexture *
//      QSGDistanceFieldGlyphCache::Texture::texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_26QSGDistanceFieldGlyphCache7Texture7texture(
    QSGDistanceFieldGlyphCache::Texture *self) {
  return self->texture;
}

//  writes the data member QRhiTexture *
//      QSGDistanceFieldGlyphCache::Texture::texture
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache7Texture7texture(
    QSGDistanceFieldGlyphCache::Texture *self,
    QRhiTexture *value) {
  self->texture = value;
}

//  reads the data member QSize QSGDistanceFieldGlyphCache::Texture::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_26QSGDistanceFieldGlyphCache7Texture4size(
    QSGDistanceFieldGlyphCache::Texture *self) {
  return &self->size;
}

//  writes the data member QSize QSGDistanceFieldGlyphCache::Texture::size
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache7Texture4size(
    QSGDistanceFieldGlyphCache::Texture *self,
    const QSize *value) {
  self->size = *value;
}

//  QList<QSGDistanceFieldGlyphCache::Texture>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGDistanceFieldGlyphCache::Texture> *ritual_list_make_QSGDistanceFieldGlyphCache__Texture() {
  return new QList<QSGDistanceFieldGlyphCache::Texture>();
}

//  void QList<QSGDistanceFieldGlyphCache::Texture>::append(const
//      QSGDistanceFieldGlyphCache::Texture &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGDistanceFieldGlyphCache__Texture(
    QList<QSGDistanceFieldGlyphCache::Texture> *self,
    const QSGDistanceFieldGlyphCache::Texture *element) {
  self->append(*element);
}

//  qsizetype QList<QSGDistanceFieldGlyphCache::Texture>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGDistanceFieldGlyphCache__Texture(
    const QList<QSGDistanceFieldGlyphCache::Texture> *self) {
  return self->size();
}

//  const QSGDistanceFieldGlyphCache::Texture
//      &QList<QSGDistanceFieldGlyphCache::Texture>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::Texture *ritual_list_at_QSGDistanceFieldGlyphCache__Texture(
    const QList<QSGDistanceFieldGlyphCache::Texture> *self,
    long long index) {
  return new QSGDistanceFieldGlyphCache::Texture(self->at(index));
}

//  QList<QSGDistanceFieldGlyphCache::Texture>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGDistanceFieldGlyphCache__Texture(
    QList<QSGDistanceFieldGlyphCache::Texture> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGDistanceFieldGlyphCache::Texture, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGDistanceFieldGlyphCache_Texture() {
  return new QMetaType(QMetaType::fromType<QSGDistanceFieldGlyphCache::Texture>());
}

//  the QMetaType of QList<QSGDistanceFieldGlyphCache::Texture>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSGDistanceFieldGlyphCache__Texture() {
  return new QMetaType(QMetaType::fromType<QList<QSGDistanceFieldGlyphCache::Texture>>());
}

//  the QMetaSequence of QList<QSGDistanceFieldGlyphCache::Texture>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSGDistanceFieldGlyphCache__Texture() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSGDistanceFieldGlyphCache::Texture>>());
}
