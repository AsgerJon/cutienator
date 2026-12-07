//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_1_0_DeprecatedBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_1_0_DeprecatedBackend9FunctionsD1Ev(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_0_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_1_0_DeprecatedBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_1_0_DeprecatedBackend::Functions();
}

//  QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Functions(const
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_0_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_1_0_DeprecatedBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_1_0_DeprecatedBackend::Functions *other) {
  return new QOpenGLFunctions_1_0_DeprecatedBackend::Functions(*other);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translatef
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10Translatef(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Translatef);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translatef
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10Translatef(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Translatef = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translated
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10Translated(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Translated);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Translated
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10Translated(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Translated = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scalef
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Scalef(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Scalef);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scalef
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Scalef(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Scalef = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scaled
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Scaled(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Scaled);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Scaled
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Scaled(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Scaled = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotatef
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Rotatef(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Rotatef);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotatef
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Rotatef(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Rotatef = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotated
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Rotated(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Rotated);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rotated
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Rotated(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Rotated = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushMatrix
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10PushMatrix(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PushMatrix);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10PushMatrix(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PushMatrix = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopMatrix
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9PopMatrix(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PopMatrix);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9PopMatrix(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PopMatrix = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble,
//      GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Ortho
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Ortho(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Ortho);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble,
//      GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Ortho
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Ortho(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Ortho = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixd
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11MultMatrixd(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultMatrixd);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixd
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11MultMatrixd(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultMatrixd = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11MultMatrixf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultMatrixf);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MultMatrixf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11MultMatrixf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultMatrixf = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MatrixMode
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10MatrixMode(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MatrixMode);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MatrixMode
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10MatrixMode(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->MatrixMode = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixd
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11LoadMatrixd(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LoadMatrixd);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixd
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11LoadMatrixd(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->LoadMatrixd = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11LoadMatrixf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LoadMatrixf);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadMatrixf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11LoadMatrixf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->LoadMatrixf = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadIdentity
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12LoadIdentity(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LoadIdentity);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadIdentity
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12LoadIdentity(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->LoadIdentity = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble,
//      GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Frustum
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Frustum(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Frustum);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble,
//      GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Frustum
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Frustum(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Frustum = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IsList
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6IsList(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsList);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IsList
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6IsList(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->IsList = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGeniv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11GetTexGeniv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexGeniv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGeniv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11GetTexGeniv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetTexGeniv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGenfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11GetTexGenfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexGenfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGenfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11GetTexGenfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetTexGenfv = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGendv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11GetTexGendv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexGendv);
}

//  writes the data member void (*)(GLenum, GLenum, GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexGendv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11GetTexGendv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetTexGendv = reinterpret_cast<void (*)(GLenum, GLenum, GLdouble *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnviv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11GetTexEnviv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexEnviv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnviv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11GetTexEnviv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetTexEnviv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnvfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11GetTexEnvfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetTexEnvfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetTexEnvfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11GetTexEnvfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetTexEnvfv = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLubyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPolygonStipple
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions17GetPolygonStipple(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetPolygonStipple);
}

//  writes the data member void (*)(GLubyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPolygonStipple
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions17GetPolygonStipple(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetPolygonStipple = reinterpret_cast<void (*)(GLubyte *)>(value);
}

//  reads the data member void (*)(GLenum, GLushort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapusv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14GetPixelMapusv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetPixelMapusv);
}

//  writes the data member void (*)(GLenum, GLushort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapusv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14GetPixelMapusv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetPixelMapusv = reinterpret_cast<void (*)(GLenum, GLushort *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14GetPixelMapuiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetPixelMapuiv);
}

//  writes the data member void (*)(GLenum, GLuint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapuiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14GetPixelMapuiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetPixelMapuiv = reinterpret_cast<void (*)(GLenum, GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13GetPixelMapfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetPixelMapfv);
}

//  writes the data member void (*)(GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetPixelMapfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13GetPixelMapfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetPixelMapfv = reinterpret_cast<void (*)(GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13GetMaterialiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetMaterialiv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13GetMaterialiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetMaterialiv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13GetMaterialfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetMaterialfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMaterialfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13GetMaterialfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetMaterialfv = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8GetMapiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetMapiv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8GetMapiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetMapiv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8GetMapfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetMapfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8GetMapfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetMapfv = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapdv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8GetMapdv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetMapdv);
}

//  writes the data member void (*)(GLenum, GLenum, GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetMapdv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8GetMapdv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetMapdv = reinterpret_cast<void (*)(GLenum, GLenum, GLdouble *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10GetLightiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetLightiv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10GetLightiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetLightiv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10GetLightfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetLightfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetLightfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10GetLightfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetLightfv = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetClipPlane
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12GetClipPlane(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetClipPlane);
}

//  writes the data member void (*)(GLenum, GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GetClipPlane
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12GetClipPlane(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetClipPlane = reinterpret_cast<void (*)(GLenum, GLdouble *)>(value);
}

//  reads the data member void (*)(GLsizei, GLsizei, GLenum, GLenum, const
//      GLvoid *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DrawPixels
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10DrawPixels(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawPixels);
}

//  writes the data member void (*)(GLsizei, GLsizei, GLenum, GLenum, const
//      GLvoid *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DrawPixels
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10DrawPixels(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->DrawPixels = reinterpret_cast<void (*)(GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLsizei, GLsizei, GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CopyPixels
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10CopyPixels(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyPixels);
}

//  writes the data member void (*)(GLint, GLint, GLsizei, GLsizei, GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CopyPixels
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10CopyPixels(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->CopyPixels = reinterpret_cast<void (*)(GLint, GLint, GLsizei, GLsizei, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLushort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapusv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11PixelMapusv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PixelMapusv);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLushort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapusv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11PixelMapusv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PixelMapusv = reinterpret_cast<void (*)(GLenum, GLsizei, const GLushort *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLuint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11PixelMapuiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PixelMapuiv);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLuint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapuiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11PixelMapuiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PixelMapuiv = reinterpret_cast<void (*)(GLenum, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10PixelMapfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PixelMapfv);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelMapfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10PixelMapfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PixelMapfv = reinterpret_cast<void (*)(GLenum, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelTransferi
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14PixelTransferi(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PixelTransferi);
}

//  writes the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelTransferi
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14PixelTransferi(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PixelTransferi = reinterpret_cast<void (*)(GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelTransferf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14PixelTransferf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PixelTransferf);
}

//  writes the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelTransferf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14PixelTransferf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PixelTransferf = reinterpret_cast<void (*)(GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelZoom
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9PixelZoom(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PixelZoom);
}

//  writes the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PixelZoom
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9PixelZoom(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PixelZoom = reinterpret_cast<void (*)(GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::AlphaFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9AlphaFunc(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->AlphaFunc);
}

//  writes the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::AlphaFunc
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9AlphaFunc(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->AlphaFunc = reinterpret_cast<void (*)(GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint2
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10EvalPoint2(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalPoint2);
}

//  writes the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint2
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10EvalPoint2(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalPoint2 = reinterpret_cast<void (*)(GLint, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh2
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9EvalMesh2(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalMesh2);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh2
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9EvalMesh2(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalMesh2 = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint1
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10EvalPoint1(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalPoint1);
}

//  writes the data member void (*)(GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalPoint1
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10EvalPoint1(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalPoint1 = reinterpret_cast<void (*)(GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh1
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9EvalMesh1(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalMesh1);
}

//  writes the data member void (*)(GLenum, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalMesh1
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9EvalMesh1(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalMesh1 = reinterpret_cast<void (*)(GLenum, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12EvalCoord2fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalCoord2fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12EvalCoord2fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalCoord2fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11EvalCoord2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalCoord2f);
}

//  writes the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11EvalCoord2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalCoord2f = reinterpret_cast<void (*)(GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12EvalCoord2dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalCoord2dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12EvalCoord2dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalCoord2dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11EvalCoord2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalCoord2d);
}

//  writes the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord2d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11EvalCoord2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalCoord2d = reinterpret_cast<void (*)(GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12EvalCoord1fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalCoord1fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12EvalCoord1fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalCoord1fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11EvalCoord1f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalCoord1f);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11EvalCoord1f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalCoord1f = reinterpret_cast<void (*)(GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12EvalCoord1dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalCoord1dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12EvalCoord1dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalCoord1dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11EvalCoord1d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EvalCoord1d);
}

//  writes the data member void (*)(GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EvalCoord1d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11EvalCoord1d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EvalCoord1d = reinterpret_cast<void (*)(GLdouble)>(value);
}

//  reads the data member void (*)(GLint, GLfloat, GLfloat, GLint, GLfloat,
//      GLfloat) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9MapGrid2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MapGrid2f);
}

//  writes the data member void (*)(GLint, GLfloat, GLfloat, GLint, GLfloat,
//      GLfloat) QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9MapGrid2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->MapGrid2f = reinterpret_cast<void (*)(GLint, GLfloat, GLfloat, GLint, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLdouble, GLdouble, GLint,
//      GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9MapGrid2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MapGrid2d);
}

//  writes the data member void (*)(GLint, GLdouble, GLdouble, GLint,
//      GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid2d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9MapGrid2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->MapGrid2d = reinterpret_cast<void (*)(GLint, GLdouble, GLdouble, GLint, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLint, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9MapGrid1f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MapGrid1f);
}

//  writes the data member void (*)(GLint, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9MapGrid1f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->MapGrid1f = reinterpret_cast<void (*)(GLint, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9MapGrid1d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MapGrid1d);
}

//  writes the data member void (*)(GLint, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::MapGrid1d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9MapGrid1d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->MapGrid1d = reinterpret_cast<void (*)(GLint, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat, GLfloat, GLint, GLint,
//      GLfloat, GLfloat, GLint, GLint, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Map2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Map2f);
}

//  writes the data member void (*)(GLenum, GLfloat, GLfloat, GLint, GLint,
//      GLfloat, GLfloat, GLint, GLint, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Map2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Map2f = reinterpret_cast<void (*)(GLenum, GLfloat, GLfloat, GLint, GLint, GLfloat, GLfloat, GLint, GLint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLdouble, GLdouble, GLint, GLint,
//      GLdouble, GLdouble, GLint, GLint, const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Map2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Map2d);
}

//  writes the data member void (*)(GLenum, GLdouble, GLdouble, GLint, GLint,
//      GLdouble, GLdouble, GLint, GLint, const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map2d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Map2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Map2d = reinterpret_cast<void (*)(GLenum, GLdouble, GLdouble, GLint, GLint, GLdouble, GLdouble, GLint, GLint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat, GLfloat, GLint, GLint,
//      const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Map1f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Map1f);
}

//  writes the data member void (*)(GLenum, GLfloat, GLfloat, GLint, GLint,
//      const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Map1f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Map1f = reinterpret_cast<void (*)(GLenum, GLfloat, GLfloat, GLint, GLint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLdouble, GLdouble, GLint, GLint,
//      const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Map1d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Map1d);
}

//  writes the data member void (*)(GLenum, GLdouble, GLdouble, GLint, GLint,
//      const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Map1d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Map1d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Map1d = reinterpret_cast<void (*)(GLenum, GLdouble, GLdouble, GLint, GLint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLbitfield)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushAttrib
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10PushAttrib(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PushAttrib);
}

//  writes the data member void (*)(GLbitfield)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushAttrib
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10PushAttrib(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PushAttrib = reinterpret_cast<void (*)(GLbitfield)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopAttrib
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9PopAttrib(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PopAttrib);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopAttrib
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9PopAttrib(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PopAttrib = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Accum
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Accum(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Accum);
}

//  writes the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Accum
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Accum(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Accum = reinterpret_cast<void (*)(GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IndexMask
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9IndexMask(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IndexMask);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::IndexMask
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9IndexMask(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->IndexMask = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearIndex
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10ClearIndex(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearIndex);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearIndex
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10ClearIndex(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->ClearIndex = reinterpret_cast<void (*)(GLfloat)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearAccum
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10ClearAccum(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearAccum);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClearAccum
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10ClearAccum(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->ClearAccum = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushName
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8PushName(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PushName);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PushName
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8PushName(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PushName = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopName
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7PopName(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PopName);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PopName
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7PopName(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PopName = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PassThrough
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11PassThrough(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PassThrough);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PassThrough
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11PassThrough(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PassThrough = reinterpret_cast<void (*)(GLfloat)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadName
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8LoadName(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LoadName);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LoadName
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8LoadName(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->LoadName = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::InitNames
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9InitNames(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->InitNames);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::InitNames
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9InitNames(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->InitNames = reinterpret_cast<void (*)()>(value);
}

//  reads the data member GLint (*)(GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RenderMode
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10RenderMode(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RenderMode);
}

//  writes the data member GLint (*)(GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RenderMode
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10RenderMode(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RenderMode = reinterpret_cast<GLint (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::SelectBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12SelectBuffer(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SelectBuffer);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::SelectBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12SelectBuffer(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->SelectBuffer = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::FeedbackBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14FeedbackBuffer(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FeedbackBuffer);
}

//  writes the data member void (*)(GLsizei, GLenum, GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::FeedbackBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14FeedbackBuffer(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->FeedbackBuffer = reinterpret_cast<void (*)(GLsizei, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeniv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8TexGeniv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexGeniv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeniv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8TexGeniv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexGeniv = reinterpret_cast<void (*)(GLenum, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeni
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7TexGeni(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexGeni);
}

//  writes the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGeni
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7TexGeni(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexGeni = reinterpret_cast<void (*)(GLenum, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8TexGenfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexGenfv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8TexGenfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexGenfv = reinterpret_cast<void (*)(GLenum, GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7TexGenf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexGenf);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGenf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7TexGenf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexGenf = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGendv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8TexGendv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexGendv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGendv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8TexGendv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexGendv = reinterpret_cast<void (*)(GLenum, GLenum, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGend
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7TexGend(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexGend);
}

//  writes the data member void (*)(GLenum, GLenum, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexGend
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7TexGend(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexGend = reinterpret_cast<void (*)(GLenum, GLenum, GLdouble)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnviv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8TexEnviv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexEnviv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnviv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8TexEnviv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexEnviv = reinterpret_cast<void (*)(GLenum, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvi
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7TexEnvi(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexEnvi);
}

//  writes the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvi
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7TexEnvi(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexEnvi = reinterpret_cast<void (*)(GLenum, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8TexEnvfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexEnvfv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8TexEnvfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexEnvfv = reinterpret_cast<void (*)(GLenum, GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7TexEnvf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexEnvf);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexEnvf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7TexEnvf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexEnvf = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ShadeModel
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10ShadeModel(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ShadeModel);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ShadeModel
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10ShadeModel(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->ShadeModel = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PolygonStipple
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14PolygonStipple(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PolygonStipple);
}

//  writes the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::PolygonStipple
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions14PolygonStipple(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->PolygonStipple = reinterpret_cast<void (*)(const GLubyte *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10Materialiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Materialiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10Materialiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Materialiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materiali
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Materiali(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Materiali);
}

//  writes the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materiali
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Materiali(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Materiali = reinterpret_cast<void (*)(GLenum, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10Materialfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Materialfv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10Materialfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Materialfv = reinterpret_cast<void (*)(GLenum, GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Materialf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Materialf);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Materialf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Materialf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Materialf = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLint, GLushort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LineStipple
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11LineStipple(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LineStipple);
}

//  writes the data member void (*)(GLint, GLushort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LineStipple
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11LineStipple(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->LineStipple = reinterpret_cast<void (*)(GLint, GLushort)>(value);
}

//  reads the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeliv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12LightModeliv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LightModeliv);
}

//  writes the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeliv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12LightModeliv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->LightModeliv = reinterpret_cast<void (*)(GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeli
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11LightModeli(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LightModeli);
}

//  writes the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModeli
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11LightModeli(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->LightModeli = reinterpret_cast<void (*)(GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12LightModelfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LightModelfv);
}

//  writes the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12LightModelfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->LightModelfv = reinterpret_cast<void (*)(GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11LightModelf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LightModelf);
}

//  writes the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::LightModelf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11LightModelf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->LightModelf = reinterpret_cast<void (*)(GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Lightiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Lightiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Lightiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Lightiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lighti
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Lighti(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Lighti);
}

//  writes the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lighti
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Lighti(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Lighti = reinterpret_cast<void (*)(GLenum, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Lightfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Lightfv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Lightfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Lightfv = reinterpret_cast<void (*)(GLenum, GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Lightf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Lightf);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Lightf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Lightf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Lightf = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Fogiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Fogiv);
}

//  writes the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Fogiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Fogiv = reinterpret_cast<void (*)(GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogi
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions4Fogi(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Fogi);
}

//  writes the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogi
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions4Fogi(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Fogi = reinterpret_cast<void (*)(GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Fogfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Fogfv);
}

//  writes the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Fogfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Fogfv = reinterpret_cast<void (*)(GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions4Fogf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Fogf);
}

//  writes the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Fogf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions4Fogf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Fogf = reinterpret_cast<void (*)(GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ColorMaterial
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13ColorMaterial(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorMaterial);
}

//  writes the data member void (*)(GLenum, GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ColorMaterial
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions13ColorMaterial(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->ColorMaterial = reinterpret_cast<void (*)(GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClipPlane
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9ClipPlane(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClipPlane);
}

//  writes the data member void (*)(GLenum, const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ClipPlane
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9ClipPlane(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->ClipPlane = reinterpret_cast<void (*)(GLenum, const GLdouble *)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex4sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex4sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex4sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex4sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex4s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex4s);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex4s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex4s = reinterpret_cast<void (*)(GLshort, GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex4iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex4iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex4iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex4iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex4i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex4i);
}

//  writes the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex4i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex4i = reinterpret_cast<void (*)(GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex4fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex4fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex4fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex4fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex4f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex4f);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex4f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex4f = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex4dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex4dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex4dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex4dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex4d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex4d);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex4d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex4d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex4d = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex3sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex3sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex3sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex3sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex3s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex3s);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex3s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex3s = reinterpret_cast<void (*)(GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex3iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex3iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex3iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex3iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex3i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex3i);
}

//  writes the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex3i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex3i = reinterpret_cast<void (*)(GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex3fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex3fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex3fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex3fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex3f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex3f);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex3f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex3f = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex3dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex3dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex3dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex3dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex3d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex3d);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex3d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex3d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex3d = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex2sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex2sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex2sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex2sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex2s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex2s);
}

//  writes the data member void (*)(GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex2s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex2s = reinterpret_cast<void (*)(GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex2iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex2iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex2iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex2iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex2i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex2i);
}

//  writes the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex2i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex2i = reinterpret_cast<void (*)(GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex2fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex2fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex2fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex2fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex2f);
}

//  writes the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex2f = reinterpret_cast<void (*)(GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex2dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex2dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Vertex2dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex2dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Vertex2d);
}

//  writes the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Vertex2d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Vertex2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Vertex2d = reinterpret_cast<void (*)(GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord4sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord4sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord4sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord4sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord4s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord4s);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord4s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord4s = reinterpret_cast<void (*)(GLshort, GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord4iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord4iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord4iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord4iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord4i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord4i);
}

//  writes the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord4i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord4i = reinterpret_cast<void (*)(GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord4fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord4fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord4fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord4fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord4f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord4f);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord4f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord4f = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord4dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord4dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord4dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord4dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord4d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord4d);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord4d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord4d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord4d = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord3sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord3sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord3sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord3sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord3s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord3s);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord3s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord3s = reinterpret_cast<void (*)(GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord3iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord3iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord3iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord3iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord3i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord3i);
}

//  writes the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord3i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord3i = reinterpret_cast<void (*)(GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord3fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord3fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord3fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord3fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord3f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord3f);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord3f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord3f = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord3dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord3dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord3dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord3dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord3d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord3d);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord3d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord3d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord3d = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord2sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord2sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord2sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord2sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord2s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord2s);
}

//  writes the data member void (*)(GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord2s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord2s = reinterpret_cast<void (*)(GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord2iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord2iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord2iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord2iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord2i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord2i);
}

//  writes the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord2i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord2i = reinterpret_cast<void (*)(GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord2fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord2fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord2fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord2fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord2f);
}

//  writes the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord2f = reinterpret_cast<void (*)(GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord2dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord2dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord2dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord2dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord2d);
}

//  writes the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord2d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord2d = reinterpret_cast<void (*)(GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord1sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord1sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord1sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord1sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord1s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord1s);
}

//  writes the data member void (*)(GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord1s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord1s = reinterpret_cast<void (*)(GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord1iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord1iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord1iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord1iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord1i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord1i);
}

//  writes the data member void (*)(GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord1i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord1i = reinterpret_cast<void (*)(GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord1fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord1fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord1fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord1fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord1f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord1f);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord1f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord1f = reinterpret_cast<void (*)(GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord1dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord1dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11TexCoord1dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord1dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord1d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoord1d);
}

//  writes the data member void (*)(GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::TexCoord1d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions10TexCoord1d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoord1d = reinterpret_cast<void (*)(GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *, const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectsv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Rectsv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Rectsv);
}

//  writes the data member void (*)(const GLshort *, const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectsv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Rectsv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Rectsv = reinterpret_cast<void (*)(const GLshort *, const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rects
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Rects(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Rects);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rects
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Rects(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Rects = reinterpret_cast<void (*)(GLshort, GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Rectiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Rectiv);
}

//  writes the data member void (*)(const GLint *, const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Rectiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Rectiv = reinterpret_cast<void (*)(const GLint *, const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Recti
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Recti(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Recti);
}

//  writes the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Recti
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Recti(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Recti = reinterpret_cast<void (*)(GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Rectfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Rectfv);
}

//  writes the data member void (*)(const GLfloat *, const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Rectfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Rectfv = reinterpret_cast<void (*)(const GLfloat *, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Rectf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Rectf);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Rectf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Rectf = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *, const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectdv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Rectdv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Rectdv);
}

//  writes the data member void (*)(const GLdouble *, const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectdv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Rectdv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Rectdv = reinterpret_cast<void (*)(const GLdouble *, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectd
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Rectd(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Rectd);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Rectd
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Rectd(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Rectd = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos4sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos4sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos4sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos4sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos4s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos4s);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos4s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos4s = reinterpret_cast<void (*)(GLshort, GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos4iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos4iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos4iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos4iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos4i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos4i);
}

//  writes the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos4i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos4i = reinterpret_cast<void (*)(GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos4fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos4fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos4fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos4fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos4f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos4f);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos4f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos4f = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos4dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos4dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos4dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos4dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos4d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos4d);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos4d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos4d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos4d = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos3sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos3sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos3sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos3sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos3s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos3s);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos3s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos3s = reinterpret_cast<void (*)(GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos3iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos3iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos3iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos3iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos3i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos3i);
}

//  writes the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos3i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos3i = reinterpret_cast<void (*)(GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos3fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos3fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos3fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos3fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos3f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos3f);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos3f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos3f = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos3dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos3dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos3dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos3dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos3d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos3d);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos3d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos3d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos3d = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos2sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos2sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos2sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos2sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos2s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos2s);
}

//  writes the data member void (*)(GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos2s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos2s = reinterpret_cast<void (*)(GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos2iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos2iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos2iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos2iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos2i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos2i);
}

//  writes the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos2i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos2i = reinterpret_cast<void (*)(GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos2fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos2fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos2fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos2fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos2f);
}

//  writes the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos2f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos2f = reinterpret_cast<void (*)(GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos2dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos2dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions12RasterPos2dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos2dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->RasterPos2d);
}

//  writes the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::RasterPos2d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11RasterPos2d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->RasterPos2d = reinterpret_cast<void (*)(GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Normal3sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Normal3sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Normal3sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Normal3sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Normal3s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Normal3s);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Normal3s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Normal3s = reinterpret_cast<void (*)(GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Normal3iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Normal3iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Normal3iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Normal3iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Normal3i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Normal3i);
}

//  writes the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Normal3i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Normal3i = reinterpret_cast<void (*)(GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Normal3fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Normal3fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Normal3fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Normal3fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Normal3f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Normal3f);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Normal3f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Normal3f = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Normal3dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Normal3dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Normal3dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Normal3dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Normal3d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Normal3d);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Normal3d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Normal3d = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLbyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3bv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Normal3bv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Normal3bv);
}

//  writes the data member void (*)(const GLbyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3bv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Normal3bv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Normal3bv = reinterpret_cast<void (*)(const GLbyte *)>(value);
}

//  reads the data member void (*)(GLbyte, GLbyte, GLbyte)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3b
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Normal3b(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Normal3b);
}

//  writes the data member void (*)(GLbyte, GLbyte, GLbyte)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Normal3b
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Normal3b(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Normal3b = reinterpret_cast<void (*)(GLbyte, GLbyte, GLbyte)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexsv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Indexsv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexsv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexsv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Indexsv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Indexsv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexs
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Indexs(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexs);
}

//  writes the data member void (*)(GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexs
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Indexs(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Indexs = reinterpret_cast<void (*)(GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Indexiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexiv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Indexiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Indexiv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexi
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Indexi(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexi);
}

//  writes the data member void (*)(GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexi
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Indexi(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Indexi = reinterpret_cast<void (*)(GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Indexfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexfv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Indexfv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Indexfv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Indexf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexf);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Indexf(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Indexf = reinterpret_cast<void (*)(GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexdv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Indexdv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexdv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexdv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Indexdv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Indexdv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexd
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Indexd(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexd);
}

//  writes the data member void (*)(GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Indexd
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Indexd(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Indexd = reinterpret_cast<void (*)(GLdouble)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::End
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions3End(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->End);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::End
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions3End(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->End = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(const GLboolean *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlagv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9EdgeFlagv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EdgeFlagv);
}

//  writes the data member void (*)(const GLboolean *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlagv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9EdgeFlagv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EdgeFlagv = reinterpret_cast<void (*)(const GLboolean *)>(value);
}

//  reads the data member void (*)(GLboolean)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlag
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8EdgeFlag(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EdgeFlag);
}

//  writes the data member void (*)(GLboolean)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EdgeFlag
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8EdgeFlag(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EdgeFlag = reinterpret_cast<void (*)(GLboolean)>(value);
}

//  reads the data member void (*)(const GLushort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4usv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color4usv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4usv);
}

//  writes the data member void (*)(const GLushort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4usv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color4usv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4usv = reinterpret_cast<void (*)(const GLushort *)>(value);
}

//  reads the data member void (*)(GLushort, GLushort, GLushort, GLushort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4us
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4us(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4us);
}

//  writes the data member void (*)(GLushort, GLushort, GLushort, GLushort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4us
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4us(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4us = reinterpret_cast<void (*)(GLushort, GLushort, GLushort, GLushort)>(value);
}

//  reads the data member void (*)(const GLuint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color4uiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4uiv);
}

//  writes the data member void (*)(const GLuint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color4uiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4uiv = reinterpret_cast<void (*)(const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4ui(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4ui);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4ui(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4ui = reinterpret_cast<void (*)(GLuint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ubv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color4ubv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4ubv);
}

//  writes the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ubv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color4ubv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4ubv = reinterpret_cast<void (*)(const GLubyte *)>(value);
}

//  reads the data member void (*)(GLubyte, GLubyte, GLubyte, GLubyte)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ub
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4ub(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4ub);
}

//  writes the data member void (*)(GLubyte, GLubyte, GLubyte, GLubyte)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4ub
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4ub(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4ub = reinterpret_cast<void (*)(GLubyte, GLubyte, GLubyte, GLubyte)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color4s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4s);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color4s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4s = reinterpret_cast<void (*)(GLshort, GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color4i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4i);
}

//  writes the data member void (*)(GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color4i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4i = reinterpret_cast<void (*)(GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color4f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4f);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color4f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4f = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color4d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4d);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color4d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4d = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLbyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4bv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4bv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4bv);
}

//  writes the data member void (*)(const GLbyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4bv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color4bv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4bv = reinterpret_cast<void (*)(const GLbyte *)>(value);
}

//  reads the data member void (*)(GLbyte, GLbyte, GLbyte, GLbyte)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4b
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color4b(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color4b);
}

//  writes the data member void (*)(GLbyte, GLbyte, GLbyte, GLbyte)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color4b
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color4b(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color4b = reinterpret_cast<void (*)(GLbyte, GLbyte, GLbyte, GLbyte)>(value);
}

//  reads the data member void (*)(const GLushort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3usv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color3usv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3usv);
}

//  writes the data member void (*)(const GLushort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3usv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color3usv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3usv = reinterpret_cast<void (*)(const GLushort *)>(value);
}

//  reads the data member void (*)(GLushort, GLushort, GLushort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3us
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3us(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3us);
}

//  writes the data member void (*)(GLushort, GLushort, GLushort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3us
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3us(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3us = reinterpret_cast<void (*)(GLushort, GLushort, GLushort)>(value);
}

//  reads the data member void (*)(const GLuint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color3uiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3uiv);
}

//  writes the data member void (*)(const GLuint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color3uiv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3uiv = reinterpret_cast<void (*)(const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3ui(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3ui);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3ui(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3ui = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ubv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color3ubv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3ubv);
}

//  writes the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ubv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9Color3ubv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3ubv = reinterpret_cast<void (*)(const GLubyte *)>(value);
}

//  reads the data member void (*)(GLubyte, GLubyte, GLubyte)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ub
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3ub(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3ub);
}

//  writes the data member void (*)(GLubyte, GLubyte, GLubyte)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3ub
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3ub(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3ub = reinterpret_cast<void (*)(GLubyte, GLubyte, GLubyte)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3sv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color3s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3s);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color3s(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3s = reinterpret_cast<void (*)(GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3iv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color3i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3i);
}

//  writes the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color3i(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3i = reinterpret_cast<void (*)(GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3fv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color3f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3f);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color3f(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3f = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3dv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color3d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3d);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color3d(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3d = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLbyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3bv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3bv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3bv);
}

//  writes the data member void (*)(const GLbyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3bv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8Color3bv(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3bv = reinterpret_cast<void (*)(const GLbyte *)>(value);
}

//  reads the data member void (*)(GLbyte, GLbyte, GLbyte)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3b
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color3b(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Color3b);
}

//  writes the data member void (*)(GLbyte, GLbyte, GLbyte)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Color3b
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7Color3b(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Color3b = reinterpret_cast<void (*)(GLbyte, GLbyte, GLbyte)>(value);
}

//  reads the data member void (*)(GLsizei, GLsizei, GLfloat, GLfloat,
//      GLfloat, GLfloat, const GLubyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Bitmap
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Bitmap(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Bitmap);
}

//  writes the data member void (*)(GLsizei, GLsizei, GLfloat, GLfloat,
//      GLfloat, GLfloat, const GLubyte *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Bitmap
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions6Bitmap(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Bitmap = reinterpret_cast<void (*)(GLsizei, GLsizei, GLfloat, GLfloat, GLfloat, GLfloat, const GLubyte *)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Begin
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Begin(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Begin);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::Begin
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions5Begin(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->Begin = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ListBase
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8ListBase(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ListBase);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::ListBase
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8ListBase(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->ListBase = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member GLuint (*)(GLsizei)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GenLists
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8GenLists(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenLists);
}

//  writes the data member GLuint (*)(GLsizei)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::GenLists
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8GenLists(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->GenLists = reinterpret_cast<GLuint (*)(GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DeleteLists
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11DeleteLists(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteLists);
}

//  writes the data member void (*)(GLuint, GLsizei)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::DeleteLists
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions11DeleteLists(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->DeleteLists = reinterpret_cast<void (*)(GLuint, GLsizei)>(value);
}

//  reads the data member void (*)(GLsizei, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallLists
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9CallLists(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CallLists);
}

//  writes the data member void (*)(GLsizei, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallLists
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions9CallLists(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->CallLists = reinterpret_cast<void (*)(GLsizei, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallList
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8CallList(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CallList);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::CallList
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions8CallList(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->CallList = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EndList
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7EndList(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EndList);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::EndList
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7EndList(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->EndList = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::NewList
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7NewList(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NewList);
}

//  writes the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_1_0_DeprecatedBackend::Functions::NewList
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_0_DeprecatedBackend9Functions7NewList(
    QOpenGLFunctions_1_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->NewList = reinterpret_cast<void (*)(GLuint, GLenum)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_0_DeprecatedBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_0_DeprecatedBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_0_DeprecatedBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
