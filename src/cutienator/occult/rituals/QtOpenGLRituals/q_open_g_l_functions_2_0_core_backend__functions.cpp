//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_2_0_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_2_0_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_2_0_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_2_0_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_2_0_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_2_0_CoreBackend::Functions();
}

//  QOpenGLFunctions_2_0_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_2_0_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_2_0_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_2_0_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_2_0_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_2_0_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLboolean, GLsizei,
//      const GLvoid *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttribPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions19VertexAttribPointer(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribPointer);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLboolean,
//      GLsizei, const GLvoid *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttribPointer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions19VertexAttribPointer(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribPointer = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLboolean, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::ValidateProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15ValidateProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ValidateProgram);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::ValidateProgram
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15ValidateProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->ValidateProgram = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16UniformMatrix4fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix4fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix4fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16UniformMatrix4fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix4fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16UniformMatrix3fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix3fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix3fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16UniformMatrix3fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix3fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16UniformMatrix2fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix2fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_0_CoreBackend::Functions::UniformMatrix2fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16UniformMatrix2fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix2fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform4iv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4iv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform4iv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform4iv = reinterpret_cast<void (*)(GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform3iv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3iv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform3iv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform3iv = reinterpret_cast<void (*)(GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform2iv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2iv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform2iv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform2iv = reinterpret_cast<void (*)(GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform1iv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1iv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform1iv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform1iv = reinterpret_cast<void (*)(GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform4fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4fv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform4fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform4fv = reinterpret_cast<void (*)(GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform3fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3fv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform3fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform3fv = reinterpret_cast<void (*)(GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform2fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2fv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform2fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform2fv = reinterpret_cast<void (*)(GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform1fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1fv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions10Uniform1fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform1fv = reinterpret_cast<void (*)(GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform4i(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4i);
}

//  writes the data member void (*)(GLint, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform4i(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform4i = reinterpret_cast<void (*)(GLint, GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform3i(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3i);
}

//  writes the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform3i(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform3i = reinterpret_cast<void (*)(GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform2i(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2i);
}

//  writes the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform2i(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform2i = reinterpret_cast<void (*)(GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform1i(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1i);
}

//  writes the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform1i(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform1i = reinterpret_cast<void (*)(GLint, GLint)>(value);
}

//  reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform4f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4f);
}

//  writes the data member void (*)(GLint, GLfloat, GLfloat, GLfloat,
//      GLfloat) QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform4f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform4f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform4f = reinterpret_cast<void (*)(GLint, GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform3f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3f);
}

//  writes the data member void (*)(GLint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform3f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform3f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform3f = reinterpret_cast<void (*)(GLint, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform2f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2f);
}

//  writes the data member void (*)(GLint, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform2f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform2f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform2f = reinterpret_cast<void (*)(GLint, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform1f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1f);
}

//  writes the data member void (*)(GLint, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::Uniform1f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions9Uniform1f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform1f = reinterpret_cast<void (*)(GLint, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::UseProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions10UseProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UseProgram);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::UseProgram
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions10UseProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->UseProgram = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLchar *const *,
//      const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::ShaderSource
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12ShaderSource(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ShaderSource);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLchar *const *,
//      const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::ShaderSource
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions12ShaderSource(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->ShaderSource = reinterpret_cast<void (*)(GLuint, GLsizei, const GLchar *const *, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::LinkProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions11LinkProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LinkProgram);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::LinkProgram
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions11LinkProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->LinkProgram = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::IsShader
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions8IsShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsShader);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::IsShader
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions8IsShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->IsShader = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::IsProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions9IsProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsProgram);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::IsProgram
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions9IsProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->IsProgram = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLvoid **)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribPointerv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions23GetVertexAttribPointerv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribPointerv);
}

//  writes the data member void (*)(GLuint, GLenum, GLvoid **)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribPointerv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions23GetVertexAttribPointerv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetVertexAttribPointerv = reinterpret_cast<void (*)(GLuint, GLenum, GLvoid **)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetVertexAttribiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetVertexAttribiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetVertexAttribiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetVertexAttribfv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribfv);
}

//  writes the data member void (*)(GLuint, GLenum, GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetVertexAttribfv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetVertexAttribfv = reinterpret_cast<void (*)(GLuint, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLdouble *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribdv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetVertexAttribdv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribdv);
}

//  writes the data member void (*)(GLuint, GLenum, GLdouble *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetVertexAttribdv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetVertexAttribdv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetVertexAttribdv = reinterpret_cast<void (*)(GLuint, GLenum, GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12GetUniformiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformiv);
}

//  writes the data member void (*)(GLuint, GLint, GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions12GetUniformiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetUniformiv = reinterpret_cast<void (*)(GLuint, GLint, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12GetUniformfv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformfv);
}

//  writes the data member void (*)(GLuint, GLint, GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions12GetUniformfv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetUniformfv = reinterpret_cast<void (*)(GLuint, GLint, GLfloat *)>(value);
}

//  reads the data member GLint (*)(GLuint, const GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformLocation
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions18GetUniformLocation(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformLocation);
}

//  writes the data member GLint (*)(GLuint, const GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetUniformLocation
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions18GetUniformLocation(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetUniformLocation = reinterpret_cast<GLint (*)(GLuint, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderSource
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15GetShaderSource(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetShaderSource);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderSource
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15GetShaderSource(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetShaderSource = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderInfoLog
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16GetShaderInfoLog(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetShaderInfoLog);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderInfoLog
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16GetShaderInfoLog(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetShaderInfoLog = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions11GetShaderiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetShaderiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetShaderiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions11GetShaderiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetShaderiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramInfoLog
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetProgramInfoLog(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramInfoLog);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramInfoLog
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetProgramInfoLog(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramInfoLog = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12GetProgramiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetProgramiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions12GetProgramiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member GLint (*)(GLuint, const GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttribLocation
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetAttribLocation(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetAttribLocation);
}

//  writes the data member GLint (*)(GLuint, const GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttribLocation
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions17GetAttribLocation(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetAttribLocation = reinterpret_cast<GLint (*)(GLuint, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLuint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttachedShaders
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions18GetAttachedShaders(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetAttachedShaders);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, GLuint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetAttachedShaders
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions18GetAttachedShaders(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetAttachedShaders = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint
//      *, GLenum *, GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveUniform
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16GetActiveUniform(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveUniform);
}

//  writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint
//      *, GLenum *, GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveUniform
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16GetActiveUniform(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetActiveUniform = reinterpret_cast<void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint *, GLenum *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint
//      *, GLenum *, GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveAttrib
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15GetActiveAttrib(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveAttrib);
}

//  writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint
//      *, GLenum *, GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::GetActiveAttrib
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15GetActiveAttrib(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->GetActiveAttrib = reinterpret_cast<void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint *, GLenum *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::EnableVertexAttribArray
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions23EnableVertexAttribArray(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EnableVertexAttribArray);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::EnableVertexAttribArray
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions23EnableVertexAttribArray(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->EnableVertexAttribArray = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::DisableVertexAttribArray
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions24DisableVertexAttribArray(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DisableVertexAttribArray);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::DisableVertexAttribArray
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions24DisableVertexAttribArray(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->DisableVertexAttribArray = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::DetachShader
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12DetachShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DetachShader);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::DetachShader
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions12DetachShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->DetachShader = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteShader
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12DeleteShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteShader);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteShader
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions12DeleteShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->DeleteShader = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions13DeleteProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteProgram);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::DeleteProgram
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions13DeleteProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->DeleteProgram = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member GLuint (*)(GLenum)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateShader
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12CreateShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateShader);
}

//  writes the data member GLuint (*)(GLenum)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateShader
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions12CreateShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->CreateShader = reinterpret_cast<GLuint (*)(GLenum)>(value);
}

//  reads the data member GLuint (*)()
//      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions13CreateProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateProgram);
}

//  writes the data member GLuint (*)()
//      QOpenGLFunctions_2_0_CoreBackend::Functions::CreateProgram
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions13CreateProgram(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->CreateProgram = reinterpret_cast<GLuint (*)()>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::CompileShader
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions13CompileShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CompileShader);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::CompileShader
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions13CompileShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->CompileShader = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, const GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::BindAttribLocation
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions18BindAttribLocation(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindAttribLocation);
}

//  writes the data member void (*)(GLuint, GLuint, const GLchar *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::BindAttribLocation
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions18BindAttribLocation(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->BindAttribLocation = reinterpret_cast<void (*)(GLuint, GLuint, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::AttachShader
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions12AttachShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->AttachShader);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::AttachShader
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions12AttachShader(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->AttachShader = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilMaskSeparate
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions19StencilMaskSeparate(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->StencilMaskSeparate);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilMaskSeparate
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions19StencilMaskSeparate(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->StencilMaskSeparate = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint, GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilFuncSeparate
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions19StencilFuncSeparate(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->StencilFuncSeparate);
}

//  writes the data member void (*)(GLenum, GLenum, GLint, GLuint)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilFuncSeparate
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions19StencilFuncSeparate(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->StencilFuncSeparate = reinterpret_cast<void (*)(GLenum, GLenum, GLint, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLenum)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilOpSeparate
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17StencilOpSeparate(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->StencilOpSeparate);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLenum)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::StencilOpSeparate
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions17StencilOpSeparate(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->StencilOpSeparate = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLsizei, const GLenum *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::DrawBuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions11DrawBuffers(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawBuffers);
}

//  writes the data member void (*)(GLsizei, const GLenum *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::DrawBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions11DrawBuffers(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->DrawBuffers = reinterpret_cast<void (*)(GLsizei, const GLenum *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::BlendEquationSeparate
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions21BlendEquationSeparate(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BlendEquationSeparate);
}

//  writes the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::BlendEquationSeparate
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions21BlendEquationSeparate(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->BlendEquationSeparate = reinterpret_cast<void (*)(GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4usv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4usv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4usv);
}

//  writes the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4usv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4usv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4usv = reinterpret_cast<void (*)(GLuint, const GLushort *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4uiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4uiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4uiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4uiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4ubv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4ubv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4ubv);
}

//  writes the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4ubv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4ubv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4ubv = reinterpret_cast<void (*)(GLuint, const GLubyte *)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4sv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib4sv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4sv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4sv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib4sv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4sv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, GLshort, GLshort, GLshort,
//      GLshort) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4s
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib4s(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4s);
}

//  writes the data member void (*)(GLuint, GLshort, GLshort, GLshort,
//      GLshort) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4s
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib4s(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4s = reinterpret_cast<void (*)(GLuint, GLshort, GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib4iv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4iv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib4iv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4iv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib4fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib4fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
//      GLfloat) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib4f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4f);
}

//  writes the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
//      GLfloat) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib4f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4f = reinterpret_cast<void (*)(GLuint, GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib4dv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib4dv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble,
//      GLdouble) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib4d(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4d);
}

//  writes the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble,
//      GLdouble) QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib4d(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4d = reinterpret_cast<void (*)(GLuint, GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4bv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib4bv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4bv);
}

//  writes the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4bv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib4bv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4bv = reinterpret_cast<void (*)(GLuint, const GLbyte *)>(value);
}

//  reads the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nusv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17VertexAttrib4Nusv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nusv);
}

//  writes the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nusv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions17VertexAttrib4Nusv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nusv = reinterpret_cast<void (*)(GLuint, const GLushort *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17VertexAttrib4Nuiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nuiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions17VertexAttrib4Nuiv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nuiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nubv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions17VertexAttrib4Nubv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nubv);
}

//  writes the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nubv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions17VertexAttrib4Nubv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nubv = reinterpret_cast<void (*)(GLuint, const GLubyte *)>(value);
}

//  reads the data member void (*)(GLuint, GLubyte, GLubyte, GLubyte,
//      GLubyte)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nub
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4Nub(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nub);
}

//  writes the data member void (*)(GLuint, GLubyte, GLubyte, GLubyte,
//      GLubyte)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nub
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4Nub(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nub = reinterpret_cast<void (*)(GLuint, GLubyte, GLubyte, GLubyte, GLubyte)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nsv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4Nsv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nsv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nsv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4Nsv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nsv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Niv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4Niv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Niv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Niv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4Niv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Niv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nbv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4Nbv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nbv);
}

//  writes the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib4Nbv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions16VertexAttrib4Nbv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nbv = reinterpret_cast<void (*)(GLuint, const GLbyte *)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3sv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib3sv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3sv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3sv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib3sv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib3sv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3s
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib3s(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3s);
}

//  writes the data member void (*)(GLuint, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3s
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib3s(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib3s = reinterpret_cast<void (*)(GLuint, GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib3fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib3fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib3fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib3f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3f);
}

//  writes the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib3f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib3f = reinterpret_cast<void (*)(GLuint, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib3dv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib3dv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib3dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib3d(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3d);
}

//  writes the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib3d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib3d(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib3d = reinterpret_cast<void (*)(GLuint, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2sv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib2sv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2sv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2sv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib2sv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib2sv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, GLshort, GLshort)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2s
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib2s(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2s);
}

//  writes the data member void (*)(GLuint, GLshort, GLshort)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2s
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib2s(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib2s = reinterpret_cast<void (*)(GLuint, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib2fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib2fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib2fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib2f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2f);
}

//  writes the data member void (*)(GLuint, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib2f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib2f = reinterpret_cast<void (*)(GLuint, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib2dv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib2dv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib2dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble, GLdouble)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib2d(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2d);
}

//  writes the data member void (*)(GLuint, GLdouble, GLdouble)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib2d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib2d(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib2d = reinterpret_cast<void (*)(GLuint, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1sv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib1sv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1sv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1sv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib1sv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib1sv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, GLshort)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1s
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib1s(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1s);
}

//  writes the data member void (*)(GLuint, GLshort)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1s
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib1s(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib1s = reinterpret_cast<void (*)(GLuint, GLshort)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib1fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib1fv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib1fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib1f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1f);
}

//  writes the data member void (*)(GLuint, GLfloat)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib1f(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib1f = reinterpret_cast<void (*)(GLuint, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib1dv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions15VertexAttrib1dv(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib1dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib1d(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1d);
}

//  writes the data member void (*)(GLuint, GLdouble)
//      QOpenGLFunctions_2_0_CoreBackend::Functions::VertexAttrib1d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_0_CoreBackend9Functions14VertexAttrib1d(
    QOpenGLFunctions_2_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttrib1d = reinterpret_cast<void (*)(GLuint, GLdouble)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_2_0_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_2_0_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_2_0_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
