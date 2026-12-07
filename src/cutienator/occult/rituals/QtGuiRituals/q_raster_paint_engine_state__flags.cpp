//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpaintengine_raster_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpaintengine_raster_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRasterPaintEngineState::Flags::~Flags()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRasterPaintEngineState5FlagsD1Ev(
    QRasterPaintEngineState::Flags *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRasterPaintEngineState::Flags::Flags()
extern "C" Q_DECL_EXPORT
QRasterPaintEngineState::Flags *ritual_ZN23QRasterPaintEngineState5FlagsC1Ev() {
  return new QRasterPaintEngineState::Flags();
}

//  QRasterPaintEngineState::Flags::Flags(const
//      QRasterPaintEngineState::Flags &other)
extern "C" Q_DECL_EXPORT
QRasterPaintEngineState::Flags *ritual_ZN23QRasterPaintEngineState5FlagsC1ERKS0_(
    const QRasterPaintEngineState::Flags *other) {
  return new QRasterPaintEngineState::Flags(*other);
}

//  reads the data member uint
//      QRasterPaintEngineState::Flags::has_clip_ownership
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState5Flags18has_clip_ownership(
    QRasterPaintEngineState::Flags *self) {
  return self->has_clip_ownership;
}

//  writes the data member uint
//      QRasterPaintEngineState::Flags::has_clip_ownership
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState5Flags18has_clip_ownership(
    QRasterPaintEngineState::Flags *self,
    uint value) {
  self->has_clip_ownership = value;
}

//  reads the data member uint QRasterPaintEngineState::Flags::fast_pen
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState5Flags8fast_pen(
    QRasterPaintEngineState::Flags *self) {
  return self->fast_pen;
}

//  writes the data member uint QRasterPaintEngineState::Flags::fast_pen
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState5Flags8fast_pen(
    QRasterPaintEngineState::Flags *self,
    uint value) {
  self->fast_pen = value;
}

//  reads the data member uint
//      QRasterPaintEngineState::Flags::non_complex_pen
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState5Flags15non_complex_pen(
    QRasterPaintEngineState::Flags *self) {
  return self->non_complex_pen;
}

//  writes the data member uint
//      QRasterPaintEngineState::Flags::non_complex_pen
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState5Flags15non_complex_pen(
    QRasterPaintEngineState::Flags *self,
    uint value) {
  self->non_complex_pen = value;
}

//  reads the data member uint QRasterPaintEngineState::Flags::antialiased
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState5Flags11antialiased(
    QRasterPaintEngineState::Flags *self) {
  return self->antialiased;
}

//  writes the data member uint QRasterPaintEngineState::Flags::antialiased
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState5Flags11antialiased(
    QRasterPaintEngineState::Flags *self,
    uint value) {
  self->antialiased = value;
}

//  reads the data member uint QRasterPaintEngineState::Flags::bilinear
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState5Flags8bilinear(
    QRasterPaintEngineState::Flags *self) {
  return self->bilinear;
}

//  writes the data member uint QRasterPaintEngineState::Flags::bilinear
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState5Flags8bilinear(
    QRasterPaintEngineState::Flags *self,
    uint value) {
  self->bilinear = value;
}

//  reads the data member uint QRasterPaintEngineState::Flags::fast_text
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState5Flags9fast_text(
    QRasterPaintEngineState::Flags *self) {
  return self->fast_text;
}

//  writes the data member uint QRasterPaintEngineState::Flags::fast_text
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState5Flags9fast_text(
    QRasterPaintEngineState::Flags *self,
    uint value) {
  self->fast_text = value;
}

//  reads the data member uint QRasterPaintEngineState::Flags::tx_noshear
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState5Flags10tx_noshear(
    QRasterPaintEngineState::Flags *self) {
  return self->tx_noshear;
}

//  writes the data member uint QRasterPaintEngineState::Flags::tx_noshear
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState5Flags10tx_noshear(
    QRasterPaintEngineState::Flags *self,
    uint value) {
  self->tx_noshear = value;
}

//  reads the data member uint QRasterPaintEngineState::Flags::fast_images
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState5Flags11fast_images(
    QRasterPaintEngineState::Flags *self) {
  return self->fast_images;
}

//  writes the data member uint QRasterPaintEngineState::Flags::fast_images
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState5Flags11fast_images(
    QRasterPaintEngineState::Flags *self,
    uint value) {
  self->fast_images = value;
}

//  reads the data member uint QRasterPaintEngineState::Flags::cosmetic_brush
extern "C" Q_DECL_EXPORT
uint ritual_get_23QRasterPaintEngineState5Flags14cosmetic_brush(
    QRasterPaintEngineState::Flags *self) {
  return self->cosmetic_brush;
}

//  writes the data member uint
//      QRasterPaintEngineState::Flags::cosmetic_brush
extern "C" Q_DECL_EXPORT
void ritual_set_23QRasterPaintEngineState5Flags14cosmetic_brush(
    QRasterPaintEngineState::Flags *self,
    uint value) {
  self->cosmetic_brush = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRasterPaintEngineState::Flags, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRasterPaintEngineState_Flags() {
  return new QMetaType(QMetaType::fromType<QRasterPaintEngineState::Flags>());
}
