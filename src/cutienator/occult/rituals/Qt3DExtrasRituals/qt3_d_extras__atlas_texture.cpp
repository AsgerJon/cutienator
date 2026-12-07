//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qtextureatlas_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DExtras::AtlasTexture::~AtlasTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras12AtlasTextureD1Ev(
    Qt3DExtras::AtlasTexture *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  Qt3DExtras::AtlasTexture::AtlasTexture()
extern "C" Q_DECL_EXPORT
Qt3DExtras::AtlasTexture *ritual_ZN10Qt3DExtras12AtlasTextureC1Ev() {
  return new Qt3DExtras::AtlasTexture();
}

//  Qt3DExtras::AtlasTexture::AtlasTexture(const Qt3DExtras::AtlasTexture
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DExtras::AtlasTexture *ritual_ZN10Qt3DExtras12AtlasTextureC1ERKS0_(
    const Qt3DExtras::AtlasTexture *other) {
  return new Qt3DExtras::AtlasTexture(*other);
}

//  reads the data member QRect Qt3DExtras::AtlasTexture::position
extern "C" Q_DECL_EXPORT
QRect *ritual_get_10Qt3DExtras12AtlasTexture8position(
    Qt3DExtras::AtlasTexture *self) {
  return &self->position;
}

//  writes the data member QRect Qt3DExtras::AtlasTexture::position
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras12AtlasTexture8position(
    Qt3DExtras::AtlasTexture *self,
    const QRect *value) {
  self->position = *value;
}

//  reads the data member int Qt3DExtras::AtlasTexture::padding
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras12AtlasTexture7padding(
    Qt3DExtras::AtlasTexture *self) {
  return self->padding;
}

//  writes the data member int Qt3DExtras::AtlasTexture::padding
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras12AtlasTexture7padding(
    Qt3DExtras::AtlasTexture *self,
    int value) {
  self->padding = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::AtlasTexture, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_AtlasTexture() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::AtlasTexture>());
}
