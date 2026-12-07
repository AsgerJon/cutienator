//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopenglextensions_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qopenglextensions_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpenGLExtensionsPrivate::~QOpenGLExtensionsPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpenGLExtensionsPrivateD1Ev(
    QOpenGLExtensionsPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QOpenGLExtensionsPrivate::QOpenGLExtensionsPrivate(const
//      QOpenGLExtensionsPrivate &other)
extern "C" Q_DECL_EXPORT
QOpenGLExtensionsPrivate *ritual_ZN24QOpenGLExtensionsPrivateC1ERKS_(
    const QOpenGLExtensionsPrivate *other) {
  return new QOpenGLExtensionsPrivate(*other);
}

//  reads the data member GLvoid *(*)(GLenum, GLenum)
//      QOpenGLExtensionsPrivate::MapBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_24QOpenGLExtensionsPrivate9MapBuffer(
    QOpenGLExtensionsPrivate *self) {
  return reinterpret_cast<void *>(self->MapBuffer);
}

//  writes the data member GLvoid *(*)(GLenum, GLenum)
//      QOpenGLExtensionsPrivate::MapBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGLExtensionsPrivate9MapBuffer(
    QOpenGLExtensionsPrivate *self,
    void *value) {
  self->MapBuffer = reinterpret_cast<GLvoid *(*)(GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, qopengl_GLintptr,
//      qopengl_GLsizeiptr, GLvoid *)
//      QOpenGLExtensionsPrivate::GetBufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_24QOpenGLExtensionsPrivate16GetBufferSubData(
    QOpenGLExtensionsPrivate *self) {
  return reinterpret_cast<void *>(self->GetBufferSubData);
}

//  writes the data member void (*)(GLenum, qopengl_GLintptr,
//      qopengl_GLsizeiptr, GLvoid *)
//      QOpenGLExtensionsPrivate::GetBufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGLExtensionsPrivate16GetBufferSubData(
    QOpenGLExtensionsPrivate *self,
    void *value) {
  self->GetBufferSubData = reinterpret_cast<void (*)(GLenum, qopengl_GLintptr, qopengl_GLsizeiptr, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLenum *)
//      QOpenGLExtensionsPrivate::DiscardFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_24QOpenGLExtensionsPrivate18DiscardFramebuffer(
    QOpenGLExtensionsPrivate *self) {
  return reinterpret_cast<void *>(self->DiscardFramebuffer);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLenum *)
//      QOpenGLExtensionsPrivate::DiscardFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGLExtensionsPrivate18DiscardFramebuffer(
    QOpenGLExtensionsPrivate *self,
    void *value) {
  self->DiscardFramebuffer = reinterpret_cast<void (*)(GLenum, GLsizei, const GLenum *)>(value);
}

//  reads the data member bool QOpenGLExtensionsPrivate::flushVendorChecked
extern "C" Q_DECL_EXPORT
bool ritual_get_24QOpenGLExtensionsPrivate18flushVendorChecked(
    QOpenGLExtensionsPrivate *self) {
  return self->flushVendorChecked;
}

//  writes the data member bool QOpenGLExtensionsPrivate::flushVendorChecked
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGLExtensionsPrivate18flushVendorChecked(
    QOpenGLExtensionsPrivate *self,
    bool value) {
  self->flushVendorChecked = value;
}

//  reads the data member bool
//      QOpenGLExtensionsPrivate::flushIsSufficientToSyncContexts
extern "C" Q_DECL_EXPORT
bool ritual_get_24QOpenGLExtensionsPrivate31flushIsSufficientToSyncContexts(
    QOpenGLExtensionsPrivate *self) {
  return self->flushIsSufficientToSyncContexts;
}

//  writes the data member bool
//      QOpenGLExtensionsPrivate::flushIsSufficientToSyncContexts
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGLExtensionsPrivate31flushIsSufficientToSyncContexts(
    QOpenGLExtensionsPrivate *self,
    bool value) {
  self->flushIsSufficientToSyncContexts = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QOpenGLExtensionsPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLExtensionsPrivate() {
  return new QMetaType(QMetaType::fromType<QOpenGLExtensionsPrivate>());
}

#endif  // QT_CONFIG(opengl)
