//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_2_0_DeprecatedBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackend9FunctionsD1Ev(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_2_0_DeprecatedBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_2_0_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_2_0_DeprecatedBackend::Functions();
}

//  QOpenGLFunctions_2_0_DeprecatedBackend::Functions::Functions(const
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_2_0_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_2_0_DeprecatedBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_2_0_DeprecatedBackend::Functions *other) {
  return new QOpenGLFunctions_2_0_DeprecatedBackend::Functions(*other);
}

//  reads the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4usv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4usv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4usv);
}

//  writes the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4usv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4usv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4usv = reinterpret_cast<void (*)(GLuint, const GLushort *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4uiv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4uiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4uiv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4uiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4ubv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4ubv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4ubv);
}

//  writes the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4ubv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4ubv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4ubv = reinterpret_cast<void (*)(GLuint, const GLubyte *)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib4sv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4sv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib4sv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4sv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, GLshort, GLshort, GLshort,
//      GLshort)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib4s(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4s);
}

//  writes the data member void (*)(GLuint, GLshort, GLshort, GLshort,
//      GLshort)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib4s(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4s = reinterpret_cast<void (*)(GLuint, GLshort, GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib4iv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4iv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib4iv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4iv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib4fv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib4fv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
//      GLfloat)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib4f(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4f);
}

//  writes the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
//      GLfloat)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib4f(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4f = reinterpret_cast<void (*)(GLuint, GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib4dv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib4dv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble,
//      GLdouble)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib4d(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4d);
}

//  writes the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble,
//      GLdouble)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib4d(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4d = reinterpret_cast<void (*)(GLuint, GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4bv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib4bv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4bv);
}

//  writes the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4bv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib4bv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4bv = reinterpret_cast<void (*)(GLuint, const GLbyte *)>(value);
}

//  reads the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nusv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions17VertexAttrib4Nusv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nusv);
}

//  writes the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nusv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions17VertexAttrib4Nusv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nusv = reinterpret_cast<void (*)(GLuint, const GLushort *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions17VertexAttrib4Nuiv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nuiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nuiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions17VertexAttrib4Nuiv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nuiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nubv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions17VertexAttrib4Nubv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nubv);
}

//  writes the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nubv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions17VertexAttrib4Nubv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nubv = reinterpret_cast<void (*)(GLuint, const GLubyte *)>(value);
}

//  reads the data member void (*)(GLuint, GLubyte, GLubyte, GLubyte,
//      GLubyte)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nub
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4Nub(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nub);
}

//  writes the data member void (*)(GLuint, GLubyte, GLubyte, GLubyte,
//      GLubyte)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nub
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4Nub(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nub = reinterpret_cast<void (*)(GLuint, GLubyte, GLubyte, GLubyte, GLubyte)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nsv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4Nsv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nsv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nsv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4Nsv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nsv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Niv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4Niv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Niv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Niv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4Niv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Niv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nbv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4Nbv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib4Nbv);
}

//  writes the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib4Nbv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions16VertexAttrib4Nbv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib4Nbv = reinterpret_cast<void (*)(GLuint, const GLbyte *)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib3sv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3sv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib3sv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib3sv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib3s(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3s);
}

//  writes the data member void (*)(GLuint, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib3s(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib3s = reinterpret_cast<void (*)(GLuint, GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib3fv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib3fv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib3fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib3f(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3f);
}

//  writes the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib3f(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib3f = reinterpret_cast<void (*)(GLuint, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib3dv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib3dv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib3dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib3d(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib3d);
}

//  writes the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib3d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib3d(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib3d = reinterpret_cast<void (*)(GLuint, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib2sv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2sv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib2sv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib2sv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, GLshort, GLshort)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib2s(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2s);
}

//  writes the data member void (*)(GLuint, GLshort, GLshort)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib2s(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib2s = reinterpret_cast<void (*)(GLuint, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib2fv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib2fv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib2fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib2f(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2f);
}

//  writes the data member void (*)(GLuint, GLfloat, GLfloat)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib2f(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib2f = reinterpret_cast<void (*)(GLuint, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib2dv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib2dv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib2dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble, GLdouble)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib2d(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib2d);
}

//  writes the data member void (*)(GLuint, GLdouble, GLdouble)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib2d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib2d(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib2d = reinterpret_cast<void (*)(GLuint, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib1sv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1sv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib1sv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib1sv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, GLshort)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib1s(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1s);
}

//  writes the data member void (*)(GLuint, GLshort)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib1s(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib1s = reinterpret_cast<void (*)(GLuint, GLshort)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib1fv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1fv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib1fv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib1fv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib1f(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1f);
}

//  writes the data member void (*)(GLuint, GLfloat)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib1f(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib1f = reinterpret_cast<void (*)(GLuint, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib1dv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions15VertexAttrib1dv(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttrib1dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib1d(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttrib1d);
}

//  writes the data member void (*)(GLuint, GLdouble)
//      QOpenGLFunctions_2_0_DeprecatedBackend::Functions::VertexAttrib1d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_2_0_DeprecatedBackend9Functions14VertexAttrib1d(
    QOpenGLFunctions_2_0_DeprecatedBackend::Functions *self,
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

//  the QMetaType of QOpenGLFunctions_2_0_DeprecatedBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_2_0_DeprecatedBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_2_0_DeprecatedBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
