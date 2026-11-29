//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgtexture_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qsgtexture.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgtexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGTexture *QSGTexturePrivate::q_func()
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZN17QSGTexturePrivate6q_funcEv(QSGTexturePrivate *self) {
  return self->q_func();
}

//  const QSGTexture *QSGTexturePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSGTexture *ritual_ZNK17QSGTexturePrivate6q_funcEv(
    const QSGTexturePrivate *self) {
  return self->q_func();
}

//  QSGTexturePrivate::QSGTexturePrivate(QSGTexture *t)
extern "C" Q_DECL_EXPORT
QSGTexturePrivate *ritual_ZN17QSGTexturePrivateC1EP10QSGTexture(
    QSGTexture *t) {
  return new QSGTexturePrivate(t);
}

//  QSGTexturePrivate *QSGTexturePrivate::get(QSGTexture *t)
extern "C" Q_DECL_EXPORT
QSGTexturePrivate *ritual_ZN17QSGTexturePrivate3getEP10QSGTexture(
    QSGTexture *t) {
  return QSGTexturePrivate::get(t);
}

//  void QSGTexturePrivate::resetDirtySamplerOptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSGTexturePrivate24resetDirtySamplerOptionsEv(
    QSGTexturePrivate *self) {
  self->resetDirtySamplerOptions();
}

//  bool QSGTexturePrivate::hasDirtySamplerOptions() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QSGTexturePrivate22hasDirtySamplerOptionsEv(
    const QSGTexturePrivate *self) {
  return self->hasDirtySamplerOptions();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint QSGTexturePrivate::wrapChanged
extern "C" Q_DECL_EXPORT
uint ritual_get_17QSGTexturePrivate11wrapChanged(QSGTexturePrivate *self) {
  return self->wrapChanged;
}

//  writes the data member uint QSGTexturePrivate::wrapChanged
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGTexturePrivate11wrapChanged(
    QSGTexturePrivate *self,
    uint value) {
  self->wrapChanged = value;
}

//  reads the data member uint QSGTexturePrivate::filteringChanged
extern "C" Q_DECL_EXPORT
uint ritual_get_17QSGTexturePrivate16filteringChanged(
    QSGTexturePrivate *self) {
  return self->filteringChanged;
}

//  writes the data member uint QSGTexturePrivate::filteringChanged
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGTexturePrivate16filteringChanged(
    QSGTexturePrivate *self,
    uint value) {
  self->filteringChanged = value;
}

//  reads the data member uint QSGTexturePrivate::anisotropyChanged
extern "C" Q_DECL_EXPORT
uint ritual_get_17QSGTexturePrivate17anisotropyChanged(
    QSGTexturePrivate *self) {
  return self->anisotropyChanged;
}

//  writes the data member uint QSGTexturePrivate::anisotropyChanged
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGTexturePrivate17anisotropyChanged(
    QSGTexturePrivate *self,
    uint value) {
  self->anisotropyChanged = value;
}

//  reads the data member uint QSGTexturePrivate::horizontalWrap
extern "C" Q_DECL_EXPORT
uint ritual_get_17QSGTexturePrivate14horizontalWrap(
    QSGTexturePrivate *self) {
  return self->horizontalWrap;
}

//  writes the data member uint QSGTexturePrivate::horizontalWrap
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGTexturePrivate14horizontalWrap(
    QSGTexturePrivate *self,
    uint value) {
  self->horizontalWrap = value;
}

//  reads the data member uint QSGTexturePrivate::verticalWrap
extern "C" Q_DECL_EXPORT
uint ritual_get_17QSGTexturePrivate12verticalWrap(QSGTexturePrivate *self) {
  return self->verticalWrap;
}

//  writes the data member uint QSGTexturePrivate::verticalWrap
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGTexturePrivate12verticalWrap(
    QSGTexturePrivate *self,
    uint value) {
  self->verticalWrap = value;
}

//  reads the data member uint QSGTexturePrivate::mipmapMode
extern "C" Q_DECL_EXPORT
uint ritual_get_17QSGTexturePrivate10mipmapMode(QSGTexturePrivate *self) {
  return self->mipmapMode;
}

//  writes the data member uint QSGTexturePrivate::mipmapMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGTexturePrivate10mipmapMode(
    QSGTexturePrivate *self,
    uint value) {
  self->mipmapMode = value;
}

//  reads the data member uint QSGTexturePrivate::filterMode
extern "C" Q_DECL_EXPORT
uint ritual_get_17QSGTexturePrivate10filterMode(QSGTexturePrivate *self) {
  return self->filterMode;
}

//  writes the data member uint QSGTexturePrivate::filterMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGTexturePrivate10filterMode(
    QSGTexturePrivate *self,
    uint value) {
  self->filterMode = value;
}

//  reads the data member uint QSGTexturePrivate::anisotropyLevel
extern "C" Q_DECL_EXPORT
uint ritual_get_17QSGTexturePrivate15anisotropyLevel(
    QSGTexturePrivate *self) {
  return self->anisotropyLevel;
}

//  writes the data member uint QSGTexturePrivate::anisotropyLevel
extern "C" Q_DECL_EXPORT
void ritual_set_17QSGTexturePrivate15anisotropyLevel(
    QSGTexturePrivate *self,
    uint value) {
  self->anisotropyLevel = value;
}
