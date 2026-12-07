//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_3_0_DeprecatedBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_3_0_DeprecatedBackend9FunctionsD1Ev(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_3_0_DeprecatedBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_0_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_3_0_DeprecatedBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_3_0_DeprecatedBackend::Functions();
}

//  QOpenGLFunctions_3_0_DeprecatedBackend::Functions::Functions(const
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_0_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_3_0_DeprecatedBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_3_0_DeprecatedBackend::Functions *other) {
  return new QOpenGLFunctions_3_0_DeprecatedBackend::Functions(*other);
}

//  reads the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4usv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI4usv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4usv);
}

//  writes the data member void (*)(GLuint, const GLushort *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4usv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI4usv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI4usv = reinterpret_cast<void (*)(GLuint, const GLushort *)>(value);
}

//  reads the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4ubv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI4ubv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4ubv);
}

//  writes the data member void (*)(GLuint, const GLubyte *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4ubv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI4ubv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI4ubv = reinterpret_cast<void (*)(GLuint, const GLubyte *)>(value);
}

//  reads the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4sv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI4sv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4sv);
}

//  writes the data member void (*)(GLuint, const GLshort *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4sv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI4sv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI4sv = reinterpret_cast<void (*)(GLuint, const GLshort *)>(value);
}

//  reads the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4bv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI4bv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4bv);
}

//  writes the data member void (*)(GLuint, const GLbyte *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4bv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI4bv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI4bv = reinterpret_cast<void (*)(GLuint, const GLbyte *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI4uiv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4uiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI4uiv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI4uiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI3uiv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI3uiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI3uiv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI3uiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI2uiv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI2uiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI2uiv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI2uiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI1uiv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI1uiv);
}

//  writes the data member void (*)(GLuint, const GLuint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions17VertexAttribI1uiv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI1uiv = reinterpret_cast<void (*)(GLuint, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI4iv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4iv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI4iv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI4iv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI3iv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI3iv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI3iv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI3iv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI2iv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI2iv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI2iv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI2iv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI1iv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI1iv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI1iv(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI1iv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI4ui(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4ui);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI4ui(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI4ui = reinterpret_cast<void (*)(GLuint, GLuint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI3ui(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI3ui);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI3ui(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI3ui = reinterpret_cast<void (*)(GLuint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI2ui(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI2ui);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI2ui(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI2ui = reinterpret_cast<void (*)(GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI1ui(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI1ui);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions16VertexAttribI1ui(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI1ui = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15VertexAttribI4i(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI4i);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI4i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15VertexAttribI4i(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI4i = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15VertexAttribI3i(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI3i);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI3i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15VertexAttribI3i(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI3i = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15VertexAttribI2i(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI2i);
}

//  writes the data member void (*)(GLuint, GLint, GLint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI2i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15VertexAttribI2i(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI2i = reinterpret_cast<void (*)(GLuint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1i
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15VertexAttribI1i(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribI1i);
}

//  writes the data member void (*)(GLuint, GLint)
//      QOpenGLFunctions_3_0_DeprecatedBackend::Functions::VertexAttribI1i
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_0_DeprecatedBackend9Functions15VertexAttribI1i(
    QOpenGLFunctions_3_0_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexAttribI1i = reinterpret_cast<void (*)(GLuint, GLint)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_3_0_DeprecatedBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_3_0_DeprecatedBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_3_0_DeprecatedBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
