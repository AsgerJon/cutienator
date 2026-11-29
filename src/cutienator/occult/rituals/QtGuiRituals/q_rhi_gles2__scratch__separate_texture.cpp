//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiGles2::Scratch::SeparateTexture::~SeparateTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles27Scratch15SeparateTextureD1Ev(
    QRhiGles2::Scratch::SeparateTexture *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QRhiGles2::Scratch::SeparateTexture::SeparateTexture()
extern "C" Q_DECL_EXPORT
QRhiGles2::Scratch::SeparateTexture *ritual_ZN9QRhiGles27Scratch15SeparateTextureC1Ev() {
  return new QRhiGles2::Scratch::SeparateTexture();
}

//  QRhiGles2::Scratch::SeparateTexture::SeparateTexture(const
//      QRhiGles2::Scratch::SeparateTexture &other)
extern "C" Q_DECL_EXPORT
QRhiGles2::Scratch::SeparateTexture *ritual_ZN9QRhiGles27Scratch15SeparateTextureC1ERKS1_(
    const QRhiGles2::Scratch::SeparateTexture *other) {
  return new QRhiGles2::Scratch::SeparateTexture(*other);
}

//  reads the data member QGles2Texture *
//      QRhiGles2::Scratch::SeparateTexture::texture
extern "C" Q_DECL_EXPORT
QGles2Texture *ritual_get_9QRhiGles27Scratch15SeparateTexture7texture(
    QRhiGles2::Scratch::SeparateTexture *self) {
  return self->texture;
}

//  writes the data member QGles2Texture *
//      QRhiGles2::Scratch::SeparateTexture::texture
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles27Scratch15SeparateTexture7texture(
    QRhiGles2::Scratch::SeparateTexture *self,
    QGles2Texture *value) {
  self->texture = value;
}

//  reads the data member int QRhiGles2::Scratch::SeparateTexture::binding
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles27Scratch15SeparateTexture7binding(
    QRhiGles2::Scratch::SeparateTexture *self) {
  return self->binding;
}

//  writes the data member int QRhiGles2::Scratch::SeparateTexture::binding
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles27Scratch15SeparateTexture7binding(
    QRhiGles2::Scratch::SeparateTexture *self,
    int value) {
  self->binding = value;
}

//  reads the data member int QRhiGles2::Scratch::SeparateTexture::elem
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles27Scratch15SeparateTexture4elem(
    QRhiGles2::Scratch::SeparateTexture *self) {
  return self->elem;
}

//  writes the data member int QRhiGles2::Scratch::SeparateTexture::elem
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles27Scratch15SeparateTexture4elem(
    QRhiGles2::Scratch::SeparateTexture *self,
    int value) {
  self->elem = value;
}

#endif  // QT_CONFIG(opengl)
