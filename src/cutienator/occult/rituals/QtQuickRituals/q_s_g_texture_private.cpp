//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgtexture_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qsgtexture.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtexture_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QSGTexturePrivate that Python can take functions over in. Every QSGTexturePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQSGTexturePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQSGTexturePrivate : public QSGTexturePrivate {
public:
  using QSGTexturePrivate::QSGTexturePrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGTexturePrivateCall0 cuteCall = reinterpret_cast<CuteQSGTexturePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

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
  return new CuteQSGTexturePrivate(t);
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQSGTexturePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGTexturePrivate(
    QSGTexturePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGTexturePrivate *>(self)->take(key, call);
}

//  the QMetaType of QSGTexturePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGTexturePrivate() {
  return new QMetaType(QMetaType::fromType<QSGTexturePrivate>());
}
