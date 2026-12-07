//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_2_1_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_2_1_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_2_1_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_2_1_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_2_1_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_2_1_CoreBackend::Functions();
}

//  QOpenGLFunctions_2_1_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_2_1_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_2_1_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_2_1_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_2_1_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_2_1_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix4x3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix4x3fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix4x3fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix4x3fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix4x3fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix4x3fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix3x4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix3x4fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix3x4fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix3x4fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix3x4fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix3x4fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix4x2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix4x2fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix4x2fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix4x2fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix4x2fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix4x2fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix2x4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix2x4fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix2x4fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix2x4fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix2x4fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix2x4fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix3x2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix3x2fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix3x2fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix3x2fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix3x2fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix3x2fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix2x3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix2x3fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UniformMatrix2x3fv);
}

//  writes the data member void (*)(GLint, GLsizei, GLboolean, const GLfloat
//      *) QOpenGLFunctions_2_1_CoreBackend::Functions::UniformMatrix2x3fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_2_1_CoreBackend9Functions18UniformMatrix2x3fv(
    QOpenGLFunctions_2_1_CoreBackend::Functions *self,
    void *value) {
  self->UniformMatrix2x3fv = reinterpret_cast<void (*)(GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_2_1_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_2_1_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_2_1_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
