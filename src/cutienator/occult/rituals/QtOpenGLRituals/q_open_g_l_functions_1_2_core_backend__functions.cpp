//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_1_2_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_1_2_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_2_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_2_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_2_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_1_2_CoreBackend::Functions();
}

//  QOpenGLFunctions_1_2_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_1_2_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_2_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_2_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_1_2_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_1_2_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint, GLint,
//      GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::CopyTexSubImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions17CopyTexSubImage3D(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyTexSubImage3D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::CopyTexSubImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_2_CoreBackend9Functions17CopyTexSubImage3D(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self,
    void *value) {
  self->CopyTexSubImage3D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint, GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::TexSubImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions13TexSubImage3D(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexSubImage3D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::TexSubImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_2_CoreBackend9Functions13TexSubImage3D(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self,
    void *value) {
  self->TexSubImage3D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLsizei,
//      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::TexImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions10TexImage3D(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexImage3D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLsizei, GLsizei,
//      GLsizei, GLint, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::TexImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_2_CoreBackend9Functions10TexImage3D(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self,
    void *value) {
  self->TexImage3D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLsizei, GLsizei, GLsizei, GLint, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum,
//      const GLvoid *)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::DrawRangeElements
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions17DrawRangeElements(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawRangeElements);
}

//  writes the data member void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum,
//      const GLvoid *)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::DrawRangeElements
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_2_CoreBackend9Functions17DrawRangeElements(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self,
    void *value) {
  self->DrawRangeElements = reinterpret_cast<void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::BlendEquation
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions13BlendEquation(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BlendEquation);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::BlendEquation
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_2_CoreBackend9Functions13BlendEquation(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self,
    void *value) {
  self->BlendEquation = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::BlendColor
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_2_CoreBackend9Functions10BlendColor(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BlendColor);
}

//  writes the data member void (*)(GLfloat, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_1_2_CoreBackend::Functions::BlendColor
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_2_CoreBackend9Functions10BlendColor(
    QOpenGLFunctions_1_2_CoreBackend::Functions *self,
    void *value) {
  self->BlendColor = reinterpret_cast<void (*)(GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_2_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_2_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_2_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
