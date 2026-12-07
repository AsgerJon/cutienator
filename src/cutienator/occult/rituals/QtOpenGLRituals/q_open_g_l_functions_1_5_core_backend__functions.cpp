//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_1_5_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_1_5_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_5_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_5_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_5_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_1_5_CoreBackend::Functions();
}

//  QOpenGLFunctions_1_5_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_1_5_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_5_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_1_5_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_1_5_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_1_5_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, GLenum, GLvoid **)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferPointerv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions17GetBufferPointerv(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetBufferPointerv);
}

//  writes the data member void (*)(GLenum, GLenum, GLvoid **)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferPointerv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions17GetBufferPointerv(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->GetBufferPointerv = reinterpret_cast<void (*)(GLenum, GLenum, GLvoid **)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions20GetBufferParameteriv(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetBufferParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions20GetBufferParameteriv(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->GetBufferParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member GLboolean (*)(GLenum)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::UnmapBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions11UnmapBuffer(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UnmapBuffer);
}

//  writes the data member GLboolean (*)(GLenum)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::UnmapBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions11UnmapBuffer(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->UnmapBuffer = reinterpret_cast<GLboolean (*)(GLenum)>(value);
}

//  reads the data member GLvoid *(*)(GLenum, GLenum)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::MapBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions9MapBuffer(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MapBuffer);
}

//  writes the data member GLvoid *(*)(GLenum, GLenum)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::MapBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions9MapBuffer(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->MapBuffer = reinterpret_cast<GLvoid *(*)(GLenum, GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLintptr, GLsizeiptr, GLvoid *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions16GetBufferSubData(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetBufferSubData);
}

//  writes the data member void (*)(GLenum, GLintptr, GLsizeiptr, GLvoid *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetBufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions16GetBufferSubData(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->GetBufferSubData = reinterpret_cast<void (*)(GLenum, GLintptr, GLsizeiptr, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLintptr, GLsizeiptr, const GLvoid
//      *) QOpenGLFunctions_1_5_CoreBackend::Functions::BufferSubData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions13BufferSubData(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BufferSubData);
}

//  writes the data member void (*)(GLenum, GLintptr, GLsizeiptr, const
//      GLvoid *) QOpenGLFunctions_1_5_CoreBackend::Functions::BufferSubData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions13BufferSubData(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->BufferSubData = reinterpret_cast<void (*)(GLenum, GLintptr, GLsizeiptr, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizeiptr, const GLvoid *,
//      GLenum) QOpenGLFunctions_1_5_CoreBackend::Functions::BufferData
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10BufferData(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BufferData);
}

//  writes the data member void (*)(GLenum, GLsizeiptr, const GLvoid *,
//      GLenum) QOpenGLFunctions_1_5_CoreBackend::Functions::BufferData
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions10BufferData(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->BufferData = reinterpret_cast<void (*)(GLenum, GLsizeiptr, const GLvoid *, GLenum)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::IsBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions8IsBuffer(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsBuffer);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::IsBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions8IsBuffer(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->IsBuffer = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GenBuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10GenBuffers(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenBuffers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GenBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions10GenBuffers(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->GenBuffers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::DeleteBuffers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions13DeleteBuffers(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteBuffers);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::DeleteBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions13DeleteBuffers(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->DeleteBuffers = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::BindBuffer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10BindBuffer(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindBuffer);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::BindBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions10BindBuffer(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->BindBuffer = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryObjectuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions17GetQueryObjectuiv(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetQueryObjectuiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryObjectuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions17GetQueryObjectuiv(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->GetQueryObjectuiv = reinterpret_cast<void (*)(GLuint, GLenum, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryObjectiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions16GetQueryObjectiv(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetQueryObjectiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryObjectiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions16GetQueryObjectiv(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->GetQueryObjectiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10GetQueryiv(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetQueryiv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GetQueryiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions10GetQueryiv(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->GetQueryiv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::EndQuery
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions8EndQuery(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EndQuery);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::EndQuery
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions8EndQuery(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->EndQuery = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::BeginQuery
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10BeginQuery(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BeginQuery);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::BeginQuery
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions10BeginQuery(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->BeginQuery = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::IsQuery
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions7IsQuery(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsQuery);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::IsQuery
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions7IsQuery(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->IsQuery = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::DeleteQueries
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions13DeleteQueries(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteQueries);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::DeleteQueries
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions13DeleteQueries(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->DeleteQueries = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GenQueries
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_1_5_CoreBackend9Functions10GenQueries(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenQueries);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_1_5_CoreBackend::Functions::GenQueries
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_1_5_CoreBackend9Functions10GenQueries(
    QOpenGLFunctions_1_5_CoreBackend::Functions *self,
    void *value) {
  self->GenQueries = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_5_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_5_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_5_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
