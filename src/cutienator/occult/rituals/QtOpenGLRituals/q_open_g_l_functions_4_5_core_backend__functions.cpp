//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_4_5_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_4_5_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_4_5_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_5_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_5_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_4_5_CoreBackend::Functions();
}

//  QOpenGLFunctions_4_5_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_4_5_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_5_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_5_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_4_5_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_4_5_CoreBackend::Functions(*other);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBarrier
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions14TextureBarrier(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureBarrier);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBarrier
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions14TextureBarrier(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureBarrier = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei, GLenum,
//      GLenum, GLsizei, void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ReadnPixels
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions11ReadnPixels(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ReadnPixels);
}

//  writes the data member void (*)(GLint, GLint, GLsizei, GLsizei, GLenum,
//      GLenum, GLsizei, void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ReadnPixels
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions11ReadnPixels(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->ReadnPixels = reinterpret_cast<void (*)(GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, GLsizei, void *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions14GetnUniformuiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnUniformuiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions14GetnUniformuiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetnUniformuiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13GetnUniformiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnUniformiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions13GetnUniformiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetnUniformiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLfloat *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13GetnUniformfv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnUniformfv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLfloat *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions13GetnUniformfv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetnUniformfv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLdouble *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformdv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13GetnUniformdv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnUniformdv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLdouble *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnUniformdv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions13GetnUniformdv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetnUniformdv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLdouble *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLenum, GLsizei,
//      void *) QOpenGLFunctions_4_5_CoreBackend::Functions::GetnTexImage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions12GetnTexImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnTexImage);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLenum, GLsizei,
//      void *) QOpenGLFunctions_4_5_CoreBackend::Functions::GetnTexImage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions12GetnTexImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetnTexImage = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLenum, GLsizei, void *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLsizei, void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnCompressedTexImage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetnCompressedTexImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnCompressedTexImage);
}

//  writes the data member void (*)(GLenum, GLint, GLsizei, void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetnCompressedTexImage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetnCompressedTexImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetnCompressedTexImage = reinterpret_cast<void (*)(GLenum, GLint, GLsizei, void *)>(value);
}

//  reads the data member GLenum (*)()
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetGraphicsResetStatus
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetGraphicsResetStatus(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetGraphicsResetStatus);
}

//  writes the data member GLenum (*)()
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetGraphicsResetStatus
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetGraphicsResetStatus(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetGraphicsResetStatus = reinterpret_cast<GLenum (*)()>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLsizei, void *) QOpenGLFunctions_4_5_Core
//      Backend::Functions::GetCompressedTextureSubImage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions28GetCompressedTextureSubImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetCompressedTextureSubImage);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLsizei, void *) QOpenGLFunctions_4_5_Core
//      Backend::Functions::GetCompressedTextureSubImage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions28GetCompressedTextureSubImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetCompressedTextureSubImage = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei, GLsizei, void *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLenum, GLsizei, void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureSubImage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18GetTextureSubImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTextureSubImage);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLenum, GLsizei, void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureSubImage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions18GetTextureSubImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetTextureSubImage = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, GLsizei, void *)>(value);
}

//  reads the data member void (*)(GLbitfield)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::MemoryBarrierByRegion
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21MemoryBarrierByRegion(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MemoryBarrierByRegion);
}

//  writes the data member void (*)(GLbitfield)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::MemoryBarrierByRegion
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions21MemoryBarrierByRegion(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->MemoryBarrierByRegion = reinterpret_cast<void (*)(GLbitfield)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateQueries
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13CreateQueries(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateQueries);
}

//  writes the data member void (*)(GLenum, GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateQueries
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions13CreateQueries(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CreateQueries = reinterpret_cast<void (*)(GLenum, GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateProgramPipelines
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22CreateProgramPipelines(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateProgramPipelines);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateProgramPipelines
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions22CreateProgramPipelines(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CreateProgramPipelines = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateSamplers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions14CreateSamplers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateSamplers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateSamplers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions14CreateSamplers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CreateSamplers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLenum, GLint64 *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayIndexed64i
//      v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetVertexArrayIndexed64iv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexArrayIndexed64iv);
}

//  writes the data member void (*)(GLuint, GLuint, GLenum, GLint64 *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayIndexed64i
//      v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetVertexArrayIndexed64iv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetVertexArrayIndexed64iv = reinterpret_cast<void (*)(GLuint, GLuint, GLenum, GLint64 *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayIndexediv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23GetVertexArrayIndexediv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexArrayIndexediv);
}

//  writes the data member void (*)(GLuint, GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayIndexediv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions23GetVertexArrayIndexediv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetVertexArrayIndexediv = reinterpret_cast<void (*)(GLuint, GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions16GetVertexArrayiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexArrayiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetVertexArrayiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions16GetVertexArrayiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetVertexArrayiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayBindingDiviso
//      r
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions25VertexArrayBindingDivisor(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexArrayBindingDivisor);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayBindingDiviso
//      r
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions25VertexArrayBindingDivisor(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->VertexArrayBindingDivisor = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLint, GLenum, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribLFormat
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexArrayAttribLFormat(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexArrayAttribLFormat);
}

//  writes the data member void (*)(GLuint, GLuint, GLint, GLenum, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribLFormat
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexArrayAttribLFormat(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->VertexArrayAttribLFormat = reinterpret_cast<void (*)(GLuint, GLuint, GLint, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLint, GLenum, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribIFormat
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexArrayAttribIFormat(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexArrayAttribIFormat);
}

//  writes the data member void (*)(GLuint, GLuint, GLint, GLenum, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribIFormat
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexArrayAttribIFormat(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->VertexArrayAttribIFormat = reinterpret_cast<void (*)(GLuint, GLuint, GLint, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLint, GLenum, GLboolean,
//      GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribFormat
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23VertexArrayAttribFormat(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexArrayAttribFormat);
}

//  writes the data member void (*)(GLuint, GLuint, GLint, GLenum, GLboolean,
//      GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribFormat
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions23VertexArrayAttribFormat(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->VertexArrayAttribFormat = reinterpret_cast<void (*)(GLuint, GLuint, GLint, GLenum, GLboolean, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribBinding
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexArrayAttribBinding(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexArrayAttribBinding);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayAttribBinding
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexArrayAttribBinding(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->VertexArrayAttribBinding = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLsizei, const GLuint *,
//      const GLintptr *, const GLsizei *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayVertexBuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexArrayVertexBuffers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexArrayVertexBuffers);
}

//  writes the data member void (*)(GLuint, GLuint, GLsizei, const GLuint *,
//      const GLintptr *, const GLsizei *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayVertexBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexArrayVertexBuffers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->VertexArrayVertexBuffers = reinterpret_cast<void (*)(GLuint, GLuint, GLsizei, const GLuint *, const GLintptr *, const GLsizei *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint, GLintptr, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayVertexBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23VertexArrayVertexBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexArrayVertexBuffer);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint, GLintptr,
//      GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayVertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions23VertexArrayVertexBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->VertexArrayVertexBuffer = reinterpret_cast<void (*)(GLuint, GLuint, GLuint, GLintptr, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayElementBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexArrayElementBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexArrayElementBuffer);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::VertexArrayElementBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions24VertexArrayElementBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->VertexArrayElementBuffer = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::EnableVertexArrayAttrib
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23EnableVertexArrayAttrib(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EnableVertexArrayAttrib);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::EnableVertexArrayAttrib
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions23EnableVertexArrayAttrib(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->EnableVertexArrayAttrib = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::DisableVertexArrayAttrib
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24DisableVertexArrayAttrib(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DisableVertexArrayAttrib);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::DisableVertexArrayAttrib
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions24DisableVertexArrayAttrib(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->DisableVertexArrayAttrib = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateVertexArrays
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18CreateVertexArrays(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateVertexArrays);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateVertexArrays
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions18CreateVertexArrays(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CreateVertexArrays = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21GetTextureParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTextureParameteriv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions21GetTextureParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetTextureParameteriv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23GetTextureParameterIuiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTextureParameterIuiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions23GetTextureParameterIuiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetTextureParameterIuiv = reinterpret_cast<void (*)(GLuint, GLenum, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetTextureParameterIiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTextureParameterIiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterIiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetTextureParameterIiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetTextureParameterIiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLfloat *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21GetTextureParameterfv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTextureParameterfv);
}

//  writes the data member void (*)(GLuint, GLenum, GLfloat *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions21GetTextureParameterfv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetTextureParameterfv = reinterpret_cast<void (*)(GLuint, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureLevelParameter
//      iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions26GetTextureLevelParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTextureLevelParameteriv);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureLevelParameter
//      iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions26GetTextureLevelParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetTextureLevelParameteriv = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLfloat *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureLevelParameter
//      fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions26GetTextureLevelParameterfv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTextureLevelParameterfv);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLfloat *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureLevelParameter
//      fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions26GetTextureLevelParameterfv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetTextureLevelParameterfv = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetCompressedTextureImag
//      e
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetCompressedTextureImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetCompressedTextureImage);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetCompressedTextureImag
//      e
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetCompressedTextureImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetCompressedTextureImage = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, void *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLenum, GLsizei,
//      void *) QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureImage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions15GetTextureImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTextureImage);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLenum, GLsizei,
//      void *) QOpenGLFunctions_4_5_CoreBackend::Functions::GetTextureImage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions15GetTextureImage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetTextureImage = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLenum, GLsizei, void *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::BindTextureUnit
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions15BindTextureUnit(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindTextureUnit);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::BindTextureUnit
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions15BindTextureUnit(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->BindTextureUnit = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GenerateTextureMipmap
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21GenerateTextureMipmap(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenerateTextureMipmap);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GenerateTextureMipmap
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions21GenerateTextureMipmap(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GenerateTextureMipmap = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18TextureParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureParameteriv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions18TextureParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureParameteriv = reinterpret_cast<void (*)(GLuint, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions20TextureParameterIuiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureParameterIuiv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions20TextureParameterIuiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureParameterIuiv = reinterpret_cast<void (*)(GLuint, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions19TextureParameterIiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureParameterIiv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterIiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions19TextureParameterIiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureParameterIiv = reinterpret_cast<void (*)(GLuint, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions17TextureParameteri(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureParameteri);
}

//  writes the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions17TextureParameteri(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureParameteri = reinterpret_cast<void (*)(GLuint, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLfloat *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18TextureParameterfv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureParameterfv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLfloat *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions18TextureParameterfv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureParameterfv = reinterpret_cast<void (*)(GLuint, GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLfloat)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterf
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions17TextureParameterf(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureParameterf);
}

//  writes the data member void (*)(GLuint, GLenum, GLfloat)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureParameterf
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions17TextureParameterf(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureParameterf = reinterpret_cast<void (*)(GLuint, GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint, GLint,
//      GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21CopyTextureSubImage3D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyTextureSubImage3D);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions21CopyTextureSubImage3D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CopyTextureSubImage3D = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint, GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21CopyTextureSubImage2D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyTextureSubImage2D);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions21CopyTextureSubImage2D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CopyTextureSubImage2D = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21CopyTextureSubImage1D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyTextureSubImage1D);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyTextureSubImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions21CopyTextureSubImage1D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CopyTextureSubImage1D = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *) QOpenGLFunc
//      tions_4_5_CoreBackend::Functions::CompressedTextureSubImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27CompressedTextureSubImage3D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTextureSubImage3D);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *) QOpenGLFunc
//      tions_4_5_CoreBackend::Functions::CompressedTextureSubImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions27CompressedTextureSubImage3D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CompressedTextureSubImage3D = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLsizei, const void *) QOpenGLFunctions_4_5_CoreBack
//      end::Functions::CompressedTextureSubImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27CompressedTextureSubImage2D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTextureSubImage2D);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLsizei, const void *) QOpenGLFunctions_4_5_CoreBack
//      end::Functions::CompressedTextureSubImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions27CompressedTextureSubImage2D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CompressedTextureSubImage2D = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLsizei, GLsizei, GLenum, GLsizei, const void *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLsizei, GLenum,
//      GLsizei, const void *) QOpenGLFunctions_4_5_CoreBackend::Functions::C
//      ompressedTextureSubImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27CompressedTextureSubImage1D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTextureSubImage1D);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLsizei, GLenum,
//      GLsizei, const void *) QOpenGLFunctions_4_5_CoreBackend::Functions::C
//      ompressedTextureSubImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions27CompressedTextureSubImage1D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CompressedTextureSubImage1D = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLsizei, GLenum, GLsizei, const void *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions17TextureSubImage3D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureSubImage3D);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions17TextureSubImage3D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureSubImage3D = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLenum, const void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions17TextureSubImage2D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureSubImage2D);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLenum, const void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions17TextureSubImage2D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureSubImage2D = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLsizei, GLenum,
//      GLenum, const void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions17TextureSubImage1D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureSubImage1D);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLsizei, GLenum,
//      GLenum, const void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureSubImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions17TextureSubImage1D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureSubImage1D = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLsizei, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei, GLsizei,
//      GLsizei, GLboolean) QOpenGLFunctions_4_5_CoreBackend::Functions::Text
//      ureStorage3DMultisample
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27TextureStorage3DMultisample(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureStorage3DMultisample);
}

//  writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
//      GLsizei, GLsizei, GLboolean) QOpenGLFunctions_4_5_CoreBackend::Functi
//      ons::TextureStorage3DMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions27TextureStorage3DMultisample(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureStorage3DMultisample = reinterpret_cast<void (*)(GLuint, GLsizei, GLenum, GLsizei, GLsizei, GLsizei, GLboolean)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei, GLsizei,
//      GLboolean) QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorag
//      e2DMultisample
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27TextureStorage2DMultisample(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureStorage2DMultisample);
}

//  writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
//      GLsizei, GLboolean) QOpenGLFunctions_4_5_CoreBackend::Functions::Text
//      ureStorage2DMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions27TextureStorage2DMultisample(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureStorage2DMultisample = reinterpret_cast<void (*)(GLuint, GLsizei, GLenum, GLsizei, GLsizei, GLboolean)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei, GLsizei,
//      GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions16TextureStorage3D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureStorage3D);
}

//  writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
//      GLsizei, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage3D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions16TextureStorage3D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureStorage3D = reinterpret_cast<void (*)(GLuint, GLsizei, GLenum, GLsizei, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions16TextureStorage2D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureStorage2D);
}

//  writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
//      GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions16TextureStorage2D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureStorage2D = reinterpret_cast<void (*)(GLuint, GLsizei, GLenum, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions16TextureStorage1D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureStorage1D);
}

//  writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureStorage1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions16TextureStorage1D(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureStorage1D = reinterpret_cast<void (*)(GLuint, GLsizei, GLenum, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLintptr, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBufferRange
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18TextureBufferRange(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureBufferRange);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLintptr,
//      GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBufferRange
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions18TextureBufferRange(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureBufferRange = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLintptr, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13TextureBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureBuffer);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TextureBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions13TextureBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TextureBuffer = reinterpret_cast<void (*)(GLuint, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateTextures
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions14CreateTextures(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateTextures);
}

//  writes the data member void (*)(GLenum, GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateTextures
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions14CreateTextures(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CreateTextures = reinterpret_cast<void (*)(GLenum, GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *) QOpenGLFunctions_
//      4_5_CoreBackend::Functions::GetNamedRenderbufferParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions31GetNamedRenderbufferParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetNamedRenderbufferParameteriv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *) QOpenGLFunctions
//      _4_5_CoreBackend::Functions::GetNamedRenderbufferParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions31GetNamedRenderbufferParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetNamedRenderbufferParameteriv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLenum, GLsizei, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedRenderbufferStorage
//      Multisample
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions35NamedRenderbufferStorageMultisample(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedRenderbufferStorageMultisample);
}

//  writes the data member void (*)(GLuint, GLsizei, GLenum, GLsizei,
//      GLsizei) QOpenGLFunctions_4_5_CoreBackend::Functions::NamedRenderbuff
//      erStorageMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions35NamedRenderbufferStorageMultisample(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedRenderbufferStorageMultisample = reinterpret_cast<void (*)(GLuint, GLsizei, GLenum, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLsizei, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedRenderbufferStorage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24NamedRenderbufferStorage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedRenderbufferStorage);
}

//  writes the data member void (*)(GLuint, GLenum, GLsizei, GLsizei)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedRenderbufferStorage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions24NamedRenderbufferStorage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedRenderbufferStorage = reinterpret_cast<void (*)(GLuint, GLenum, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateRenderbuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions19CreateRenderbuffers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateRenderbuffers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateRenderbuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions19CreateRenderbuffers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CreateRenderbuffers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum, GLint *) QOpenGLFu
//      nctions_4_5_CoreBackend::Functions::GetNamedFramebufferAttachmentPara
//      meteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions40GetNamedFramebufferAttachmentParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetNamedFramebufferAttachmentParameteriv);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum, GLint *) QOpenGLF
//      unctions_4_5_CoreBackend::Functions::GetNamedFramebufferAttachmentPar
//      ameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions40GetNamedFramebufferAttachmentParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetNamedFramebufferAttachmentParameteriv = reinterpret_cast<void (*)(GLuint, GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *) QOpenGLFunctions_
//      4_5_CoreBackend::Functions::GetNamedFramebufferParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions30GetNamedFramebufferParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetNamedFramebufferParameteriv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *) QOpenGLFunctions
//      _4_5_CoreBackend::Functions::GetNamedFramebufferParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions30GetNamedFramebufferParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetNamedFramebufferParameteriv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member GLenum (*)(GLuint, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CheckNamedFramebufferSta
//      tus
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27CheckNamedFramebufferStatus(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CheckNamedFramebufferStatus);
}

//  writes the data member GLenum (*)(GLuint, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CheckNamedFramebufferSta
//      tus
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions27CheckNamedFramebufferStatus(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CheckNamedFramebufferStatus = reinterpret_cast<GLenum (*)(GLuint, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLint, GLint, GLint,
//      GLint, GLint, GLint, GLint, GLint, GLbitfield, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::BlitNamedFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions20BlitNamedFramebuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BlitNamedFramebuffer);
}

//  writes the data member void (*)(GLuint, GLuint, GLint, GLint, GLint,
//      GLint, GLint, GLint, GLint, GLint, GLbitfield, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::BlitNamedFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions20BlitNamedFramebuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->BlitNamedFramebuffer = reinterpret_cast<void (*)(GLuint, GLuint, GLint, GLint, GLint, GLint, GLint, GLint, GLint, GLint, GLbitfield, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLfloat, GLint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferfi
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNamedFramebufferfi(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearNamedFramebufferfi);
}

//  writes the data member void (*)(GLuint, GLenum, GLfloat, GLint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferfi
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNamedFramebufferfi(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->ClearNamedFramebufferfi = reinterpret_cast<void (*)(GLuint, GLenum, GLfloat, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint, const GLfloat *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNamedFramebufferfv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearNamedFramebufferfv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint, const GLfloat *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNamedFramebufferfv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->ClearNamedFramebufferfv = reinterpret_cast<void (*)(GLuint, GLenum, GLint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint, const GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24ClearNamedFramebufferuiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearNamedFramebufferuiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint, const GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions24ClearNamedFramebufferuiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->ClearNamedFramebufferuiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint, const GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNamedFramebufferiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearNamedFramebufferiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint, const GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedFramebufferiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNamedFramebufferiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->ClearNamedFramebufferiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLenum *, GLint,
//      GLint, GLsizei, GLsizei) QOpenGLFunctions_4_5_CoreBackend::Functions:
//      :InvalidateNamedFramebufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions33InvalidateNamedFramebufferSubData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->InvalidateNamedFramebufferSubData);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLenum *, GLint,
//      GLint, GLsizei, GLsizei) QOpenGLFunctions_4_5_CoreBackend::Functions:
//      :InvalidateNamedFramebufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions33InvalidateNamedFramebufferSubData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->InvalidateNamedFramebufferSubData = reinterpret_cast<void (*)(GLuint, GLsizei, const GLenum *, GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLenum *) QOpenGLFu
//      nctions_4_5_CoreBackend::Functions::InvalidateNamedFramebufferData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions30InvalidateNamedFramebufferData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->InvalidateNamedFramebufferData);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLenum *) QOpenGLF
//      unctions_4_5_CoreBackend::Functions::InvalidateNamedFramebufferData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions30InvalidateNamedFramebufferData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->InvalidateNamedFramebufferData = reinterpret_cast<void (*)(GLuint, GLsizei, const GLenum *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferReadBuff
//      er
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions26NamedFramebufferReadBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedFramebufferReadBuffer);
}

//  writes the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferReadBuff
//      er
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions26NamedFramebufferReadBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedFramebufferReadBuffer = reinterpret_cast<void (*)(GLuint, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLenum *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferDrawBuff
//      ers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27NamedFramebufferDrawBuffers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedFramebufferDrawBuffers);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLenum *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferDrawBuff
//      ers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions27NamedFramebufferDrawBuffers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedFramebufferDrawBuffers = reinterpret_cast<void (*)(GLuint, GLsizei, const GLenum *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferDrawBuff
//      er
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions26NamedFramebufferDrawBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedFramebufferDrawBuffer);
}

//  writes the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferDrawBuff
//      er
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions26NamedFramebufferDrawBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedFramebufferDrawBuffer = reinterpret_cast<void (*)(GLuint, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLint, GLint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferTextureL
//      ayer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions28NamedFramebufferTextureLayer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedFramebufferTextureLayer);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLint, GLint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferTextureL
//      ayer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions28NamedFramebufferTextureLayer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedFramebufferTextureLayer = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferTexture
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23NamedFramebufferTexture(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedFramebufferTexture);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferTexture
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions23NamedFramebufferTexture(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedFramebufferTexture = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferParamete
//      ri
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions26NamedFramebufferParameteri(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedFramebufferParameteri);
}

//  writes the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferParamete
//      ri
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions26NamedFramebufferParameteri(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedFramebufferParameteri = reinterpret_cast<void (*)(GLuint, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferRenderbu
//      ffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions28NamedFramebufferRenderbuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedFramebufferRenderbuffer);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedFramebufferRenderbu
//      ffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions28NamedFramebufferRenderbuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedFramebufferRenderbuffer = reinterpret_cast<void (*)(GLuint, GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateFramebuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18CreateFramebuffers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateFramebuffers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateFramebuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions18CreateFramebuffers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CreateFramebuffers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLintptr, GLsizeiptr, void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions21GetNamedBufferSubData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetNamedBufferSubData);
}

//  writes the data member void (*)(GLuint, GLintptr, GLsizeiptr, void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions21GetNamedBufferSubData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetNamedBufferSubData = reinterpret_cast<void (*)(GLuint, GLintptr, GLsizeiptr, void *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLvoid **)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferPointerv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetNamedBufferPointerv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetNamedBufferPointerv);
}

//  writes the data member void (*)(GLuint, GLenum, GLvoid **)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferPointerv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetNamedBufferPointerv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetNamedBufferPointerv = reinterpret_cast<void (*)(GLuint, GLenum, GLvoid **)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint64 *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferParameteri
//      64v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27GetNamedBufferParameteri64v(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetNamedBufferParameteri64v);
}

//  writes the data member void (*)(GLuint, GLenum, GLint64 *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferParameteri
//      64v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions27GetNamedBufferParameteri64v(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetNamedBufferParameteri64v = reinterpret_cast<void (*)(GLuint, GLenum, GLint64 *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferParameteri
//      v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetNamedBufferParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetNamedBufferParameteriv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetNamedBufferParameteri
//      v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetNamedBufferParameteriv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetNamedBufferParameteriv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLintptr, GLsizeiptr)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::FlushMappedNamedBufferRa
//      nge
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27FlushMappedNamedBufferRange(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FlushMappedNamedBufferRange);
}

//  writes the data member void (*)(GLuint, GLintptr, GLsizeiptr)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::FlushMappedNamedBufferRa
//      nge
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions27FlushMappedNamedBufferRange(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->FlushMappedNamedBufferRange = reinterpret_cast<void (*)(GLuint, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::UnmapNamedBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions16UnmapNamedBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UnmapNamedBuffer);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::UnmapNamedBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions16UnmapNamedBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->UnmapNamedBuffer = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member GLvoid *(*)(GLuint, GLintptr, GLsizeiptr,
//      GLbitfield)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBufferRange
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions19MapNamedBufferRange(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MapNamedBufferRange);
}

//  writes the data member GLvoid *(*)(GLuint, GLintptr, GLsizeiptr,
//      GLbitfield)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBufferRange
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions19MapNamedBufferRange(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->MapNamedBufferRange = reinterpret_cast<GLvoid *(*)(GLuint, GLintptr, GLsizeiptr, GLbitfield)>(value);
}

//  reads the data member GLvoid *(*)(GLuint, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions14MapNamedBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MapNamedBuffer);
}

//  writes the data member GLvoid *(*)(GLuint, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::MapNamedBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions14MapNamedBuffer(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->MapNamedBuffer = reinterpret_cast<GLvoid *(*)(GLuint, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLintptr, GLsizeiptr,
//      GLenum, GLenum, const void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedBufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNamedBufferSubData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearNamedBufferSubData);
}

//  writes the data member void (*)(GLuint, GLenum, GLintptr, GLsizeiptr,
//      GLenum, GLenum, const void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedBufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions23ClearNamedBufferSubData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->ClearNamedBufferSubData = reinterpret_cast<void (*)(GLuint, GLenum, GLintptr, GLsizeiptr, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum, GLenum, const void
//      *) QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedBufferData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions20ClearNamedBufferData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearNamedBufferData);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum, GLenum, const
//      void *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClearNamedBufferData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions20ClearNamedBufferData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->ClearNamedBufferData = reinterpret_cast<void (*)(GLuint, GLenum, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLintptr, GLintptr,
//      GLsizeiptr)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyNamedBufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22CopyNamedBufferSubData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyNamedBufferSubData);
}

//  writes the data member void (*)(GLuint, GLuint, GLintptr, GLintptr,
//      GLsizeiptr)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CopyNamedBufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions22CopyNamedBufferSubData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CopyNamedBufferSubData = reinterpret_cast<void (*)(GLuint, GLuint, GLintptr, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member void (*)(GLuint, GLintptr, GLsizeiptr, const void
//      *) QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18NamedBufferSubData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedBufferSubData);
}

//  writes the data member void (*)(GLuint, GLintptr, GLsizeiptr, const void
//      *) QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions18NamedBufferSubData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedBufferSubData = reinterpret_cast<void (*)(GLuint, GLintptr, GLsizeiptr, const void *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizeiptr, const void *, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions15NamedBufferData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedBufferData);
}

//  writes the data member void (*)(GLuint, GLsizeiptr, const void *, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions15NamedBufferData(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedBufferData = reinterpret_cast<void (*)(GLuint, GLsizeiptr, const void *, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLsizeiptr, const void *,
//      GLbitfield)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferStorage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions18NamedBufferStorage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NamedBufferStorage);
}

//  writes the data member void (*)(GLuint, GLsizeiptr, const void *,
//      GLbitfield)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::NamedBufferStorage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions18NamedBufferStorage(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->NamedBufferStorage = reinterpret_cast<void (*)(GLuint, GLsizeiptr, const void *, GLbitfield)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateBuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions13CreateBuffers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateBuffers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions13CreateBuffers(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CreateBuffers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLint64 *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbacki64_
//      v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetTransformFeedbacki64_v(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTransformFeedbacki64_v);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLint64 *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbacki64_
//      v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions25GetTransformFeedbacki64_v(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetTransformFeedbacki64_v = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLint64 *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbacki_v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions23GetTransformFeedbacki_v(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTransformFeedbacki_v);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbacki_v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions23GetTransformFeedbacki_v(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetTransformFeedbacki_v = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbackiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetTransformFeedbackiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTransformFeedbackiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::GetTransformFeedbackiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions22GetTransformFeedbackiv(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->GetTransformFeedbackiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint, GLintptr,
//      GLsizeiptr) QOpenGLFunctions_4_5_CoreBackend::Functions::TransformFee
//      dbackBufferRange
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions28TransformFeedbackBufferRange(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TransformFeedbackBufferRange);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint, GLintptr,
//      GLsizeiptr) QOpenGLFunctions_4_5_CoreBackend::Functions::TransformFee
//      dbackBufferRange
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions28TransformFeedbackBufferRange(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TransformFeedbackBufferRange = reinterpret_cast<void (*)(GLuint, GLuint, GLuint, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TransformFeedbackBufferB
//      ase
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions27TransformFeedbackBufferBase(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TransformFeedbackBufferBase);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::TransformFeedbackBufferB
//      ase
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions27TransformFeedbackBufferBase(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->TransformFeedbackBufferBase = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateTransformFeedbacks
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions24CreateTransformFeedbacks(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateTransformFeedbacks);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::CreateTransformFeedbacks
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions24CreateTransformFeedbacks(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->CreateTransformFeedbacks = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClipControl
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_5_CoreBackend9Functions11ClipControl(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClipControl);
}

//  writes the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_4_5_CoreBackend::Functions::ClipControl
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_5_CoreBackend9Functions11ClipControl(
    QOpenGLFunctions_4_5_CoreBackend::Functions *self,
    void *value) {
  self->ClipControl = reinterpret_cast<void (*)(GLenum, GLenum)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_4_5_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_4_5_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_4_5_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
