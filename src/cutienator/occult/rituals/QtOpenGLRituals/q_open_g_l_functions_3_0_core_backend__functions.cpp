//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_3_0_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_3_0_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_3_0_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_0_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_3_0_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_3_0_CoreBackend::Functions();
}

//  QOpenGLFunctions_3_0_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_3_0_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_0_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_3_0_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_3_0_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_3_0_CoreBackend::Functions(*other);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::IsVertexArray
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13IsVertexArray(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsVertexArray);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::IsVertexArray
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions13IsVertexArray(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->IsVertexArray = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GenVertexArrays
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15GenVertexArrays(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenVertexArrays);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GenVertexArrays
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions15GenVertexArrays(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GenVertexArrays = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteVertexArrays
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions18DeleteVertexArrays(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteVertexArrays);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteVertexArrays
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions18DeleteVertexArrays(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->DeleteVertexArrays = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindVertexArray
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15BindVertexArray(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindVertexArray);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindVertexArray
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions15BindVertexArray(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->BindVertexArray = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLintptr, GLsizeiptr)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FlushMappedBufferRange
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions22FlushMappedBufferRange(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FlushMappedBufferRange);
}

//  writes the data member void (*)(GLenum, GLintptr, GLsizeiptr)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FlushMappedBufferRange
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions22FlushMappedBufferRange(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->FlushMappedBufferRange = reinterpret_cast<void (*)(GLenum, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member GLvoid *(*)(GLenum, GLintptr, GLsizeiptr,
//      GLbitfield)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::MapBufferRange
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions14MapBufferRange(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MapBufferRange);
}

//  writes the data member GLvoid *(*)(GLenum, GLintptr, GLsizeiptr,
//      GLbitfield)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::MapBufferRange
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions14MapBufferRange(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->MapBufferRange = reinterpret_cast<GLvoid *(*)(GLenum, GLintptr, GLsizeiptr, GLbitfield)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint, GLint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTextureLayer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions23FramebufferTextureLayer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferTextureLayer);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint, GLint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTextureLayer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions23FramebufferTextureLayer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->FramebufferTextureLayer = reinterpret_cast<void (*)(GLenum, GLenum, GLuint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::RenderbufferStorageMulti
//      sample
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions30RenderbufferStorageMultisample(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RenderbufferStorageMultisample);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei) QOpenGLFunctions_3_0_CoreBackend::Functions::RenderbufferSto
//      rageMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions30RenderbufferStorageMultisample(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->RenderbufferStorageMultisample = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint, GLint, GLint, GLint,
//      GLint, GLint, GLbitfield, GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BlitFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15BlitFramebuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BlitFramebuffer);
}

//  writes the data member void (*)(GLint, GLint, GLint, GLint, GLint, GLint,
//      GLint, GLint, GLbitfield, GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BlitFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions15BlitFramebuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->BlitFramebuffer = reinterpret_cast<void (*)(GLint, GLint, GLint, GLint, GLint, GLint, GLint, GLint, GLbitfield, GLenum)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GenerateMipmap
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions14GenerateMipmap(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenerateMipmap);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GenerateMipmap
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions14GenerateMipmap(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GenerateMipmap = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLint *) QOpenGLFu
//      nctions_3_0_CoreBackend::Functions::GetFramebufferAttachmentParameter
//      iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions35GetFramebufferAttachmentParameteriv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetFramebufferAttachmentParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLint *) QOpenGLF
//      unctions_3_0_CoreBackend::Functions::GetFramebufferAttachmentParamete
//      riv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions35GetFramebufferAttachmentParameteriv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GetFramebufferAttachmentParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferRenderbuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions23FramebufferRenderbuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferRenderbuffer);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferRenderbuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions23FramebufferRenderbuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->FramebufferRenderbuffer = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint,
//      GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture3D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20FramebufferTexture3D(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferTexture3D);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint,
//      GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture3D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions20FramebufferTexture3D(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->FramebufferTexture3D = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLuint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20FramebufferTexture2D(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferTexture2D);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions20FramebufferTexture2D(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->FramebufferTexture2D = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLuint, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20FramebufferTexture1D(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferTexture1D);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::FramebufferTexture1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions20FramebufferTexture1D(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->FramebufferTexture1D = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLuint, GLint)>(value);
}

//  reads the data member GLenum (*)(GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::CheckFramebufferStatus
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions22CheckFramebufferStatus(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CheckFramebufferStatus);
}

//  writes the data member GLenum (*)(GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::CheckFramebufferStatus
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions22CheckFramebufferStatus(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->CheckFramebufferStatus = reinterpret_cast<GLenum (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GenFramebuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15GenFramebuffers(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenFramebuffers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GenFramebuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions15GenFramebuffers(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GenFramebuffers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteFramebuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions18DeleteFramebuffers(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteFramebuffers);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteFramebuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions18DeleteFramebuffers(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->DeleteFramebuffers = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15BindFramebuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindFramebuffer);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions15BindFramebuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->BindFramebuffer = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::IsFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13IsFramebuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsFramebuffer);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::IsFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions13IsFramebuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->IsFramebuffer = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetRenderbufferParameter
//      iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions26GetRenderbufferParameteriv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetRenderbufferParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetRenderbufferParameter
//      iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions26GetRenderbufferParameteriv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GetRenderbufferParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLsizei, GLsizei)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::RenderbufferStorage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions19RenderbufferStorage(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RenderbufferStorage);
}

//  writes the data member void (*)(GLenum, GLenum, GLsizei, GLsizei)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::RenderbufferStorage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions19RenderbufferStorage(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->RenderbufferStorage = reinterpret_cast<void (*)(GLenum, GLenum, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GenRenderbuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16GenRenderbuffers(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenRenderbuffers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GenRenderbuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16GenRenderbuffers(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GenRenderbuffers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteRenderbuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions19DeleteRenderbuffers(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteRenderbuffers);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::DeleteRenderbuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions19DeleteRenderbuffers(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->DeleteRenderbuffers = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindRenderbuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16BindRenderbuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindRenderbuffer);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindRenderbuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16BindRenderbuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->BindRenderbuffer = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::IsRenderbuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions14IsRenderbuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsRenderbuffer);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::IsRenderbuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions14IsRenderbuffer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->IsRenderbuffer = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member const GLubyte *(*)(GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetStringi
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10GetStringi(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetStringi);
}

//  reads the data member void (*)(GLenum, GLint, GLfloat, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfi
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13ClearBufferfi(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearBufferfi);
}

//  writes the data member void (*)(GLenum, GLint, GLfloat, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfi
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions13ClearBufferfi(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->ClearBufferfi = reinterpret_cast<void (*)(GLenum, GLint, GLfloat, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLint, const GLfloat *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13ClearBufferfv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearBufferfv);
}

//  writes the data member void (*)(GLenum, GLint, const GLfloat *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions13ClearBufferfv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->ClearBufferfv = reinterpret_cast<void (*)(GLenum, GLint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions14ClearBufferuiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearBufferuiv);
}

//  writes the data member void (*)(GLenum, GLint, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions14ClearBufferuiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->ClearBufferuiv = reinterpret_cast<void (*)(GLenum, GLint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13ClearBufferiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearBufferiv);
}

//  writes the data member void (*)(GLenum, GLint, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::ClearBufferiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions13ClearBufferiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->ClearBufferiv = reinterpret_cast<void (*)(GLenum, GLint, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions19GetTexParameterIuiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexParameterIuiv);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions19GetTexParameterIuiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GetTexParameterIuiv = reinterpret_cast<void (*)(GLenum, GLenum, GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions18GetTexParameterIiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexParameterIiv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetTexParameterIiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions18GetTexParameterIiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GetTexParameterIiv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16TexParameterIuiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameterIuiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16TexParameterIuiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->TexParameterIuiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15TexParameterIiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameterIiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::TexParameterIiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions15TexParameterIiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->TexParameterIiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform4uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4uiv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform4uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform4uiv = reinterpret_cast<void (*)(GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform3uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3uiv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform3uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform3uiv = reinterpret_cast<void (*)(GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform2uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2uiv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform2uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform2uiv = reinterpret_cast<void (*)(GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform1uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1uiv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions11Uniform1uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform1uiv = reinterpret_cast<void (*)(GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLint, GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform4ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4ui);
}

//  writes the data member void (*)(GLint, GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform4ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform4ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform4ui = reinterpret_cast<void (*)(GLint, GLuint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform3ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3ui);
}

//  writes the data member void (*)(GLint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform3ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform3ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform3ui = reinterpret_cast<void (*)(GLint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform2ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2ui);
}

//  writes the data member void (*)(GLint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform2ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform2ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform2ui = reinterpret_cast<void (*)(GLint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform1ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1ui);
}

//  writes the data member void (*)(GLint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Uniform1ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions10Uniform1ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform1ui = reinterpret_cast<void (*)(GLint, GLuint)>(value);
}

//  reads the data member GLint (*)(GLuint, const GLchar *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetFragDataLocation
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions19GetFragDataLocation(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetFragDataLocation);
}

//  writes the data member GLint (*)(GLuint, const GLchar *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetFragDataLocation
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions19GetFragDataLocation(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GetFragDataLocation = reinterpret_cast<GLint (*)(GLuint, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, const GLchar *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindFragDataLocation
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20BindFragDataLocation(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindFragDataLocation);
}

//  writes the data member void (*)(GLuint, GLuint, const GLchar *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindFragDataLocation
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions20BindFragDataLocation(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->BindFragDataLocation = reinterpret_cast<void (*)(GLuint, GLuint, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetUniformuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13GetUniformuiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformuiv);
}

//  writes the data member void (*)(GLuint, GLint, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetUniformuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions13GetUniformuiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GetUniformuiv = reinterpret_cast<void (*)(GLuint, GLint, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions19GetVertexAttribIuiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribIuiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions19GetVertexAttribIuiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GetVertexAttribIuiv = reinterpret_cast<void (*)(GLuint, GLenum, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions18GetVertexAttribIiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribIiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetVertexAttribIiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions18GetVertexAttribIiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GetVertexAttribIiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLsizei, const
//      GLvoid *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribIPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20VertexAttribIPointer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribIPointer);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLsizei, const
//      GLvoid *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribIPointer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions20VertexAttribIPointer(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribIPointer = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_3_0_CoreBackend::Functions::EndConditionalRender
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20EndConditionalRender(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EndConditionalRender);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_3_0_CoreBackend::Functions::EndConditionalRender
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions20EndConditionalRender(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->EndConditionalRender = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BeginConditionalRender
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions22BeginConditionalRender(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BeginConditionalRender);
}

//  writes the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BeginConditionalRender
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions22BeginConditionalRender(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->BeginConditionalRender = reinterpret_cast<void (*)(GLuint, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::ClampColor
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10ClampColor(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClampColor);
}

//  writes the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::ClampColor
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions10ClampColor(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->ClampColor = reinterpret_cast<void (*)(GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
//      GLsizei *, GLenum *, GLchar *) QOpenGLFunctions_3_0_CoreBackend::Func
//      tions::GetTransformFeedbackVarying
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions27GetTransformFeedbackVarying(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTransformFeedbackVarying);
}

//  writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *,
//      GLsizei *, GLenum *, GLchar *) QOpenGLFunctions_3_0_CoreBackend::Func
//      tions::GetTransformFeedbackVarying
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions27GetTransformFeedbackVarying(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GetTransformFeedbackVarying = reinterpret_cast<void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLsizei *, GLenum *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLchar *const *,
//      GLenum) QOpenGLFunctions_3_0_CoreBackend::Functions::TransformFeedbac
//      kVaryings
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions25TransformFeedbackVaryings(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TransformFeedbackVaryings);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLchar *const *,
//      GLenum) QOpenGLFunctions_3_0_CoreBackend::Functions::TransformFeedbac
//      kVaryings
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions25TransformFeedbackVaryings(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->TransformFeedbackVaryings = reinterpret_cast<void (*)(GLuint, GLsizei, const GLchar *const *, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferBase
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions14BindBufferBase(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindBufferBase);
}

//  writes the data member void (*)(GLenum, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferBase
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions14BindBufferBase(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->BindBufferBase = reinterpret_cast<void (*)(GLenum, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLuint, GLintptr,
//      GLsizeiptr)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferRange
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15BindBufferRange(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindBufferRange);
}

//  writes the data member void (*)(GLenum, GLuint, GLuint, GLintptr,
//      GLsizeiptr)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BindBufferRange
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions15BindBufferRange(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->BindBufferRange = reinterpret_cast<void (*)(GLenum, GLuint, GLuint, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_3_0_CoreBackend::Functions::EndTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions20EndTransformFeedback(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EndTransformFeedback);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_3_0_CoreBackend::Functions::EndTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions20EndTransformFeedback(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->EndTransformFeedback = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BeginTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions22BeginTransformFeedback(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BeginTransformFeedback);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::BeginTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions22BeginTransformFeedback(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->BeginTransformFeedback = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member GLboolean (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::IsEnabledi
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10IsEnabledi(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsEnabledi);
}

//  writes the data member GLboolean (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::IsEnabledi
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions10IsEnabledi(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->IsEnabledi = reinterpret_cast<GLboolean (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Disablei
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions8Disablei(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Disablei);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Disablei
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions8Disablei(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->Disablei = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Enablei
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions7Enablei(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Enablei);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::Enablei
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions7Enablei(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->Enablei = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetIntegeri_v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13GetIntegeri_v(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetIntegeri_v);
}

//  writes the data member void (*)(GLenum, GLuint, GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetIntegeri_v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions13GetIntegeri_v(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GetIntegeri_v = reinterpret_cast<void (*)(GLenum, GLuint, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLboolean *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetBooleani_v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions13GetBooleani_v(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetBooleani_v);
}

//  writes the data member void (*)(GLenum, GLuint, GLboolean *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::GetBooleani_v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions13GetBooleani_v(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->GetBooleani_v = reinterpret_cast<void (*)(GLenum, GLuint, GLboolean *)>(value);
}

//  reads the data member void (*)(GLuint, GLboolean, GLboolean, GLboolean,
//      GLboolean) QOpenGLFunctions_3_0_CoreBackend::Functions::ColorMaski
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions10ColorMaski(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorMaski);
}

//  writes the data member void (*)(GLuint, GLboolean, GLboolean, GLboolean,
//      GLboolean) QOpenGLFunctions_3_0_CoreBackend::Functions::ColorMaski
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions10ColorMaski(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->ColorMaski = reinterpret_cast<void (*)(GLuint, GLboolean, GLboolean, GLboolean, GLboolean)>(value);
}

//  reads the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4usv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI4usv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4usv);
}

//  writes the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4usv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI4usv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI4usv = reinterpret_cast<void (*)(GLuint, const GLushort *)>(value);
}

//  reads the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ubv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI4ubv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4ubv);
}

//  writes the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ubv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI4ubv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI4ubv = reinterpret_cast<void (*)(GLuint, const GLubyte *)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4sv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI4sv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4sv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4sv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI4sv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI4sv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4bv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI4bv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4bv);
}

//  writes the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4bv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI4bv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI4bv = reinterpret_cast<void (*)(GLuint, const GLbyte *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI4uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4uiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI4uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI4uiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI3uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI3uiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI3uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI3uiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI2uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI2uiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI2uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI2uiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI1uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI1uiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions17VertexAttribI1uiv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI1uiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI4iv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4iv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI4iv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI4iv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI3iv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI3iv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI3iv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI3iv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI2iv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI2iv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI2iv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI2iv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI1iv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI1iv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI1iv(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI1iv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI4ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4ui);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI4ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI4ui = reinterpret_cast<void (*)(GLuint, GLuint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI3ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI3ui);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI3ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI3ui = reinterpret_cast<void (*)(GLuint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI2ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI2ui);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI2ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI2ui = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI1ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI1ui);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions16VertexAttribI1ui(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI1ui = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexAttribI4i(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4i);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI4i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexAttribI4i(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI4i = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexAttribI3i(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI3i);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI3i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexAttribI3i(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI3i = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexAttribI2i(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI2i);
}

//  writes the data member void (*)(GLuint, GLint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI2i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexAttribI2i(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI2i = reinterpret_cast<void (*)(GLuint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexAttribI1i(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI1i);
}

//  writes the data member void (*)(GLuint, GLint)
//      QOpenGLFunctions_3_0_CoreBackend::Functions::VertexAttribI1i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_0_CoreBackend9Functions15VertexAttribI1i(
    QOpenGLFunctions_3_0_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribI1i = reinterpret_cast<void (*)(GLuint, GLint)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_3_0_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_3_0_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_3_0_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
