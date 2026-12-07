//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopenglframebufferobject_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglframebufferobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/qopenglframebufferobject.h>
#include <QtOpenGL/private/qopenglframebufferobject_p.h>
#include <QtCore/qdebug.h>
#include <QtGui/private/qopengl_p.h>
#include <QtGui/private/qopenglcontext_p.h>
#include <QtGui/private/qopenglextensions_p.h>
#include <QtGui/private/qfont_p.h>
#include <QtGui/qwindow.h>
#include <QtGui/qimage.h>
#include <QtCore/qbytearray.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/opengl/qopenglframebufferobject.cpp, line 454, as local:qopenglframebufferobject.cpp:freeRenderbufferFunc
namespace {
inline void freeRenderbufferFunc(QOpenGLFunctions *funcs, GLuint id)
    {
        funcs->glDeleteRenderbuffers(1, &id);
    }
}  // namespace

//  from src/opengl/qopenglframebufferobject.cpp, line 459, as local:qopenglframebufferobject.cpp:freeTextureFunc
namespace {
inline void freeTextureFunc(QOpenGLFunctions *funcs, GLuint id)
    {
        funcs->glDeleteTextures(1, &id);
    }
}  // namespace

//  from src/opengl/qopenglframebufferobject.cpp, line 392, as _ZNK31QOpenGLFramebufferObjectPrivate22checkFramebufferStatusEP14QOpenGLContext
inline bool QOpenGLFramebufferObjectPrivate::checkFramebufferStatus(QOpenGLContext *ctx) const
{
    if (!ctx)
        return false;   // Context no longer exists.
    GLenum status = ctx->functions()->glCheckFramebufferStatus(GL_FRAMEBUFFER);
    switch(status) {
    case GL_NO_ERROR:
    case GL_FRAMEBUFFER_COMPLETE:
        return true;
    case GL_FRAMEBUFFER_UNSUPPORTED:
        qDebug("QOpenGLFramebufferObject: Unsupported framebuffer format.");
        break;
    case GL_FRAMEBUFFER_INCOMPLETE_ATTACHMENT:
        qDebug("QOpenGLFramebufferObject: Framebuffer incomplete attachment.");
        break;
    case GL_FRAMEBUFFER_INCOMPLETE_MISSING_ATTACHMENT:
        qDebug("QOpenGLFramebufferObject: Framebuffer incomplete, missing attachment.");
        break;
#ifdef GL_FRAMEBUFFER_INCOMPLETE_DUPLICATE_ATTACHMENT
    case GL_FRAMEBUFFER_INCOMPLETE_DUPLICATE_ATTACHMENT:
        qDebug("QOpenGLFramebufferObject: Framebuffer incomplete, duplicate attachment.");
        break;
#endif
#ifdef GL_FRAMEBUFFER_INCOMPLETE_DIMENSIONS
    case GL_FRAMEBUFFER_INCOMPLETE_DIMENSIONS:
        qDebug("QOpenGLFramebufferObject: Framebuffer incomplete, attached images must have same dimensions.");
        break;
#endif
#ifdef GL_FRAMEBUFFER_INCOMPLETE_FORMATS
    case GL_FRAMEBUFFER_INCOMPLETE_FORMATS:
        qDebug("QOpenGLFramebufferObject: Framebuffer incomplete, attached images must have same format.");
        break;
#endif
#ifdef GL_FRAMEBUFFER_INCOMPLETE_DRAW_BUFFER
    case GL_FRAMEBUFFER_INCOMPLETE_DRAW_BUFFER:
        qDebug("QOpenGLFramebufferObject: Framebuffer incomplete, missing draw buffer.");
        break;
#endif
#ifdef GL_FRAMEBUFFER_INCOMPLETE_READ_BUFFER
    case GL_FRAMEBUFFER_INCOMPLETE_READ_BUFFER:
        qDebug("QOpenGLFramebufferObject: Framebuffer incomplete, missing read buffer.");
        break;
#endif
#ifdef GL_FRAMEBUFFER_INCOMPLETE_MULTISAMPLE
    case GL_FRAMEBUFFER_INCOMPLETE_MULTISAMPLE:
        qDebug("QOpenGLFramebufferObject: Framebuffer incomplete, attachments must have same number of samples per pixel.");
        break;
#endif
    default:
        qDebug() <<"QOpenGLFramebufferObject: An undefined error has occurred: "<< status;
        break;
    }
    return false;
}
//  -----------------------------------------------------------------------

//  QOpenGLFramebufferObjectPrivate::QOpenGLFramebufferObjectPrivate()
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObjectPrivate *ritual_ZN31QOpenGLFramebufferObjectPrivateC1Ev() {
  return new QOpenGLFramebufferObjectPrivate();
}

//  QOpenGLFramebufferObjectPrivate::~QOpenGLFramebufferObjectPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QOpenGLFramebufferObjectPrivateD1Ev(
    QOpenGLFramebufferObjectPrivate *self) {
  delete self;
}

//  bool
//      QOpenGLFramebufferObjectPrivate::checkFramebufferStatus(QOpenGLContex
//      t *ctx) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QOpenGLFramebufferObjectPrivate22checkFramebufferStatusEP14QOpenGLContext(
    const QOpenGLFramebufferObjectPrivate *self,
    QOpenGLContext *ctx) {
  return self->checkFramebufferStatus(ctx);
}

//  GLuint QOpenGLFramebufferObjectPrivate::fbo() const
extern "C" Q_DECL_EXPORT
GLuint ritual_ZNK31QOpenGLFramebufferObjectPrivate3fboEv(
    const QOpenGLFramebufferObjectPrivate *self) {
  return self->fbo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtGui/QtGui>
#include <QtGui/private/qopenglextensions_p.h>

//  QOpenGLFramebufferObjectPrivate::QOpenGLFramebufferObjectPrivate(const
//      QOpenGLFramebufferObjectPrivate &other)
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObjectPrivate *ritual_ZN31QOpenGLFramebufferObjectPrivateC1ERKS_(
    const QOpenGLFramebufferObjectPrivate *other) {
  return new QOpenGLFramebufferObjectPrivate(*other);
}

//  reads the data member QOpenGLSharedResourceGuard *
//      QOpenGLFramebufferObjectPrivate::fbo_guard
extern "C" Q_DECL_EXPORT
QOpenGLSharedResourceGuard *ritual_get_31QOpenGLFramebufferObjectPrivate9fbo_guard(
    QOpenGLFramebufferObjectPrivate *self) {
  return self->fbo_guard;
}

//  writes the data member QOpenGLSharedResourceGuard *
//      QOpenGLFramebufferObjectPrivate::fbo_guard
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate9fbo_guard(
    QOpenGLFramebufferObjectPrivate *self,
    QOpenGLSharedResourceGuard *value) {
  self->fbo_guard = value;
}

//  reads the data member QOpenGLSharedResourceGuard *
//      QOpenGLFramebufferObjectPrivate::depth_buffer_guard
extern "C" Q_DECL_EXPORT
QOpenGLSharedResourceGuard *ritual_get_31QOpenGLFramebufferObjectPrivate18depth_buffer_guard(
    QOpenGLFramebufferObjectPrivate *self) {
  return self->depth_buffer_guard;
}

//  writes the data member QOpenGLSharedResourceGuard *
//      QOpenGLFramebufferObjectPrivate::depth_buffer_guard
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate18depth_buffer_guard(
    QOpenGLFramebufferObjectPrivate *self,
    QOpenGLSharedResourceGuard *value) {
  self->depth_buffer_guard = value;
}

//  reads the data member QOpenGLSharedResourceGuard *
//      QOpenGLFramebufferObjectPrivate::stencil_buffer_guard
extern "C" Q_DECL_EXPORT
QOpenGLSharedResourceGuard *ritual_get_31QOpenGLFramebufferObjectPrivate20stencil_buffer_guard(
    QOpenGLFramebufferObjectPrivate *self) {
  return self->stencil_buffer_guard;
}

//  writes the data member QOpenGLSharedResourceGuard *
//      QOpenGLFramebufferObjectPrivate::stencil_buffer_guard
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate20stencil_buffer_guard(
    QOpenGLFramebufferObjectPrivate *self,
    QOpenGLSharedResourceGuard *value) {
  self->stencil_buffer_guard = value;
}

//  reads the data member GLenum QOpenGLFramebufferObjectPrivate::target
extern "C" Q_DECL_EXPORT
GLenum ritual_get_31QOpenGLFramebufferObjectPrivate6target(
    QOpenGLFramebufferObjectPrivate *self) {
  return self->target;
}

//  writes the data member GLenum QOpenGLFramebufferObjectPrivate::target
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate6target(
    QOpenGLFramebufferObjectPrivate *self,
    GLenum value) {
  self->target = value;
}

//  reads the data member QSize QOpenGLFramebufferObjectPrivate::dsSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_31QOpenGLFramebufferObjectPrivate6dsSize(
    QOpenGLFramebufferObjectPrivate *self) {
  return &self->dsSize;
}

//  writes the data member QSize QOpenGLFramebufferObjectPrivate::dsSize
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate6dsSize(
    QOpenGLFramebufferObjectPrivate *self,
    const QSize *value) {
  self->dsSize = *value;
}

//  reads the data member QOpenGLFramebufferObjectFormat
//      QOpenGLFramebufferObjectPrivate::format
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObjectFormat *ritual_get_31QOpenGLFramebufferObjectPrivate6format(
    QOpenGLFramebufferObjectPrivate *self) {
  return &self->format;
}

//  writes the data member QOpenGLFramebufferObjectFormat
//      QOpenGLFramebufferObjectPrivate::format
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate6format(
    QOpenGLFramebufferObjectPrivate *self,
    const QOpenGLFramebufferObjectFormat *value) {
  self->format = *value;
}

//  reads the data member int
//      QOpenGLFramebufferObjectPrivate::requestedSamples
extern "C" Q_DECL_EXPORT
int ritual_get_31QOpenGLFramebufferObjectPrivate16requestedSamples(
    QOpenGLFramebufferObjectPrivate *self) {
  return self->requestedSamples;
}

//  writes the data member int
//      QOpenGLFramebufferObjectPrivate::requestedSamples
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate16requestedSamples(
    QOpenGLFramebufferObjectPrivate *self,
    int value) {
  self->requestedSamples = value;
}

//  reads the data member uint QOpenGLFramebufferObjectPrivate::valid
extern "C" Q_DECL_EXPORT
uint ritual_get_31QOpenGLFramebufferObjectPrivate5valid(
    QOpenGLFramebufferObjectPrivate *self) {
  return self->valid;
}

//  writes the data member uint QOpenGLFramebufferObjectPrivate::valid
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate5valid(
    QOpenGLFramebufferObjectPrivate *self,
    uint value) {
  self->valid = value;
}

//  reads the data member QOpenGLFramebufferObject::Attachment
//      QOpenGLFramebufferObjectPrivate::fbo_attachment
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObject::Attachment ritual_get_31QOpenGLFramebufferObjectPrivate14fbo_attachment(
    QOpenGLFramebufferObjectPrivate *self) {
  return self->fbo_attachment;
}

//  writes the data member QOpenGLFramebufferObject::Attachment
//      QOpenGLFramebufferObjectPrivate::fbo_attachment
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate14fbo_attachment(
    QOpenGLFramebufferObjectPrivate *self,
    QOpenGLFramebufferObject::Attachment value) {
  self->fbo_attachment = value;
}

//  reads the data member QOpenGLExtensions
//      QOpenGLFramebufferObjectPrivate::funcs
extern "C" Q_DECL_EXPORT
QOpenGLExtensions *ritual_get_31QOpenGLFramebufferObjectPrivate5funcs(
    QOpenGLFramebufferObjectPrivate *self) {
  return &self->funcs;
}

//  writes the data member QOpenGLExtensions
//      QOpenGLFramebufferObjectPrivate::funcs
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate5funcs(
    QOpenGLFramebufferObjectPrivate *self,
    const QOpenGLExtensions *value) {
  self->funcs = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLFramebufferObjectPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFramebufferObjectPrivate() {
  return new QMetaType(QMetaType::fromType<QOpenGLFramebufferObjectPrivate>());
}
