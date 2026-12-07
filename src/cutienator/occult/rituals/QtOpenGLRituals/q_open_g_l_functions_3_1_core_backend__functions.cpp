//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_3_1_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_3_1_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_3_1_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_1_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_3_1_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_3_1_CoreBackend::Functions();
}

//  QOpenGLFunctions_3_1_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_3_1_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_1_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_3_1_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_3_1_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_3_1_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, GLenum, GLintptr, GLintptr,
//      GLsizeiptr)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::CopyBufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions17CopyBufferSubData(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyBufferSubData);
}

//  writes the data member void (*)(GLenum, GLenum, GLintptr, GLintptr,
//      GLsizeiptr)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::CopyBufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions17CopyBufferSubData(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->CopyBufferSubData = reinterpret_cast<void (*)(GLenum, GLenum, GLintptr, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::UniformBlockBinding
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions19UniformBlockBinding(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformBlockBinding);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::UniformBlockBinding
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions19UniformBlockBinding(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->UniformBlockBinding = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLchar
//      *) QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformBlock
//      Name
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions25GetActiveUniformBlockName(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveUniformBlockName);
}

//  writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
//      GLchar *) QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUnifo
//      rmBlockName
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions25GetActiveUniformBlockName(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->GetActiveUniformBlockName = reinterpret_cast<void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLenum, GLint *)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformBlockiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions23GetActiveUniformBlockiv(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveUniformBlockiv);
}

//  writes the data member void (*)(GLuint, GLuint, GLenum, GLint *)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformBlockiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions23GetActiveUniformBlockiv(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->GetActiveUniformBlockiv = reinterpret_cast<void (*)(GLuint, GLuint, GLenum, GLint *)>(value);
}

//  reads the data member GLuint (*)(GLuint, const GLchar *)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::GetUniformBlockIndex
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions20GetUniformBlockIndex(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformBlockIndex);
}

//  writes the data member GLuint (*)(GLuint, const GLchar *)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::GetUniformBlockIndex
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions20GetUniformBlockIndex(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->GetUniformBlockIndex = reinterpret_cast<GLuint (*)(GLuint, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLchar
//      *) QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformName
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions20GetActiveUniformName(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveUniformName);
}

//  writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
//      GLchar *)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformName
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions20GetActiveUniformName(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->GetActiveUniformName = reinterpret_cast<void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLuint *, GLenum,
//      GLint *)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformsiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions19GetActiveUniformsiv(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveUniformsiv);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLuint *, GLenum,
//      GLint *)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::GetActiveUniformsiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions19GetActiveUniformsiv(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->GetActiveUniformsiv = reinterpret_cast<void (*)(GLuint, GLsizei, const GLuint *, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLchar *const *,
//      GLuint *)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::GetUniformIndices
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions17GetUniformIndices(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformIndices);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLchar *const *,
//      GLuint *)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::GetUniformIndices
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions17GetUniformIndices(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->GetUniformIndices = reinterpret_cast<void (*)(GLuint, GLsizei, const GLchar *const *, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::PrimitiveRestartIndex
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions21PrimitiveRestartIndex(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PrimitiveRestartIndex);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::PrimitiveRestartIndex
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions21PrimitiveRestartIndex(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->PrimitiveRestartIndex = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::TexBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions9TexBuffer(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexBuffer);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::TexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions9TexBuffer(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->TexBuffer = reinterpret_cast<void (*)(GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid *,
//      GLsizei)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::DrawElementsInstanced
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions21DrawElementsInstanced(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElementsInstanced);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid *,
//      GLsizei)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::DrawElementsInstanced
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions21DrawElementsInstanced(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->DrawElementsInstanced = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, const GLvoid *, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::DrawArraysInstanced
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_1_CoreBackend9Functions19DrawArraysInstanced(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawArraysInstanced);
}

//  writes the data member void (*)(GLenum, GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_3_1_CoreBackend::Functions::DrawArraysInstanced
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_1_CoreBackend9Functions19DrawArraysInstanced(
    QOpenGLFunctions_3_1_CoreBackend::Functions *self,
    void *value) {
  self->DrawArraysInstanced = reinterpret_cast<void (*)(GLenum, GLint, GLsizei, GLsizei)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_3_1_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_3_1_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_3_1_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
