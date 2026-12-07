//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_1_3_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_1_3_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_3_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_3_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_3_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_1_3_CoreBackend::Functions();
}

//  QOpenGLFunctions_1_3_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_1_3_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_3_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_3_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_1_3_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_1_3_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, GLint, GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::GetCompressedTexImage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_3_CoreBackend9Functions21GetCompressedTexImage(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetCompressedTexImage);
}

//  writes the data member void (*)(GLenum, GLint, GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::GetCompressedTexImage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_3_CoreBackend9Functions21GetCompressedTexImage(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self,
    void *value) {
  self->GetCompressedTexImage = reinterpret_cast<void (*)(GLenum, GLint, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
//      GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexSubImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_3_CoreBackend9Functions23CompressedTexSubImage1D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTexSubImage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
//      GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexSubImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_3_CoreBackend9Functions23CompressedTexSubImage1D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self,
    void *value) {
  self->CompressedTexSubImage1D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLsizei, GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexSubImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_3_CoreBackend9Functions23CompressedTexSubImage2D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTexSubImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexSubImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_3_CoreBackend9Functions23CompressedTexSubImage2D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self,
    void *value) {
  self->CompressedTexSubImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexSubImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_3_CoreBackend9Functions23CompressedTexSubImage3D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTexSubImage3D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexSubImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_3_CoreBackend9Functions23CompressedTexSubImage3D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self,
    void *value) {
  self->CompressedTexSubImage3D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLint,
//      GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_3_CoreBackend9Functions20CompressedTexImage1D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTexImage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLint,
//      GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_3_CoreBackend9Functions20CompressedTexImage1D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self,
    void *value) {
  self->CompressedTexImage1D = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLsizei, GLint, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei,
//      GLint, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_3_CoreBackend9Functions20CompressedTexImage2D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTexImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei,
//      GLint, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_3_CoreBackend9Functions20CompressedTexImage2D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self,
    void *value) {
  self->CompressedTexImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei, GLint, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei,
//      GLsizei, GLint, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexImage3D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_3_CoreBackend9Functions20CompressedTexImage3D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CompressedTexImage3D);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei,
//      GLsizei, GLint, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::CompressedTexImage3D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_3_CoreBackend9Functions20CompressedTexImage3D(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self,
    void *value) {
  self->CompressedTexImage3D = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLsizei, GLsizei, GLsizei, GLint, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLfloat, GLboolean)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::SampleCoverage
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_3_CoreBackend9Functions14SampleCoverage(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SampleCoverage);
}

//  writes the data member void (*)(GLfloat, GLboolean)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::SampleCoverage
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_3_CoreBackend9Functions14SampleCoverage(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self,
    void *value) {
  self->SampleCoverage = reinterpret_cast<void (*)(GLfloat, GLboolean)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::ActiveTexture
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_3_CoreBackend9Functions13ActiveTexture(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ActiveTexture);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_3_CoreBackend::Functions::ActiveTexture
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_3_CoreBackend9Functions13ActiveTexture(
    QOpenGLFunctions_1_3_CoreBackend::Functions *self,
    void *value) {
  self->ActiveTexture = reinterpret_cast<void (*)(GLenum)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_3_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_3_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_3_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
