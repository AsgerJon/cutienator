//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_4_1_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_4_1_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_4_1_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_1_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_1_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_4_1_CoreBackend::Functions();
}

//  QOpenGLFunctions_4_1_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_4_1_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_1_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_4_1_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_4_1_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_4_1_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLenum, GLuint, GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetDoublei_v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions12GetDoublei_v(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetDoublei_v);
}

//  writes the data member void (*)(GLenum, GLuint, GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetDoublei_v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions12GetDoublei_v(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->GetDoublei_v = reinterpret_cast<void (*)(GLenum, GLuint, GLdouble *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetFloati_v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions11GetFloati_v(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetFloati_v);
}

//  writes the data member void (*)(GLenum, GLuint, GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetFloati_v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions11GetFloati_v(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->GetFloati_v = reinterpret_cast<void (*)(GLenum, GLuint, GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeIndexed
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17DepthRangeIndexed(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DepthRangeIndexed);
}

//  writes the data member void (*)(GLuint, GLdouble, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeIndexed
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17DepthRangeIndexed(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->DepthRangeIndexed = reinterpret_cast<void (*)(GLuint, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeArrayv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16DepthRangeArrayv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DepthRangeArrayv);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangeArrayv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16DepthRangeArrayv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->DepthRangeArrayv = reinterpret_cast<void (*)(GLuint, GLsizei, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexedv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions15ScissorIndexedv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ScissorIndexedv);
}

//  writes the data member void (*)(GLuint, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexedv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions15ScissorIndexedv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ScissorIndexedv = reinterpret_cast<void (*)(GLuint, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexed
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions14ScissorIndexed(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ScissorIndexed);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLsizei, GLsizei)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorIndexed
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions14ScissorIndexed(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ScissorIndexed = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLsizei, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorArrayv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions13ScissorArrayv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ScissorArrayv);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ScissorArrayv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions13ScissorArrayv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ScissorArrayv = reinterpret_cast<void (*)(GLuint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedfv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ViewportIndexedfv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ViewportIndexedfv);
}

//  writes the data member void (*)(GLuint, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedfv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ViewportIndexedfv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ViewportIndexedfv = reinterpret_cast<void (*)(GLuint, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
//      GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedf
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ViewportIndexedf(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ViewportIndexedf);
}

//  writes the data member void (*)(GLuint, GLfloat, GLfloat, GLfloat,
//      GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportIndexedf
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ViewportIndexedf(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ViewportIndexedf = reinterpret_cast<void (*)(GLuint, GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportArrayv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions14ViewportArrayv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ViewportArrayv);
}

//  writes the data member void (*)(GLuint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ViewportArrayv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions14ViewportArrayv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ViewportArrayv = reinterpret_cast<void (*)(GLuint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetVertexAttribLdv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions18GetVertexAttribLdv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetVertexAttribLdv);
}

//  writes the data member void (*)(GLuint, GLenum, GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetVertexAttribLdv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions18GetVertexAttribLdv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->GetVertexAttribLdv = reinterpret_cast<void (*)(GLuint, GLenum, GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLenum, GLsizei, const
//      GLvoid *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribLPointer
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions20VertexAttribLPointer(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribLPointer);
}

//  writes the data member void (*)(GLuint, GLint, GLenum, GLsizei, const
//      GLvoid *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribLPointer
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions20VertexAttribLPointer(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribLPointer = reinterpret_cast<void (*)(GLuint, GLint, GLenum, GLsizei, const GLvoid *)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexAttribL4dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribL4dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexAttribL4dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribL4dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexAttribL3dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribL3dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexAttribL3dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribL3dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexAttribL2dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribL2dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexAttribL2dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribL2dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexAttribL1dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribL1dv);
}

//  writes the data member void (*)(GLuint, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16VertexAttribL1dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribL1dv = reinterpret_cast<void (*)(GLuint, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble,
//      GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexAttribL4d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribL4d);
}

//  writes the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble,
//      GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL4d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexAttribL4d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribL4d = reinterpret_cast<void (*)(GLuint, GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexAttribL3d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribL3d);
}

//  writes the data member void (*)(GLuint, GLdouble, GLdouble, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL3d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexAttribL3d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribL3d = reinterpret_cast<void (*)(GLuint, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexAttribL2d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribL2d);
}

//  writes the data member void (*)(GLuint, GLdouble, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL2d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexAttribL2d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribL2d = reinterpret_cast<void (*)(GLuint, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexAttribL1d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->VertexAttribL1d);
}

//  writes the data member void (*)(GLuint, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::VertexAttribL1d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions15VertexAttribL1d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->VertexAttribL1d = reinterpret_cast<void (*)(GLuint, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramPipelineInfoLo
//      g
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25GetProgramPipelineInfoLog(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramPipelineInfoLog);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, GLchar *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramPipelineInfoLo
//      g
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25GetProgramPipelineInfoLog(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramPipelineInfoLog = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, GLchar *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ValidateProgramPipeline
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23ValidateProgramPipeline(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ValidateProgramPipeline);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ValidateProgramPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions23ValidateProgramPipeline(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ValidateProgramPipeline = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix4x3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix4x3dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix4x3dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix4x3dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix4x3dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix4x3dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix3x4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix3x4dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix3x4dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix3x4dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix3x4dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix3x4dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix4x2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix4x2dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix4x2dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix4x2dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix4x2dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix4x2dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix2x4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix2x4dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix2x4dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix2x4dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix2x4dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix2x4dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix3x2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix3x2dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix3x2dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix3x2dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix3x2dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix3x2dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix2x3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix2x3dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix2x3dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifo
//      rmMatrix2x3dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix2x3dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix2x3dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix4x3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix4x3fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix4x3fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix4x3fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix4x3fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix4x3fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix3x4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix3x4fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix3x4fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix3x4fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix3x4fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix3x4fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix4x2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix4x2fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix4x2fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix4x2fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix4x2fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix4x2fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix2x4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix2x4fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix2x4fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix2x4fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix2x4fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix2x4fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix3x2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix3x2fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix3x2fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix3x2fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix3x2fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix3x2fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix2x3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix2x3fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix2x3fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUnifor
//      mMatrix2x3fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions25ProgramUniformMatrix2x3fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix2x3fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix4dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix4dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix4dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix4dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix3dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix3dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix3dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix3dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix2dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix2dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix2dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix2dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix4fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix4fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix4fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix4fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix4fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix3fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix3fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix3fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix3fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix3fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix2fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniformMatrix2fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, GLboolean, const
//      GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniformMatrix2fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions23ProgramUniformMatrix2fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniformMatrix2fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, GLboolean, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions18ProgramUniform4uiv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4uiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions18ProgramUniform4uiv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform4uiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLuint, GLuint, GLuint,
//      GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform4ui(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4ui);
}

//  writes the data member void (*)(GLuint, GLint, GLuint, GLuint, GLuint,
//      GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform4ui(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform4ui = reinterpret_cast<void (*)(GLuint, GLint, GLuint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform4dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform4dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform4dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLdouble, GLdouble,
//      GLdouble, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform4d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4d);
}

//  writes the data member void (*)(GLuint, GLint, GLdouble, GLdouble,
//      GLdouble, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform4d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform4d = reinterpret_cast<void (*)(GLuint, GLint, GLdouble, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform4fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform4fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform4fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat,
//      GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform4f(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4f);
}

//  writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat,
//      GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform4f(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform4f = reinterpret_cast<void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform4iv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4iv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform4iv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform4iv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform4i(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform4i);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint,
//      GLint) QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform4i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform4i(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform4i = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions18ProgramUniform3uiv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3uiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions18ProgramUniform3uiv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform3uiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform3ui(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3ui);
}

//  writes the data member void (*)(GLuint, GLint, GLuint, GLuint, GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform3ui(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform3ui = reinterpret_cast<void (*)(GLuint, GLint, GLuint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform3dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform3dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform3dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLdouble, GLdouble,
//      GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform3d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3d);
}

//  writes the data member void (*)(GLuint, GLint, GLdouble, GLdouble,
//      GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform3d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform3d = reinterpret_cast<void (*)(GLuint, GLint, GLdouble, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform3fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform3fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform3fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform3f(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3f);
}

//  writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform3f(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform3f = reinterpret_cast<void (*)(GLuint, GLint, GLfloat, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform3iv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3iv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform3iv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform3iv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform3i(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform3i);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint, GLint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform3i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform3i(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform3i = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions18ProgramUniform2uiv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2uiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions18ProgramUniform2uiv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform2uiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLuint, GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform2ui(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2ui);
}

//  writes the data member void (*)(GLuint, GLint, GLuint, GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform2ui(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform2ui = reinterpret_cast<void (*)(GLuint, GLint, GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform2dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform2dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform2dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLdouble, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform2d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2d);
}

//  writes the data member void (*)(GLuint, GLint, GLdouble, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform2d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform2d = reinterpret_cast<void (*)(GLuint, GLint, GLdouble, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform2fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform2fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform2fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLfloat, GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform2f(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2f);
}

//  writes the data member void (*)(GLuint, GLint, GLfloat, GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform2f(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform2f = reinterpret_cast<void (*)(GLuint, GLint, GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform2iv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2iv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform2iv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform2iv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint, GLint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform2i(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform2i);
}

//  writes the data member void (*)(GLuint, GLint, GLint, GLint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform2i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform2i(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform2i = reinterpret_cast<void (*)(GLuint, GLint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1uiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions18ProgramUniform1uiv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1uiv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1uiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions18ProgramUniform1uiv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform1uiv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1ui
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform1ui(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1ui);
}

//  writes the data member void (*)(GLuint, GLint, GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1ui
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform1ui(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform1ui = reinterpret_cast<void (*)(GLuint, GLint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1dv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform1dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1dv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLdouble *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1dv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform1dv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform1dv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLdouble *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1d
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform1d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1d);
}

//  writes the data member void (*)(GLuint, GLint, GLdouble)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1d
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform1d(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform1d = reinterpret_cast<void (*)(GLuint, GLint, GLdouble)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1fv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform1fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1fv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLfloat *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1fv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform1fv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform1fv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLfloat *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1f
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform1f(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1f);
}

//  writes the data member void (*)(GLuint, GLint, GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1f
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform1f(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform1f = reinterpret_cast<void (*)(GLuint, GLint, GLfloat)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1iv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform1iv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1iv);
}

//  writes the data member void (*)(GLuint, GLint, GLsizei, const GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1iv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramUniform1iv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform1iv = reinterpret_cast<void (*)(GLuint, GLint, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLuint, GLint, GLint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1i
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform1i(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramUniform1i);
}

//  writes the data member void (*)(GLuint, GLint, GLint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramUniform1i
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16ProgramUniform1i(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramUniform1i = reinterpret_cast<void (*)(GLuint, GLint, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramPipelineiv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions20GetProgramPipelineiv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramPipelineiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramPipelineiv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions20GetProgramPipelineiv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramPipelineiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::IsProgramPipeline
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17IsProgramPipeline(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsProgramPipeline);
}

//  writes the data member GLboolean (*)(GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::IsProgramPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17IsProgramPipeline(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->IsProgramPipeline = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GenProgramPipelines
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions19GenProgramPipelines(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GenProgramPipelines);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GenProgramPipelines
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions19GenProgramPipelines(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->GenProgramPipelines = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::DeleteProgramPipelines
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions22DeleteProgramPipelines(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteProgramPipelines);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::DeleteProgramPipelines
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions22DeleteProgramPipelines(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->DeleteProgramPipelines = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::BindProgramPipeline
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions19BindProgramPipeline(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->BindProgramPipeline);
}

//  writes the data member void (*)(GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::BindProgramPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions19BindProgramPipeline(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->BindProgramPipeline = reinterpret_cast<void (*)(GLuint)>(value);
}

//  reads the data member GLuint (*)(GLenum, GLsizei, const GLchar *const *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::CreateShaderProgramv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions20CreateShaderProgramv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->CreateShaderProgramv);
}

//  writes the data member GLuint (*)(GLenum, GLsizei, const GLchar *const *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::CreateShaderProgramv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions20CreateShaderProgramv(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->CreateShaderProgramv = reinterpret_cast<GLuint (*)(GLenum, GLsizei, const GLchar *const *)>(value);
}

//  reads the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ActiveShaderProgram
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions19ActiveShaderProgram(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ActiveShaderProgram);
}

//  writes the data member void (*)(GLuint, GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ActiveShaderProgram
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions19ActiveShaderProgram(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ActiveShaderProgram = reinterpret_cast<void (*)(GLuint, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLbitfield, GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::UseProgramStages
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16UseProgramStages(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->UseProgramStages);
}

//  writes the data member void (*)(GLuint, GLbitfield, GLuint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::UseProgramStages
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16UseProgramStages(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->UseProgramStages = reinterpret_cast<void (*)(GLuint, GLbitfield, GLuint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramParameteri
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramParameteri(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramParameteri);
}

//  writes the data member void (*)(GLuint, GLenum, GLint)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramParameteri
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions17ProgramParameteri(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramParameteri = reinterpret_cast<void (*)(GLuint, GLenum, GLint)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, const GLvoid *, GLsizei)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramBinary
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions13ProgramBinary(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProgramBinary);
}

//  writes the data member void (*)(GLuint, GLenum, const GLvoid *, GLsizei)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ProgramBinary
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions13ProgramBinary(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ProgramBinary = reinterpret_cast<void (*)(GLuint, GLenum, const GLvoid *, GLsizei)>(value);
}

//  reads the data member void (*)(GLuint, GLsizei, GLsizei *, GLenum *,
//      GLvoid *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramBinary
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions16GetProgramBinary(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetProgramBinary);
}

//  writes the data member void (*)(GLuint, GLsizei, GLsizei *, GLenum *,
//      GLvoid *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetProgramBinary
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions16GetProgramBinary(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->GetProgramBinary = reinterpret_cast<void (*)(GLuint, GLsizei, GLsizei *, GLenum *, GLvoid *)>(value);
}

//  reads the data member void (*)(GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ClearDepthf
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions11ClearDepthf(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClearDepthf);
}

//  writes the data member void (*)(GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ClearDepthf
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions11ClearDepthf(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ClearDepthf = reinterpret_cast<void (*)(GLfloat)>(value);
}

//  reads the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangef
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions11DepthRangef(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DepthRangef);
}

//  writes the data member void (*)(GLfloat, GLfloat)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::DepthRangef
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions11DepthRangef(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->DepthRangef = reinterpret_cast<void (*)(GLfloat, GLfloat)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *, GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetShaderPrecisionFormat
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions24GetShaderPrecisionFormat(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetShaderPrecisionFormat);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *, GLint *)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::GetShaderPrecisionFormat
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions24GetShaderPrecisionFormat(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->GetShaderPrecisionFormat = reinterpret_cast<void (*)(GLenum, GLenum, GLint *, GLint *)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *, GLenum, const
//      GLvoid *, GLsizei)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ShaderBinary
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions12ShaderBinary(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ShaderBinary);
}

//  writes the data member void (*)(GLsizei, const GLuint *, GLenum, const
//      GLvoid *, GLsizei)
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ShaderBinary
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions12ShaderBinary(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ShaderBinary = reinterpret_cast<void (*)(GLsizei, const GLuint *, GLenum, const GLvoid *, GLsizei)>(value);
}

//  reads the data member void (*)()
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ReleaseShaderCompiler
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_4_1_CoreBackend9Functions21ReleaseShaderCompiler(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ReleaseShaderCompiler);
}

//  writes the data member void (*)()
//      QOpenGLFunctions_4_1_CoreBackend::Functions::ReleaseShaderCompiler
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_4_1_CoreBackend9Functions21ReleaseShaderCompiler(
    QOpenGLFunctions_4_1_CoreBackend::Functions *self,
    void *value) {
  self->ReleaseShaderCompiler = reinterpret_cast<void (*)()>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_4_1_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_4_1_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_4_1_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
