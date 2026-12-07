//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_1_1_DeprecatedBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_1_1_DeprecatedBackend9FunctionsD1Ev(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_1_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_1_1_DeprecatedBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_1_1_DeprecatedBackend::Functions();
}

//  QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Functions(const
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_1_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_1_1_DeprecatedBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_1_1_DeprecatedBackend::Functions *other) {
  return new QOpenGLFunctions_1_1_DeprecatedBackend::Functions(*other);
}

//  reads the data member void (*)(GLbitfield)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PushClientAttrib
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions16PushClientAttrib(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PushClientAttrib);
}

//  writes the data member void (*)(GLbitfield)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PushClientAttrib
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions16PushClientAttrib(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->PushClientAttrib = reinterpret_cast<void (*)(GLbitfield)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PopClientAttrib
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions15PopClientAttrib(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PopClientAttrib);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PopClientAttrib
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions15PopClientAttrib(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->PopClientAttrib = reinterpret_cast<void (*)()>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *, const GLfloat *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PrioritizeTextures
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions18PrioritizeTextures(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->PrioritizeTextures);
}

//  writes the data member void (*)(GLsizei, const GLuint *, const GLfloat *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::PrioritizeTextures
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions18PrioritizeTextures(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->PrioritizeTextures = reinterpret_cast<void (*)(GLsizei, const GLuint *, const GLfloat *)>(value);
}

//  reads the data member GLboolean (*)(GLsizei, const GLuint *, GLboolean *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::AreTexturesResiden
//      t
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions19AreTexturesResident(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->AreTexturesResident);
}

//  writes the data member GLboolean (*)(GLsizei, const GLuint *, GLboolean
//      *) QOpenGLFunctions_1_1_DeprecatedBackend::Functions::AreTexturesResi
//      dent
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions19AreTexturesResident(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->AreTexturesResident = reinterpret_cast<GLboolean (*)(GLsizei, const GLuint *, GLboolean *)>(value);
}

//  reads the data member void (*)(GLint, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::VertexPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions13VertexPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexPointer);
}

//  writes the data member void (*)(GLint, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::VertexPointer
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions13VertexPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexPointer = reinterpret_cast<void (*)(GLint, GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLint, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::TexCoordPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions15TexCoordPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordPointer);
}

//  writes the data member void (*)(GLint, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::TexCoordPointer
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions15TexCoordPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoordPointer = reinterpret_cast<void (*)(GLint, GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::NormalPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions13NormalPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NormalPointer);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::NormalPointer
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions13NormalPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->NormalPointer = reinterpret_cast<void (*)(GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::InterleavedArrays
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions17InterleavedArrays(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->InterleavedArrays);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::InterleavedArrays
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions17InterleavedArrays(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->InterleavedArrays = reinterpret_cast<void (*)(GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::IndexPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions12IndexPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IndexPointer);
}

//  writes the data member void (*)(GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::IndexPointer
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions12IndexPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->IndexPointer = reinterpret_cast<void (*)(GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::EnableClientState
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions17EnableClientState(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EnableClientState);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::EnableClientState
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions17EnableClientState(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->EnableClientState = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::EdgeFlagPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions15EdgeFlagPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->EdgeFlagPointer);
}

//  writes the data member void (*)(GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::EdgeFlagPointer
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions15EdgeFlagPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->EdgeFlagPointer = reinterpret_cast<void (*)(GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::DisableClientState
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions18DisableClientState(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DisableClientState);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::DisableClientState
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions18DisableClientState(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->DisableClientState = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLint, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::ColorPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions12ColorPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorPointer);
}

//  writes the data member void (*)(GLint, GLenum, GLsizei, const GLvoid *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::ColorPointer
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions12ColorPointer(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->ColorPointer = reinterpret_cast<void (*)(GLint, GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLint)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::ArrayElement
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions12ArrayElement(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ArrayElement);
}

//  writes the data member void (*)(GLint)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::ArrayElement
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions12ArrayElement(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->ArrayElement = reinterpret_cast<void (*)(GLint)>(value);
}

//  reads the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Indexubv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions8Indexubv(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexubv);
}

//  writes the data member void (*)(const GLubyte *)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Indexubv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions8Indexubv(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->Indexubv = reinterpret_cast<void (*)(const GLubyte *)>(value);
}

//  reads the data member void (*)(GLubyte)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Indexub
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions7Indexub(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Indexub);
}

//  writes the data member void (*)(GLubyte)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::Indexub
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions7Indexub(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->Indexub = reinterpret_cast<void (*)(GLubyte)>(value);
}

//  reads the data member void (*)(GLenum, GLvoid **)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::GetPointerv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions11GetPointerv(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetPointerv);
}

//  writes the data member void (*)(GLenum, GLvoid **)
//      QOpenGLFunctions_1_1_DeprecatedBackend::Functions::GetPointerv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_1_DeprecatedBackend9Functions11GetPointerv(
    QOpenGLFunctions_1_1_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetPointerv = reinterpret_cast<void (*)(GLenum, GLvoid **)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_1_DeprecatedBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_1_DeprecatedBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_1_DeprecatedBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
