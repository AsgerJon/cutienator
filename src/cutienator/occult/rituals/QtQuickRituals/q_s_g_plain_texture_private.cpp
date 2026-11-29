//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgplaintexture_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgplaintexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGPlainTexture *QSGPlainTexturePrivate::q_func()
extern "C" Q_DECL_EXPORT
QSGPlainTexture *ritual_ZN22QSGPlainTexturePrivate6q_funcEv(
    QSGPlainTexturePrivate *self) {
  return self->q_func();
}

//  const QSGPlainTexture *QSGPlainTexturePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSGPlainTexture *ritual_ZNK22QSGPlainTexturePrivate6q_funcEv(
    const QSGPlainTexturePrivate *self) {
  return self->q_func();
}

//  QSGPlainTexturePrivate::QSGPlainTexturePrivate(QSGTexture *t)
extern "C" Q_DECL_EXPORT
QSGPlainTexturePrivate *ritual_ZN22QSGPlainTexturePrivateC1EP10QSGTexture(
    QSGTexture *t) {
  return new QSGPlainTexturePrivate(t);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSGTexture::Filtering
//      QSGPlainTexturePrivate::m_last_mipmap_filter
extern "C" Q_DECL_EXPORT
QSGTexture::Filtering ritual_get_22QSGPlainTexturePrivate20m_last_mipmap_filter(
    QSGPlainTexturePrivate *self) {
  return self->m_last_mipmap_filter;
}

//  writes the data member QSGTexture::Filtering
//      QSGPlainTexturePrivate::m_last_mipmap_filter
extern "C" Q_DECL_EXPORT
void ritual_set_22QSGPlainTexturePrivate20m_last_mipmap_filter(
    QSGPlainTexturePrivate *self,
    QSGTexture::Filtering value) {
  self->m_last_mipmap_filter = value;
}
