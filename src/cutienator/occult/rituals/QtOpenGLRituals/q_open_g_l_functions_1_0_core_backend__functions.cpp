//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_1_0_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_1_0_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_0_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_0_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_0_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_1_0_CoreBackend::Functions();
}

//  QOpenGLFunctions_1_0_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_1_0_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_0_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_0_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_1_0_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_1_0_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Viewport
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions8Viewport(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Viewport);
}

//  writes the data member void (*)(GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Viewport
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions8Viewport(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->Viewport = reinterpret_cast<void (*)(GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthRange
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10DepthRange(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DepthRange);
}

//  writes the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthRange
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions10DepthRange(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->DepthRange = reinterpret_cast<void (*)(GLdouble, GLdouble)>(value);
}

//  reads the data member GLboolean (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::IsEnabled
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9IsEnabled(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsEnabled);
}

//  writes the data member GLboolean (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::IsEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions9IsEnabled(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->IsEnabled = reinterpret_cast<GLboolean (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLint *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexLevelParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions22GetTexLevelParameteriv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexLevelParameteriv);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLint *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexLevelParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions22GetTexLevelParameteriv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->GetTexLevelParameteriv = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexLevelParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions22GetTexLevelParameterfv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexLevelParameterfv);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexLevelParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions22GetTexLevelParameterfv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->GetTexLevelParameterfv = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions17GetTexParameteriv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions17GetTexParameteriv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->GetTexParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions17GetTexParameterfv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexParameterfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions17GetTexParameterfv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->GetTexParameterfv = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLenum, GLvoid *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexImage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11GetTexImage(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexImage);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLenum, GLvoid *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetTexImage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions11GetTexImage(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->GetTexImage = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLenum, GLvoid *)>(value);
}

//  reads the data member const GLubyte *(*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetString
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9GetString(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetString);
}

//  reads the data member void (*)(GLenum, GLint *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetIntegerv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11GetIntegerv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetIntegerv);
}

//  writes the data member void (*)(GLenum, GLint *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetIntegerv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions11GetIntegerv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->GetIntegerv = reinterpret_cast<void (*)(GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetFloatv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9GetFloatv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetFloatv);
}

//  writes the data member void (*)(GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetFloatv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions9GetFloatv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->GetFloatv = reinterpret_cast<void (*)(GLenum, GLfloat *)>(value);
}

//  reads the data member GLenum (*)()
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetError
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions8GetError(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetError);
}

//  writes the data member GLenum (*)()
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetError
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions8GetError(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->GetError = reinterpret_cast<GLenum (*)()>(value);
}

//  reads the data member void (*)(GLenum, GLdouble *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetDoublev
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10GetDoublev(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetDoublev);
}

//  writes the data member void (*)(GLenum, GLdouble *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetDoublev
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions10GetDoublev(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->GetDoublev = reinterpret_cast<void (*)(GLenum, GLdouble *)>(value);
}

//  reads the data member void (*)(GLenum, GLboolean *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetBooleanv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11GetBooleanv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetBooleanv);
}

//  writes the data member void (*)(GLenum, GLboolean *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::GetBooleanv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions11GetBooleanv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->GetBooleanv = reinterpret_cast<void (*)(GLenum, GLboolean *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei, GLenum,
//      GLenum, GLvoid *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadPixels
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10ReadPixels(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ReadPixels);
}

//  writes the data member void (*)(GLint, GLint, GLsizei, GLsizei, GLenum,
//      GLenum, GLvoid *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadPixels
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions10ReadPixels(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->ReadPixels = reinterpret_cast<void (*)(GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10ReadBuffer(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ReadBuffer);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::ReadBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions10ReadBuffer(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->ReadBuffer = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStorei
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11PixelStorei(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PixelStorei);
}

//  writes the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStorei
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions11PixelStorei(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->PixelStorei = reinterpret_cast<void (*)(GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStoref
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11PixelStoref(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PixelStoref);
}

//  writes the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::PixelStoref
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions11PixelStoref(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->PixelStoref = reinterpret_cast<void (*)(GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9DepthFunc(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DepthFunc);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthFunc
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions9DepthFunc(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->DepthFunc = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilOp
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9StencilOp(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->StencilOp);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilOp
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions9StencilOp(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->StencilOp = reinterpret_cast<void (*)(GLenum, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLuint)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11StencilFunc(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->StencilFunc);
}

//  writes the data member void (*)(GLenum, GLint, GLuint)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilFunc
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions11StencilFunc(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->StencilFunc = reinterpret_cast<void (*)(GLenum, GLint, GLuint)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::LogicOp
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions7LogicOp(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LogicOp);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::LogicOp
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions7LogicOp(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->LogicOp = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::BlendFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9BlendFunc(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BlendFunc);
}

//  writes the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::BlendFunc
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions9BlendFunc(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->BlendFunc = reinterpret_cast<void (*)(GLenum, GLenum)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Flush
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions5Flush(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Flush);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Flush
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions5Flush(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->Flush = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Finish
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions6Finish(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Finish);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Finish
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions6Finish(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->Finish = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Enable
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions6Enable(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Enable);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Enable
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions6Enable(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->Enable = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Disable
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions7Disable(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Disable);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Disable
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions7Disable(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->Disable = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLboolean)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthMask
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9DepthMask(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DepthMask);
}

//  writes the data member void (*)(GLboolean)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::DepthMask
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions9DepthMask(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->DepthMask = reinterpret_cast<void (*)(GLboolean)>(value);
}

//  reads the data member void (*)(GLboolean, GLboolean, GLboolean,
//      GLboolean) QOpenGLFunctions_1_0_CoreBackend::Functions::ColorMask
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9ColorMask(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorMask);
}

//  writes the data member void (*)(GLboolean, GLboolean, GLboolean,
//      GLboolean) QOpenGLFunctions_1_0_CoreBackend::Functions::ColorMask
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions9ColorMask(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->ColorMask = reinterpret_cast<void (*)(GLboolean, GLboolean, GLboolean, GLboolean)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilMask
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11StencilMask(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->StencilMask);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::StencilMask
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions11StencilMask(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->StencilMask = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLdouble)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearDepth
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10ClearDepth(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearDepth);
}

//  writes the data member void (*)(GLdouble)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearDepth
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions10ClearDepth(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->ClearDepth = reinterpret_cast<void (*)(GLdouble)>(value);
}

//  reads the data member void (*)(GLint)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearStencil
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions12ClearStencil(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearStencil);
}

//  writes the data member void (*)(GLint)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearStencil
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions12ClearStencil(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->ClearStencil = reinterpret_cast<void (*)(GLint)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearColor
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10ClearColor(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearColor);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::ClearColor
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions10ClearColor(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->ClearColor = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLbitfield)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Clear
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions5Clear(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Clear);
}

//  writes the data member void (*)(GLbitfield)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Clear
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions5Clear(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->Clear = reinterpret_cast<void (*)(GLbitfield)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::DrawBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10DrawBuffer(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawBuffer);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::DrawBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions10DrawBuffer(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->DrawBuffer = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLsizei,
//      GLint, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10TexImage2D(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLsizei, GLsizei,
//      GLint, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions10TexImage2D(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->TexImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLsizei, GLsizei, GLint, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLint,
//      GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions10TexImage1D(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexImage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLsizei, GLint,
//      GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions10TexImage1D(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->TexImage1D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLsizei, GLint, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions14TexParameteriv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions14TexParameteriv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->TexParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions13TexParameteri(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameteri);
}

//  writes the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions13TexParameteri(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->TexParameteri = reinterpret_cast<void (*)(GLenum, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions14TexParameterfv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameterfv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions14TexParameterfv(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->TexParameterfv = reinterpret_cast<void (*)(GLenum, GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterf
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions13TexParameterf(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameterf);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::TexParameterf
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions13TexParameterf(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->TexParameterf = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Scissor
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions7Scissor(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Scissor);
}

//  writes the data member void (*)(GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Scissor
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions7Scissor(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->Scissor = reinterpret_cast<void (*)(GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::PolygonMode
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions11PolygonMode(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PolygonMode);
}

//  writes the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::PolygonMode
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions11PolygonMode(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->PolygonMode = reinterpret_cast<void (*)(GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::PointSize
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9PointSize(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PointSize);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::PointSize
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions9PointSize(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->PointSize = reinterpret_cast<void (*)(GLfloat)>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::LineWidth
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9LineWidth(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LineWidth);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::LineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions9LineWidth(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->LineWidth = reinterpret_cast<void (*)(GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Hint
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions4Hint(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Hint);
}

//  writes the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::Hint
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions4Hint(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->Hint = reinterpret_cast<void (*)(GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::FrontFace
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions9FrontFace(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FrontFace);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::FrontFace
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions9FrontFace(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->FrontFace = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::CullFace
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_0_CoreBackend9Functions8CullFace(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CullFace);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_CoreBackend::Functions::CullFace
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_0_CoreBackend9Functions8CullFace(
    QOpenGLFunctions_1_0_CoreBackend::Functions *self,
    void *value) {
  self->CullFace = reinterpret_cast<void (*)(GLenum)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_0_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_0_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_0_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
