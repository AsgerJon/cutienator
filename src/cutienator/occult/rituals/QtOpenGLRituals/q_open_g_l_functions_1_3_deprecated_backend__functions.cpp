//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_1_3_DeprecatedBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_1_3_DeprecatedBackend9FunctionsD1Ev(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_3_DeprecatedBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_3_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_1_3_DeprecatedBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_1_3_DeprecatedBackend::Functions();
}

//  QOpenGLFunctions_1_3_DeprecatedBackend::Functions::Functions(const
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_3_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_1_3_DeprecatedBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_1_3_DeprecatedBackend::Functions *other) {
  return new QOpenGLFunctions_1_3_DeprecatedBackend::Functions(*other);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultTransposeMatri
//      xd
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20MultTransposeMatrixd(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultTransposeMatrixd);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultTransposeMatri
//      xd
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20MultTransposeMatrixd(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultTransposeMatrixd = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultTransposeMatri
//      xf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20MultTransposeMatrixf(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultTransposeMatrixf);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultTransposeMatri
//      xf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20MultTransposeMatrixf(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultTransposeMatrixf = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::LoadTransposeMatri
//      xd
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20LoadTransposeMatrixd(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LoadTransposeMatrixd);
}

//  writes the data member void (*)(const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::LoadTransposeMatri
//      xd
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20LoadTransposeMatrixd(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->LoadTransposeMatrixd = reinterpret_cast<void (*)(const GLdouble *)>(value);
}

//  reads the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::LoadTransposeMatri
//      xf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20LoadTransposeMatrixf(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->LoadTransposeMatrixf);
}

//  writes the data member void (*)(const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::LoadTransposeMatri
//      xf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions20LoadTransposeMatrixf(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->LoadTransposeMatrixf = reinterpret_cast<void (*)(const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, const GLshort *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord4sv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord4sv);
}

//  writes the data member void (*)(GLenum, const GLshort *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord4sv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord4sv = reinterpret_cast<void (*)(GLenum, const GLshort *)>(value);
}

//  reads the data member void (*)(GLenum, GLshort, GLshort, GLshort,
//      GLshort)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord4s(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord4s);
}

//  writes the data member void (*)(GLenum, GLshort, GLshort, GLshort,
//      GLshort)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord4s(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord4s = reinterpret_cast<void (*)(GLenum, GLshort, GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord4iv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord4iv);
}

//  writes the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord4iv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord4iv = reinterpret_cast<void (*)(GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord4i(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord4i);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord4i(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord4i = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord4fv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord4fv);
}

//  writes the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord4fv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord4fv = reinterpret_cast<void (*)(GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat, GLfloat, GLfloat,
//      GLfloat)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord4f(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord4f);
}

//  writes the data member void (*)(GLenum, GLfloat, GLfloat, GLfloat,
//      GLfloat)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord4f(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord4f = reinterpret_cast<void (*)(GLenum, GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord4dv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord4dv);
}

//  writes the data member void (*)(GLenum, const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord4dv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord4dv = reinterpret_cast<void (*)(GLenum, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLenum, GLdouble, GLdouble, GLdouble,
//      GLdouble)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord4d(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord4d);
}

//  writes the data member void (*)(GLenum, GLdouble, GLdouble, GLdouble,
//      GLdouble)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord4d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord4d(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord4d = reinterpret_cast<void (*)(GLenum, GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLenum, const GLshort *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord3sv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord3sv);
}

//  writes the data member void (*)(GLenum, const GLshort *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord3sv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord3sv = reinterpret_cast<void (*)(GLenum, const GLshort *)>(value);
}

//  reads the data member void (*)(GLenum, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord3s(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord3s);
}

//  writes the data member void (*)(GLenum, GLshort, GLshort, GLshort)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord3s(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord3s = reinterpret_cast<void (*)(GLenum, GLshort, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord3iv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord3iv);
}

//  writes the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord3iv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord3iv = reinterpret_cast<void (*)(GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord3i(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord3i);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord3i(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord3i = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord3fv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord3fv);
}

//  writes the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord3fv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord3fv = reinterpret_cast<void (*)(GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord3f(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord3f);
}

//  writes the data member void (*)(GLenum, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord3f(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord3f = reinterpret_cast<void (*)(GLenum, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord3dv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord3dv);
}

//  writes the data member void (*)(GLenum, const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord3dv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord3dv = reinterpret_cast<void (*)(GLenum, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLenum, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord3d(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord3d);
}

//  writes the data member void (*)(GLenum, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord3d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord3d(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord3d = reinterpret_cast<void (*)(GLenum, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLenum, const GLshort *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord2sv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord2sv);
}

//  writes the data member void (*)(GLenum, const GLshort *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord2sv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord2sv = reinterpret_cast<void (*)(GLenum, const GLshort *)>(value);
}

//  reads the data member void (*)(GLenum, GLshort, GLshort)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord2s(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord2s);
}

//  writes the data member void (*)(GLenum, GLshort, GLshort)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord2s(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord2s = reinterpret_cast<void (*)(GLenum, GLshort, GLshort)>(value);
}

//  reads the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord2iv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord2iv);
}

//  writes the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord2iv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord2iv = reinterpret_cast<void (*)(GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord2i(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord2i);
}

//  writes the data member void (*)(GLenum, GLint, GLint)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord2i(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord2i = reinterpret_cast<void (*)(GLenum, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord2fv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord2fv);
}

//  writes the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord2fv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord2fv = reinterpret_cast<void (*)(GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat, GLfloat)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord2f(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord2f);
}

//  writes the data member void (*)(GLenum, GLfloat, GLfloat)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord2f(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord2f = reinterpret_cast<void (*)(GLenum, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord2dv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord2dv);
}

//  writes the data member void (*)(GLenum, const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord2dv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord2dv = reinterpret_cast<void (*)(GLenum, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLenum, GLdouble, GLdouble)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord2d(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord2d);
}

//  writes the data member void (*)(GLenum, GLdouble, GLdouble)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord2d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord2d(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord2d = reinterpret_cast<void (*)(GLenum, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLenum, const GLshort *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord1sv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord1sv);
}

//  writes the data member void (*)(GLenum, const GLshort *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord1sv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord1sv = reinterpret_cast<void (*)(GLenum, const GLshort *)>(value);
}

//  reads the data member void (*)(GLenum, GLshort)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1s
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord1s(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord1s);
}

//  writes the data member void (*)(GLenum, GLshort)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1s
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord1s(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord1s = reinterpret_cast<void (*)(GLenum, GLshort)>(value);
}

//  reads the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord1iv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord1iv);
}

//  writes the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord1iv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord1iv = reinterpret_cast<void (*)(GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord1i(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord1i);
}

//  writes the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord1i(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord1i = reinterpret_cast<void (*)(GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord1fv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord1fv);
}

//  writes the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord1fv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord1fv = reinterpret_cast<void (*)(GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1f
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord1f(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord1f);
}

//  writes the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1f
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord1f(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord1f = reinterpret_cast<void (*)(GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1dv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord1dv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord1dv);
}

//  writes the data member void (*)(GLenum, const GLdouble *)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1dv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions16MultiTexCoord1dv(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord1dv = reinterpret_cast<void (*)(GLenum, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLenum, GLdouble)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1d
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord1d(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoord1d);
}

//  writes the data member void (*)(GLenum, GLdouble)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::MultiTexCoord1d
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions15MultiTexCoord1d(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoord1d = reinterpret_cast<void (*)(GLenum, GLdouble)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::ClientActiveTextur
//      e
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions19ClientActiveTexture(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClientActiveTexture);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_3_DeprecatedBackend::Functions::ClientActiveTextur
//      e
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_3_DeprecatedBackend9Functions19ClientActiveTexture(
    QOpenGLFunctions_1_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->ClientActiveTexture = reinterpret_cast<void (*)(GLenum)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_3_DeprecatedBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_3_DeprecatedBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_3_DeprecatedBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
