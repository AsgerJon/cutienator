//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_3_3_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_3_3_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_3_3_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_3_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_3_3_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_3_3_CoreBackend::Functions();
}

//  QOpenGLFunctions_3_3_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_3_3_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_3_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_3_3_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_3_3_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_3_3_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLuint, GLenum, GLboolean, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexAttribP4uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribP4uiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLboolean, const GLuint
//      *) QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexAttribP4uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribP4uiv = reinterpret_cast<void (*)(GLuint, GLenum, GLboolean, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexAttribP4ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribP4ui);
}

//  writes the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP4ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexAttribP4ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribP4ui = reinterpret_cast<void (*)(GLuint, GLenum, GLboolean, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLboolean, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexAttribP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribP3uiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLboolean, const GLuint
//      *) QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexAttribP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribP3uiv = reinterpret_cast<void (*)(GLuint, GLenum, GLboolean, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexAttribP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribP3ui);
}

//  writes the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexAttribP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribP3ui = reinterpret_cast<void (*)(GLuint, GLenum, GLboolean, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLboolean, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexAttribP2uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribP2uiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLboolean, const GLuint
//      *) QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexAttribP2uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribP2uiv = reinterpret_cast<void (*)(GLuint, GLenum, GLboolean, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexAttribP2ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribP2ui);
}

//  writes the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP2ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexAttribP2ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribP2ui = reinterpret_cast<void (*)(GLuint, GLenum, GLboolean, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLboolean, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP1uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexAttribP1uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribP1uiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLboolean, const GLuint
//      *) QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP1uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions17VertexAttribP1uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribP1uiv = reinterpret_cast<void (*)(GLuint, GLenum, GLboolean, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP1ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexAttribP1ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribP1ui);
}

//  writes the data member void (*)(GLuint, GLenum, GLboolean, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribP1ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions16VertexAttribP1ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribP1ui = reinterpret_cast<void (*)(GLuint, GLenum, GLboolean, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SecondaryColorP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions19SecondaryColorP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColorP3uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SecondaryColorP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions19SecondaryColorP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->SecondaryColorP3uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SecondaryColorP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18SecondaryColorP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColorP3ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SecondaryColorP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions18SecondaryColorP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->SecondaryColorP3ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10ColorP4uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorP4uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions10ColorP4uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->ColorP4uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions9ColorP4ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorP4ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP4ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions9ColorP4ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->ColorP4ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10ColorP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorP3uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions10ColorP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->ColorP3uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions9ColorP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorP3ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::ColorP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions9ColorP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->ColorP3ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::NormalP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11NormalP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NormalP3uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::NormalP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions11NormalP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->NormalP3uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::NormalP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10NormalP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NormalP3ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::NormalP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions10NormalP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->NormalP3ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTexCoordP4uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP4uiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTexCoordP4uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP4uiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTexCoordP4ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP4ui);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP4ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTexCoordP4ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP4ui = reinterpret_cast<void (*)(GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTexCoordP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP3uiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTexCoordP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP3uiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTexCoordP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP3ui);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTexCoordP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP3ui = reinterpret_cast<void (*)(GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTexCoordP2uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP2uiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTexCoordP2uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP2uiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTexCoordP2ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP2ui);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP2ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTexCoordP2ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP2ui = reinterpret_cast<void (*)(GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP1uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTexCoordP1uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP1uiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP1uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions18MultiTexCoordP1uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP1uiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP1ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTexCoordP1ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP1ui);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::MultiTexCoordP1ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions17MultiTexCoordP1ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP1ui = reinterpret_cast<void (*)(GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoordP4uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP4uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoordP4uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->TexCoordP4uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoordP4ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP4ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP4ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoordP4ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->TexCoordP4ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoordP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP3uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoordP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->TexCoordP3uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoordP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP3ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoordP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->TexCoordP3ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoordP2uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP2uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoordP2uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->TexCoordP2uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoordP2ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP2ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP2ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoordP2ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->TexCoordP2ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP1uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoordP1uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP1uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP1uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions13TexCoordP1uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->TexCoordP1uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP1ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoordP1ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP1ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::TexCoordP1ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions12TexCoordP1ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->TexCoordP1ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11VertexP4uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP4uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions11VertexP4uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexP4uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10VertexP4ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP4ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP4ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions10VertexP4ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexP4ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11VertexP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP3uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions11VertexP3uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexP3uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10VertexP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP3ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions10VertexP3ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexP3ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11VertexP2uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP2uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions11VertexP2uiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexP2uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions10VertexP2ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP2ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexP2ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions10VertexP2ui(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexP2ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint64 *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetQueryObjectui64v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions19GetQueryObjectui64v(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetQueryObjectui64v);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint64 *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetQueryObjectui64v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions19GetQueryObjectui64v(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->GetQueryObjectui64v = reinterpret_cast<void (*)(GLuint, GLenum, GLuint64 *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint64 *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetQueryObjecti64v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18GetQueryObjecti64v(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetQueryObjecti64v);
}

//  writes the data member void (*)(GLuint, GLenum, GLint64 *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetQueryObjecti64v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions18GetQueryObjecti64v(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->GetQueryObjecti64v = reinterpret_cast<void (*)(GLuint, GLenum, GLint64 *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::QueryCounter
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions12QueryCounter(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->QueryCounter);
}

//  writes the data member void (*)(GLuint, GLenum)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::QueryCounter
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions12QueryCounter(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->QueryCounter = reinterpret_cast<void (*)(GLuint, GLenum)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions23GetSamplerParameterIuiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetSamplerParameterIuiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions23GetSamplerParameterIuiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->GetSamplerParameterIuiv = reinterpret_cast<void (*)(GLuint, GLenum, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLfloat *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions21GetSamplerParameterfv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetSamplerParameterfv);
}

//  writes the data member void (*)(GLuint, GLenum, GLfloat *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions21GetSamplerParameterfv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->GetSamplerParameterfv = reinterpret_cast<void (*)(GLuint, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions22GetSamplerParameterIiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetSamplerParameterIiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameterIiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions22GetSamplerParameterIiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->GetSamplerParameterIiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions21GetSamplerParameteriv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetSamplerParameteriv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetSamplerParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions21GetSamplerParameteriv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->GetSamplerParameteriv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterIuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions20SamplerParameterIuiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameterIuiv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterIuiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions20SamplerParameterIuiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->SamplerParameterIuiv = reinterpret_cast<void (*)(GLuint, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterIiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions19SamplerParameterIiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameterIiv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterIiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions19SamplerParameterIiv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->SamplerParameterIiv = reinterpret_cast<void (*)(GLuint, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLfloat *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18SamplerParameterfv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameterfv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLfloat *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions18SamplerParameterfv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->SamplerParameterfv = reinterpret_cast<void (*)(GLuint, GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLfloat)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterf
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17SamplerParameterf(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameterf);
}

//  writes the data member void (*)(GLuint, GLenum, GLfloat)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameterf
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions17SamplerParameterf(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->SamplerParameterf = reinterpret_cast<void (*)(GLuint, GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions18SamplerParameteriv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameteriv);
}

//  writes the data member void (*)(GLuint, GLenum, const GLint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions18SamplerParameteriv(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->SamplerParameteriv = reinterpret_cast<void (*)(GLuint, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions17SamplerParameteri(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SamplerParameteri);
}

//  writes the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::SamplerParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions17SamplerParameteri(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->SamplerParameteri = reinterpret_cast<void (*)(GLuint, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::BindSampler
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11BindSampler(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindSampler);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::BindSampler
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions11BindSampler(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->BindSampler = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::IsSampler
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions9IsSampler(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsSampler);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::IsSampler
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions9IsSampler(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->IsSampler = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::DeleteSamplers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions14DeleteSamplers(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteSamplers);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::DeleteSamplers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions14DeleteSamplers(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->DeleteSamplers = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GenSamplers
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions11GenSamplers(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenSamplers);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GenSamplers
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions11GenSamplers(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->GenSamplers = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member GLint (*)(GLuint, const GLchar *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetFragDataIndex
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions16GetFragDataIndex(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetFragDataIndex);
}

//  writes the data member GLint (*)(GLuint, const GLchar *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::GetFragDataIndex
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions16GetFragDataIndex(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->GetFragDataIndex = reinterpret_cast<GLint (*)(GLuint, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint, GLuint, const GLchar *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::BindFragDataLocationInde
//      xed
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions27BindFragDataLocationIndexed(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindFragDataLocationIndexed);
}

//  writes the data member void (*)(GLuint, GLuint, GLuint, const GLchar *)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::BindFragDataLocationInde
//      xed
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions27BindFragDataLocationIndexed(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->BindFragDataLocationIndexed = reinterpret_cast<void (*)(GLuint, GLuint, GLuint, const GLchar *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribDivisor
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_3_CoreBackend9Functions19VertexAttribDivisor(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribDivisor);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_3_3_CoreBackend::Functions::VertexAttribDivisor
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_3_CoreBackend9Functions19VertexAttribDivisor(
    QOpenGLFunctions_3_3_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribDivisor = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_3_3_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_3_3_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_3_3_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
