//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  DrawHelper::~DrawHelper()
extern "C" Q_DECL_EXPORT
void ritual_ZN10DrawHelperD1Ev(DrawHelper *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  DrawHelper::DrawHelper()
extern "C" Q_DECL_EXPORT
DrawHelper *ritual_ZN10DrawHelperC1Ev() {
  return new DrawHelper();
}

//  DrawHelper::DrawHelper(const DrawHelper &other)
extern "C" Q_DECL_EXPORT
DrawHelper *ritual_ZN10DrawHelperC1ERKS_(const DrawHelper *other) {
  return new DrawHelper(*other);
}

//  reads the data member ProcessSpans DrawHelper::blendColor
extern "C" Q_DECL_EXPORT
void *ritual_get_10DrawHelper10blendColor(DrawHelper *self) {
  return reinterpret_cast<void *>(self->blendColor);
}

//  writes the data member ProcessSpans DrawHelper::blendColor
extern "C" Q_DECL_EXPORT
void ritual_set_10DrawHelper10blendColor(DrawHelper *self, void *value) {
  self->blendColor = reinterpret_cast<ProcessSpans>(value);
}

//  reads the data member BitmapBlitFunc DrawHelper::bitmapBlit
extern "C" Q_DECL_EXPORT
void *ritual_get_10DrawHelper10bitmapBlit(DrawHelper *self) {
  return reinterpret_cast<void *>(self->bitmapBlit);
}

//  writes the data member BitmapBlitFunc DrawHelper::bitmapBlit
extern "C" Q_DECL_EXPORT
void ritual_set_10DrawHelper10bitmapBlit(DrawHelper *self, void *value) {
  self->bitmapBlit = reinterpret_cast<BitmapBlitFunc>(value);
}

//  reads the data member AlphamapBlitFunc DrawHelper::alphamapBlit
extern "C" Q_DECL_EXPORT
void *ritual_get_10DrawHelper12alphamapBlit(DrawHelper *self) {
  return reinterpret_cast<void *>(self->alphamapBlit);
}

//  writes the data member AlphamapBlitFunc DrawHelper::alphamapBlit
extern "C" Q_DECL_EXPORT
void ritual_set_10DrawHelper12alphamapBlit(DrawHelper *self, void *value) {
  self->alphamapBlit = reinterpret_cast<AlphamapBlitFunc>(value);
}

//  reads the data member AlphaRGBBlitFunc DrawHelper::alphaRGBBlit
extern "C" Q_DECL_EXPORT
void *ritual_get_10DrawHelper12alphaRGBBlit(DrawHelper *self) {
  return reinterpret_cast<void *>(self->alphaRGBBlit);
}

//  writes the data member AlphaRGBBlitFunc DrawHelper::alphaRGBBlit
extern "C" Q_DECL_EXPORT
void ritual_set_10DrawHelper12alphaRGBBlit(DrawHelper *self, void *value) {
  self->alphaRGBBlit = reinterpret_cast<AlphaRGBBlitFunc>(value);
}

//  reads the data member RectFillFunc DrawHelper::fillRect
extern "C" Q_DECL_EXPORT
void *ritual_get_10DrawHelper8fillRect(DrawHelper *self) {
  return reinterpret_cast<void *>(self->fillRect);
}

//  writes the data member RectFillFunc DrawHelper::fillRect
extern "C" Q_DECL_EXPORT
void ritual_set_10DrawHelper8fillRect(DrawHelper *self, void *value) {
  self->fillRect = reinterpret_cast<RectFillFunc>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DrawHelper, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DrawHelper() {
  return new QMetaType(QMetaType::fromType<DrawHelper>());
}
