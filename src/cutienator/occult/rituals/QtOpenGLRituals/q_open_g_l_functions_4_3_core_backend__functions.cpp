//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_4_3_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_4_3_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_4_3_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_3_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_3_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_4_3_CoreBackend::Functions();
}

//  QOpenGLFunctions_4_3_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_4_3_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_3_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_3_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_4_3_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_4_3_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei,
//      GLsizei, GLboolean)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::TexStorage3DMultisample
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23TexStorage3DMultisample(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexStorage3DMultisample);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei, GLsizei, GLboolean)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::TexStorage3DMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions23TexStorage3DMultisample(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->TexStorage3DMultisample = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei, GLsizei, GLboolean)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei,
//      GLboolean)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::TexStorage2DMultisample
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23TexStorage2DMultisample(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexStorage2DMultisample);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei, GLboolean)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::TexStorage2DMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions23TexStorage2DMultisample(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->TexStorage2DMultisample = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei, GLboolean)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
//      GLsizeiptr)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::TexBufferRange
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions14TexBufferRange(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexBufferRange);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
//      GLsizeiptr)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::TexBufferRange
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions14TexBufferRange(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->TexBufferRange = reinterpret_cast<void (*)(GLenum, GLenum, GLuint, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::ShaderStorageBlockBindin
//      g
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions25ShaderStorageBlockBinding(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ShaderStorageBlockBinding);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::ShaderStorageBlockBindin
//      g
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions25ShaderStorageBlockBinding(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->ShaderStorageBlockBinding = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member GLint (*)(GLuint, GLenum, const GLchar *) QOpenGLFu
//      nctions_4_3_CoreBackend::Functions::GetProgramResourceLocationIndex
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions31GetProgramResourceLocationIndex(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramResourceLocationIndex);
}

//  writes the data member GLint (*)(GLuint, GLenum, const GLchar *) QOpenGLF
//      unctions_4_3_CoreBackend::Functions::GetProgramResourceLocationIndex
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions31GetProgramResourceLocationIndex(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramResourceLocationIndex = reinterpret_cast<GLint (*)(GLuint, GLenum, const GLchar *)>(value);
}

//  reads the data member GLint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceLocati
//      on
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions26GetProgramResourceLocation(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramResourceLocation);
}

//  writes the data member GLint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceLocati
//      on
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions26GetProgramResourceLocation(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramResourceLocation = reinterpret_cast<GLint (*)(GLuint, GLenum, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei, const
//      GLenum *, GLsizei, GLsizei *, GLint *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions20GetProgramResourceiv(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramResourceiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei, const
//      GLenum *, GLsizei, GLsizei *, GLint *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions20GetProgramResourceiv(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramResourceiv = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLsizei, const GLenum *, GLsizei, GLsizei *, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei
//      *, GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceName
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions22GetProgramResourceName(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramResourceName);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei
//      *, GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceName
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions22GetProgramResourceName(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramResourceName = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member GLuint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceIndex
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23GetProgramResourceIndex(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramResourceIndex);
}

//  writes the data member GLuint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceIndex
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions23GetProgramResourceIndex(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramResourceIndex = reinterpret_cast<GLuint (*)(GLuint, GLenum, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum, GLint *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramInterfaceiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions21GetProgramInterfaceiv(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramInterfaceiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum, GLint *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramInterfaceiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions21GetProgramInterfaceiv(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramInterfaceiv = reinterpret_cast<void (*)(GLuint, GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const void *, GLsizei,
//      GLsizei) QOpenGLFunctions_4_3_CoreBackend::Functions::MultiDrawElemen
//      tsIndirect
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions25MultiDrawElementsIndirect(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiDrawElementsIndirect);
}

//  writes the data member void (*)(GLenum, GLenum, const void *, GLsizei,
//      GLsizei) QOpenGLFunctions_4_3_CoreBackend::Functions::MultiDrawElemen
//      tsIndirect
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions25MultiDrawElementsIndirect(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->MultiDrawElementsIndirect = reinterpret_cast<void (*)(GLenum, GLenum, const void *, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, const void *, GLsizei, GLsizei)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::MultiDrawArraysIndirect
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23MultiDrawArraysIndirect(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiDrawArraysIndirect);
}

//  writes the data member void (*)(GLenum, const void *, GLsizei, GLsizei)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::MultiDrawArraysIndirect
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions23MultiDrawArraysIndirect(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->MultiDrawArraysIndirect = reinterpret_cast<void (*)(GLenum, const void *, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLenum *, GLint,
//      GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateSubFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions24InvalidateSubFramebuffer(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->InvalidateSubFramebuffer);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLenum *, GLint,
//      GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateSubFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions24InvalidateSubFramebuffer(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->InvalidateSubFramebuffer = reinterpret_cast<void (*)(GLenum, GLsizei, const GLenum *, GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLenum *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions21InvalidateFramebuffer(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->InvalidateFramebuffer);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLenum *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions21InvalidateFramebuffer(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->InvalidateFramebuffer = reinterpret_cast<void (*)(GLenum, GLsizei, const GLenum *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateBufferData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions20InvalidateBufferData(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->InvalidateBufferData);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateBufferData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions20InvalidateBufferData(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->InvalidateBufferData = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLintptr, GLsizeiptr)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateBufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23InvalidateBufferSubData(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->InvalidateBufferSubData);
}

//  writes the data member void (*)(GLuint, GLintptr, GLsizeiptr)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateBufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions23InvalidateBufferSubData(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->InvalidateBufferSubData = reinterpret_cast<void (*)(GLuint, GLintptr, GLsizeiptr)>(value);
}

//  reads the data member void (*)(GLuint, GLint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateTexImage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions18InvalidateTexImage(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->InvalidateTexImage);
}

//  writes the data member void (*)(GLuint, GLint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateTexImage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions18InvalidateTexImage(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->InvalidateTexImage = reinterpret_cast<void (*)(GLuint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateTexSubImage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions21InvalidateTexSubImage(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->InvalidateTexSubImage);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateTexSubImage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions21InvalidateTexSubImage(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->InvalidateTexSubImage = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLint64
//      *) QOpenGLFunctions_4_3_CoreBackend::Functions::GetInternalformati64v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions21GetInternalformati64v(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetInternalformati64v);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLint64
//      *) QOpenGLFunctions_4_3_CoreBackend::Functions::GetInternalformati64v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions21GetInternalformati64v(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->GetInternalformati64v = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLsizei, GLint64 *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetFramebufferParameteri
//      v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions25GetFramebufferParameteriv(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetFramebufferParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetFramebufferParameteri
//      v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions25GetFramebufferParameteriv(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->GetFramebufferParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::FramebufferParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions21FramebufferParameteri(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferParameteri);
}

//  writes the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::FramebufferParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions21FramebufferParameteri(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->FramebufferParameteri = reinterpret_cast<void (*)(GLenum, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexBindingDivisor
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions20VertexBindingDivisor(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexBindingDivisor);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexBindingDivisor
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions20VertexBindingDivisor(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexBindingDivisor = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribBinding
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions19VertexAttribBinding(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribBinding);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribBinding
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions19VertexAttribBinding(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribBinding = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribLFormat
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions19VertexAttribLFormat(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribLFormat);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribLFormat
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions19VertexAttribLFormat(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribLFormat = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribIFormat
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions19VertexAttribIFormat(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribIFormat);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribIFormat
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions19VertexAttribIFormat(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribIFormat = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLboolean, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribFormat
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions18VertexAttribFormat(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribFormat);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLboolean, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribFormat
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions18VertexAttribFormat(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribFormat = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLboolean, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLintptr, GLsizei)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::BindVertexBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions16BindVertexBuffer(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindVertexBuffer);
}

//  writes the data member void (*)(GLuint, GLuint, GLintptr, GLsizei)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::BindVertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions16BindVertexBuffer(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->BindVertexBuffer = reinterpret_cast<void (*)(GLuint, GLuint, GLintptr, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLenum, GLuint,
//      GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::TextureView
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions11TextureView(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TextureView);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLenum, GLuint,
//      GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::TextureView
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions11TextureView(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->TextureView = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLenum, GLuint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint, GLint, GLint,
//      GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei,
//      GLsizei)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::CopyImageSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions16CopyImageSubData(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyImageSubData);
}

//  writes the data member void (*)(GLuint, GLenum, GLint, GLint, GLint,
//      GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei,
//      GLsizei)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::CopyImageSubData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions16CopyImageSubData(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->CopyImageSubData = reinterpret_cast<void (*)(GLuint, GLenum, GLint, GLint, GLint, GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLintptr)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::DispatchComputeIndirect
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions23DispatchComputeIndirect(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DispatchComputeIndirect);
}

//  writes the data member void (*)(GLintptr)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::DispatchComputeIndirect
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions23DispatchComputeIndirect(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->DispatchComputeIndirect = reinterpret_cast<void (*)(GLintptr)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::DispatchCompute
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions15DispatchCompute(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DispatchCompute);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::DispatchCompute
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions15DispatchCompute(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->DispatchCompute = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLintptr, GLsizeiptr,
//      GLenum, GLenum, const void *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions18ClearBufferSubData(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearBufferSubData);
}

//  writes the data member void (*)(GLenum, GLenum, GLintptr, GLsizeiptr,
//      GLenum, GLenum, const void *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions18ClearBufferSubData(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->ClearBufferSubData = reinterpret_cast<void (*)(GLenum, GLenum, GLintptr, GLsizeiptr, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLenum, const void
//      *) QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions15ClearBufferData(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearBufferData);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLenum, const
//      void *) QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions15ClearBufferData(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->ClearBufferData = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLenum, const void *)>(value);
}

//  reads the data member void (*)(const GLvoid *, GLsizei, GLsizei *, GLchar
//      *) QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectPtrLabel
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions17GetObjectPtrLabel(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetObjectPtrLabel);
}

//  writes the data member void (*)(const GLvoid *, GLsizei, GLsizei *,
//      GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectPtrLabel
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions17GetObjectPtrLabel(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->GetObjectPtrLabel = reinterpret_cast<void (*)(const GLvoid *, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(const GLvoid *, GLsizei, const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectPtrLabel
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions14ObjectPtrLabel(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ObjectPtrLabel);
}

//  writes the data member void (*)(const GLvoid *, GLsizei, const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectPtrLabel
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions14ObjectPtrLabel(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->ObjectPtrLabel = reinterpret_cast<void (*)(const GLvoid *, GLsizei, const GLchar *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLsizei, GLsizei *, GLchar
//      *) QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectLabel
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions14GetObjectLabel(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetObjectLabel);
}

//  writes the data member void (*)(GLenum, GLuint, GLsizei, GLsizei *,
//      GLchar *) QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectLabel
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions14GetObjectLabel(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->GetObjectLabel = reinterpret_cast<void (*)(GLenum, GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectLabel
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions11ObjectLabel(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ObjectLabel);
}

//  writes the data member void (*)(GLenum, GLuint, GLsizei, const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectLabel
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions11ObjectLabel(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->ObjectLabel = reinterpret_cast<void (*)(GLenum, GLuint, GLsizei, const GLchar *)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_4_3_CoreBackend::Functions::PopDebugGroup
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions13PopDebugGroup(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PopDebugGroup);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_4_3_CoreBackend::Functions::PopDebugGroup
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions13PopDebugGroup(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->PopDebugGroup = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::PushDebugGroup
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions14PushDebugGroup(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PushDebugGroup);
}

//  writes the data member void (*)(GLenum, GLuint, GLsizei, const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::PushDebugGroup
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions14PushDebugGroup(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->PushDebugGroup = reinterpret_cast<void (*)(GLenum, GLuint, GLsizei, const GLchar *)>(value);
}

//  reads the data member GLuint (*)(GLuint, GLsizei, GLenum *, GLenum *,
//      GLuint *, GLenum *, GLsizei *, GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetDebugMessageLog
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions18GetDebugMessageLog(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetDebugMessageLog);
}

//  writes the data member GLuint (*)(GLuint, GLsizei, GLenum *, GLenum *,
//      GLuint *, GLenum *, GLsizei *, GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::GetDebugMessageLog
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions18GetDebugMessageLog(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->GetDebugMessageLog = reinterpret_cast<GLuint (*)(GLuint, GLsizei, GLenum *, GLenum *, GLuint *, GLenum *, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLDEBUGPROC, const GLvoid *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageCallback
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions20DebugMessageCallback(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DebugMessageCallback);
}

//  writes the data member void (*)(GLDEBUGPROC, const GLvoid *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageCallback
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions20DebugMessageCallback(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->DebugMessageCallback = reinterpret_cast<void (*)(GLDEBUGPROC, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint, GLenum, GLsizei,
//      const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageInsert
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions18DebugMessageInsert(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DebugMessageInsert);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint, GLenum, GLsizei,
//      const GLchar *)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageInsert
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions18DebugMessageInsert(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->DebugMessageInsert = reinterpret_cast<void (*)(GLenum, GLenum, GLuint, GLenum, GLsizei, const GLchar *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei, const
//      GLuint *, GLboolean)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageControl
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_3_CoreBackend9Functions19DebugMessageControl(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DebugMessageControl);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei, const
//      GLuint *, GLboolean)
//      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageControl
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_3_CoreBackend9Functions19DebugMessageControl(
    QOpenGLFunctions_4_3_CoreBackend::Functions *self,
    void *value) {
  self->DebugMessageControl = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLsizei, const GLuint *, GLboolean)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_4_3_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_4_3_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_4_3_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
