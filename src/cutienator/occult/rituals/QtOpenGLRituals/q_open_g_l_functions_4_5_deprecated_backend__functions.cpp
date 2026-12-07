//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_4_5_DeprecatedBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackend9FunctionsD1Ev(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_4_5_DeprecatedBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_5_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_4_5_DeprecatedBackend::Functions();
}

//  QOpenGLFunctions_4_5_DeprecatedBackend::Functions::Functions(const
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_5_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_4_5_DeprecatedBackend::Functions *other) {
  return new QOpenGLFunctions_4_5_DeprecatedBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, GLboolean, GLenum, GLenum,
//      GLsizei, GLvoid *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMinmax
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions10GetnMinmax(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnMinmax);
}

//  writes the data member void (*)(GLenum, GLboolean, GLenum, GLenum,
//      GLsizei, GLvoid *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMinmax
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions10GetnMinmax(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnMinmax = reinterpret_cast<void (*)(GLenum, GLboolean, GLenum, GLenum, GLsizei, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLboolean, GLenum, GLenum,
//      GLsizei, GLvoid *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnHistogram
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions13GetnHistogram(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnHistogram);
}

//  writes the data member void (*)(GLenum, GLboolean, GLenum, GLenum,
//      GLsizei, GLvoid *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnHistogram
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions13GetnHistogram(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnHistogram = reinterpret_cast<void (*)(GLenum, GLboolean, GLenum, GLenum, GLsizei, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLvoid *,
//      GLsizei, GLvoid *, GLvoid *) QOpenGLFunctions_4_5_DeprecatedBackend::
//      Functions::GetnSeparableFilter
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions19GetnSeparableFilter(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnSeparableFilter);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLvoid
//      *, GLsizei, GLvoid *, GLvoid *) QOpenGLFunctions_4_5_DeprecatedBacken
//      d::Functions::GetnSeparableFilter
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions19GetnSeparableFilter(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnSeparableFilter = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLsizei, GLvoid *, GLsizei, GLvoid *, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLvoid *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnConvolutionFil
//      ter
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions21GetnConvolutionFilter(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnConvolutionFilter);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLvoid
//      *) QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnConvolution
//      Filter
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions21GetnConvolutionFilter(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnConvolutionFilter = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLsizei, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLvoid *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnColorTable
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions14GetnColorTable(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnColorTable);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLsizei, GLvoid
//      *) QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnColorTable
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions14GetnColorTable(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnColorTable = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLsizei, GLvoid *)>(value);
}

//  reads the data member void (*)(GLsizei, GLubyte *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPolygonStipple
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions18GetnPolygonStipple(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnPolygonStipple);
}

//  writes the data member void (*)(GLsizei, GLubyte *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPolygonStipple
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions18GetnPolygonStipple(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnPolygonStipple = reinterpret_cast<void (*)(GLsizei, GLubyte *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLushort *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapusv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions15GetnPixelMapusv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnPixelMapusv);
}

//  writes the data member void (*)(GLenum, GLsizei, GLushort *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapusv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions15GetnPixelMapusv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnPixelMapusv = reinterpret_cast<void (*)(GLenum, GLsizei, GLushort *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions15GetnPixelMapuiv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnPixelMapuiv);
}

//  writes the data member void (*)(GLenum, GLsizei, GLuint *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapuiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions15GetnPixelMapuiv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnPixelMapuiv = reinterpret_cast<void (*)(GLenum, GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLfloat *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions14GetnPixelMapfv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnPixelMapfv);
}

//  writes the data member void (*)(GLenum, GLsizei, GLfloat *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnPixelMapfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions14GetnPixelMapfv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnPixelMapfv = reinterpret_cast<void (*)(GLenum, GLsizei, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLsizei, GLint *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapiv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions9GetnMapiv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnMapiv);
}

//  writes the data member void (*)(GLenum, GLenum, GLsizei, GLint *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapiv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions9GetnMapiv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnMapiv = reinterpret_cast<void (*)(GLenum, GLenum, GLsizei, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLsizei, GLfloat *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions9GetnMapfv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnMapfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLsizei, GLfloat *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions9GetnMapfv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnMapfv = reinterpret_cast<void (*)(GLenum, GLenum, GLsizei, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLsizei, GLdouble *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapdv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions9GetnMapdv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetnMapdv);
}

//  writes the data member void (*)(GLenum, GLenum, GLsizei, GLdouble *)
//      QOpenGLFunctions_4_5_DeprecatedBackend::Functions::GetnMapdv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_4_5_DeprecatedBackend9Functions9GetnMapdv(
    QOpenGLFunctions_4_5_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetnMapdv = reinterpret_cast<void (*)(GLenum, GLenum, GLsizei, GLdouble *)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_4_5_DeprecatedBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_4_5_DeprecatedBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_4_5_DeprecatedBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
