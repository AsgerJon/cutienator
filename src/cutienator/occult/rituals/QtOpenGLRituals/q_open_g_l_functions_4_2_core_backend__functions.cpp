//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_4_2_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_4_2_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_4_2_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_2_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_2_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_4_2_CoreBackend::Functions();
}

//  QOpenGLFunctions_4_2_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_4_2_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_2_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_2_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_4_2_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_4_2_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei,
//      GLsizei) QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions12TexStorage3D(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexStorage3D);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei, GLsizei)
//      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage3D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions12TexStorage3D(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->TexStorage3D = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei)
//      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions12TexStorage2D(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexStorage2D);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei) QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions12TexStorage2D(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->TexStorage2D = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei)
//      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions12TexStorage1D(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexStorage1D);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei)
//      QOpenGLFunctions_4_2_CoreBackend::Functions::TexStorage1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions12TexStorage1D(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->TexStorage1D = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei)>(value);
}

//  reads the data member void (*)(GLbitfield)
//      QOpenGLFunctions_4_2_CoreBackend::Functions::MemoryBarrier
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions13MemoryBarrier(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MemoryBarrier);
}

//  writes the data member void (*)(GLbitfield)
//      QOpenGLFunctions_4_2_CoreBackend::Functions::MemoryBarrier
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions13MemoryBarrier(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->MemoryBarrier = reinterpret_cast<void (*)(GLbitfield)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLint, GLboolean, GLint,
//      GLenum, GLenum)
//      QOpenGLFunctions_4_2_CoreBackend::Functions::BindImageTexture
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions16BindImageTexture(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindImageTexture);
}

//  writes the data member void (*)(GLuint, GLuint, GLint, GLboolean, GLint,
//      GLenum, GLenum)
//      QOpenGLFunctions_4_2_CoreBackend::Functions::BindImageTexture
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions16BindImageTexture(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->BindImageTexture = reinterpret_cast<void (*)(GLuint, GLuint, GLint, GLboolean, GLint, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLenum, GLint *) QOpenGLFu
//      nctions_4_2_CoreBackend::Functions::GetActiveAtomicCounterBufferiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions30GetActiveAtomicCounterBufferiv(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveAtomicCounterBufferiv);
}

//  writes the data member void (*)(GLuint, GLuint, GLenum, GLint *) QOpenGLF
//      unctions_4_2_CoreBackend::Functions::GetActiveAtomicCounterBufferiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions30GetActiveAtomicCounterBufferiv(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->GetActiveAtomicCounterBufferiv = reinterpret_cast<void (*)(GLuint, GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLint *)
//      QOpenGLFunctions_4_2_CoreBackend::Functions::GetInternalformativ
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions19GetInternalformativ(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetInternalformativ);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLint *)
//      QOpenGLFunctions_4_2_CoreBackend::Functions::GetInternalformativ
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions19GetInternalformativ(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->GetInternalformativ = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLsizei, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei) QOpenGLFu
//      nctions_4_2_CoreBackend::Functions::DrawTransformFeedbackStreamInstan
//      ced
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions36DrawTransformFeedbackStreamInstanced(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawTransformFeedbackStreamInstanced);
}

//  writes the data member void (*)(GLenum, GLuint, GLuint, GLsizei) QOpenGLF
//      unctions_4_2_CoreBackend::Functions::DrawTransformFeedbackStreamInsta
//      nced
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions36DrawTransformFeedbackStreamInstanced(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->DrawTransformFeedbackStreamInstanced = reinterpret_cast<void (*)(GLenum, GLuint, GLuint, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLsizei) QOpenGLFunctions_
//      4_2_CoreBackend::Functions::DrawTransformFeedbackInstanced
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions30DrawTransformFeedbackInstanced(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawTransformFeedbackInstanced);
}

//  writes the data member void (*)(GLenum, GLuint, GLsizei) QOpenGLFunctions
//      _4_2_CoreBackend::Functions::DrawTransformFeedbackInstanced
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions30DrawTransformFeedbackInstanced(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->DrawTransformFeedbackInstanced = reinterpret_cast<void (*)(GLenum, GLuint, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, const void *,
//      GLsizei, GLint, GLuint) QOpenGLFunctions_4_2_CoreBackend::Functions::
//      DrawElementsInstancedBaseVertexBaseInstance
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions43DrawElementsInstancedBaseVertexBaseInstance(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElementsInstancedBaseVertexBaseInstance);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, const void *,
//      GLsizei, GLint, GLuint) QOpenGLFunctions_4_2_CoreBackend::Functions::
//      DrawElementsInstancedBaseVertexBaseInstance
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions43DrawElementsInstancedBaseVertexBaseInstance(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->DrawElementsInstancedBaseVertexBaseInstance = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, const void *, GLsizei, GLint, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, const void *,
//      GLsizei, GLuint) QOpenGLFunctions_4_2_CoreBackend::Functions::DrawEle
//      mentsInstancedBaseInstance
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions33DrawElementsInstancedBaseInstance(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElementsInstancedBaseInstance);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, const void *,
//      GLsizei, GLuint) QOpenGLFunctions_4_2_CoreBackend::Functions::DrawEle
//      mentsInstancedBaseInstance
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions33DrawElementsInstancedBaseInstance(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->DrawElementsInstancedBaseInstance = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, const void *, GLsizei, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLsizei, GLsizei, GLuint) Q
//      OpenGLFunctions_4_2_CoreBackend::Functions::DrawArraysInstancedBaseIn
//      stance
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_2_CoreBackend9Functions31DrawArraysInstancedBaseInstance(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawArraysInstancedBaseInstance);
}

//  writes the data member void (*)(GLenum, GLint, GLsizei, GLsizei, GLuint)
//      QOpenGLFunctions_4_2_CoreBackend::Functions::DrawArraysInstancedBaseI
//      nstance
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_2_CoreBackend9Functions31DrawArraysInstancedBaseInstance(
    QOpenGLFunctions_4_2_CoreBackend::Functions *self,
    void *value) {
  self->DrawArraysInstancedBaseInstance = reinterpret_cast<void (*)(GLenum, GLint, GLsizei, GLsizei, GLuint)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_4_2_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_4_2_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_4_2_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
