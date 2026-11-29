//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiPassResourceTracker::Texture::~Texture()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiPassResourceTracker7TextureD1Ev(
    QRhiPassResourceTracker::Texture *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiPassResourceTracker::Texture::Texture()
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::Texture *ritual_ZN23QRhiPassResourceTracker7TextureC1Ev() {
  return new QRhiPassResourceTracker::Texture();
}

//  QRhiPassResourceTracker::Texture::Texture(const
//      QRhiPassResourceTracker::Texture &other)
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::Texture *ritual_ZN23QRhiPassResourceTracker7TextureC1ERKS0_(
    const QRhiPassResourceTracker::Texture *other) {
  return new QRhiPassResourceTracker::Texture(*other);
}

//  reads the data member TextureAccess
//      QRhiPassResourceTracker::Texture::access
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::TextureAccess ritual_get_23QRhiPassResourceTracker7Texture6access(
    QRhiPassResourceTracker::Texture *self) {
  return self->access;
}

//  writes the data member TextureAccess
//      QRhiPassResourceTracker::Texture::access
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiPassResourceTracker7Texture6access(
    QRhiPassResourceTracker::Texture *self,
    QRhiPassResourceTracker::TextureAccess value) {
  self->access = value;
}

//  reads the data member TextureStage
//      QRhiPassResourceTracker::Texture::stage
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::TextureStage ritual_get_23QRhiPassResourceTracker7Texture5stage(
    QRhiPassResourceTracker::Texture *self) {
  return self->stage;
}

//  writes the data member TextureStage
//      QRhiPassResourceTracker::Texture::stage
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiPassResourceTracker7Texture5stage(
    QRhiPassResourceTracker::Texture *self,
    QRhiPassResourceTracker::TextureStage value) {
  self->stage = value;
}

//  reads the data member UsageState
//      QRhiPassResourceTracker::Texture::stateAtPassBegin
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::UsageState *ritual_get_23QRhiPassResourceTracker7Texture16stateAtPassBegin(
    QRhiPassResourceTracker::Texture *self) {
  return &self->stateAtPassBegin;
}

//  writes the data member UsageState
//      QRhiPassResourceTracker::Texture::stateAtPassBegin
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiPassResourceTracker7Texture16stateAtPassBegin(
    QRhiPassResourceTracker::Texture *self,
    const QRhiPassResourceTracker::UsageState *value) {
  self->stateAtPassBegin = *value;
}
