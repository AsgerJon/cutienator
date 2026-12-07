//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_1_4_DeprecatedBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackend9FunctionsD1Ev(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_4_DeprecatedBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_4_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_1_4_DeprecatedBackend::Functions();
}

//  QOpenGLFunctions_1_4_DeprecatedBackend::Functions::Functions(const
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_4_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_1_4_DeprecatedBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_1_4_DeprecatedBackend::Functions *other) {
  return new QOpenGLFunctions_1_4_DeprecatedBackend::Functions(*other);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos3sv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos3sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos3sv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos3sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos3s(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos3s);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos3s(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos3s = reinterpret_cast<void (*)(GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos3iv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos3iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos3iv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos3iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos3i(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos3i);
}

//  writes the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos3i(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos3i = reinterpret_cast<void (*)(GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos3fv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos3fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos3fv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos3fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos3f(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos3f);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos3f(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos3f = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos3dv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos3dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos3dv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos3dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos3d(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos3d);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos3d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos3d(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos3d = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos2sv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos2sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos2sv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos2sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos2s(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos2s);
}

//  writes the data member void (*)(GLshort, GLshort)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos2s(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos2s = reinterpret_cast<void (*)(GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos2iv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos2iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos2iv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos2iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos2i(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos2i);
}

//  writes the data member void (*)(GLint, GLint)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos2i(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos2i = reinterpret_cast<void (*)(GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos2fv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos2fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos2fv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos2fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos2f(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos2f);
}

//  writes the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos2f(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos2f = reinterpret_cast<void (*)(GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos2dv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos2dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions12WindowPos2dv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos2dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos2d(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WindowPos2d);
}

//  writes the data member void (*)(GLdouble, GLdouble)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::WindowPos2d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions11WindowPos2d(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->WindowPos2d = reinterpret_cast<void (*)(GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLint, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColorPoin
//      ter
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions21SecondaryColorPointer(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColorPointer);
}

//  writes the data member void (*)(GLint, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColorPoin
//      ter
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions21SecondaryColorPointer(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColorPointer = reinterpret_cast<void (*)(GLint, GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(const GLushort *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3usv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions18SecondaryColor3usv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3usv);
}

//  writes the data member void (*)(const GLushort *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3usv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions18SecondaryColor3usv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3usv = reinterpret_cast<void (*)(const GLushort *)>(value);
}

//  reads the data member void (*)(GLushort, GLushort, GLushort)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3us
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3us(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3us);
}

//  writes the data member void (*)(GLushort, GLushort, GLushort)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3us
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3us(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3us = reinterpret_cast<void (*)(GLushort, GLushort, GLushort)>(value);
}

//  reads the data member void (*)(const GLuint *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions18SecondaryColor3uiv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3uiv);
}

//  writes the data member void (*)(const GLuint *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions18SecondaryColor3uiv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3uiv = reinterpret_cast<void (*)(const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3ui(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3ui);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3ui(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3ui = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ubv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions18SecondaryColor3ubv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3ubv);
}

//  writes the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ubv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions18SecondaryColor3ubv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3ubv = reinterpret_cast<void (*)(const GLubyte *)>(value);
}

//  reads the data member void (*)(GLubyte, GLubyte, GLubyte)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ub
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3ub(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3ub);
}

//  writes the data member void (*)(GLubyte, GLubyte, GLubyte)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3ub
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3ub(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3ub = reinterpret_cast<void (*)(GLubyte, GLubyte, GLubyte)>(value);
}

//  reads the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3sv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3sv);
}

//  writes the data member void (*)(const GLshort *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3sv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3sv = reinterpret_cast<void (*)(const GLshort *)>(value);
}

//  reads the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16SecondaryColor3s(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3s);
}

//  writes the data member void (*)(GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16SecondaryColor3s(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3s = reinterpret_cast<void (*)(GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3iv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3iv);
}

//  writes the data member void (*)(const GLint *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3iv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3iv = reinterpret_cast<void (*)(const GLint *)>(value);
}

//  reads the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16SecondaryColor3i(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3i);
}

//  writes the data member void (*)(GLint, GLint, GLint)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16SecondaryColor3i(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3i = reinterpret_cast<void (*)(GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3fv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3fv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3fv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3fv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16SecondaryColor3f(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3f);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16SecondaryColor3f(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3f = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3dv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3dv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3dv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3dv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16SecondaryColor3d(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3d);
}

//  writes the data member void (*)(GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16SecondaryColor3d(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3d = reinterpret_cast<void (*)(GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(const GLbyte *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3bv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3bv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3bv);
}

//  writes the data member void (*)(const GLbyte *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3bv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions17SecondaryColor3bv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3bv = reinterpret_cast<void (*)(const GLbyte *)>(value);
}

//  reads the data member void (*)(GLbyte, GLbyte, GLbyte)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3b
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16SecondaryColor3b(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColor3b);
}

//  writes the data member void (*)(GLbyte, GLbyte, GLbyte)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::SecondaryColor3b
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions16SecondaryColor3b(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColor3b = reinterpret_cast<void (*)(GLbyte, GLbyte, GLbyte)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions15FogCoordPointer(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FogCoordPointer);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordPointer
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions15FogCoordPointer(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->FogCoordPointer = reinterpret_cast<void (*)(GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoorddv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions10FogCoorddv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FogCoorddv);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoorddv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions10FogCoorddv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->FogCoorddv = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(GLdouble)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordd
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions9FogCoordd(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FogCoordd);
}

//  writes the data member void (*)(GLdouble)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordd
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions9FogCoordd(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->FogCoordd = reinterpret_cast<void (*)(GLdouble)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions10FogCoordfv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FogCoordfv);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions10FogCoordfv(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->FogCoordfv = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions9FogCoordf(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FogCoordf);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLFunctions_1_4_DeprecatedBackend::Functions::FogCoordf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_4_DeprecatedBackend9Functions9FogCoordf(
    QOpenGLFunctions_1_4_DeprecatedBackend::Functions *self,
    void *value) {
  self->FogCoordf = reinterpret_cast<void (*)(GLfloat)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_4_DeprecatedBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_4_DeprecatedBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_4_DeprecatedBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
