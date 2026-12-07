//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_1_2_DeprecatedBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackend9FunctionsD1Ev(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_2_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_1_2_DeprecatedBackend::Functions();
}

//  QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Functions(const
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_2_DeprecatedBackend::Functions *ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_1_2_DeprecatedBackend::Functions *other) {
  return new QOpenGLFunctions_1_2_DeprecatedBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorTableParamete
//      rfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21ColorTableParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorTableParameterfv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorTableParamete
//      rfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21ColorTableParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ColorTableParameterfv = reinterpret_cast<void (*)(GLenum, GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorTableParamete
//      riv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21ColorTableParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorTableParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorTableParamete
//      riv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21ColorTableParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ColorTableParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint, GLint, GLsizei)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyColorTable
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions14CopyColorTable(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyColorTable);
}

//  writes the data member void (*)(GLenum, GLenum, GLint, GLint, GLsizei)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyColorTable
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions14CopyColorTable(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->CopyColorTable = reinterpret_cast<void (*)(GLenum, GLenum, GLint, GLint, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetColorTable
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions13GetColorTable(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetColorTable);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetColorTable
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions13GetColorTable(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetColorTable = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat *) QOpenGLFunction
//      s_1_2_DeprecatedBackend::Functions::GetColorTableParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions24GetColorTableParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetColorTableParameterfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat *) QOpenGLFunctio
//      ns_1_2_DeprecatedBackend::Functions::GetColorTableParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions24GetColorTableParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetColorTableParameterfv = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *) QOpenGLFunctions_
//      1_2_DeprecatedBackend::Functions::GetColorTableParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions24GetColorTableParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetColorTableParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *) QOpenGLFunctions
//      _1_2_DeprecatedBackend::Functions::GetColorTableParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions24GetColorTableParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetColorTableParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLsizei, GLenum, GLenum,
//      const GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorSubTable
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions13ColorSubTable(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorSubTable);
}

//  writes the data member void (*)(GLenum, GLsizei, GLsizei, GLenum, GLenum,
//      const GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorSubTable
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions13ColorSubTable(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ColorSubTable = reinterpret_cast<void (*)(GLenum, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLint, GLint, GLsizei)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyColorSubTable
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions17CopyColorSubTable(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyColorSubTable);
}

//  writes the data member void (*)(GLenum, GLsizei, GLint, GLint, GLsizei)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyColorSubTable
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions17CopyColorSubTable(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->CopyColorSubTable = reinterpret_cast<void (*)(GLenum, GLsizei, GLint, GLint, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLsizei, GLenum, GLenum,
//      const GLvoid *) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Co
//      nvolutionFilter1D
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions19ConvolutionFilter1D(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ConvolutionFilter1D);
}

//  writes the data member void (*)(GLenum, GLenum, GLsizei, GLenum, GLenum,
//      const GLvoid *) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Co
//      nvolutionFilter1D
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions19ConvolutionFilter1D(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ConvolutionFilter1D = reinterpret_cast<void (*)(GLenum, GLenum, GLsizei, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLsizei, GLsizei, GLenum,
//      GLenum, const GLvoid *) QOpenGLFunctions_1_2_DeprecatedBackend::Funct
//      ions::ConvolutionFilter2D
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions19ConvolutionFilter2D(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ConvolutionFilter2D);
}

//  writes the data member void (*)(GLenum, GLenum, GLsizei, GLsizei, GLenum,
//      GLenum, const GLvoid *) QOpenGLFunctions_1_2_DeprecatedBackend::Funct
//      ions::ConvolutionFilter2D
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions19ConvolutionFilter2D(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ConvolutionFilter2D = reinterpret_cast<void (*)(GLenum, GLenum, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParamet
//      erf
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21ConvolutionParameterf(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ConvolutionParameterf);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParamet
//      erf
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21ConvolutionParameterf(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ConvolutionParameterf = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParamet
//      erfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions22ConvolutionParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ConvolutionParameterfv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLfloat *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParamet
//      erfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions22ConvolutionParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ConvolutionParameterfv = reinterpret_cast<void (*)(GLenum, GLenum, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParamet
//      eri
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21ConvolutionParameteri(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ConvolutionParameteri);
}

//  writes the data member void (*)(GLenum, GLenum, GLint)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParamet
//      eri
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions21ConvolutionParameteri(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ConvolutionParameteri = reinterpret_cast<void (*)(GLenum, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParamet
//      eriv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions22ConvolutionParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ConvolutionParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, const GLint *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ConvolutionParamet
//      eriv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions22ConvolutionParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ConvolutionParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint, GLint, GLsizei) QOp
//      enGLFunctions_1_2_DeprecatedBackend::Functions::CopyConvolutionFilter
//      1D
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23CopyConvolutionFilter1D(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyConvolutionFilter1D);
}

//  writes the data member void (*)(GLenum, GLenum, GLint, GLint, GLsizei) QO
//      penGLFunctions_1_2_DeprecatedBackend::Functions::CopyConvolutionFilte
//      r1D
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23CopyConvolutionFilter1D(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->CopyConvolutionFilter1D = reinterpret_cast<void (*)(GLenum, GLenum, GLint, GLint, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint, GLint, GLsizei,
//      GLsizei) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyConvo
//      lutionFilter2D
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23CopyConvolutionFilter2D(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CopyConvolutionFilter2D);
}

//  writes the data member void (*)(GLenum, GLenum, GLint, GLint, GLsizei,
//      GLsizei) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::CopyConvo
//      lutionFilter2D
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23CopyConvolutionFilter2D(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->CopyConvolutionFilter2D = reinterpret_cast<void (*)(GLenum, GLenum, GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetConvolutionFilt
//      er
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions20GetConvolutionFilter(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetConvolutionFilter);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetConvolutionFilt
//      er
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions20GetConvolutionFilter(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetConvolutionFilter = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat *) QOpenGLFunction
//      s_1_2_DeprecatedBackend::Functions::GetConvolutionParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions25GetConvolutionParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetConvolutionParameterfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat *) QOpenGLFunctio
//      ns_1_2_DeprecatedBackend::Functions::GetConvolutionParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions25GetConvolutionParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetConvolutionParameterfv = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *) QOpenGLFunctions_
//      1_2_DeprecatedBackend::Functions::GetConvolutionParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions25GetConvolutionParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetConvolutionParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *) QOpenGLFunctions
//      _1_2_DeprecatedBackend::Functions::GetConvolutionParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions25GetConvolutionParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetConvolutionParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLenum, GLvoid *, GLvoid
//      *, GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetSeparableFilter
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions18GetSeparableFilter(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetSeparableFilter);
}

//  writes the data member void (*)(GLenum, GLenum, GLenum, GLvoid *, GLvoid
//      *, GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetSeparableFilter
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions18GetSeparableFilter(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetSeparableFilter = reinterpret_cast<void (*)(GLenum, GLenum, GLenum, GLvoid *, GLvoid *, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLsizei, GLsizei, GLenum,
//      GLenum, const GLvoid *, const GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::SeparableFilter2D
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions17SeparableFilter2D(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SeparableFilter2D);
}

//  writes the data member void (*)(GLenum, GLenum, GLsizei, GLsizei, GLenum,
//      GLenum, const GLvoid *, const GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::SeparableFilter2D
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions17SeparableFilter2D(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->SeparableFilter2D = reinterpret_cast<void (*)(GLenum, GLenum, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLboolean, GLenum, GLenum, GLvoid
//      *) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetHistogram
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions12GetHistogram(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetHistogram);
}

//  writes the data member void (*)(GLenum, GLboolean, GLenum, GLenum, GLvoid
//      *) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetHistogram
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions12GetHistogram(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetHistogram = reinterpret_cast<void (*)(GLenum, GLboolean, GLenum, GLenum, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat *) QOpenGLFunction
//      s_1_2_DeprecatedBackend::Functions::GetHistogramParameterfv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23GetHistogramParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetHistogramParameterfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat *) QOpenGLFunctio
//      ns_1_2_DeprecatedBackend::Functions::GetHistogramParameterfv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23GetHistogramParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetHistogramParameterfv = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *) QOpenGLFunctions_
//      1_2_DeprecatedBackend::Functions::GetHistogramParameteriv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23GetHistogramParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetHistogramParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *) QOpenGLFunctions
//      _1_2_DeprecatedBackend::Functions::GetHistogramParameteriv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions23GetHistogramParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetHistogramParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLboolean, GLenum, GLenum, GLvoid
//      *) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetMinmax
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions9GetMinmax(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetMinmax);
}

//  writes the data member void (*)(GLenum, GLboolean, GLenum, GLenum, GLvoid
//      *) QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetMinmax
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions9GetMinmax(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetMinmax = reinterpret_cast<void (*)(GLenum, GLboolean, GLenum, GLenum, GLvoid *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetMinmaxParameter
//      fv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions20GetMinmaxParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetMinmaxParameterfv);
}

//  writes the data member void (*)(GLenum, GLenum, GLfloat *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetMinmaxParameter
//      fv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions20GetMinmaxParameterfv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetMinmaxParameterfv = reinterpret_cast<void (*)(GLenum, GLenum, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetMinmaxParameter
//      iv
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions20GetMinmaxParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetMinmaxParameteriv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::GetMinmaxParameter
//      iv
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions20GetMinmaxParameteriv(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->GetMinmaxParameteriv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLboolean)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Histogram
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions9Histogram(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Histogram);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLboolean)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Histogram
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions9Histogram(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->Histogram = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLboolean)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLboolean)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Minmax
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions6Minmax(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->Minmax);
}

//  writes the data member void (*)(GLenum, GLenum, GLboolean)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::Minmax
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions6Minmax(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->Minmax = reinterpret_cast<void (*)(GLenum, GLenum, GLboolean)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ResetHistogram
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions14ResetHistogram(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ResetHistogram);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ResetHistogram
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions14ResetHistogram(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ResetHistogram = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ResetMinmax
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions11ResetMinmax(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ResetMinmax);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ResetMinmax
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions11ResetMinmax(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ResetMinmax = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLsizei, GLenum, GLenum,
//      const GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorTable
extern "C" Q_DECL_EXPORT
void *ritual_get_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions10ColorTable(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ColorTable);
}

//  writes the data member void (*)(GLenum, GLenum, GLsizei, GLenum, GLenum,
//      const GLvoid *)
//      QOpenGLFunctions_1_2_DeprecatedBackend::Functions::ColorTable
extern "C" Q_DECL_EXPORT
void ritual_set_38QOpenGLFunctions_1_2_DeprecatedBackend9Functions10ColorTable(
    QOpenGLFunctions_1_2_DeprecatedBackend::Functions *self,
    void *value) {
  self->ColorTable = reinterpret_cast<void (*)(GLenum, GLenum, GLsizei, GLenum, GLenum, const GLvoid *)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_2_DeprecatedBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_2_DeprecatedBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_2_DeprecatedBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
