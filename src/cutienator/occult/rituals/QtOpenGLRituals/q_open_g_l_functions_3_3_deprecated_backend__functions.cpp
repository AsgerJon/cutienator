//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_3_3_DeprecatedBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackend9FunctionsD1Ev(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_3_3_DeprecatedBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_3_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_3_3_DeprecatedBackend::Functions();
}

//  QOpenGLFunctions_3_3_DeprecatedBackend::Functions::Functions(const
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_3_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_3_3_DeprecatedBackend::Functions *other) {
  return new QOpenGLFunctions_3_3_DeprecatedBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::SecondaryColorP3ui
//      v
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions19SecondaryColorP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColorP3uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::SecondaryColorP3ui
//      v
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions19SecondaryColorP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColorP3uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::SecondaryColorP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18SecondaryColorP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SecondaryColorP3ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::SecondaryColorP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18SecondaryColorP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->SecondaryColorP3ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10ColorP4uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorP4uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10ColorP4uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->ColorP4uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions9ColorP4ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorP4ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP4ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions9ColorP4ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->ColorP4ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10ColorP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorP3uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10ColorP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->ColorP3uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions9ColorP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorP3ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::ColorP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions9ColorP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->ColorP3ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::NormalP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11NormalP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NormalP3uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::NormalP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11NormalP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->NormalP3uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::NormalP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10NormalP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->NormalP3ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::NormalP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10NormalP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->NormalP3ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18MultiTexCoordP4uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP4uiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18MultiTexCoordP4uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP4uiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17MultiTexCoordP4ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP4ui);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP4ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17MultiTexCoordP4ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP4ui = reinterpret_cast<void (*)(GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18MultiTexCoordP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP3uiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18MultiTexCoordP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP3uiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17MultiTexCoordP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP3ui);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17MultiTexCoordP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP3ui = reinterpret_cast<void (*)(GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18MultiTexCoordP2uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP2uiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18MultiTexCoordP2uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP2uiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17MultiTexCoordP2ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP2ui);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP2ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17MultiTexCoordP2ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP2ui = reinterpret_cast<void (*)(GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP1uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18MultiTexCoordP1uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP1uiv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP1uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions18MultiTexCoordP1uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP1uiv = reinterpret_cast<void (*)(GLenum, GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP1ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17MultiTexCoordP1ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiTexCoordP1ui);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::MultiTexCoordP1ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions17MultiTexCoordP1ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->MultiTexCoordP1ui = reinterpret_cast<void (*)(GLenum, GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13TexCoordP4uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP4uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13TexCoordP4uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoordP4uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12TexCoordP4ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP4ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP4ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12TexCoordP4ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoordP4ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13TexCoordP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP3uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13TexCoordP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoordP3uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12TexCoordP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP3ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12TexCoordP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoordP3ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13TexCoordP2uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP2uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13TexCoordP2uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoordP2uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12TexCoordP2ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP2ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP2ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12TexCoordP2ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoordP2ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP1uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13TexCoordP1uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP1uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP1uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions13TexCoordP1uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoordP1uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP1ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12TexCoordP1ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexCoordP1ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::TexCoordP1ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions12TexCoordP1ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->TexCoordP1ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11VertexP4uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP4uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11VertexP4uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexP4uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10VertexP4ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP4ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP4ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10VertexP4ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexP4ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11VertexP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP3uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11VertexP3uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexP3uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10VertexP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP3ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP3ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10VertexP3ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexP3ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11VertexP2uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP2uiv);
}

//  writes the data member void (*)(GLenum, const GLuint *)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions11VertexP2uiv(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexP2uiv = reinterpret_cast<void (*)(GLenum, const GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10VertexP2ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexP2ui);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLFunctions_3_3_DeprecatedBackend::Functions::VertexP2ui
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_3_3_DeprecatedBackend9Functions10VertexP2ui(
    QOpenGLFunctions_3_3_DeprecatedBackend::Functions *self,
    void *value) {
  self->VertexP2ui = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_3_3_DeprecatedBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_3_3_DeprecatedBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_3_3_DeprecatedBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
