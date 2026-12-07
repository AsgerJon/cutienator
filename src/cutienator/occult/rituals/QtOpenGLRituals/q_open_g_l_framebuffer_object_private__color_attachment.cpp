//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopenglframebufferobject_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglframebufferobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>

//  QOpenGLFramebufferObjectPrivate::ColorAttachment::ColorAttachment()
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObjectPrivate::ColorAttachment *ritual_ZN31QOpenGLFramebufferObjectPrivate15ColorAttachmentC1Ev() {
  return new QOpenGLFramebufferObjectPrivate::ColorAttachment();
}

//  QOpenGLFramebufferObjectPrivate::ColorAttachment::ColorAttachment(const
//      QSize &size, GLenum internalFormat)
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObjectPrivate::ColorAttachment *ritual_ZN31QOpenGLFramebufferObjectPrivate15ColorAttachmentC1ERK5QSizej(
    const QSize *size,
    GLenum internalFormat) {
  return new QOpenGLFramebufferObjectPrivate::ColorAttachment(
      *size,
      internalFormat);
}

//  QOpenGLFramebufferObjectPrivate::ColorAttachment::~ColorAttachment()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QOpenGLFramebufferObjectPrivate15ColorAttachmentD1Ev(
    QOpenGLFramebufferObjectPrivate::ColorAttachment *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QOpenGLFramebufferObjectPrivate::ColorAttachment::ColorAttachment(const
//      QOpenGLFramebufferObjectPrivate::ColorAttachment &other)
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObjectPrivate::ColorAttachment *ritual_ZN31QOpenGLFramebufferObjectPrivate15ColorAttachmentC1ERKS0_(
    const QOpenGLFramebufferObjectPrivate::ColorAttachment *other) {
  return new QOpenGLFramebufferObjectPrivate::ColorAttachment(*other);
}

//  reads the data member QSize
//      QOpenGLFramebufferObjectPrivate::ColorAttachment::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_31QOpenGLFramebufferObjectPrivate15ColorAttachment4size(
    QOpenGLFramebufferObjectPrivate::ColorAttachment *self) {
  return &self->size;
}

//  writes the data member QSize
//      QOpenGLFramebufferObjectPrivate::ColorAttachment::size
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate15ColorAttachment4size(
    QOpenGLFramebufferObjectPrivate::ColorAttachment *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member GLenum
//      QOpenGLFramebufferObjectPrivate::ColorAttachment::internalFormat
extern "C" Q_DECL_EXPORT
GLenum ritual_get_31QOpenGLFramebufferObjectPrivate15ColorAttachment14internalFormat(
    QOpenGLFramebufferObjectPrivate::ColorAttachment *self) {
  return self->internalFormat;
}

//  writes the data member GLenum
//      QOpenGLFramebufferObjectPrivate::ColorAttachment::internalFormat
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate15ColorAttachment14internalFormat(
    QOpenGLFramebufferObjectPrivate::ColorAttachment *self,
    GLenum value) {
  self->internalFormat = value;
}

//  reads the data member QOpenGLSharedResourceGuard *
//      QOpenGLFramebufferObjectPrivate::ColorAttachment::guard
extern "C" Q_DECL_EXPORT
QOpenGLSharedResourceGuard *ritual_get_31QOpenGLFramebufferObjectPrivate15ColorAttachment5guard(
    QOpenGLFramebufferObjectPrivate::ColorAttachment *self) {
  return self->guard;
}

//  writes the data member QOpenGLSharedResourceGuard *
//      QOpenGLFramebufferObjectPrivate::ColorAttachment::guard
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLFramebufferObjectPrivate15ColorAttachment5guard(
    QOpenGLFramebufferObjectPrivate::ColorAttachment *self,
    QOpenGLSharedResourceGuard *value) {
  self->guard = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLFramebufferObjectPrivate::ColorAttachment, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFramebufferObjectPrivate_ColorAttachment() {
  return new QMetaType(QMetaType::fromType<QOpenGLFramebufferObjectPrivate::ColorAttachment>());
}
