//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qopenglfunctions.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtGui/qopenglfunctions.h>

//  QOpenGLFunctionsPrivate::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QOpenGLFunctionsPrivate9FunctionsD1Ev(
    QOpenGLFunctionsPrivate::Functions *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)

//  QOpenGLFunctionsPrivate::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctionsPrivate::Functions *ritual_ZN23QOpenGLFunctionsPrivate9FunctionsC1Ev() {
  return new QOpenGLFunctionsPrivate::Functions();
}

//  QOpenGLFunctionsPrivate::Functions::Functions(const
//      QOpenGLFunctionsPrivate::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctionsPrivate::Functions *ritual_ZN23QOpenGLFunctionsPrivate9FunctionsC1ERKS0_(
    const QOpenGLFunctionsPrivate::Functions *other) {
  return new QOpenGLFunctionsPrivate::Functions(*other);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::BindTexture
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions11BindTexture(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindTexture);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::BindTexture
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions11BindTexture(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BindTexture = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::BlendFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9BlendFunc(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BlendFunc);
}

//  writes the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::BlendFunc
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9BlendFunc(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BlendFunc = reinterpret_cast<void (*)(GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLbitfield)
//      QOpenGLFunctionsPrivate::Functions::Clear
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions5Clear(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Clear);
}

//  writes the data member void (*)(GLbitfield)
//      QOpenGLFunctionsPrivate::Functions::Clear
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions5Clear(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Clear = reinterpret_cast<void (*)(GLbitfield)>(value);
}

//  reads the data member void (*)(GLclampf, GLclampf, GLclampf, GLclampf)
//      QOpenGLFunctionsPrivate::Functions::ClearColor
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10ClearColor(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ClearColor);
}

//  writes the data member void (*)(GLclampf, GLclampf, GLclampf, GLclampf)
//      QOpenGLFunctionsPrivate::Functions::ClearColor
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10ClearColor(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->ClearColor = reinterpret_cast<void (*)(GLclampf, GLclampf, GLclampf, GLclampf)>(value);
}

//  reads the data member void (*)(GLclampf)
//      QOpenGLFunctionsPrivate::Functions::ClearDepthf
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions11ClearDepthf(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ClearDepthf);
}

//  writes the data member void (*)(GLclampf)
//      QOpenGLFunctionsPrivate::Functions::ClearDepthf
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions11ClearDepthf(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->ClearDepthf = reinterpret_cast<void (*)(GLclampf)>(value);
}

//  reads the data member void (*)(GLint)
//      QOpenGLFunctionsPrivate::Functions::ClearStencil
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions12ClearStencil(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ClearStencil);
}

//  writes the data member void (*)(GLint)
//      QOpenGLFunctionsPrivate::Functions::ClearStencil
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions12ClearStencil(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->ClearStencil = reinterpret_cast<void (*)(GLint)>(value);
}

//  reads the data member void (*)(GLboolean, GLboolean, GLboolean,
//      GLboolean) QOpenGLFunctionsPrivate::Functions::ColorMask
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9ColorMask(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ColorMask);
}

//  writes the data member void (*)(GLboolean, GLboolean, GLboolean,
//      GLboolean) QOpenGLFunctionsPrivate::Functions::ColorMask
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9ColorMask(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->ColorMask = reinterpret_cast<void (*)(GLboolean, GLboolean, GLboolean, GLboolean)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLint, GLint,
//      GLsizei, GLsizei, GLint)
//      QOpenGLFunctionsPrivate::Functions::CopyTexImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions14CopyTexImage2D(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CopyTexImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLint, GLint,
//      GLsizei, GLsizei, GLint)
//      QOpenGLFunctionsPrivate::Functions::CopyTexImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions14CopyTexImage2D(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->CopyTexImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLint, GLint, GLsizei, GLsizei, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei)
//      QOpenGLFunctionsPrivate::Functions::CopyTexSubImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions17CopyTexSubImage2D(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CopyTexSubImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLint, GLsizei, GLsizei)
//      QOpenGLFunctionsPrivate::Functions::CopyTexSubImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions17CopyTexSubImage2D(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->CopyTexSubImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::CullFace
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions8CullFace(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CullFace);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::CullFace
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions8CullFace(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->CullFace = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctionsPrivate::Functions::DeleteTextures
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions14DeleteTextures(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteTextures);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctionsPrivate::Functions::DeleteTextures
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions14DeleteTextures(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteTextures = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::DepthFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9DepthFunc(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DepthFunc);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::DepthFunc
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9DepthFunc(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DepthFunc = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLboolean)
//      QOpenGLFunctionsPrivate::Functions::DepthMask
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9DepthMask(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DepthMask);
}

//  writes the data member void (*)(GLboolean)
//      QOpenGLFunctionsPrivate::Functions::DepthMask
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9DepthMask(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DepthMask = reinterpret_cast<void (*)(GLboolean)>(value);
}

//  reads the data member void (*)(GLclampf, GLclampf)
//      QOpenGLFunctionsPrivate::Functions::DepthRangef
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions11DepthRangef(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DepthRangef);
}

//  writes the data member void (*)(GLclampf, GLclampf)
//      QOpenGLFunctionsPrivate::Functions::DepthRangef
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions11DepthRangef(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DepthRangef = reinterpret_cast<void (*)(GLclampf, GLclampf)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::Disable
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions7Disable(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Disable);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::Disable
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions7Disable(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Disable = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLsizei)
//      QOpenGLFunctionsPrivate::Functions::DrawArrays
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10DrawArrays(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DrawArrays);
}

//  writes the data member void (*)(GLenum, GLint, GLsizei)
//      QOpenGLFunctionsPrivate::Functions::DrawArrays
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10DrawArrays(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DrawArrays = reinterpret_cast<void (*)(GLenum, GLint, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid *)
//      QOpenGLFunctionsPrivate::Functions::DrawElements
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions12DrawElements(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElements);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid *)
//      QOpenGLFunctionsPrivate::Functions::DrawElements
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions12DrawElements(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DrawElements = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::Enable
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions6Enable(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Enable);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::Enable
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions6Enable(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Enable = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctionsPrivate::Functions::Finish
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions6Finish(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Finish);
}

//  writes the data member void (*)()
//      QOpenGLFunctionsPrivate::Functions::Finish
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions6Finish(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Finish = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctionsPrivate::Functions::Flush
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions5Flush(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Flush);
}

//  writes the data member void (*)()
//      QOpenGLFunctionsPrivate::Functions::Flush
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions5Flush(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Flush = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::FrontFace
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9FrontFace(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->FrontFace);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::FrontFace
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9FrontFace(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->FrontFace = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctionsPrivate::Functions::GenTextures
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions11GenTextures(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GenTextures);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctionsPrivate::Functions::GenTextures
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions11GenTextures(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GenTextures = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLboolean *)
//      QOpenGLFunctionsPrivate::Functions::GetBooleanv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions11GetBooleanv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetBooleanv);
}

//  writes the data member void (*)(GLenum, GLboolean *)
//      QOpenGLFunctionsPrivate::Functions::GetBooleanv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions11GetBooleanv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetBooleanv = reinterpret_cast<void (*)(GLenum, GLboolean *)>(value);
}

//  reads the data member GLenum (*)()
//      QOpenGLFunctionsPrivate::Functions::GetError
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions8GetError(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetError);
}

//  writes the data member GLenum (*)()
//      QOpenGLFunctionsPrivate::Functions::GetError
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions8GetError(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetError = reinterpret_cast<GLenum (*)()>(value);
}

//  reads the data member void (*)(GLenum, GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::GetFloatv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9GetFloatv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetFloatv);
}

//  writes the data member void (*)(GLenum, GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::GetFloatv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9GetFloatv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetFloatv = reinterpret_cast<void (*)(GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetIntegerv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions11GetIntegerv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetIntegerv);
}

//  writes the data member void (*)(GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetIntegerv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions11GetIntegerv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetIntegerv = reinterpret_cast<void (*)(GLenum, GLint *)>(value);
}

//  reads the data member const GLubyte *(*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::GetString
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9GetString(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetString);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::GetTexParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions17GetTexParameterfv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexParameterfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::GetTexParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions17GetTexParameterfv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetTexParameterfv = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetTexParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions17GetTexParameteriv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetTexParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions17GetTexParameteriv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetTexParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::Hint
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions4Hint(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Hint);
}

//  writes the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::Hint
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions4Hint(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Hint = reinterpret_cast<void (*)(GLenum, GLenum)>(value);
}

//  reads the data member GLboolean (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::IsEnabled
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9IsEnabled(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsEnabled);
}

//  writes the data member GLboolean (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::IsEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9IsEnabled(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->IsEnabled = reinterpret_cast<GLboolean (*)(GLenum)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsTexture
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9IsTexture(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsTexture);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsTexture
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9IsTexture(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->IsTexture = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLFunctionsPrivate::Functions::LineWidth
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9LineWidth(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->LineWidth);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLFunctionsPrivate::Functions::LineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9LineWidth(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->LineWidth = reinterpret_cast<void (*)(GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLint)
//      QOpenGLFunctionsPrivate::Functions::PixelStorei
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions11PixelStorei(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->PixelStorei);
}

//  writes the data member void (*)(GLenum, GLint)
//      QOpenGLFunctionsPrivate::Functions::PixelStorei
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions11PixelStorei(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->PixelStorei = reinterpret_cast<void (*)(GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::PolygonOffset
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13PolygonOffset(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->PolygonOffset);
}

//  writes the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::PolygonOffset
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13PolygonOffset(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->PolygonOffset = reinterpret_cast<void (*)(GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei, GLenum,
//      GLenum, GLvoid *) QOpenGLFunctionsPrivate::Functions::ReadPixels
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10ReadPixels(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ReadPixels);
}

//  writes the data member void (*)(GLint, GLint, GLsizei, GLsizei, GLenum,
//      GLenum, GLvoid *) QOpenGLFunctionsPrivate::Functions::ReadPixels
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10ReadPixels(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->ReadPixels = reinterpret_cast<void (*)(GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, GLvoid *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctionsPrivate::Functions::Scissor
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions7Scissor(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Scissor);
}

//  writes the data member void (*)(GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctionsPrivate::Functions::Scissor
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions7Scissor(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Scissor = reinterpret_cast<void (*)(GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLuint)
//      QOpenGLFunctionsPrivate::Functions::StencilFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions11StencilFunc(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->StencilFunc);
}

//  writes the data member void (*)(GLenum, GLint, GLuint)
//      QOpenGLFunctionsPrivate::Functions::StencilFunc
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions11StencilFunc(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->StencilFunc = reinterpret_cast<void (*)(GLenum, GLint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::StencilMask
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions11StencilMask(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->StencilMask);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::StencilMask
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions11StencilMask(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->StencilMask = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::StencilOp
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9StencilOp(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->StencilOp);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::StencilOp
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9StencilOp(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->StencilOp = reinterpret_cast<void (*)(GLenum, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLsizei,
//      GLint, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctionsPrivate::Functions::TexImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10TexImage2D(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLsizei, GLsizei,
//      GLint, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctionsPrivate::Functions::TexImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10TexImage2D(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->TexImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLsizei, GLsizei, GLint, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::TexParameterf
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13TexParameterf(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameterf);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::TexParameterf
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13TexParameterf(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->TexParameterf = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::TexParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions14TexParameterfv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameterfv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::TexParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions14TexParameterfv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->TexParameterfv = reinterpret_cast<void (*)(GLenum, GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctionsPrivate::Functions::TexParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13TexParameteri(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameteri);
}

//  writes the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctionsPrivate::Functions::TexParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13TexParameteri(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->TexParameteri = reinterpret_cast<void (*)(GLenum, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctionsPrivate::Functions::TexParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions14TexParameteriv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctionsPrivate::Functions::TexParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions14TexParameteriv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->TexParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctionsPrivate::Functions::TexSubImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13TexSubImage2D(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->TexSubImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctionsPrivate::Functions::TexSubImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13TexSubImage2D(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->TexSubImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctionsPrivate::Functions::Viewport
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions8Viewport(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Viewport);
}

//  writes the data member void (*)(GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctionsPrivate::Functions::Viewport
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions8Viewport(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Viewport = reinterpret_cast<void (*)(GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::ActiveTexture
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13ActiveTexture(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ActiveTexture);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::ActiveTexture
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13ActiveTexture(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->ActiveTexture = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctionsPrivate::Functions::AttachShader
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions12AttachShader(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->AttachShader);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctionsPrivate::Functions::AttachShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions12AttachShader(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->AttachShader = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, const char *)
//      QOpenGLFunctionsPrivate::Functions::BindAttribLocation
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions18BindAttribLocation(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindAttribLocation);
}

//  writes the data member void (*)(GLuint, GLuint, const char *)
//      QOpenGLFunctionsPrivate::Functions::BindAttribLocation
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions18BindAttribLocation(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BindAttribLocation = reinterpret_cast<void (*)(GLuint, GLuint, const char *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::BindBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10BindBuffer(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindBuffer);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::BindBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10BindBuffer(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BindBuffer = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::BindFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions15BindFramebuffer(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindFramebuffer);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::BindFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions15BindFramebuffer(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BindFramebuffer = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::BindRenderbuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions16BindRenderbuffer(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BindRenderbuffer);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::BindRenderbuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions16BindRenderbuffer(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BindRenderbuffer = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLclampf, GLclampf, GLclampf, GLclampf)
//      QOpenGLFunctionsPrivate::Functions::BlendColor
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10BlendColor(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BlendColor);
}

//  writes the data member void (*)(GLclampf, GLclampf, GLclampf, GLclampf)
//      QOpenGLFunctionsPrivate::Functions::BlendColor
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10BlendColor(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BlendColor = reinterpret_cast<void (*)(GLclampf, GLclampf, GLclampf, GLclampf)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::BlendEquation
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13BlendEquation(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BlendEquation);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::BlendEquation
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13BlendEquation(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BlendEquation = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::BlendEquationSeparate
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions21BlendEquationSeparate(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BlendEquationSeparate);
}

//  writes the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::BlendEquationSeparate
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions21BlendEquationSeparate(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BlendEquationSeparate = reinterpret_cast<void (*)(GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::BlendFuncSeparate
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions17BlendFuncSeparate(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BlendFuncSeparate);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::BlendFuncSeparate
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions17BlendFuncSeparate(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BlendFuncSeparate = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, qopengl_GLsizeiptr, const void *,
//      GLenum) QOpenGLFunctionsPrivate::Functions::BufferData
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10BufferData(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BufferData);
}

//  writes the data member void (*)(GLenum, qopengl_GLsizeiptr, const void *,
//      GLenum) QOpenGLFunctionsPrivate::Functions::BufferData
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10BufferData(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BufferData = reinterpret_cast<void (*)(GLenum, qopengl_GLsizeiptr, const void *, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, qopengl_GLintptr,
//      qopengl_GLsizeiptr, const void *)
//      QOpenGLFunctionsPrivate::Functions::BufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13BufferSubData(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->BufferSubData);
}

//  writes the data member void (*)(GLenum, qopengl_GLintptr,
//      qopengl_GLsizeiptr, const void *)
//      QOpenGLFunctionsPrivate::Functions::BufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13BufferSubData(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->BufferSubData = reinterpret_cast<void (*)(GLenum, qopengl_GLintptr, qopengl_GLsizeiptr, const void *)>(value);
}

//  reads the data member GLenum (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::CheckFramebufferStatus
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions22CheckFramebufferStatus(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CheckFramebufferStatus);
}

//  writes the data member GLenum (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::CheckFramebufferStatus
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions22CheckFramebufferStatus(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->CheckFramebufferStatus = reinterpret_cast<GLenum (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::CompileShader
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13CompileShader(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CompileShader);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::CompileShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13CompileShader(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->CompileShader = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei,
//      GLint, GLsizei, const void *)
//      QOpenGLFunctionsPrivate::Functions::CompressedTexImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions20CompressedTexImage2D(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTexImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei,
//      GLint, GLsizei, const void *)
//      QOpenGLFunctionsPrivate::Functions::CompressedTexImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions20CompressedTexImage2D(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->CompressedTexImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei, GLint, GLsizei, const void *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLsizei, const void *)
//      QOpenGLFunctionsPrivate::Functions::CompressedTexSubImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions23CompressedTexSubImage2D(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTexSubImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLsizei, const void *)
//      QOpenGLFunctionsPrivate::Functions::CompressedTexSubImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions23CompressedTexSubImage2D(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->CompressedTexSubImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLsizei, GLsizei, GLenum, GLsizei, const void *)>(value);
}

//  reads the data member GLuint (*)()
//      QOpenGLFunctionsPrivate::Functions::CreateProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13CreateProgram(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CreateProgram);
}

//  writes the data member GLuint (*)()
//      QOpenGLFunctionsPrivate::Functions::CreateProgram
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13CreateProgram(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->CreateProgram = reinterpret_cast<GLuint (*)()>(value);
}

//  reads the data member GLuint (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::CreateShader
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions12CreateShader(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->CreateShader);
}

//  writes the data member GLuint (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::CreateShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions12CreateShader(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->CreateShader = reinterpret_cast<GLuint (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctionsPrivate::Functions::DeleteBuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13DeleteBuffers(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteBuffers);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctionsPrivate::Functions::DeleteBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13DeleteBuffers(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteBuffers = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctionsPrivate::Functions::DeleteFramebuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions18DeleteFramebuffers(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteFramebuffers);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctionsPrivate::Functions::DeleteFramebuffers
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions18DeleteFramebuffers(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteFramebuffers = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::DeleteProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13DeleteProgram(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteProgram);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::DeleteProgram
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13DeleteProgram(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteProgram = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctionsPrivate::Functions::DeleteRenderbuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions19DeleteRenderbuffers(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteRenderbuffers);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctionsPrivate::Functions::DeleteRenderbuffers
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions19DeleteRenderbuffers(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteRenderbuffers = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::DeleteShader
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions12DeleteShader(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteShader);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::DeleteShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions12DeleteShader(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DeleteShader = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctionsPrivate::Functions::DetachShader
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions12DetachShader(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DetachShader);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctionsPrivate::Functions::DetachShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions12DetachShader(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DetachShader = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::DisableVertexAttribArray
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions24DisableVertexAttribArray(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DisableVertexAttribArray);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::DisableVertexAttribArray
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions24DisableVertexAttribArray(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DisableVertexAttribArray = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::EnableVertexAttribArray
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions23EnableVertexAttribArray(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->EnableVertexAttribArray);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::EnableVertexAttribArray
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions23EnableVertexAttribArray(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->EnableVertexAttribArray = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::FramebufferRenderbuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions23FramebufferRenderbuffer(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferRenderbuffer);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::FramebufferRenderbuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions23FramebufferRenderbuffer(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->FramebufferRenderbuffer = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
//      QOpenGLFunctionsPrivate::Functions::FramebufferTexture2D
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions20FramebufferTexture2D(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferTexture2D);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
//      QOpenGLFunctionsPrivate::Functions::FramebufferTexture2D
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions20FramebufferTexture2D(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->FramebufferTexture2D = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLuint, GLint)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctionsPrivate::Functions::GenBuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10GenBuffers(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GenBuffers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctionsPrivate::Functions::GenBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10GenBuffers(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GenBuffers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::GenerateMipmap
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions14GenerateMipmap(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GenerateMipmap);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctionsPrivate::Functions::GenerateMipmap
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions14GenerateMipmap(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GenerateMipmap = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctionsPrivate::Functions::GenFramebuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions15GenFramebuffers(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GenFramebuffers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctionsPrivate::Functions::GenFramebuffers
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions15GenFramebuffers(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GenFramebuffers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctionsPrivate::Functions::GenRenderbuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions16GenRenderbuffers(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GenRenderbuffers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctionsPrivate::Functions::GenRenderbuffers
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions16GenRenderbuffers(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GenRenderbuffers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint
//      *, GLenum *, char *)
//      QOpenGLFunctionsPrivate::Functions::GetActiveAttrib
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions15GetActiveAttrib(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveAttrib);
}

//  writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint
//      *, GLenum *, char *)
//      QOpenGLFunctionsPrivate::Functions::GetActiveAttrib
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions15GetActiveAttrib(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetActiveAttrib = reinterpret_cast<void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint *, GLenum *, char *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint
//      *, GLenum *, char *)
//      QOpenGLFunctionsPrivate::Functions::GetActiveUniform
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions16GetActiveUniform(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveUniform);
}

//  writes the data member void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint
//      *, GLenum *, char *)
//      QOpenGLFunctionsPrivate::Functions::GetActiveUniform
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions16GetActiveUniform(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetActiveUniform = reinterpret_cast<void (*)(GLuint, GLuint, GLsizei, GLsizei *, GLint *, GLenum *, char *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLuint *)
//      QOpenGLFunctionsPrivate::Functions::GetAttachedShaders
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions18GetAttachedShaders(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetAttachedShaders);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, GLuint *)
//      QOpenGLFunctionsPrivate::Functions::GetAttachedShaders
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions18GetAttachedShaders(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetAttachedShaders = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, GLuint *)>(value);
}

//  reads the data member GLint (*)(GLuint, const char *)
//      QOpenGLFunctionsPrivate::Functions::GetAttribLocation
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions17GetAttribLocation(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetAttribLocation);
}

//  writes the data member GLint (*)(GLuint, const char *)
//      QOpenGLFunctionsPrivate::Functions::GetAttribLocation
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions17GetAttribLocation(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetAttribLocation = reinterpret_cast<GLint (*)(GLuint, const char *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetBufferParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions20GetBufferParameteriv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetBufferParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetBufferParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions20GetBufferParameteriv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetBufferParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetFramebufferAttachmentParameter
//      iv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions35GetFramebufferAttachmentParameteriv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetFramebufferAttachmentParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetFramebufferAttachmentParameter
//      iv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions35GetFramebufferAttachmentParameteriv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetFramebufferAttachmentParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetProgramiv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions12GetProgramiv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetProgramiv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions12GetProgramiv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetProgramiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, char *)
//      QOpenGLFunctionsPrivate::Functions::GetProgramInfoLog
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions17GetProgramInfoLog(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramInfoLog);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, char *)
//      QOpenGLFunctionsPrivate::Functions::GetProgramInfoLog
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions17GetProgramInfoLog(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetProgramInfoLog = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, char *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetRenderbufferParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions26GetRenderbufferParameteriv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetRenderbufferParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetRenderbufferParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions26GetRenderbufferParameteriv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetRenderbufferParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetShaderiv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions11GetShaderiv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetShaderiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetShaderiv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions11GetShaderiv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetShaderiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, char *)
//      QOpenGLFunctionsPrivate::Functions::GetShaderInfoLog
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions16GetShaderInfoLog(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetShaderInfoLog);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, char *)
//      QOpenGLFunctionsPrivate::Functions::GetShaderInfoLog
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions16GetShaderInfoLog(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetShaderInfoLog = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, char *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetShaderPrecisionFormat
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions24GetShaderPrecisionFormat(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetShaderPrecisionFormat);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetShaderPrecisionFormat
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions24GetShaderPrecisionFormat(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetShaderPrecisionFormat = reinterpret_cast<void (*)(GLenum, GLenum, GLint *, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, char *)
//      QOpenGLFunctionsPrivate::Functions::GetShaderSource
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions15GetShaderSource(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetShaderSource);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, char *)
//      QOpenGLFunctionsPrivate::Functions::GetShaderSource
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions15GetShaderSource(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetShaderSource = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, char *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::GetUniformfv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions12GetUniformfv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformfv);
}

//  writes the data member void (*)(GLuint, GLint, GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::GetUniformfv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions12GetUniformfv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetUniformfv = reinterpret_cast<void (*)(GLuint, GLint, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetUniformiv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions12GetUniformiv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformiv);
}

//  writes the data member void (*)(GLuint, GLint, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetUniformiv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions12GetUniformiv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetUniformiv = reinterpret_cast<void (*)(GLuint, GLint, GLint *)>(value);
}

//  reads the data member GLint (*)(GLuint, const char *)
//      QOpenGLFunctionsPrivate::Functions::GetUniformLocation
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions18GetUniformLocation(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformLocation);
}

//  writes the data member GLint (*)(GLuint, const char *)
//      QOpenGLFunctionsPrivate::Functions::GetUniformLocation
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions18GetUniformLocation(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetUniformLocation = reinterpret_cast<GLint (*)(GLuint, const char *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::GetVertexAttribfv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions17GetVertexAttribfv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribfv);
}

//  writes the data member void (*)(GLuint, GLenum, GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::GetVertexAttribfv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions17GetVertexAttribfv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetVertexAttribfv = reinterpret_cast<void (*)(GLuint, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetVertexAttribiv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions17GetVertexAttribiv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctionsPrivate::Functions::GetVertexAttribiv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions17GetVertexAttribiv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetVertexAttribiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, void **)
//      QOpenGLFunctionsPrivate::Functions::GetVertexAttribPointerv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions23GetVertexAttribPointerv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribPointerv);
}

//  writes the data member void (*)(GLuint, GLenum, void **)
//      QOpenGLFunctionsPrivate::Functions::GetVertexAttribPointerv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions23GetVertexAttribPointerv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->GetVertexAttribPointerv = reinterpret_cast<void (*)(GLuint, GLenum, void **)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions8IsBuffer(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsBuffer);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions8IsBuffer(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->IsBuffer = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsFramebuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions13IsFramebuffer(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsFramebuffer);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsFramebuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions13IsFramebuffer(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->IsFramebuffer = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9IsProgram(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsProgram);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsProgram
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9IsProgram(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->IsProgram = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsRenderbuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions14IsRenderbuffer(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsRenderbuffer);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsRenderbuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions14IsRenderbuffer(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->IsRenderbuffer = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsShader
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions8IsShader(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->IsShader);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::IsShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions8IsShader(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->IsShader = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::LinkProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions11LinkProgram(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->LinkProgram);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::LinkProgram
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions11LinkProgram(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->LinkProgram = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctionsPrivate::Functions::ReleaseShaderCompiler
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions21ReleaseShaderCompiler(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ReleaseShaderCompiler);
}

//  writes the data member void (*)()
//      QOpenGLFunctionsPrivate::Functions::ReleaseShaderCompiler
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions21ReleaseShaderCompiler(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->ReleaseShaderCompiler = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLsizei, GLsizei)
//      QOpenGLFunctionsPrivate::Functions::RenderbufferStorage
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions19RenderbufferStorage(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->RenderbufferStorage);
}

//  writes the data member void (*)(GLenum, GLenum, GLsizei, GLsizei)
//      QOpenGLFunctionsPrivate::Functions::RenderbufferStorage
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions19RenderbufferStorage(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->RenderbufferStorage = reinterpret_cast<void (*)(GLenum, GLenum, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLclampf, GLboolean)
//      QOpenGLFunctionsPrivate::Functions::SampleCoverage
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions14SampleCoverage(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->SampleCoverage);
}

//  writes the data member void (*)(GLclampf, GLboolean)
//      QOpenGLFunctionsPrivate::Functions::SampleCoverage
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions14SampleCoverage(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->SampleCoverage = reinterpret_cast<void (*)(GLclampf, GLboolean)>(value);
}

//  reads the data member void (*)(GLint, const GLuint *, GLenum, const void
//      *, GLint) QOpenGLFunctionsPrivate::Functions::ShaderBinary
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions12ShaderBinary(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ShaderBinary);
}

//  writes the data member void (*)(GLint, const GLuint *, GLenum, const void
//      *, GLint) QOpenGLFunctionsPrivate::Functions::ShaderBinary
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions12ShaderBinary(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->ShaderBinary = reinterpret_cast<void (*)(GLint, const GLuint *, GLenum, const void *, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const char **, const
//      GLint *) QOpenGLFunctionsPrivate::Functions::ShaderSource
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions12ShaderSource(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ShaderSource);
}

//  writes the data member void (*)(GLuint, GLsizei, const char **, const
//      GLint *) QOpenGLFunctionsPrivate::Functions::ShaderSource
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions12ShaderSource(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->ShaderSource = reinterpret_cast<void (*)(GLuint, GLsizei, const char **, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint, GLuint)
//      QOpenGLFunctionsPrivate::Functions::StencilFuncSeparate
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions19StencilFuncSeparate(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->StencilFuncSeparate);
}

//  writes the data member void (*)(GLenum, GLenum, GLint, GLuint)
//      QOpenGLFunctionsPrivate::Functions::StencilFuncSeparate
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions19StencilFuncSeparate(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->StencilFuncSeparate = reinterpret_cast<void (*)(GLenum, GLenum, GLint, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::StencilMaskSeparate
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions19StencilMaskSeparate(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->StencilMaskSeparate);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctionsPrivate::Functions::StencilMaskSeparate
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions19StencilMaskSeparate(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->StencilMaskSeparate = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::StencilOpSeparate
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions17StencilOpSeparate(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->StencilOpSeparate);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLenum)
//      QOpenGLFunctionsPrivate::Functions::StencilOpSeparate
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions17StencilOpSeparate(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->StencilOpSeparate = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLint, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::Uniform1f
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform1f(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1f);
}

//  writes the data member void (*)(GLint, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::Uniform1f
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9Uniform1f(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform1f = reinterpret_cast<void (*)(GLint, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::Uniform1fv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform1fv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1fv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::Uniform1fv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10Uniform1fv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform1fv = reinterpret_cast<void (*)(GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLint)
//      QOpenGLFunctionsPrivate::Functions::Uniform1i
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform1i(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1i);
}

//  writes the data member void (*)(GLint, GLint)
//      QOpenGLFunctionsPrivate::Functions::Uniform1i
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9Uniform1i(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform1i = reinterpret_cast<void (*)(GLint, GLint)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctionsPrivate::Functions::Uniform1iv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform1iv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1iv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctionsPrivate::Functions::Uniform1iv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10Uniform1iv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform1iv = reinterpret_cast<void (*)(GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLfloat, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::Uniform2f
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform2f(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2f);
}

//  writes the data member void (*)(GLint, GLfloat, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::Uniform2f
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9Uniform2f(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform2f = reinterpret_cast<void (*)(GLint, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::Uniform2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform2fv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2fv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::Uniform2fv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10Uniform2fv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform2fv = reinterpret_cast<void (*)(GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctionsPrivate::Functions::Uniform2i
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform2i(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2i);
}

//  writes the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctionsPrivate::Functions::Uniform2i
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9Uniform2i(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform2i = reinterpret_cast<void (*)(GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctionsPrivate::Functions::Uniform2iv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform2iv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2iv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctionsPrivate::Functions::Uniform2iv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10Uniform2iv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform2iv = reinterpret_cast<void (*)(GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::Uniform3f
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform3f(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3f);
}

//  writes the data member void (*)(GLint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::Uniform3f
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9Uniform3f(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform3f = reinterpret_cast<void (*)(GLint, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::Uniform3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform3fv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3fv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::Uniform3fv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10Uniform3fv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform3fv = reinterpret_cast<void (*)(GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctionsPrivate::Functions::Uniform3i
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform3i(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3i);
}

//  writes the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctionsPrivate::Functions::Uniform3i
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9Uniform3i(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform3i = reinterpret_cast<void (*)(GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctionsPrivate::Functions::Uniform3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform3iv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3iv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctionsPrivate::Functions::Uniform3iv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10Uniform3iv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform3iv = reinterpret_cast<void (*)(GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::Uniform4f
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform4f(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4f);
}

//  writes the data member void (*)(GLint, GLfloat, GLfloat, GLfloat,
//      GLfloat) QOpenGLFunctionsPrivate::Functions::Uniform4f
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9Uniform4f(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform4f = reinterpret_cast<void (*)(GLint, GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::Uniform4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform4fv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4fv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::Uniform4fv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10Uniform4fv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform4fv = reinterpret_cast<void (*)(GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint, GLint, GLint)
//      QOpenGLFunctionsPrivate::Functions::Uniform4i
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions9Uniform4i(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4i);
}

//  writes the data member void (*)(GLint, GLint, GLint, GLint, GLint)
//      QOpenGLFunctionsPrivate::Functions::Uniform4i
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions9Uniform4i(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform4i = reinterpret_cast<void (*)(GLint, GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctionsPrivate::Functions::Uniform4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10Uniform4iv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4iv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLint *)
//      QOpenGLFunctionsPrivate::Functions::Uniform4iv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10Uniform4iv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->Uniform4iv = reinterpret_cast<void (*)(GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctionsPrivate::Functions::UniformMatrix2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions16UniformMatrix2fv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix2fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctionsPrivate::Functions::UniformMatrix2fv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions16UniformMatrix2fv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->UniformMatrix2fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctionsPrivate::Functions::UniformMatrix3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions16UniformMatrix3fv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix3fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctionsPrivate::Functions::UniformMatrix3fv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions16UniformMatrix3fv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->UniformMatrix3fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctionsPrivate::Functions::UniformMatrix4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions16UniformMatrix4fv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix4fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctionsPrivate::Functions::UniformMatrix4fv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions16UniformMatrix4fv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->UniformMatrix4fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::UseProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10UseProgram(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->UseProgram);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::UseProgram
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10UseProgram(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->UseProgram = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::ValidateProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions15ValidateProgram(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ValidateProgram);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctionsPrivate::Functions::ValidateProgram
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions15ValidateProgram(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->ValidateProgram = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib1f
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions14VertexAttrib1f(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1f);
}

//  writes the data member void (*)(GLuint, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib1f
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions14VertexAttrib1f(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttrib1f = reinterpret_cast<void (*)(GLuint, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib1fv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions15VertexAttrib1fv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib1fv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions15VertexAttrib1fv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttrib1fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib2f
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions14VertexAttrib2f(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2f);
}

//  writes the data member void (*)(GLuint, GLfloat, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib2f
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions14VertexAttrib2f(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttrib2f = reinterpret_cast<void (*)(GLuint, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions15VertexAttrib2fv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib2fv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions15VertexAttrib2fv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttrib2fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib3f
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions14VertexAttrib3f(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3f);
}

//  writes the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib3f
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions14VertexAttrib3f(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttrib3f = reinterpret_cast<void (*)(GLuint, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions15VertexAttrib3fv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib3fv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions15VertexAttrib3fv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttrib3fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
//      GLfloat) QOpenGLFunctionsPrivate::Functions::VertexAttrib4f
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions14VertexAttrib4f(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4f);
}

//  writes the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
//      GLfloat) QOpenGLFunctionsPrivate::Functions::VertexAttrib4f
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions14VertexAttrib4f(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttrib4f = reinterpret_cast<void (*)(GLuint, GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions15VertexAttrib4fv(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctionsPrivate::Functions::VertexAttrib4fv
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions15VertexAttrib4fv(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttrib4fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLboolean, GLsizei,
//      const void *) QOpenGLFunctionsPrivate::Functions::VertexAttribPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions19VertexAttribPointer(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribPointer);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLboolean,
//      GLsizei, const void *)
//      QOpenGLFunctionsPrivate::Functions::VertexAttribPointer
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions19VertexAttribPointer(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->VertexAttribPointer = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLboolean, GLsizei, const void *)>(value);
}

//  reads the data member void (*)(GLdouble)
//      QOpenGLFunctionsPrivate::Functions::ClearDepth
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10ClearDepth(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->ClearDepth);
}

//  writes the data member void (*)(GLdouble)
//      QOpenGLFunctionsPrivate::Functions::ClearDepth
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10ClearDepth(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->ClearDepth = reinterpret_cast<void (*)(GLdouble)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctionsPrivate::Functions::DepthRange
extern "C" Q_DECL_EXPORT
void *ritual_get_23QOpenGLFunctionsPrivate9Functions10DepthRange(
    QOpenGLFunctionsPrivate::Functions *self) {
  return reinterpret_cast<void *>(self->DepthRange);
}

//  writes the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctionsPrivate::Functions::DepthRange
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLFunctionsPrivate9Functions10DepthRange(
    QOpenGLFunctionsPrivate::Functions *self,
    void *value) {
  self->DepthRange = reinterpret_cast<void (*)(GLdouble, GLdouble)>(value);
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)

//  the QMetaType of QOpenGLFunctionsPrivate::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctionsPrivate_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctionsPrivate::Functions>());
}

#endif  // !defined(QT_NO_OPENGL)
