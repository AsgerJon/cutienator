//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopengltextureglyphcache_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopengltextureglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QOpenGLGlyphTexture that Python can take functions over in. Every QOpenGLGlyphTexture
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_OPENGL)
typedef void (*CuteQOpenGLGlyphTextureCall0)(const void *, QOpenGLContext *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef void (*CuteQOpenGLGlyphTextureCall1)(const void *, int *);
#endif  // !defined(QT_NO_OPENGL)
class CuteQOpenGLGlyphTexture : public QOpenGLGlyphTexture {
public:
  using QOpenGLGlyphTexture::QOpenGLGlyphTexture;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN21QOpenGLSharedResource12freeResourceEP14QOpenGLContext")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN21QOpenGLSharedResource18invalidateResourceEv")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
    return false;
  }

#if !defined(QT_NO_OPENGL)
  //  void QOpenGLGlyphTexture::freeResource(QOpenGLContext *context)
  void freeResource(QOpenGLContext *context) override {
    if (taken[0]) {
      int handled = 0;
      CuteQOpenGLGlyphTextureCall0 call = reinterpret_cast<CuteQOpenGLGlyphTextureCall0>(taken[0]);
      call(this, context, &handled);
      if (handled) return;
    }
    QOpenGLGlyphTexture::freeResource(context);
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  void QOpenGLGlyphTexture::invalidateResource()
  void invalidateResource() override {
    if (taken[1]) {
      int handled = 0;
      CuteQOpenGLGlyphTextureCall1 call = reinterpret_cast<CuteQOpenGLGlyphTextureCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QOpenGLGlyphTexture::invalidateResource();
  }
#endif  // !defined(QT_NO_OPENGL)
};

//  QOpenGLGlyphTexture::QOpenGLGlyphTexture(QOpenGLContext *ctx)
extern "C" Q_DECL_EXPORT
QOpenGLGlyphTexture *ritual_ZN19QOpenGLGlyphTextureC1EP14QOpenGLContext(
    QOpenGLContext *ctx) {
  return new CuteQOpenGLGlyphTexture(ctx);
}

//  void QOpenGLGlyphTexture::freeResource(QOpenGLContext *context)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpenGLGlyphTexture12freeResourceEP14QOpenGLContext(
    QOpenGLGlyphTexture *self,
    QOpenGLContext *context) {
  self->freeResource(context);
}

//  void QOpenGLGlyphTexture::invalidateResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpenGLGlyphTexture18invalidateResourceEv(
    QOpenGLGlyphTexture *self) {
  self->invalidateResource();
}

//  a Python function taken by a CuteQOpenGLGlyphTexture, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpenGLGlyphTexture(
    QOpenGLGlyphTexture *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpenGLGlyphTexture *>(self)->take(key, call);
}

//  void QOpenGLGlyphTexture::freeResource(QOpenGLContext *context)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QOpenGLGlyphTexture12freeResourceEP14QOpenGLContext(
    QOpenGLGlyphTexture *self,
    QOpenGLContext *context) {
  self->QOpenGLGlyphTexture::freeResource(context);
}

//  void QOpenGLGlyphTexture::invalidateResource()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QOpenGLGlyphTexture18invalidateResourceEv(
    QOpenGLGlyphTexture *self) {
  self->QOpenGLGlyphTexture::invalidateResource();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member GLuint QOpenGLGlyphTexture::m_texture
extern "C" Q_DECL_EXPORT
GLuint ritual_get_19QOpenGLGlyphTexture9m_texture(
    QOpenGLGlyphTexture *self) {
  return self->m_texture;
}

//  writes the data member GLuint QOpenGLGlyphTexture::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpenGLGlyphTexture9m_texture(
    QOpenGLGlyphTexture *self,
    GLuint value) {
  self->m_texture = value;
}

//  reads the data member GLuint QOpenGLGlyphTexture::m_fbo
extern "C" Q_DECL_EXPORT
GLuint ritual_get_19QOpenGLGlyphTexture5m_fbo(QOpenGLGlyphTexture *self) {
  return self->m_fbo;
}

//  writes the data member GLuint QOpenGLGlyphTexture::m_fbo
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpenGLGlyphTexture5m_fbo(
    QOpenGLGlyphTexture *self,
    GLuint value) {
  self->m_fbo = value;
}

//  reads the data member int QOpenGLGlyphTexture::m_width
extern "C" Q_DECL_EXPORT
int ritual_get_19QOpenGLGlyphTexture7m_width(QOpenGLGlyphTexture *self) {
  return self->m_width;
}

//  writes the data member int QOpenGLGlyphTexture::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpenGLGlyphTexture7m_width(
    QOpenGLGlyphTexture *self,
    int value) {
  self->m_width = value;
}

//  reads the data member int QOpenGLGlyphTexture::m_height
extern "C" Q_DECL_EXPORT
int ritual_get_19QOpenGLGlyphTexture8m_height(QOpenGLGlyphTexture *self) {
  return self->m_height;
}

//  writes the data member int QOpenGLGlyphTexture::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_19QOpenGLGlyphTexture8m_height(
    QOpenGLGlyphTexture *self,
    int value) {
  self->m_height = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLGlyphTexture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLGlyphTexture() {
  return new QMetaType(QMetaType::fromType<QOpenGLGlyphTexture>());
}
