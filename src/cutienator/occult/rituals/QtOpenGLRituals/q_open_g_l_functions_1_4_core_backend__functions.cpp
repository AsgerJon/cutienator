//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_1_4_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_1_4_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_4_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_4_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_4_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_1_4_CoreBackend::Functions();
}

//  QOpenGLFunctions_1_4_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_1_4_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_4_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_4_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_1_4_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_1_4_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::PointParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_4_CoreBackend9Functions16PointParameteriv(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PointParameteriv);
}

//  writes the data member void (*)(GLenum, const GLint *)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::PointParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_4_CoreBackend9Functions16PointParameteriv(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self,
    void *value) {
  self->PointParameteriv = reinterpret_cast<void (*)(GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::PointParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_4_CoreBackend9Functions15PointParameteri(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PointParameteri);
}

//  writes the data member void (*)(GLenum, GLint)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::PointParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_4_CoreBackend9Functions15PointParameteri(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self,
    void *value) {
  self->PointParameteri = reinterpret_cast<void (*)(GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::PointParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_4_CoreBackend9Functions16PointParameterfv(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PointParameterfv);
}

//  writes the data member void (*)(GLenum, const GLfloat *)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::PointParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_4_CoreBackend9Functions16PointParameterfv(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self,
    void *value) {
  self->PointParameterfv = reinterpret_cast<void (*)(GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::PointParameterf
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_4_CoreBackend9Functions15PointParameterf(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PointParameterf);
}

//  writes the data member void (*)(GLenum, GLfloat)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::PointParameterf
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_4_CoreBackend9Functions15PointParameterf(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self,
    void *value) {
  self->PointParameterf = reinterpret_cast<void (*)(GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, const GLsizei *, GLenum, const
//      GLvoid *const *, GLsizei)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::MultiDrawElements
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_4_CoreBackend9Functions17MultiDrawElements(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiDrawElements);
}

//  writes the data member void (*)(GLenum, const GLsizei *, GLenum, const
//      GLvoid *const *, GLsizei)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::MultiDrawElements
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_4_CoreBackend9Functions17MultiDrawElements(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self,
    void *value) {
  self->MultiDrawElements = reinterpret_cast<void (*)(GLenum, const GLsizei *, GLenum, const GLvoid *const *, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, const GLint *, const GLsizei *,
//      GLsizei) QOpenGLFunctions_1_4_CoreBackend::Functions::MultiDrawArrays
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_4_CoreBackend9Functions15MultiDrawArrays(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiDrawArrays);
}

//  writes the data member void (*)(GLenum, const GLint *, const GLsizei *,
//      GLsizei) QOpenGLFunctions_1_4_CoreBackend::Functions::MultiDrawArrays
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_4_CoreBackend9Functions15MultiDrawArrays(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self,
    void *value) {
  self->MultiDrawArrays = reinterpret_cast<void (*)(GLenum, const GLint *, const GLsizei *, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLenum)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::BlendFuncSeparate
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_4_CoreBackend9Functions17BlendFuncSeparate(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BlendFuncSeparate);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLenum)
//      QOpenGLFunctions_1_4_CoreBackend::Functions::BlendFuncSeparate
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_4_CoreBackend9Functions17BlendFuncSeparate(
    QOpenGLFunctions_1_4_CoreBackend::Functions *self,
    void *value) {
  self->BlendFuncSeparate = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLenum)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_4_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_4_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_4_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
