//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_4_0_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_4_0_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_4_0_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_0_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_0_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_4_0_CoreBackend::Functions();
}

//  QOpenGLFunctions_4_0_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_4_0_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_0_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_0_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_4_0_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_4_0_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetQueryIndexediv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions17GetQueryIndexediv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetQueryIndexediv);
}

//  writes the data member void (*)(GLenum, GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetQueryIndexediv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions17GetQueryIndexediv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->GetQueryIndexediv = reinterpret_cast<void (*)(GLenum, GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::EndQueryIndexed
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions15EndQueryIndexed(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EndQueryIndexed);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::EndQueryIndexed
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions15EndQueryIndexed(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->EndQueryIndexed = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BeginQueryIndexed
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions17BeginQueryIndexed(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BeginQueryIndexed);
}

//  writes the data member void (*)(GLenum, GLuint, GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BeginQueryIndexed
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions17BeginQueryIndexed(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->BeginQueryIndexed = reinterpret_cast<void (*)(GLenum, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawTransformFeedbackStr
//      eam
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions27DrawTransformFeedbackStream(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawTransformFeedbackStream);
}

//  writes the data member void (*)(GLenum, GLuint, GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawTransformFeedbackStr
//      eam
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions27DrawTransformFeedbackStream(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->DrawTransformFeedbackStream = reinterpret_cast<void (*)(GLenum, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions21DrawTransformFeedback(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawTransformFeedback);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions21DrawTransformFeedback(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->DrawTransformFeedback = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_4_0_CoreBackend::Functions::ResumeTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions23ResumeTransformFeedback(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ResumeTransformFeedback);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_4_0_CoreBackend::Functions::ResumeTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions23ResumeTransformFeedback(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->ResumeTransformFeedback = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_4_0_CoreBackend::Functions::PauseTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions22PauseTransformFeedback(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PauseTransformFeedback);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_4_0_CoreBackend::Functions::PauseTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions22PauseTransformFeedback(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->PauseTransformFeedback = reinterpret_cast<void (*)()>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::IsTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions19IsTransformFeedback(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsTransformFeedback);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::IsTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions19IsTransformFeedback(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->IsTransformFeedback = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GenTransformFeedbacks
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions21GenTransformFeedbacks(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenTransformFeedbacks);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GenTransformFeedbacks
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions21GenTransformFeedbacks(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->GenTransformFeedbacks = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::DeleteTransformFeedbacks
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions24DeleteTransformFeedbacks(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteTransformFeedbacks);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::DeleteTransformFeedbacks
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions24DeleteTransformFeedbacks(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->DeleteTransformFeedbacks = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BindTransformFeedback
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions21BindTransformFeedback(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindTransformFeedback);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BindTransformFeedback
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions21BindTransformFeedback(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->BindTransformFeedback = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::PatchParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions16PatchParameterfv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PatchParameterfv);
}

//  writes the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::PatchParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions16PatchParameterfv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->PatchParameterfv = reinterpret_cast<void (*)(GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::PatchParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions15PatchParameteri(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PatchParameteri);
}

//  writes the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::PatchParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions15PatchParameteri(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->PatchParameteri = reinterpret_cast<void (*)(GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum, GLint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetProgramStageiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions17GetProgramStageiv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramStageiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum, GLint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetProgramStageiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions17GetProgramStageiv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramStageiv = reinterpret_cast<void (*)(GLuint, GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLuint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetUniformSubroutineuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions23GetUniformSubroutineuiv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformSubroutineuiv);
}

//  writes the data member void (*)(GLenum, GLint, GLuint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetUniformSubroutineuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions23GetUniformSubroutineuiv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->GetUniformSubroutineuiv = reinterpret_cast<void (*)(GLenum, GLint, GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformSubroutinesuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions21UniformSubroutinesuiv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformSubroutinesuiv);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::UniformSubroutinesuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions21UniformSubroutinesuiv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformSubroutinesuiv = reinterpret_cast<void (*)(GLenum, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei
//      *, GLchar *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetActiveSubroutineName
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions23GetActiveSubroutineName(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveSubroutineName);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei
//      *, GLchar *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetActiveSubroutineName
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions23GetActiveSubroutineName(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->GetActiveSubroutineName = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei
//      *, GLchar *) QOpenGLFunctions_4_0_CoreBackend::Functions::GetActiveSu
//      broutineUniformName
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions30GetActiveSubroutineUniformName(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveSubroutineUniformName);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei
//      *, GLchar *) QOpenGLFunctions_4_0_CoreBackend::Functions::GetActiveSu
//      broutineUniformName
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions30GetActiveSubroutineUniformName(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->GetActiveSubroutineUniformName = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetActiveSubroutineUnifo
//      rmiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions28GetActiveSubroutineUniformiv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetActiveSubroutineUniformiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetActiveSubroutineUnifo
//      rmiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions28GetActiveSubroutineUniformiv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->GetActiveSubroutineUniformiv = reinterpret_cast<void (*)(GLuint, GLenum, GLuint, GLenum, GLint *)>(value);
}

//  reads the data member GLuint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetSubroutineIndex
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18GetSubroutineIndex(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetSubroutineIndex);
}

//  writes the data member GLuint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetSubroutineIndex
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions18GetSubroutineIndex(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->GetSubroutineIndex = reinterpret_cast<GLuint (*)(GLuint, GLenum, const GLchar *)>(value);
}

//  reads the data member GLint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetSubroutineUniformLoca
//      tion
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions28GetSubroutineUniformLocation(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetSubroutineUniformLocation);
}

//  writes the data member GLint (*)(GLuint, GLenum, const GLchar *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetSubroutineUniformLoca
//      tion
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions28GetSubroutineUniformLocation(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->GetSubroutineUniformLocation = reinterpret_cast<GLint (*)(GLuint, GLenum, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLdouble *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetUniformdv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions12GetUniformdv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetUniformdv);
}

//  writes the data member void (*)(GLuint, GLint, GLdouble *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::GetUniformdv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions12GetUniformdv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->GetUniformdv = reinterpret_cast<void (*)(GLuint, GLint, GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4x3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix4x3dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix4x3dv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4x3dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix4x3dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix4x3dv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4x2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix4x2dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix4x2dv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4x2dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix4x2dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix4x2dv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3x4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix3x4dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix3x4dv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3x4dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix3x4dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix3x4dv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3x2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix3x2dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix3x2dv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3x2dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix3x2dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix3x2dv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2x4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix2x4dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix2x4dv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2x4dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix2x4dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix2x4dv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2x3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix2x3dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix2x3dv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2x3dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions18UniformMatrix2x3dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix2x3dv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions16UniformMatrix4dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix4dv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix4dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions16UniformMatrix4dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix4dv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions16UniformMatrix3dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix3dv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix3dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions16UniformMatrix3dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix3dv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions16UniformMatrix2dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix2dv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLdouble
//      *) QOpenGLFunctions_4_0_CoreBackend::Functions::UniformMatrix2dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions16UniformMatrix2dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix2dv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform4dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4dv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform4dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform4dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform4dv = reinterpret_cast<void (*)(GLint, GLsizei, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform3dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3dv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform3dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform3dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform3dv = reinterpret_cast<void (*)(GLint, GLsizei, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform2dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2dv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform2dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform2dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform2dv = reinterpret_cast<void (*)(GLint, GLsizei, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform1dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform1dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1dv);
}

//  writes the data member void (*)(GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform1dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions10Uniform1dv(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform1dv = reinterpret_cast<void (*)(GLint, GLsizei, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLint, GLdouble, GLdouble, GLdouble,
//      GLdouble) QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform4d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform4d(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform4d);
}

//  writes the data member void (*)(GLint, GLdouble, GLdouble, GLdouble,
//      GLdouble) QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform4d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform4d(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform4d = reinterpret_cast<void (*)(GLint, GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLint, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform3d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform3d(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform3d);
}

//  writes the data member void (*)(GLint, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform3d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform3d(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform3d = reinterpret_cast<void (*)(GLint, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLint, GLdouble, GLdouble)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform2d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform2d(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform2d);
}

//  writes the data member void (*)(GLint, GLdouble, GLdouble)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform2d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform2d(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform2d = reinterpret_cast<void (*)(GLint, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLint, GLdouble)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform1d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform1d(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Uniform1d);
}

//  writes the data member void (*)(GLint, GLdouble)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::Uniform1d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions9Uniform1d(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->Uniform1d = reinterpret_cast<void (*)(GLint, GLdouble)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawElementsIndirect
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions20DrawElementsIndirect(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElementsIndirect);
}

//  writes the data member void (*)(GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawElementsIndirect
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions20DrawElementsIndirect(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->DrawElementsIndirect = reinterpret_cast<void (*)(GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, const GLvoid *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawArraysIndirect
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18DrawArraysIndirect(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawArraysIndirect);
}

//  writes the data member void (*)(GLenum, const GLvoid *)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::DrawArraysIndirect
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions18DrawArraysIndirect(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->DrawArraysIndirect = reinterpret_cast<void (*)(GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum, GLenum, GLenum)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendFuncSeparatei
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions18BlendFuncSeparatei(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BlendFuncSeparatei);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum, GLenum, GLenum)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendFuncSeparatei
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions18BlendFuncSeparatei(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->BlendFuncSeparatei = reinterpret_cast<void (*)(GLuint, GLenum, GLenum, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendFunci
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions10BlendFunci(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BlendFunci);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendFunci
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions10BlendFunci(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->BlendFunci = reinterpret_cast<void (*)(GLuint, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLenum)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendEquationSeparatei
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions22BlendEquationSeparatei(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BlendEquationSeparatei);
}

//  writes the data member void (*)(GLuint, GLenum, GLenum)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendEquationSeparatei
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions22BlendEquationSeparatei(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->BlendEquationSeparatei = reinterpret_cast<void (*)(GLuint, GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendEquationi
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions14BlendEquationi(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BlendEquationi);
}

//  writes the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::BlendEquationi
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions14BlendEquationi(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->BlendEquationi = reinterpret_cast<void (*)(GLuint, GLenum)>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::MinSampleShading
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_0_CoreBackend9Functions16MinSampleShading(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MinSampleShading);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLFunctions_4_0_CoreBackend::Functions::MinSampleShading
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_0_CoreBackend9Functions16MinSampleShading(
    QOpenGLFunctions_4_0_CoreBackend::Functions *self,
    void *value) {
  self->MinSampleShading = reinterpret_cast<void (*)(GLfloat)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_4_0_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_4_0_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_4_0_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
