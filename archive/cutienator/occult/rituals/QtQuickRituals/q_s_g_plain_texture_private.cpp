//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgplaintexture_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgplaintexture_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QSGPlainTexturePrivate that Python can take functions over in. Every QSGPlainTexturePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQSGPlainTexturePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQSGPlainTexturePrivate : public QSGPlainTexturePrivate {
public:
  using QSGPlainTexturePrivate::QSGPlainTexturePrivate;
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
      CuteQSGPlainTexturePrivateCall0 cuteCall = reinterpret_cast<CuteQSGPlainTexturePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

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
  return new CuteQSGPlainTexturePrivate(t);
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQSGPlainTexturePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGPlainTexturePrivate(
    QSGPlainTexturePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGPlainTexturePrivate *>(self)->take(key, call);
}

//  the QMetaType of QSGPlainTexturePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGPlainTexturePrivate() {
  return new QMetaType(QMetaType::fromType<QSGPlainTexturePrivate>());
}
