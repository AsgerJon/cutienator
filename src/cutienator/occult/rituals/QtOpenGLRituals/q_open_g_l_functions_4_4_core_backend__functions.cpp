//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_4_4_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_4_4_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_4_4_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_4_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_4_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_4_4_CoreBackend::Functions();
}

//  QOpenGLFunctions_4_4_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_4_4_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_4_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_4_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_4_4_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_4_4_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLuint *, const
//      GLintptr *, const GLsizei *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindVertexBuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_4_CoreBackend9Functions17BindVertexBuffers(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindVertexBuffers);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLuint *, const
//      GLintptr *, const GLsizei *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindVertexBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_4_CoreBackend9Functions17BindVertexBuffers(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self,
    void *value) {
  self->BindVertexBuffers = reinterpret_cast<void (*)(GLuint, GLsizei, const GLuint *, const GLintptr *, const GLsizei *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindImageTextures
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_4_CoreBackend9Functions17BindImageTextures(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindImageTextures);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindImageTextures
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_4_CoreBackend9Functions17BindImageTextures(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self,
    void *value) {
  self->BindImageTextures = reinterpret_cast<void (*)(GLuint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindSamplers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_4_CoreBackend9Functions12BindSamplers(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindSamplers);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindSamplers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_4_CoreBackend9Functions12BindSamplers(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self,
    void *value) {
  self->BindSamplers = reinterpret_cast<void (*)(GLuint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindTextures
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_4_CoreBackend9Functions12BindTextures(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindTextures);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindTextures
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_4_CoreBackend9Functions12BindTextures(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self,
    void *value) {
  self->BindTextures = reinterpret_cast<void (*)(GLuint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLuint *,
//      const GLintptr *, const GLsizeiptr *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindBuffersRange
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_4_CoreBackend9Functions16BindBuffersRange(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindBuffersRange);
}

//  writes the data member void (*)(GLenum, GLuint, GLsizei, const GLuint *,
//      const GLintptr *, const GLsizeiptr *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindBuffersRange
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_4_CoreBackend9Functions16BindBuffersRange(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self,
    void *value) {
  self->BindBuffersRange = reinterpret_cast<void (*)(GLenum, GLuint, GLsizei, const GLuint *, const GLintptr *, const GLsizeiptr *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindBuffersBase
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_4_CoreBackend9Functions15BindBuffersBase(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindBuffersBase);
}

//  writes the data member void (*)(GLenum, GLuint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BindBuffersBase
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_4_CoreBackend9Functions15BindBuffersBase(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self,
    void *value) {
  self->BindBuffersBase = reinterpret_cast<void (*)(GLenum, GLuint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::ClearTexSubImage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_4_CoreBackend9Functions16ClearTexSubImage(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearTexSubImage);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::ClearTexSubImage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_4_CoreBackend9Functions16ClearTexSubImage(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self,
    void *value) {
  self->ClearTexSubImage = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLenum, const void
//      *) QOpenGLFunctions_4_4_CoreBackend::Functions::ClearTexImage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_4_CoreBackend9Functions13ClearTexImage(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearTexImage);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLenum, const void
//      *) QOpenGLFunctions_4_4_CoreBackend::Functions::ClearTexImage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_4_CoreBackend9Functions13ClearTexImage(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self,
    void *value) {
  self->ClearTexImage = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizeiptr, const void *,
//      GLbitfield)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BufferStorage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_4_CoreBackend9Functions13BufferStorage(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BufferStorage);
}

//  writes the data member void (*)(GLenum, GLsizeiptr, const void *,
//      GLbitfield)
//      QOpenGLFunctions_4_4_CoreBackend::Functions::BufferStorage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_4_CoreBackend9Functions13BufferStorage(
    QOpenGLFunctions_4_4_CoreBackend::Functions *self,
    void *value) {
  self->BufferStorage = reinterpret_cast<void (*)(GLenum, GLsizeiptr, const void *, GLbitfield)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_4_4_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_4_4_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_4_4_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
