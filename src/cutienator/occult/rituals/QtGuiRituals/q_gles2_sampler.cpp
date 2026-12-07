//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#include <QtGui/QOffscreenSurface>
#include <QtGui/QOpenGLContext>
#include <QtCore/qmap.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qopenglextensions_p.h>
#include <QtGui/private/qopenglprogrambinarycache_p.h>
#include <QtGui/private/qwindow_p.h>
#include <QtGui/qpa/qplatformopenglcontext.h>
#include <QtCore/qmath.h>
#include <limits>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/rhi/qrhigles2.cpp, line 3179, as local:qrhigles2.cpp:toGlMinFilter
static inline GLenum toGlMinFilter(QRhiSampler::Filter f, QRhiSampler::Filter m)
{
    switch (f) {
    case QRhiSampler::Nearest:
        if (m == QRhiSampler::None)
            return GL_NEAREST;
        else
            return m == QRhiSampler::Nearest ? GL_NEAREST_MIPMAP_NEAREST : GL_NEAREST_MIPMAP_LINEAR;
    case QRhiSampler::Linear:
        if (m == QRhiSampler::None)
            return GL_LINEAR;
        else
            return m == QRhiSampler::Nearest ? GL_LINEAR_MIPMAP_NEAREST : GL_LINEAR_MIPMAP_LINEAR;
    default:
        Q_UNREACHABLE_RETURN(GL_LINEAR);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3197, as local:qrhigles2.cpp:toGlMagFilter
static inline GLenum toGlMagFilter(QRhiSampler::Filter f)
{
    switch (f) {
    case QRhiSampler::Nearest:
        return GL_NEAREST;
    case QRhiSampler::Linear:
        return GL_LINEAR;
    default:
        Q_UNREACHABLE_RETURN(GL_LINEAR);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 3209, as local:qrhigles2.cpp:toGlWrapMode
static inline GLenum toGlWrapMode(QRhiSampler::AddressMode m)
{
    switch (m) {
    case QRhiSampler::Repeat:
        return GL_REPEAT;
    case QRhiSampler::ClampToEdge:
        return GL_CLAMP_TO_EDGE;
    case QRhiSampler::Mirror:
        return GL_MIRRORED_REPEAT;
    default:
        Q_UNREACHABLE_RETURN(GL_CLAMP_TO_EDGE);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 6439, as _ZN13QGles2Sampler7destroyEv
inline void QGles2Sampler::destroy()
{
    QRHI_RES_RHI(QRhiGles2);
    if (rhiD)
        rhiD->unregisterResource(this);
}

//  from src/gui/rhi/qrhigles2.cpp, line 6434, as _ZN13QGles2SamplerD1Ev
inline QGles2Sampler::~QGles2Sampler()
{
    destroy();
}

//  from src/gui/rhi/qrhigles2.cpp, line 3223, as local:qrhigles2.cpp:toGlTextureCompareFunc
static inline GLenum toGlTextureCompareFunc(QRhiSampler::CompareOp op)
{
    switch (op) {
    case QRhiSampler::Never:
        return GL_NEVER;
    case QRhiSampler::Less:
        return GL_LESS;
    case QRhiSampler::Equal:
        return GL_EQUAL;
    case QRhiSampler::LessOrEqual:
        return GL_LEQUAL;
    case QRhiSampler::Greater:
        return GL_GREATER;
    case QRhiSampler::NotEqual:
        return GL_NOTEQUAL;
    case QRhiSampler::GreaterOrEqual:
        return GL_GEQUAL;
    case QRhiSampler::Always:
        return GL_ALWAYS;
    default:
        Q_UNREACHABLE_RETURN(GL_NEVER);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 6446, as _ZN13QGles2Sampler6createEv
inline bool QGles2Sampler::create()
{
    d.glminfilter = toGlMinFilter(m_minFilter, m_mipmapMode);
    d.glmagfilter = toGlMagFilter(m_magFilter);
    d.glwraps = toGlWrapMode(m_addressU);
    d.glwrapt = toGlWrapMode(m_addressV);
    d.glwrapr = toGlWrapMode(m_addressW);
    d.gltexcomparefunc = toGlTextureCompareFunc(m_compareOp);

    generation += 1;
    QRHI_RES_RHI(QRhiGles2);
    rhiD->registerResource(this, false);
    return true;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6428, as _ZN13QGles2SamplerC1EP18QRhiImplementationN11QRhiSampler6FilterES3_S3_NS2_11AddressModeES4_S4_
inline QGles2Sampler::QGles2Sampler(QRhiImplementation *rhi, Filter magFilter, Filter minFilter, Filter mipmapMode,
                             AddressMode u, AddressMode v, AddressMode w)
    : QRhiSampler(rhi, magFilter, minFilter, mipmapMode, u, v, w)
{
}
//  -----------------------------------------------------------------------

//  A QGles2Sampler that Python can take functions over in. Every QGles2Sampler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGles2SamplerCall0)(const void *, int *);
typedef bool (*CuteQGles2SamplerCall1)(const void *, int *);
typedef int (*CuteQGles2SamplerCall2)(const void *, int *);
class CuteQGles2Sampler : public QGles2Sampler {
public:
  using QGles2Sampler::QGles2Sampler;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QRhiSampler6createEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QGles2Sampler::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQGles2SamplerCall0 call = reinterpret_cast<CuteQGles2SamplerCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QGles2Sampler::destroy();
  }

  //  bool QGles2Sampler::create()
  bool create() override {
    if (taken[1]) {
      int handled = 0;
      CuteQGles2SamplerCall1 call = reinterpret_cast<CuteQGles2SamplerCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QGles2Sampler::create();
  }

  //  QRhiResource::Type QRhiSampler::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQGles2SamplerCall2 call = reinterpret_cast<CuteQGles2SamplerCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiSampler::resourceType();
  }
};

//  QGles2Sampler::~QGles2Sampler()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGles2SamplerD1Ev(QGles2Sampler *self) {
  delete self;
}

//  void QGles2Sampler::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGles2Sampler7destroyEv(QGles2Sampler *self) {
  self->destroy();
}

//  bool QGles2Sampler::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QGles2Sampler6createEv(QGles2Sampler *self) {
  return self->create();
}

//  a Python function taken by a CuteQGles2Sampler, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGles2Sampler(
    QGles2Sampler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGles2Sampler *>(self)->take(key, call);
}

//  void QGles2Sampler::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGles2Sampler7destroyEv(QGles2Sampler *self) {
  self->QGles2Sampler::destroy();
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  reads the data member QGles2SamplerData QGles2Sampler::d
extern "C" Q_DECL_EXPORT
QGles2SamplerData *ritual_get_13QGles2Sampler1d(QGles2Sampler *self) {
  return &self->d;
}

//  writes the data member QGles2SamplerData QGles2Sampler::d
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Sampler1d(
    QGles2Sampler *self,
    const QGles2SamplerData *value) {
  self->d = *value;
}

//  reads the data member uint QGles2Sampler::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_13QGles2Sampler10generation(QGles2Sampler *self) {
  return self->generation;
}

//  writes the data member uint QGles2Sampler::generation
extern "C" Q_DECL_EXPORT
void ritual_set_13QGles2Sampler10generation(
    QGles2Sampler *self,
    uint value) {
  self->generation = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(opengl)

//  QGles2Sampler::QGles2Sampler(QRhiImplementation *rhi, Filter magFilter,
//      Filter minFilter, Filter mipmapMode, AddressMode u, AddressMode v,
//      AddressMode w)
extern "C" Q_DECL_EXPORT
QGles2Sampler *ritual_ZN13QGles2SamplerC1EP18QRhiImplementationN11QRhiSampler6FilterES3_S3_NS2_11AddressModeES4_S4_(
    QRhiImplementation *rhi,
    QRhiSampler::Filter magFilter,
    QRhiSampler::Filter minFilter,
    QRhiSampler::Filter mipmapMode,
    QRhiSampler::AddressMode u,
    QRhiSampler::AddressMode v,
    QRhiSampler::AddressMode w) {
  return new CuteQGles2Sampler(
      rhi,
      magFilter,
      minFilter,
      mipmapMode,
      u,
      v,
      w);
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2Sampler, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2Sampler() {
  return new QMetaType(QMetaType::fromType<QGles2Sampler>());
}

#endif  // QT_CONFIG(opengl)
