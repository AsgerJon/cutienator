//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qabstractgeotilecache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qabstractgeotilecache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGeoTileTexture::~QGeoTileTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGeoTileTextureD1Ev(QGeoTileTexture *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtLocation/private/qgeotilespec_p.h>
#include <QtGui/qimage.h>

//  QGeoTileTexture::QGeoTileTexture()
extern "C" Q_DECL_EXPORT
QGeoTileTexture *ritual_ZN15QGeoTileTextureC1Ev() {
  return new QGeoTileTexture();
}

//  QGeoTileTexture::QGeoTileTexture(const QGeoTileTexture &other)
extern "C" Q_DECL_EXPORT
QGeoTileTexture *ritual_ZN15QGeoTileTextureC1ERKS_(
    const QGeoTileTexture *other) {
  return new QGeoTileTexture(*other);
}

//  reads the data member QGeoTileSpec QGeoTileTexture::spec
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_get_15QGeoTileTexture4spec(QGeoTileTexture *self) {
  return &self->spec;
}

//  writes the data member QGeoTileSpec QGeoTileTexture::spec
extern "C" Q_DECL_EXPORT
void ritual_set_15QGeoTileTexture4spec(
    QGeoTileTexture *self,
    const QGeoTileSpec *value) {
  self->spec = *value;
}

//  reads the data member QImage QGeoTileTexture::image
extern "C" Q_DECL_EXPORT
QImage *ritual_get_15QGeoTileTexture5image(QGeoTileTexture *self) {
  return &self->image;
}

//  writes the data member QImage QGeoTileTexture::image
extern "C" Q_DECL_EXPORT
void ritual_set_15QGeoTileTexture5image(
    QGeoTileTexture *self,
    const QImage *value) {
  self->image = *value;
}

//  reads the data member bool QGeoTileTexture::textureBound
extern "C" Q_DECL_EXPORT
bool ritual_get_15QGeoTileTexture12textureBound(QGeoTileTexture *self) {
  return self->textureBound;
}

//  writes the data member bool QGeoTileTexture::textureBound
extern "C" Q_DECL_EXPORT
void ritual_set_15QGeoTileTexture12textureBound(
    QGeoTileTexture *self,
    bool value) {
  self->textureBound = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoTileTexture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoTileTexture() {
  return new QMetaType(QMetaType::fromType<QGeoTileTexture>());
}
