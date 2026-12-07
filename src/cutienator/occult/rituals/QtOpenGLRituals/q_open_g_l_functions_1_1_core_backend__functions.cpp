//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_1_1_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_1_1_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_1_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_1_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_1_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_1_1_CoreBackend::Functions();
}

//  QOpenGLFunctions_1_1_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_1_1_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_1_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_1_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_1_1_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_1_1_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::Indexubv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions8Indexubv(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexubv);
}

//  writes the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::Indexubv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions8Indexubv(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->Indexubv = reinterpret_cast<void (*)(const GLubyte *)>(value);
}

//  reads the data member void (*)(GLubyte)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::Indexub
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions7Indexub(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexub);
}

//  writes the data member void (*)(GLubyte)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::Indexub
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions7Indexub(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->Indexub = reinterpret_cast<void (*)(GLubyte)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::IsTexture
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions9IsTexture(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsTexture);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::IsTexture
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions9IsTexture(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->IsTexture = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::GenTextures
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions11GenTextures(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenTextures);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::GenTextures
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions11GenTextures(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->GenTextures = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::DeleteTextures
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions14DeleteTextures(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteTextures);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::DeleteTextures
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions14DeleteTextures(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->DeleteTextures = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::BindTexture
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions11BindTexture(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindTexture);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::BindTexture
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions11BindTexture(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->BindTexture = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::TexSubImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions13TexSubImage2D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexSubImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLsizei,
//      GLsizei, GLenum, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::TexSubImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions13TexSubImage2D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->TexSubImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
//      GLenum, const GLvoid *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::TexSubImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions13TexSubImage1D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexSubImage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
//      GLenum, const GLvoid *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::TexSubImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions13TexSubImage1D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->TexSubImage1D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLsizei, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint, GLint,
//      GLsizei, GLsizei)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexSubImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions17CopyTexSubImage2D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyTexSubImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexSubImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions17CopyTexSubImage2D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->CopyTexSubImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexSubImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions17CopyTexSubImage1D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyTexSubImage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
//      GLsizei)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexSubImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions17CopyTexSubImage1D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->CopyTexSubImage1D = reinterpret_cast<void (*)(GLenum, GLint, GLint, GLint, GLint, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLint, GLint,
//      GLsizei, GLsizei, GLint)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexImage2D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions14CopyTexImage2D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyTexImage2D);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLint, GLint,
//      GLsizei, GLsizei, GLint)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexImage2D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions14CopyTexImage2D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->CopyTexImage2D = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLint, GLint, GLsizei, GLsizei, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLenum, GLint, GLint,
//      GLsizei, GLint)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexImage1D
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions14CopyTexImage1D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyTexImage1D);
}

//  writes the data member void (*)(GLenum, GLint, GLenum, GLint, GLint,
//      GLsizei, GLint)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::CopyTexImage1D
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions14CopyTexImage1D(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->CopyTexImage1D = reinterpret_cast<void (*)(GLenum, GLint, GLenum, GLint, GLint, GLsizei, GLint)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::PolygonOffset
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions13PolygonOffset(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PolygonOffset);
}

//  writes the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::PolygonOffset
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions13PolygonOffset(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->PolygonOffset = reinterpret_cast<void (*)(GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLvoid **)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::GetPointerv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions11GetPointerv(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetPointerv);
}

//  writes the data member void (*)(GLenum, GLvoid **)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::GetPointerv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions11GetPointerv(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->GetPointerv = reinterpret_cast<void (*)(GLenum, GLvoid **)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::DrawElements
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions12DrawElements(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElements);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid *)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::DrawElements
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions12DrawElements(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->DrawElements = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLint, GLsizei)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::DrawArrays
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_1_CoreBackend9Functions10DrawArrays(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawArrays);
}

//  writes the data member void (*)(GLenum, GLint, GLsizei)
//      QOpenGLFunctions_1_1_CoreBackend::Functions::DrawArrays
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_1_CoreBackend9Functions10DrawArrays(
    QOpenGLFunctions_1_1_CoreBackend::Functions *self,
    void *value) {
  self->DrawArrays = reinterpret_cast<void (*)(GLenum, GLint, GLsizei)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_1_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_1_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_1_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
