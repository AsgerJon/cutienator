//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qopenglextrafunctions.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtGui/qopenglextrafunctions.h>

//  QOpenGLExtraFunctionsPrivate::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOpenGLExtraFunctionsPrivate9FunctionsD1Ev(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)

//  QOpenGLExtraFunctionsPrivate::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLExtraFunctionsPrivate::Functions *ritual_ZN28QOpenGLExtraFunctionsPrivate9FunctionsC1Ev() {
  return new QOpenGLExtraFunctionsPrivate::Functions();
}

//  QOpenGLExtraFunctionsPrivate::Functions::Functions(const
//      QOpenGLExtraFunctionsPrivate::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLExtraFunctionsPrivate::Functions *ritual_ZN28QOpenGLExtraFunctionsPrivate9FunctionsC1ERKS0_(
    const QOpenGLExtraFunctionsPrivate::Functions *other) {
  return new QOpenGLExtraFunctionsPrivate::Functions(*other);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::ReadBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10ReadBuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ReadBuffer);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::ReadBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10ReadBuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ReadBuffer = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum,
//      const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawRangeElements
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17DrawRangeElements(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DrawRangeElements);
}

//  writes the data member void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum,
//      const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawRangeElements
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17DrawRangeElements(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DrawRangeElements = reinterpret_cast<void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLsizei,
//      GLsizei, GLint, GLenum, GLenum, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::TexImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10TexImage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexImage3D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLsizei, GLsizei,
//      GLsizei, GLint, GLenum, GLenum, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::TexImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10TexImage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->TexImage3D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLsizei, GLsizei, GLsizei, GLint, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::TexSubImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13TexSubImage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexSubImage3D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::TexSubImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13TexSubImage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->TexSubImage3D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint, GLint,
//      GLint, GLsizei, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::CopyTexSubImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17CopyTexSubImage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CopyTexSubImage3D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLint, GLint, GLsizei, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::CopyTexSubImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17CopyTexSubImage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->CopyTexSubImage3D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint, GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei,
//      GLsizei, GLint, GLsizei, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20CompressedTexImage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTexImage3D);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei,
//      GLsizei, GLint, GLsizei, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20CompressedTexImage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->CompressedTexImage3D = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei, GLsizei, GLint, GLsizei, const void *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexSubImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23CompressedTexSubImage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTexSubImage3D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::CompressedTexSubImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23CompressedTexSubImage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->CompressedTexSubImage3D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const void *)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GenQueries
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10GenQueries(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GenQueries);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GenQueries
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10GenQueries(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GenQueries = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteQueries
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13DeleteQueries(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteQueries);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteQueries
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13DeleteQueries(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteQueries = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsQuery
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions7IsQuery(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsQuery);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsQuery
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions7IsQuery(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->IsQuery = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BeginQuery
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10BeginQuery(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BeginQuery);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BeginQuery
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10BeginQuery(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BeginQuery = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::EndQuery
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions8EndQuery(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->EndQuery);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::EndQuery
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions8EndQuery(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->EndQuery = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetQueryiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10GetQueryiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetQueryiv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetQueryiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10GetQueryiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetQueryiv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetQueryObjectuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17GetQueryObjectuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetQueryObjectuiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetQueryObjectuiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17GetQueryObjectuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetQueryObjectuiv = reinterpret_cast<void (*)(GLuint, GLenum, GLuint *)>(value);
}

//  reads the data member GLboolean (*)(GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::UnmapBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11UnmapBuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UnmapBuffer);
}

//  writes the data member GLboolean (*)(GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::UnmapBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11UnmapBuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->UnmapBuffer = reinterpret_cast<GLboolean (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, void **)
//      QOpenGLExtraFunctionsPrivate::Functions::GetBufferPointerv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17GetBufferPointerv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetBufferPointerv);
}

//  writes the data member void (*)(GLenum, GLenum, void **)
//      QOpenGLExtraFunctionsPrivate::Functions::GetBufferPointerv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17GetBufferPointerv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetBufferPointerv = reinterpret_cast<void (*)(GLenum, GLenum, void **)>(value);
}

//  reads the data member void (*)(GLsizei, const GLenum *)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawBuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11DrawBuffers(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DrawBuffers);
}

//  writes the data member void (*)(GLsizei, const GLenum *)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11DrawBuffers(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DrawBuffers = reinterpret_cast<void (*)(GLsizei, const GLenum *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix2x3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix2x3fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x3fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix2x3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->UniformMatrix2x3fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix3x2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix3x2fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x2fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix3x2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->UniformMatrix3x2fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix2x4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix2x4fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix2x4fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix2x4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->UniformMatrix2x4fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix4x2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix4x2fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x2fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix4x2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->UniformMatrix4x2fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix3x4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix3x4fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix3x4fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix3x4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->UniformMatrix3x4fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix4x3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix4x3fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLExtraFunctionsPrivate::Functions::UniformMatrix4x3fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18UniformMatrix4x3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->UniformMatrix4x3fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint, GLint, GLint, GLint,
//      GLint, GLint, GLbitfield, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BlitFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15BlitFramebuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BlitFramebuffer);
}

//  writes the data member void (*)(GLint, GLint, GLint, GLint, GLint, GLint,
//      GLint, GLint, GLbitfield, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BlitFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions15BlitFramebuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BlitFramebuffer = reinterpret_cast<void (*)(GLint, GLint, GLint, GLint, GLint, GLint, GLint, GLint, GLbitfield, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::RenderbufferStorageMultisamp
//      le
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions30RenderbufferStorageMultisample(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->RenderbufferStorageMultisample);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::RenderbufferStorage
//      Multisample
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions30RenderbufferStorageMultisample(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->RenderbufferStorageMultisample = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint, GLint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTextureLayer
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23FramebufferTextureLayer(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferTextureLayer);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint, GLint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTextureLayer
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23FramebufferTextureLayer(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->FramebufferTextureLayer = reinterpret_cast<void (*)(GLenum, GLenum, GLuint, GLint, GLint)>(value);
}

//  reads the data member void *(*)(GLenum, GLintptr, GLsizeiptr, GLbitfield)
//      QOpenGLExtraFunctionsPrivate::Functions::MapBufferRange
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14MapBufferRange(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->MapBufferRange);
}

//  writes the data member void *(*)(GLenum, GLintptr, GLsizeiptr,
//      GLbitfield) QOpenGLExtraFunctionsPrivate::Functions::MapBufferRange
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions14MapBufferRange(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->MapBufferRange = reinterpret_cast<void *(*)(GLenum, GLintptr, GLsizeiptr, GLbitfield)>(value);
}

//  reads the data member void (*)(GLenum, GLintptr, GLsizeiptr)
//      QOpenGLExtraFunctionsPrivate::Functions::FlushMappedBufferRange
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22FlushMappedBufferRange(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->FlushMappedBufferRange);
}

//  writes the data member void (*)(GLenum, GLintptr, GLsizeiptr)
//      QOpenGLExtraFunctionsPrivate::Functions::FlushMappedBufferRange
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22FlushMappedBufferRange(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->FlushMappedBufferRange = reinterpret_cast<void (*)(GLenum, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BindVertexArray
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15BindVertexArray(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindVertexArray);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BindVertexArray
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions15BindVertexArray(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BindVertexArray = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteVertexArrays
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18DeleteVertexArrays(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteVertexArrays);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteVertexArrays
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18DeleteVertexArrays(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteVertexArrays = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GenVertexArrays
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15GenVertexArrays(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GenVertexArrays);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GenVertexArrays
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions15GenVertexArrays(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GenVertexArrays = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsVertexArray
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13IsVertexArray(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsVertexArray);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsVertexArray
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13IsVertexArray(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->IsVertexArray = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetIntegeri_v
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetIntegeri_v(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetIntegeri_v);
}

//  writes the data member void (*)(GLenum, GLuint, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetIntegeri_v
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13GetIntegeri_v(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetIntegeri_v = reinterpret_cast<void (*)(GLenum, GLuint, GLint *)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BeginTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22BeginTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BeginTransformFeedback);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BeginTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22BeginTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BeginTransformFeedback = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::EndTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20EndTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->EndTransformFeedback);
}

//  writes the data member void (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::EndTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20EndTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->EndTransformFeedback = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLuint, GLintptr,
//      GLsizeiptr) QOpenGLExtraFunctionsPrivate::Functions::BindBufferRange
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15BindBufferRange(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindBufferRange);
}

//  writes the data member void (*)(GLenum, GLuint, GLuint, GLintptr,
//      GLsizeiptr) QOpenGLExtraFunctionsPrivate::Functions::BindBufferRange
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions15BindBufferRange(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BindBufferRange = reinterpret_cast<void (*)(GLenum, GLuint, GLuint, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BindBufferBase
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14BindBufferBase(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindBufferBase);
}

//  writes the data member void (*)(GLenum, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BindBufferBase
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions14BindBufferBase(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BindBufferBase = reinterpret_cast<void (*)(GLenum, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLchar *const *,
//      GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::TransformFeedbackVaryings
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25TransformFeedbackVaryings(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TransformFeedbackVaryings);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLchar *const *,
//      GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::TransformFeedbackVaryings
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions25TransformFeedbackVaryings(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->TransformFeedbackVaryings = reinterpret_cast<void (*)(GLuint, GLsizei, const GLchar *const *, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
//      GLsizei *, GLenum *, GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetTransformFeedbackVarying
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions27GetTransformFeedbackVarying(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetTransformFeedbackVarying);
}

//  writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
//      GLsizei *, GLenum *, GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetTransformFeedbackVarying
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions27GetTransformFeedbackVarying(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetTransformFeedbackVarying = reinterpret_cast<void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLsizei *, GLenum *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLsizei, const void
//      *) QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20VertexAttribIPointer(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribIPointer);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLsizei, const
//      void *) QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIPointer
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20VertexAttribIPointer(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttribIPointer = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLsizei, const void *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18GetVertexAttribIiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribIiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18GetVertexAttribIiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetVertexAttribIiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GetVertexAttribIuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribIuiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetVertexAttribIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19GetVertexAttribIuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetVertexAttribIuiv = reinterpret_cast<void (*)(GLuint, GLenum, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4i
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15VertexAttribI4i(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4i);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4i
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions15VertexAttribI4i(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttribI4i = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16VertexAttribI4ui(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4ui);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4ui
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16VertexAttribI4ui(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttribI4ui = reinterpret_cast<void (*)(GLuint, GLuint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16VertexAttribI4iv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4iv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4iv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16VertexAttribI4iv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttribI4iv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17VertexAttribI4uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4uiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribI4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17VertexAttribI4uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttribI4uiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetUniformuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetUniformuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformuiv);
}

//  writes the data member void (*)(GLuint, GLint, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetUniformuiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13GetUniformuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetUniformuiv = reinterpret_cast<void (*)(GLuint, GLint, GLuint *)>(value);
}

//  reads the data member GLint (*)(GLuint, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetFragDataLocation
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GetFragDataLocation(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetFragDataLocation);
}

//  writes the data member GLint (*)(GLuint, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetFragDataLocation
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19GetFragDataLocation(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetFragDataLocation = reinterpret_cast<GLint (*)(GLuint, const GLchar *)>(value);
}

//  reads the data member void (*)(GLint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform1ui
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10Uniform1ui(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1ui);
}

//  writes the data member void (*)(GLint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform1ui
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10Uniform1ui(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform1ui = reinterpret_cast<void (*)(GLint, GLuint)>(value);
}

//  reads the data member void (*)(GLint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10Uniform2ui(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2ui);
}

//  writes the data member void (*)(GLint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform2ui
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10Uniform2ui(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform2ui = reinterpret_cast<void (*)(GLint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLint, GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10Uniform3ui(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3ui);
}

//  writes the data member void (*)(GLint, GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform3ui
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10Uniform3ui(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform3ui = reinterpret_cast<void (*)(GLint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLint, GLuint, GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10Uniform4ui(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4ui);
}

//  writes the data member void (*)(GLint, GLuint, GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform4ui
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10Uniform4ui(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform4ui = reinterpret_cast<void (*)(GLint, GLuint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform1uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11Uniform1uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1uiv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform1uiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11Uniform1uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform1uiv = reinterpret_cast<void (*)(GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11Uniform2uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2uiv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11Uniform2uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform2uiv = reinterpret_cast<void (*)(GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11Uniform3uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3uiv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11Uniform3uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform3uiv = reinterpret_cast<void (*)(GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11Uniform4uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4uiv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::Uniform4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11Uniform4uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform4uiv = reinterpret_cast<void (*)(GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13ClearBufferiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ClearBufferiv);
}

//  writes the data member void (*)(GLenum, GLint, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13ClearBufferiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ClearBufferiv = reinterpret_cast<void (*)(GLenum, GLint, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14ClearBufferuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ClearBufferuiv);
}

//  writes the data member void (*)(GLenum, GLint, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferuiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions14ClearBufferuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ClearBufferuiv = reinterpret_cast<void (*)(GLenum, GLint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13ClearBufferfv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ClearBufferfv);
}

//  writes the data member void (*)(GLenum, GLint, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13ClearBufferfv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ClearBufferfv = reinterpret_cast<void (*)(GLenum, GLint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLfloat, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfi
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13ClearBufferfi(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ClearBufferfi);
}

//  writes the data member void (*)(GLenum, GLint, GLfloat, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::ClearBufferfi
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13ClearBufferfi(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ClearBufferfi = reinterpret_cast<void (*)(GLenum, GLint, GLfloat, GLint)>(value);
}

//  reads the data member const GLubyte *(*)(GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::GetStringi
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10GetStringi(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetStringi);
}

//  reads the data member void (*)(GLenum, GLenum, GLintptr, GLintptr,
//      GLsizeiptr)
//      QOpenGLExtraFunctionsPrivate::Functions::CopyBufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17CopyBufferSubData(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CopyBufferSubData);
}

//  writes the data member void (*)(GLenum, GLenum, GLintptr, GLintptr,
//      GLsizeiptr)
//      QOpenGLExtraFunctionsPrivate::Functions::CopyBufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17CopyBufferSubData(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->CopyBufferSubData = reinterpret_cast<void (*)(GLenum, GLenum, GLintptr, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLchar *const *,
//      GLuint *) QOpenGLExtraFunctionsPrivate::Functions::GetUniformIndices
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17GetUniformIndices(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformIndices);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLchar *const *,
//      GLuint *) QOpenGLExtraFunctionsPrivate::Functions::GetUniformIndices
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17GetUniformIndices(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetUniformIndices = reinterpret_cast<void (*)(GLuint, GLsizei, const GLchar *const *, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLuint *, GLenum,
//      GLint *) QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformsiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GetActiveUniformsiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveUniformsiv);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLuint *, GLenum,
//      GLint *) QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformsiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19GetActiveUniformsiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetActiveUniformsiv = reinterpret_cast<void (*)(GLuint, GLsizei, const GLuint *, GLenum, GLint *)>(value);
}

//  reads the data member GLuint (*)(GLuint, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetUniformBlockIndex
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20GetUniformBlockIndex(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformBlockIndex);
}

//  writes the data member GLuint (*)(GLuint, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetUniformBlockIndex
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20GetUniformBlockIndex(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetUniformBlockIndex = reinterpret_cast<GLuint (*)(GLuint, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformBlockiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23GetActiveUniformBlockiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveUniformBlockiv);
}

//  writes the data member void (*)(GLuint, GLuint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformBlockiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23GetActiveUniformBlockiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetActiveUniformBlockiv = reinterpret_cast<void (*)(GLuint, GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLchar
//      *) QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformBlockName
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25GetActiveUniformBlockName(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveUniformBlockName);
}

//  writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
//      GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetActiveUniformBlockName
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions25GetActiveUniformBlockName(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetActiveUniformBlockName = reinterpret_cast<void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::UniformBlockBinding
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19UniformBlockBinding(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UniformBlockBinding);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::UniformBlockBinding
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19UniformBlockBinding(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->UniformBlockBinding = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLsizei, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysInstanced
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19DrawArraysInstanced(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DrawArraysInstanced);
}

//  writes the data member void (*)(GLenum, GLint, GLsizei, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysInstanced
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19DrawArraysInstanced(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DrawArraysInstanced = reinterpret_cast<void (*)(GLenum, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, const void *,
//      GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsInstanced
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21DrawElementsInstanced(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElementsInstanced);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, const void *,
//      GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsInstanced
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions21DrawElementsInstanced(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DrawElementsInstanced = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, const void *, GLsizei)>(value);
}

//  reads the data member GLsync (*)(GLenum, GLbitfield)
//      QOpenGLExtraFunctionsPrivate::Functions::FenceSync
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions9FenceSync(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->FenceSync);
}

//  writes the data member GLsync (*)(GLenum, GLbitfield)
//      QOpenGLExtraFunctionsPrivate::Functions::FenceSync
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions9FenceSync(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->FenceSync = reinterpret_cast<GLsync (*)(GLenum, GLbitfield)>(value);
}

//  reads the data member GLboolean (*)(GLsync)
//      QOpenGLExtraFunctionsPrivate::Functions::IsSync
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions6IsSync(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsSync);
}

//  writes the data member GLboolean (*)(GLsync)
//      QOpenGLExtraFunctionsPrivate::Functions::IsSync
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions6IsSync(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->IsSync = reinterpret_cast<GLboolean (*)(GLsync)>(value);
}

//  reads the data member void (*)(GLsync)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteSync
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10DeleteSync(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteSync);
}

//  writes the data member void (*)(GLsync)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteSync
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10DeleteSync(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteSync = reinterpret_cast<void (*)(GLsync)>(value);
}

//  reads the data member GLenum (*)(GLsync, GLbitfield, GLuint64)
//      QOpenGLExtraFunctionsPrivate::Functions::ClientWaitSync
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14ClientWaitSync(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ClientWaitSync);
}

//  writes the data member GLenum (*)(GLsync, GLbitfield, GLuint64)
//      QOpenGLExtraFunctionsPrivate::Functions::ClientWaitSync
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions14ClientWaitSync(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ClientWaitSync = reinterpret_cast<GLenum (*)(GLsync, GLbitfield, GLuint64)>(value);
}

//  reads the data member void (*)(GLsync, GLbitfield, GLuint64)
//      QOpenGLExtraFunctionsPrivate::Functions::WaitSync
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions8WaitSync(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->WaitSync);
}

//  writes the data member void (*)(GLsync, GLbitfield, GLuint64)
//      QOpenGLExtraFunctionsPrivate::Functions::WaitSync
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions8WaitSync(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->WaitSync = reinterpret_cast<void (*)(GLsync, GLbitfield, GLuint64)>(value);
}

//  reads the data member void (*)(GLenum, GLint64 *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64v
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetInteger64v(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetInteger64v);
}

//  writes the data member void (*)(GLenum, GLint64 *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64v
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13GetInteger64v(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetInteger64v = reinterpret_cast<void (*)(GLenum, GLint64 *)>(value);
}

//  reads the data member void (*)(GLsync, GLenum, GLsizei, GLsizei *, GLint
//      *) QOpenGLExtraFunctionsPrivate::Functions::GetSynciv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions9GetSynciv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetSynciv);
}

//  writes the data member void (*)(GLsync, GLenum, GLsizei, GLsizei *, GLint
//      *) QOpenGLExtraFunctionsPrivate::Functions::GetSynciv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions9GetSynciv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetSynciv = reinterpret_cast<void (*)(GLsync, GLenum, GLsizei, GLsizei *, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLint64 *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64i_v
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15GetInteger64i_v(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetInteger64i_v);
}

//  writes the data member void (*)(GLenum, GLuint, GLint64 *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetInteger64i_v
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions15GetInteger64i_v(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetInteger64i_v = reinterpret_cast<void (*)(GLenum, GLuint, GLint64 *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint64 *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetBufferParameteri64v
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetBufferParameteri64v(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetBufferParameteri64v);
}

//  writes the data member void (*)(GLenum, GLenum, GLint64 *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetBufferParameteri64v
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22GetBufferParameteri64v(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetBufferParameteri64v = reinterpret_cast<void (*)(GLenum, GLenum, GLint64 *)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GenSamplers
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11GenSamplers(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GenSamplers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GenSamplers
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11GenSamplers(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GenSamplers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteSamplers
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14DeleteSamplers(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteSamplers);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteSamplers
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions14DeleteSamplers(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteSamplers = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsSampler
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions9IsSampler(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsSampler);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsSampler
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions9IsSampler(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->IsSampler = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BindSampler
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11BindSampler(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindSampler);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BindSampler
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11BindSampler(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BindSampler = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17SamplerParameteri(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameteri);
}

//  writes the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17SamplerParameteri(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->SamplerParameteri = reinterpret_cast<void (*)(GLuint, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18SamplerParameteriv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameteriv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18SamplerParameteriv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->SamplerParameteriv = reinterpret_cast<void (*)(GLuint, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterf
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17SamplerParameterf(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameterf);
}

//  writes the data member void (*)(GLuint, GLenum, GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterf
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17SamplerParameterf(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->SamplerParameterf = reinterpret_cast<void (*)(GLuint, GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18SamplerParameterfv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameterfv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18SamplerParameterfv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->SamplerParameterfv = reinterpret_cast<void (*)(GLuint, GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21GetSamplerParameteriv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetSamplerParameteriv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions21GetSamplerParameteriv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetSamplerParameteriv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21GetSamplerParameterfv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetSamplerParameterfv);
}

//  writes the data member void (*)(GLuint, GLenum, GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions21GetSamplerParameterfv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetSamplerParameterfv = reinterpret_cast<void (*)(GLuint, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribDivisor
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19VertexAttribDivisor(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribDivisor);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribDivisor
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19VertexAttribDivisor(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttribDivisor = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BindTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21BindTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindTransformFeedback);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BindTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions21BindTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BindTransformFeedback = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteTransformFeedbacks
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions24DeleteTransformFeedbacks(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteTransformFeedbacks);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteTransformFeedbacks
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions24DeleteTransformFeedbacks(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteTransformFeedbacks = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GenTransformFeedbacks
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21GenTransformFeedbacks(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GenTransformFeedbacks);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GenTransformFeedbacks
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions21GenTransformFeedbacks(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GenTransformFeedbacks = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19IsTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsTransformFeedback);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19IsTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->IsTransformFeedback = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::PauseTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22PauseTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->PauseTransformFeedback);
}

//  writes the data member void (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::PauseTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22PauseTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->PauseTransformFeedback = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::ResumeTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23ResumeTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ResumeTransformFeedback);
}

//  writes the data member void (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::ResumeTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23ResumeTransformFeedback(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ResumeTransformFeedback = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLenum *, void
//      *) QOpenGLExtraFunctionsPrivate::Functions::GetProgramBinary
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16GetProgramBinary(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramBinary);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, GLenum *,
//      void *) QOpenGLExtraFunctionsPrivate::Functions::GetProgramBinary
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16GetProgramBinary(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetProgramBinary = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, GLenum *, void *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const void *, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramBinary
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13ProgramBinary(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramBinary);
}

//  writes the data member void (*)(GLuint, GLenum, const void *, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramBinary
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13ProgramBinary(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramBinary = reinterpret_cast<void (*)(GLuint, GLenum, const void *, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramParameteri(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramParameteri);
}

//  writes the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramParameteri(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramParameteri = reinterpret_cast<void (*)(GLuint, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLenum *)
//      QOpenGLExtraFunctionsPrivate::Functions::InvalidateFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21InvalidateFramebuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->InvalidateFramebuffer);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLenum *)
//      QOpenGLExtraFunctionsPrivate::Functions::InvalidateFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions21InvalidateFramebuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->InvalidateFramebuffer = reinterpret_cast<void (*)(GLenum, GLsizei, const GLenum *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLenum *, GLint,
//      GLint, GLsizei, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::InvalidateSubFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions24InvalidateSubFramebuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->InvalidateSubFramebuffer);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLenum *, GLint,
//      GLint, GLsizei, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::InvalidateSubFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions24InvalidateSubFramebuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->InvalidateSubFramebuffer = reinterpret_cast<void (*)(GLenum, GLsizei, const GLenum *, GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::TexStorage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions12TexStorage2D(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexStorage2D);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::TexStorage2D
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions12TexStorage2D(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->TexStorage2D = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei,
//      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::TexStorage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions12TexStorage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexStorage3D);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::TexStorage3D
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions12TexStorage3D(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->TexStorage3D = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetInternalformativ
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GetInternalformativ(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetInternalformativ);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetInternalformativ
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19GetInternalformativ(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetInternalformativ = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLsizei, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::DispatchCompute
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15DispatchCompute(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DispatchCompute);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::DispatchCompute
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions15DispatchCompute(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DispatchCompute = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLintptr)
//      QOpenGLExtraFunctionsPrivate::Functions::DispatchComputeIndirect
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23DispatchComputeIndirect(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DispatchComputeIndirect);
}

//  writes the data member void (*)(GLintptr)
//      QOpenGLExtraFunctionsPrivate::Functions::DispatchComputeIndirect
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23DispatchComputeIndirect(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DispatchComputeIndirect = reinterpret_cast<void (*)(GLintptr)>(value);
}

//  reads the data member void (*)(GLenum, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysIndirect
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18DrawArraysIndirect(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DrawArraysIndirect);
}

//  writes the data member void (*)(GLenum, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawArraysIndirect
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18DrawArraysIndirect(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DrawArraysIndirect = reinterpret_cast<void (*)(GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsIndirect
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20DrawElementsIndirect(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElementsIndirect);
}

//  writes the data member void (*)(GLenum, GLenum, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsIndirect
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20DrawElementsIndirect(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DrawElementsIndirect = reinterpret_cast<void (*)(GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::FramebufferParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21FramebufferParameteri(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferParameteri);
}

//  writes the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::FramebufferParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions21FramebufferParameteri(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->FramebufferParameteri = reinterpret_cast<void (*)(GLenum, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetFramebufferParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25GetFramebufferParameteriv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetFramebufferParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetFramebufferParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions25GetFramebufferParameteriv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetFramebufferParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramInterfaceiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21GetProgramInterfaceiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramInterfaceiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramInterfaceiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions21GetProgramInterfaceiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetProgramInterfaceiv = reinterpret_cast<void (*)(GLuint, GLenum, GLenum, GLint *)>(value);
}

//  reads the data member GLuint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceIndex
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23GetProgramResourceIndex(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramResourceIndex);
}

//  writes the data member GLuint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceIndex
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23GetProgramResourceIndex(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetProgramResourceIndex = reinterpret_cast<GLuint (*)(GLuint, GLenum, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei
//      *, GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceName
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetProgramResourceName(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramResourceName);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei
//      *, GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceName
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22GetProgramResourceName(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetProgramResourceName = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei, const
//      GLenum *, GLsizei, GLsizei *, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20GetProgramResourceiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramResourceiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei, const
//      GLenum *, GLsizei, GLsizei *, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20GetProgramResourceiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetProgramResourceiv = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLsizei, const GLenum *, GLsizei, GLsizei *, GLint *)>(value);
}

//  reads the data member GLint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceLocation
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions26GetProgramResourceLocation(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramResourceLocation);
}

//  writes the data member GLint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramResourceLocation
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions26GetProgramResourceLocation(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetProgramResourceLocation = reinterpret_cast<GLint (*)(GLuint, GLenum, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLbitfield, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::UseProgramStages
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16UseProgramStages(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UseProgramStages);
}

//  writes the data member void (*)(GLuint, GLbitfield, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::UseProgramStages
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16UseProgramStages(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->UseProgramStages = reinterpret_cast<void (*)(GLuint, GLbitfield, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::ActiveShaderProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19ActiveShaderProgram(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ActiveShaderProgram);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::ActiveShaderProgram
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19ActiveShaderProgram(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ActiveShaderProgram = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member GLuint (*)(GLenum, GLsizei, const GLchar *const *)
//      QOpenGLExtraFunctionsPrivate::Functions::CreateShaderProgramv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20CreateShaderProgramv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CreateShaderProgramv);
}

//  writes the data member GLuint (*)(GLenum, GLsizei, const GLchar *const *)
//      QOpenGLExtraFunctionsPrivate::Functions::CreateShaderProgramv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20CreateShaderProgramv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->CreateShaderProgramv = reinterpret_cast<GLuint (*)(GLenum, GLsizei, const GLchar *const *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BindProgramPipeline
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19BindProgramPipeline(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindProgramPipeline);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::BindProgramPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19BindProgramPipeline(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BindProgramPipeline = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteProgramPipelines
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22DeleteProgramPipelines(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteProgramPipelines);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::DeleteProgramPipelines
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22DeleteProgramPipelines(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteProgramPipelines = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GenProgramPipelines
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GenProgramPipelines(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GenProgramPipelines);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GenProgramPipelines
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19GenProgramPipelines(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GenProgramPipelines = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsProgramPipeline
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17IsProgramPipeline(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsProgramPipeline);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsProgramPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17IsProgramPipeline(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->IsProgramPipeline = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramPipelineiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20GetProgramPipelineiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramPipelineiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramPipelineiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20GetProgramPipelineiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetProgramPipelineiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1i
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform1i(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1i);
}

//  writes the data member void (*)(GLuint, GLint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1i
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform1i(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform1i = reinterpret_cast<void (*)(GLuint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2i
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform2i(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2i);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2i
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform2i(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform2i = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3i
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform3i(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3i);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3i
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform3i(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform3i = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4i
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform4i(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4i);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLint) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4i
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform4i(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform4i = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1ui
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform1ui(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1ui);
}

//  writes the data member void (*)(GLuint, GLint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1ui
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform1ui(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform1ui = reinterpret_cast<void (*)(GLuint, GLint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform2ui(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2ui);
}

//  writes the data member void (*)(GLuint, GLint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2ui
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform2ui(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform2ui = reinterpret_cast<void (*)(GLuint, GLint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform3ui(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3ui);
}

//  writes the data member void (*)(GLuint, GLint, GLuint, GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3ui
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform3ui(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform3ui = reinterpret_cast<void (*)(GLuint, GLint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLuint, GLuint, GLuint,
//      GLuint) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform4ui(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4ui);
}

//  writes the data member void (*)(GLuint, GLint, GLuint, GLuint, GLuint,
//      GLuint) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4ui
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform4ui(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform4ui = reinterpret_cast<void (*)(GLuint, GLint, GLuint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1f
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform1f(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1f);
}

//  writes the data member void (*)(GLuint, GLint, GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1f
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform1f(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform1f = reinterpret_cast<void (*)(GLuint, GLint, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2f
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform2f(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2f);
}

//  writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2f
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform2f(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform2f = reinterpret_cast<void (*)(GLuint, GLint, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3f
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform3f(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3f);
}

//  writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3f
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform3f(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform3f = reinterpret_cast<void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat,
//      GLfloat) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4f
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform4f(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4f);
}

//  writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat,
//      GLfloat) QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4f
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16ProgramUniform4f(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform4f = reinterpret_cast<void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1iv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform1iv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1iv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1iv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform1iv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform1iv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2iv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform2iv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2iv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2iv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform2iv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform2iv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform3iv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3iv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3iv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform3iv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform3iv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform4iv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4iv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4iv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform4iv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform4iv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUniform1uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1uiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1uiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUniform1uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform1uiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUniform2uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2uiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUniform2uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform2uiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUniform3uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3uiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUniform3uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform3uiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUniform4uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4uiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18ProgramUniform4uiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform4uiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform1fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform1fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform1fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform1fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform2fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform2fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform3fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform3fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniform4fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17ProgramUniform4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniform4fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23ProgramUniformMatrix2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix2fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23ProgramUniformMatrix2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniformMatrix2fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23ProgramUniformMatrix3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix3fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23ProgramUniformMatrix3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniformMatrix3fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23ProgramUniformMatrix4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix4fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23ProgramUniformMatrix4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniformMatrix4fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2x3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix2x3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix2x3fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2x3fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix2x3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniformMatrix2x3fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3x2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix3x2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix3x2fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3x2fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix3x2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniformMatrix3x2fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2x4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix2x4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix2x4fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix2x4fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix2x4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniformMatrix2x4fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4x2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix4x2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix4x2fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4x2fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix4x2fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniformMatrix4x2fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3x4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix3x4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix3x4fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix3x4fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix3x4fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniformMatrix3x4fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4x3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix4x3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix4x3fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::ProgramUniformMatrix4x3fv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions25ProgramUniformMatrix4x3fv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ProgramUniformMatrix4x3fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::ValidateProgramPipeline
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23ValidateProgramPipeline(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ValidateProgramPipeline);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::ValidateProgramPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23ValidateProgramPipeline(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ValidateProgramPipeline = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramPipelineInfoLog
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions25GetProgramPipelineInfoLog(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramPipelineInfoLog);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetProgramPipelineInfoLog
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions25GetProgramPipelineInfoLog(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetProgramPipelineInfoLog = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLint, GLboolean, GLint,
//      GLenum, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BindImageTexture
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16BindImageTexture(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindImageTexture);
}

//  writes the data member void (*)(GLuint, GLuint, GLint, GLboolean, GLint,
//      GLenum, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BindImageTexture
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16BindImageTexture(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BindImageTexture = reinterpret_cast<void (*)(GLuint, GLuint, GLint, GLboolean, GLint, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLboolean *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetBooleani_v
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetBooleani_v(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetBooleani_v);
}

//  writes the data member void (*)(GLenum, GLuint, GLboolean *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetBooleani_v
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13GetBooleani_v(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetBooleani_v = reinterpret_cast<void (*)(GLenum, GLuint, GLboolean *)>(value);
}

//  reads the data member void (*)(GLbitfield)
//      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrier
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13MemoryBarrier(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->MemoryBarrier);
}

//  writes the data member void (*)(GLbitfield)
//      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrier
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13MemoryBarrier(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->MemoryBarrier = reinterpret_cast<void (*)(GLbitfield)>(value);
}

//  reads the data member void (*)(GLbitfield)
//      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrierByRegion
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions21MemoryBarrierByRegion(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->MemoryBarrierByRegion);
}

//  writes the data member void (*)(GLbitfield)
//      QOpenGLExtraFunctionsPrivate::Functions::MemoryBarrierByRegion
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions21MemoryBarrierByRegion(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->MemoryBarrierByRegion = reinterpret_cast<void (*)(GLbitfield)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei,
//      GLboolean)
//      QOpenGLExtraFunctionsPrivate::Functions::TexStorage2DMultisample
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23TexStorage2DMultisample(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexStorage2DMultisample);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei, GLboolean)
//      QOpenGLExtraFunctionsPrivate::Functions::TexStorage2DMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23TexStorage2DMultisample(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->TexStorage2DMultisample = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei, GLboolean)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetMultisamplefv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16GetMultisamplefv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetMultisamplefv);
}

//  writes the data member void (*)(GLenum, GLuint, GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetMultisamplefv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16GetMultisamplefv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetMultisamplefv = reinterpret_cast<void (*)(GLenum, GLuint, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLbitfield)
//      QOpenGLExtraFunctionsPrivate::Functions::SampleMaski
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11SampleMaski(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->SampleMaski);
}

//  writes the data member void (*)(GLuint, GLbitfield)
//      QOpenGLExtraFunctionsPrivate::Functions::SampleMaski
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11SampleMaski(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->SampleMaski = reinterpret_cast<void (*)(GLuint, GLbitfield)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetTexLevelParameteriv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexLevelParameteriv);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22GetTexLevelParameteriv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetTexLevelParameteriv = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetTexLevelParameterfv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexLevelParameterfv);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetTexLevelParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22GetTexLevelParameterfv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetTexLevelParameterfv = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLintptr, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::BindVertexBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16BindVertexBuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindVertexBuffer);
}

//  writes the data member void (*)(GLuint, GLuint, GLintptr, GLsizei)
//      QOpenGLExtraFunctionsPrivate::Functions::BindVertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16BindVertexBuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BindVertexBuffer = reinterpret_cast<void (*)(GLuint, GLuint, GLintptr, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLboolean, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribFormat
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18VertexAttribFormat(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribFormat);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLboolean, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribFormat
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18VertexAttribFormat(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttribFormat = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLboolean, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIFormat
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19VertexAttribIFormat(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribIFormat);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribIFormat
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19VertexAttribIFormat(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttribIFormat = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribBinding
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19VertexAttribBinding(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribBinding);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexAttribBinding
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19VertexAttribBinding(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttribBinding = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexBindingDivisor
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20VertexBindingDivisor(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexBindingDivisor);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::VertexBindingDivisor
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20VertexBindingDivisor(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexBindingDivisor = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::BlendBarrier
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions12BlendBarrier(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BlendBarrier);
}

//  writes the data member void (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::BlendBarrier
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions12BlendBarrier(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BlendBarrier = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationSeparatei
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22BlendEquationSeparatei(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BlendEquationSeparatei);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationSeparatei
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22BlendEquationSeparatei(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BlendEquationSeparatei = reinterpret_cast<void (*)(GLuint, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationi
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14BlendEquationi(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BlendEquationi);
}

//  writes the data member void (*)(GLuint, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BlendEquationi
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions14BlendEquationi(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BlendEquationi = reinterpret_cast<void (*)(GLuint, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum, GLenum, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BlendFuncSeparatei
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18BlendFuncSeparatei(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BlendFuncSeparatei);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum, GLenum, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BlendFuncSeparatei
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18BlendFuncSeparatei(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BlendFuncSeparatei = reinterpret_cast<void (*)(GLuint, GLenum, GLenum, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BlendFunci
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10BlendFunci(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BlendFunci);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum)
//      QOpenGLExtraFunctionsPrivate::Functions::BlendFunci
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10BlendFunci(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->BlendFunci = reinterpret_cast<void (*)(GLuint, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLboolean, GLboolean, GLboolean,
//      GLboolean) QOpenGLExtraFunctionsPrivate::Functions::ColorMaski
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10ColorMaski(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ColorMaski);
}

//  writes the data member void (*)(GLuint, GLboolean, GLboolean, GLboolean,
//      GLboolean) QOpenGLExtraFunctionsPrivate::Functions::ColorMaski
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10ColorMaski(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ColorMaski = reinterpret_cast<void (*)(GLuint, GLboolean, GLboolean, GLboolean, GLboolean)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint, GLint, GLint,
//      GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei,
//      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::CopyImageSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16CopyImageSubData(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CopyImageSubData);
}

//  writes the data member void (*)(GLuint, GLenum, GLint, GLint, GLint,
//      GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei,
//      GLsizei) QOpenGLExtraFunctionsPrivate::Functions::CopyImageSubData
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16CopyImageSubData(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->CopyImageSubData = reinterpret_cast<void (*)(GLuint, GLenum, GLint, GLint, GLint, GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLDEBUGPROC, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageCallback
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20DebugMessageCallback(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DebugMessageCallback);
}

//  writes the data member void (*)(GLDEBUGPROC, const void *)
//      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageCallback
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20DebugMessageCallback(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DebugMessageCallback = reinterpret_cast<void (*)(GLDEBUGPROC, const void *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei, const
//      GLuint *, GLboolean)
//      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageControl
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19DebugMessageControl(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DebugMessageControl);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei, const
//      GLuint *, GLboolean)
//      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageControl
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19DebugMessageControl(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DebugMessageControl = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLsizei, const GLuint *, GLboolean)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint, GLenum, GLsizei,
//      const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageInsert
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18DebugMessageInsert(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DebugMessageInsert);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint, GLenum, GLsizei,
//      const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::DebugMessageInsert
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18DebugMessageInsert(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DebugMessageInsert = reinterpret_cast<void (*)(GLenum, GLenum, GLuint, GLenum, GLsizei, const GLchar *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Disablei
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions8Disablei(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Disablei);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Disablei
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions8Disablei(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->Disablei = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, const void *,
//      GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsBaseVertex
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22DrawElementsBaseVertex(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElementsBaseVertex);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, const void *,
//      GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawElementsBaseVertex
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22DrawElementsBaseVertex(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DrawElementsBaseVertex = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, const void *, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, const void *,
//      GLsizei, GLint) QOpenGLExtraFunctionsPrivate::Functions::DrawElements
//      InstancedBaseVertex
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions31DrawElementsInstancedBaseVertex(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElementsInstancedBaseVertex);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, const void *,
//      GLsizei, GLint) QOpenGLExtraFunctionsPrivate::Functions::DrawElements
//      InstancedBaseVertex
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions31DrawElementsInstancedBaseVertex(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DrawElementsInstancedBaseVertex = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, const void *, GLsizei, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum,
//      const void *, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawRangeElementsBaseVertex
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions27DrawRangeElementsBaseVertex(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DrawRangeElementsBaseVertex);
}

//  writes the data member void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum,
//      const void *, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::DrawRangeElementsBaseVertex
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions27DrawRangeElementsBaseVertex(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->DrawRangeElementsBaseVertex = reinterpret_cast<void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum, const void *, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Enablei
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions7Enablei(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Enablei);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::Enablei
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions7Enablei(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->Enablei = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTexture
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18FramebufferTexture(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferTexture);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::FramebufferTexture
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18FramebufferTexture(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->FramebufferTexture = reinterpret_cast<void (*)(GLenum, GLenum, GLuint, GLint)>(value);
}

//  reads the data member GLuint (*)(GLuint, GLsizei, GLenum *, GLenum *,
//      GLuint *, GLenum *, GLsizei *, GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetDebugMessageLog
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18GetDebugMessageLog(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetDebugMessageLog);
}

//  writes the data member GLuint (*)(GLuint, GLsizei, GLenum *, GLenum *,
//      GLuint *, GLenum *, GLsizei *, GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetDebugMessageLog
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18GetDebugMessageLog(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetDebugMessageLog = reinterpret_cast<GLuint (*)(GLuint, GLsizei, GLenum *, GLenum *, GLuint *, GLenum *, GLsizei *, GLchar *)>(value);
}

//  reads the data member GLenum (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::GetGraphicsResetStatus
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetGraphicsResetStatus(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetGraphicsResetStatus);
}

//  writes the data member GLenum (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::GetGraphicsResetStatus
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22GetGraphicsResetStatus(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetGraphicsResetStatus = reinterpret_cast<GLenum (*)()>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLsizei, GLsizei *, GLchar
//      *) QOpenGLExtraFunctionsPrivate::Functions::GetObjectLabel
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14GetObjectLabel(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetObjectLabel);
}

//  writes the data member void (*)(GLenum, GLuint, GLsizei, GLsizei *,
//      GLchar *) QOpenGLExtraFunctionsPrivate::Functions::GetObjectLabel
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions14GetObjectLabel(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetObjectLabel = reinterpret_cast<void (*)(GLenum, GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(const void *, GLsizei, GLsizei *, GLchar
//      *) QOpenGLExtraFunctionsPrivate::Functions::GetObjectPtrLabel
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions17GetObjectPtrLabel(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetObjectPtrLabel);
}

//  writes the data member void (*)(const void *, GLsizei, GLsizei *, GLchar
//      *) QOpenGLExtraFunctionsPrivate::Functions::GetObjectPtrLabel
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions17GetObjectPtrLabel(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetObjectPtrLabel = reinterpret_cast<void (*)(const void *, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLenum, void **)
//      QOpenGLExtraFunctionsPrivate::Functions::GetPointerv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11GetPointerv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetPointerv);
}

//  writes the data member void (*)(GLenum, void **)
//      QOpenGLExtraFunctionsPrivate::Functions::GetPointerv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11GetPointerv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetPointerv = reinterpret_cast<void (*)(GLenum, void **)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions22GetSamplerParameterIiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetSamplerParameterIiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions22GetSamplerParameterIiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetSamplerParameterIiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23GetSamplerParameterIuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetSamplerParameterIuiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetSamplerParameterIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23GetSamplerParameterIuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetSamplerParameterIuiv = reinterpret_cast<void (*)(GLuint, GLenum, GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions18GetTexParameterIiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexParameterIiv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions18GetTexParameterIiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetTexParameterIiv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19GetTexParameterIuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexParameterIuiv);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetTexParameterIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19GetTexParameterIuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetTexParameterIuiv = reinterpret_cast<void (*)(GLenum, GLenum, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformfv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetnUniformfv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetnUniformfv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLfloat *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformfv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13GetnUniformfv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetnUniformfv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13GetnUniformiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetnUniformiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13GetnUniformiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetnUniformiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14GetnUniformuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetnUniformuiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::GetnUniformuiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions14GetnUniformuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->GetnUniformuiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLuint *)>(value);
}

//  reads the data member GLboolean (*)(GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsEnabledi
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions10IsEnabledi(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsEnabledi);
}

//  writes the data member GLboolean (*)(GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::IsEnabledi
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions10IsEnabledi(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->IsEnabledi = reinterpret_cast<GLboolean (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::MinSampleShading
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16MinSampleShading(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->MinSampleShading);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::MinSampleShading
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16MinSampleShading(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->MinSampleShading = reinterpret_cast<void (*)(GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::ObjectLabel
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11ObjectLabel(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ObjectLabel);
}

//  writes the data member void (*)(GLenum, GLuint, GLsizei, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::ObjectLabel
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11ObjectLabel(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ObjectLabel = reinterpret_cast<void (*)(GLenum, GLuint, GLsizei, const GLchar *)>(value);
}

//  reads the data member void (*)(const void *, GLsizei, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::ObjectPtrLabel
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14ObjectPtrLabel(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ObjectPtrLabel);
}

//  writes the data member void (*)(const void *, GLsizei, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::ObjectPtrLabel
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions14ObjectPtrLabel(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ObjectPtrLabel = reinterpret_cast<void (*)(const void *, GLsizei, const GLchar *)>(value);
}

//  reads the data member void (*)(GLenum, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::PatchParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15PatchParameteri(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->PatchParameteri);
}

//  writes the data member void (*)(GLenum, GLint)
//      QOpenGLExtraFunctionsPrivate::Functions::PatchParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions15PatchParameteri(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->PatchParameteri = reinterpret_cast<void (*)(GLenum, GLint)>(value);
}

//  reads the data member void (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::PopDebugGroup
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions13PopDebugGroup(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->PopDebugGroup);
}

//  writes the data member void (*)()
//      QOpenGLExtraFunctionsPrivate::Functions::PopDebugGroup
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions13PopDebugGroup(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->PopDebugGroup = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat,
//      GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::PrimitiveBoundingBox
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20PrimitiveBoundingBox(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->PrimitiveBoundingBox);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat,
//      GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLExtraFunctionsPrivate::Functions::PrimitiveBoundingBox
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20PrimitiveBoundingBox(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->PrimitiveBoundingBox = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat, GLfloat, GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::PushDebugGroup
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14PushDebugGroup(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->PushDebugGroup);
}

//  writes the data member void (*)(GLenum, GLuint, GLsizei, const GLchar *)
//      QOpenGLExtraFunctionsPrivate::Functions::PushDebugGroup
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions14PushDebugGroup(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->PushDebugGroup = reinterpret_cast<void (*)(GLenum, GLuint, GLsizei, const GLchar *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei, GLenum,
//      GLenum, GLsizei, void *)
//      QOpenGLExtraFunctionsPrivate::Functions::ReadnPixels
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions11ReadnPixels(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ReadnPixels);
}

//  writes the data member void (*)(GLint, GLint, GLsizei, GLsizei, GLenum,
//      GLenum, GLsizei, void *)
//      QOpenGLExtraFunctionsPrivate::Functions::ReadnPixels
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions11ReadnPixels(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->ReadnPixels = reinterpret_cast<void (*)(GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, GLsizei, void *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions19SamplerParameterIiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameterIiv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions19SamplerParameterIiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->SamplerParameterIiv = reinterpret_cast<void (*)(GLuint, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions20SamplerParameterIuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameterIuiv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::SamplerParameterIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions20SamplerParameterIuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->SamplerParameterIuiv = reinterpret_cast<void (*)(GLuint, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::TexBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions9TexBuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexBuffer);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLExtraFunctionsPrivate::Functions::TexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions9TexBuffer(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->TexBuffer = reinterpret_cast<void (*)(GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
//      GLsizeiptr) QOpenGLExtraFunctionsPrivate::Functions::TexBufferRange
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions14TexBufferRange(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexBufferRange);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
//      GLsizeiptr) QOpenGLExtraFunctionsPrivate::Functions::TexBufferRange
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions14TexBufferRange(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->TexBufferRange = reinterpret_cast<void (*)(GLenum, GLenum, GLuint, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions15TexParameterIiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameterIiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions15TexParameterIiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->TexParameterIiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions16TexParameterIuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameterIuiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLExtraFunctionsPrivate::Functions::TexParameterIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions16TexParameterIuiv(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->TexParameterIuiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei,
//      GLsizei, GLboolean)
//      QOpenGLExtraFunctionsPrivate::Functions::TexStorage3DMultisample
extern "C" Q_DECL_EXPORT
void *ritual_get_28QOpenGLExtraFunctionsPrivate9Functions23TexStorage3DMultisample(
    QOpenGLExtraFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexStorage3DMultisample);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei, GLsizei, GLboolean)
//      QOpenGLExtraFunctionsPrivate::Functions::TexStorage3DMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_28QOpenGLExtraFunctionsPrivate9Functions23TexStorage3DMultisample(
    QOpenGLExtraFunctionsPrivate::Functions *self,
    void *value) {
  self->TexStorage3DMultisample = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei, GLsizei, GLboolean)>(value);
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)

//  the QMetaType of QOpenGLExtraFunctionsPrivate::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLExtraFunctionsPrivate_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLExtraFunctionsPrivate::Functions>());
}

#endif  // !defined(QT_NO_OPENGL)
