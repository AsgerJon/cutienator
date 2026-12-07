//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLFunctions_3_2_CoreBackend::Functions::~Functions()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_3_2_CoreBackend9FunctionsD1Ev(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_3_2_CoreBackend::Functions::Functions()
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_2_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_3_2_CoreBackend9FunctionsC1Ev() {
  return new QOpenGLFunctions_3_2_CoreBackend::Functions();
}

//  QOpenGLFunctions_3_2_CoreBackend::Functions::Functions(const
//      QOpenGLFunctions_3_2_CoreBackend::Functions &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_2_CoreBackend::Functions *ritual_ZN32QOpenGLFunctions_3_2_CoreBackend9FunctionsC1ERKS0_(
    const QOpenGLFunctions_3_2_CoreBackend::Functions *other) {
  return new QOpenGLFunctions_3_2_CoreBackend::Functions(*other);
}

//  reads the data member void (*)(GLuint, GLbitfield)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::SampleMaski
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions11SampleMaski(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->SampleMaski);
}

//  writes the data member void (*)(GLuint, GLbitfield)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::SampleMaski
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions11SampleMaski(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->SampleMaski = reinterpret_cast<void (*)(GLuint, GLbitfield)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLfloat *)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::GetMultisamplefv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions16GetMultisamplefv(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetMultisamplefv);
}

//  writes the data member void (*)(GLenum, GLuint, GLfloat *)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::GetMultisamplefv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions16GetMultisamplefv(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->GetMultisamplefv = reinterpret_cast<void (*)(GLenum, GLuint, GLfloat *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei,
//      GLsizei, GLboolean)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::TexImage3DMultisample
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions21TexImage3DMultisample(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexImage3DMultisample);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei, GLsizei, GLboolean)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::TexImage3DMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions21TexImage3DMultisample(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->TexImage3DMultisample = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei, GLsizei, GLboolean)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei,
//      GLboolean)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::TexImage2DMultisample
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions21TexImage2DMultisample(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->TexImage2DMultisample);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
//      GLsizei, GLboolean)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::TexImage2DMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions21TexImage2DMultisample(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->TexImage2DMultisample = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, GLsizei, GLsizei, GLboolean)>(value);
}

//  reads the data member void (*)(GLsync, GLenum, GLsizei, GLsizei *, GLint
//      *) QOpenGLFunctions_3_2_CoreBackend::Functions::GetSynciv
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions9GetSynciv(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetSynciv);
}

//  writes the data member void (*)(GLsync, GLenum, GLsizei, GLsizei *, GLint
//      *) QOpenGLFunctions_3_2_CoreBackend::Functions::GetSynciv
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions9GetSynciv(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->GetSynciv = reinterpret_cast<void (*)(GLsync, GLenum, GLsizei, GLsizei *, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint64 *)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::GetInteger64v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions13GetInteger64v(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetInteger64v);
}

//  writes the data member void (*)(GLenum, GLint64 *)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::GetInteger64v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions13GetInteger64v(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->GetInteger64v = reinterpret_cast<void (*)(GLenum, GLint64 *)>(value);
}

//  reads the data member void (*)(GLsync, GLbitfield, GLuint64)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::WaitSync
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions8WaitSync(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->WaitSync);
}

//  writes the data member void (*)(GLsync, GLbitfield, GLuint64)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::WaitSync
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions8WaitSync(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->WaitSync = reinterpret_cast<void (*)(GLsync, GLbitfield, GLuint64)>(value);
}

//  reads the data member GLenum (*)(GLsync, GLbitfield, GLuint64)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::ClientWaitSync
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions14ClientWaitSync(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ClientWaitSync);
}

//  writes the data member GLenum (*)(GLsync, GLbitfield, GLuint64)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::ClientWaitSync
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions14ClientWaitSync(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->ClientWaitSync = reinterpret_cast<GLenum (*)(GLsync, GLbitfield, GLuint64)>(value);
}

//  reads the data member void (*)(GLsync)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::DeleteSync
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions10DeleteSync(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DeleteSync);
}

//  writes the data member void (*)(GLsync)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::DeleteSync
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions10DeleteSync(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->DeleteSync = reinterpret_cast<void (*)(GLsync)>(value);
}

//  reads the data member GLboolean (*)(GLsync)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::IsSync
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions6IsSync(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->IsSync);
}

//  writes the data member GLboolean (*)(GLsync)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::IsSync
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions6IsSync(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->IsSync = reinterpret_cast<GLboolean (*)(GLsync)>(value);
}

//  reads the data member GLsync (*)(GLenum, GLbitfield)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::FenceSync
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions9FenceSync(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FenceSync);
}

//  writes the data member GLsync (*)(GLenum, GLbitfield)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::FenceSync
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions9FenceSync(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->FenceSync = reinterpret_cast<GLsync (*)(GLenum, GLbitfield)>(value);
}

//  reads the data member void (*)(GLenum)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::ProvokingVertex
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions15ProvokingVertex(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->ProvokingVertex);
}

//  writes the data member void (*)(GLenum)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::ProvokingVertex
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions15ProvokingVertex(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->ProvokingVertex = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, const GLsizei *, GLenum, const
//      GLvoid *const *, GLsizei, const GLint *) QOpenGLFunctions_3_2_CoreBac
//      kend::Functions::MultiDrawElementsBaseVertex
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions27MultiDrawElementsBaseVertex(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->MultiDrawElementsBaseVertex);
}

//  writes the data member void (*)(GLenum, const GLsizei *, GLenum, const
//      GLvoid *const *, GLsizei, const GLint *) QOpenGLFunctions_3_2_CoreBac
//      kend::Functions::MultiDrawElementsBaseVertex
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions27MultiDrawElementsBaseVertex(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->MultiDrawElementsBaseVertex = reinterpret_cast<void (*)(GLenum, const GLsizei *, GLenum, const GLvoid *const *, GLsizei, const GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid *,
//      GLsizei, GLint) QOpenGLFunctions_3_2_CoreBackend::Functions::DrawElem
//      entsInstancedBaseVertex
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions31DrawElementsInstancedBaseVertex(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElementsInstancedBaseVertex);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid *,
//      GLsizei, GLint) QOpenGLFunctions_3_2_CoreBackend::Functions::DrawElem
//      entsInstancedBaseVertex
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions31DrawElementsInstancedBaseVertex(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->DrawElementsInstancedBaseVertex = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, const GLvoid *, GLsizei, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum,
//      const GLvoid *, GLint) QOpenGLFunctions_3_2_CoreBackend::Functions::D
//      rawRangeElementsBaseVertex
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions27DrawRangeElementsBaseVertex(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawRangeElementsBaseVertex);
}

//  writes the data member void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum,
//      const GLvoid *, GLint) QOpenGLFunctions_3_2_CoreBackend::Functions::D
//      rawRangeElementsBaseVertex
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions27DrawRangeElementsBaseVertex(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->DrawRangeElementsBaseVertex = reinterpret_cast<void (*)(GLenum, GLuint, GLuint, GLsizei, GLenum, const GLvoid *, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid *,
//      GLint)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::DrawElementsBaseVertex
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions22DrawElementsBaseVertex(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->DrawElementsBaseVertex);
}

//  writes the data member void (*)(GLenum, GLsizei, GLenum, const GLvoid *,
//      GLint)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::DrawElementsBaseVertex
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions22DrawElementsBaseVertex(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->DrawElementsBaseVertex = reinterpret_cast<void (*)(GLenum, GLsizei, GLenum, const GLvoid *, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLuint, GLint)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::FramebufferTexture
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions18FramebufferTexture(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->FramebufferTexture);
}

//  writes the data member void (*)(GLenum, GLenum, GLuint, GLint)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::FramebufferTexture
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions18FramebufferTexture(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->FramebufferTexture = reinterpret_cast<void (*)(GLenum, GLenum, GLuint, GLint)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint64 *)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::GetBufferParameteri64v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions22GetBufferParameteri64v(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetBufferParameteri64v);
}

//  writes the data member void (*)(GLenum, GLenum, GLint64 *)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::GetBufferParameteri64v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions22GetBufferParameteri64v(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->GetBufferParameteri64v = reinterpret_cast<void (*)(GLenum, GLenum, GLint64 *)>(value);
}

//  reads the data member void (*)(GLenum, GLuint, GLint64 *)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::GetInteger64i_v
extern "C" Q_DECL_EXPORT
void *ritual_get_32QOpenGLFunctions_3_2_CoreBackend9Functions15GetInteger64i_v(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self) {
  return reinterpret_cast<void *>(self->GetInteger64i_v);
}

//  writes the data member void (*)(GLenum, GLuint, GLint64 *)
//      QOpenGLFunctions_3_2_CoreBackend::Functions::GetInteger64i_v
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLFunctions_3_2_CoreBackend9Functions15GetInteger64i_v(
    QOpenGLFunctions_3_2_CoreBackend::Functions *self,
    void *value) {
  self->GetInteger64i_v = reinterpret_cast<void (*)(GLenum, GLuint, GLint64 *)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_3_2_CoreBackend::Functions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_3_2_CoreBackend_Functions() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_3_2_CoreBackend::Functions>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
