//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopenglqueryhelper_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#include <QtCore/private/qglobal_p.h>
#if !QT_CONFIG(opengles2)
#if !QT_CONFIG(opengles2)
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglqueryhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpenGLQueryHelper::QOpenGLQueryHelper(QOpenGLContext *context)
extern "C" Q_DECL_EXPORT
QOpenGLQueryHelper *ritual_ZN18QOpenGLQueryHelperC1EP14QOpenGLContext(
    QOpenGLContext *context) {
  return new QOpenGLQueryHelper(context);
}

//  void QOpenGLQueryHelper::glGetQueryObjectuiv(GLuint id, GLenum pname,
//      GLuint *params)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelper19glGetQueryObjectuivEjjPj(
    QOpenGLQueryHelper *self,
    GLuint id,
    GLenum pname,
    GLuint *params) {
  self->glGetQueryObjectuiv(id, pname, params);
}

//  void QOpenGLQueryHelper::glGetQueryObjectiv(GLuint id, GLenum pname,
//      GLint *params)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelper18glGetQueryObjectivEjjPi(
    QOpenGLQueryHelper *self,
    GLuint id,
    GLenum pname,
    GLint *params) {
  self->glGetQueryObjectiv(id, pname, params);
}

//  void QOpenGLQueryHelper::glGetQueryiv(GLenum target, GLenum pname, GLint
//      *params)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelper12glGetQueryivEjjPi(
    QOpenGLQueryHelper *self,
    GLenum target,
    GLenum pname,
    GLint *params) {
  self->glGetQueryiv(target, pname, params);
}

//  void QOpenGLQueryHelper::glEndQuery(GLenum target)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelper10glEndQueryEj(
    QOpenGLQueryHelper *self,
    GLenum target) {
  self->glEndQuery(target);
}

//  void QOpenGLQueryHelper::glBeginQuery(GLenum target, GLuint id)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelper12glBeginQueryEjj(
    QOpenGLQueryHelper *self,
    GLenum target,
    GLuint id) {
  self->glBeginQuery(target, id);
}

//  GLboolean QOpenGLQueryHelper::glIsQuery(GLuint id)
extern "C" Q_DECL_EXPORT
GLboolean ritual_ZN18QOpenGLQueryHelper9glIsQueryEj(
    QOpenGLQueryHelper *self,
    GLuint id) {
  return self->glIsQuery(id);
}

//  void QOpenGLQueryHelper::glDeleteQueries(GLsizei n, const GLuint *ids)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelper15glDeleteQueriesEiPKj(
    QOpenGLQueryHelper *self,
    GLsizei n,
    const GLuint *ids) {
  self->glDeleteQueries(n, ids);
}

//  void QOpenGLQueryHelper::glGenQueries(GLsizei n, GLuint *ids)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelper12glGenQueriesEiPj(
    QOpenGLQueryHelper *self,
    GLsizei n,
    GLuint *ids) {
  self->glGenQueries(n, ids);
}

//  void QOpenGLQueryHelper::glGetInteger64v(GLenum pname, GLint64 *params)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelper15glGetInteger64vEjPl(
    QOpenGLQueryHelper *self,
    GLenum pname,
    GLint64 *params) {
  self->glGetInteger64v(pname, params);
}

//  void QOpenGLQueryHelper::glGetQueryObjectui64v(GLuint id, GLenum pname,
//      GLuint64 *params)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelper21glGetQueryObjectui64vEjjPm(
    QOpenGLQueryHelper *self,
    GLuint id,
    GLenum pname,
    GLuint64 *params) {
  self->glGetQueryObjectui64v(id, pname, params);
}

//  void QOpenGLQueryHelper::glGetQueryObjecti64v(GLuint id, GLenum pname,
//      GLint64 *params)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelper20glGetQueryObjecti64vEjjPl(
    QOpenGLQueryHelper *self,
    GLuint id,
    GLenum pname,
    GLint64 *params) {
  self->glGetQueryObjecti64v(id, pname, params);
}

//  void QOpenGLQueryHelper::glQueryCounter(GLuint id, GLenum target)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelper14glQueryCounterEjj(
    QOpenGLQueryHelper *self,
    GLuint id,
    GLenum target) {
  self->glQueryCounter(id, target);
}

//  QOpenGLQueryHelper::~QOpenGLQueryHelper()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLQueryHelperD1Ev(QOpenGLQueryHelper *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !QT_CONFIG(opengles2)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !QT_CONFIG(opengles2)
#if !QT_CONFIG(opengles2)

//  QOpenGLQueryHelper::QOpenGLQueryHelper(const QOpenGLQueryHelper &other)
extern "C" Q_DECL_EXPORT
QOpenGLQueryHelper *ritual_ZN18QOpenGLQueryHelperC1ERKS_(
    const QOpenGLQueryHelper *other) {
  return new QOpenGLQueryHelper(*other);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLQueryHelper::GetQueryObjectuiv
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper17GetQueryObjectuiv(
    QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->GetQueryObjectuiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint *)
//      QOpenGLQueryHelper::GetQueryObjectuiv
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper17GetQueryObjectuiv(
    QOpenGLQueryHelper *self,
    void *value) {
  self->GetQueryObjectuiv = reinterpret_cast<void (*)(GLuint, GLenum, GLuint *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLQueryHelper::GetQueryObjectiv
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper16GetQueryObjectiv(
    QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->GetQueryObjectiv);
}

//  writes the data member void (*)(GLuint, GLenum, GLint *)
//      QOpenGLQueryHelper::GetQueryObjectiv
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper16GetQueryObjectiv(
    QOpenGLQueryHelper *self,
    void *value) {
  self->GetQueryObjectiv = reinterpret_cast<void (*)(GLuint, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLQueryHelper::GetQueryiv
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper10GetQueryiv(QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->GetQueryiv);
}

//  writes the data member void (*)(GLenum, GLenum, GLint *)
//      QOpenGLQueryHelper::GetQueryiv
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper10GetQueryiv(
    QOpenGLQueryHelper *self,
    void *value) {
  self->GetQueryiv = reinterpret_cast<void (*)(GLenum, GLenum, GLint *)>(value);
}

//  reads the data member void (*)(GLenum) QOpenGLQueryHelper::EndQuery
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper8EndQuery(QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->EndQuery);
}

//  writes the data member void (*)(GLenum) QOpenGLQueryHelper::EndQuery
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper8EndQuery(
    QOpenGLQueryHelper *self,
    void *value) {
  self->EndQuery = reinterpret_cast<void (*)(GLenum)>(value);
}

//  reads the data member void (*)(GLenum, GLuint)
//      QOpenGLQueryHelper::BeginQuery
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper10BeginQuery(QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->BeginQuery);
}

//  writes the data member void (*)(GLenum, GLuint)
//      QOpenGLQueryHelper::BeginQuery
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper10BeginQuery(
    QOpenGLQueryHelper *self,
    void *value) {
  self->BeginQuery = reinterpret_cast<void (*)(GLenum, GLuint)>(value);
}

//  reads the data member GLboolean (*)(GLuint) QOpenGLQueryHelper::IsQuery
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper7IsQuery(QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->IsQuery);
}

//  writes the data member GLboolean (*)(GLuint) QOpenGLQueryHelper::IsQuery
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper7IsQuery(
    QOpenGLQueryHelper *self,
    void *value) {
  self->IsQuery = reinterpret_cast<GLboolean (*)(GLuint)>(value);
}

//  reads the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLQueryHelper::DeleteQueries
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper13DeleteQueries(
    QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->DeleteQueries);
}

//  writes the data member void (*)(GLsizei, const GLuint *)
//      QOpenGLQueryHelper::DeleteQueries
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper13DeleteQueries(
    QOpenGLQueryHelper *self,
    void *value) {
  self->DeleteQueries = reinterpret_cast<void (*)(GLsizei, const GLuint *)>(value);
}

//  reads the data member void (*)(GLsizei, GLuint *)
//      QOpenGLQueryHelper::GenQueries
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper10GenQueries(QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->GenQueries);
}

//  writes the data member void (*)(GLsizei, GLuint *)
//      QOpenGLQueryHelper::GenQueries
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper10GenQueries(
    QOpenGLQueryHelper *self,
    void *value) {
  self->GenQueries = reinterpret_cast<void (*)(GLsizei, GLuint *)>(value);
}

//  reads the data member void (*)(GLenum, GLint64 *)
//      QOpenGLQueryHelper::GetInteger64v
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper13GetInteger64v(
    QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->GetInteger64v);
}

//  writes the data member void (*)(GLenum, GLint64 *)
//      QOpenGLQueryHelper::GetInteger64v
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper13GetInteger64v(
    QOpenGLQueryHelper *self,
    void *value) {
  self->GetInteger64v = reinterpret_cast<void (*)(GLenum, GLint64 *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLuint64 *)
//      QOpenGLQueryHelper::GetQueryObjectui64v
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper19GetQueryObjectui64v(
    QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->GetQueryObjectui64v);
}

//  writes the data member void (*)(GLuint, GLenum, GLuint64 *)
//      QOpenGLQueryHelper::GetQueryObjectui64v
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper19GetQueryObjectui64v(
    QOpenGLQueryHelper *self,
    void *value) {
  self->GetQueryObjectui64v = reinterpret_cast<void (*)(GLuint, GLenum, GLuint64 *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum, GLint64 *)
//      QOpenGLQueryHelper::GetQueryObjecti64v
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper18GetQueryObjecti64v(
    QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->GetQueryObjecti64v);
}

//  writes the data member void (*)(GLuint, GLenum, GLint64 *)
//      QOpenGLQueryHelper::GetQueryObjecti64v
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper18GetQueryObjecti64v(
    QOpenGLQueryHelper *self,
    void *value) {
  self->GetQueryObjecti64v = reinterpret_cast<void (*)(GLuint, GLenum, GLint64 *)>(value);
}

//  reads the data member void (*)(GLuint, GLenum)
//      QOpenGLQueryHelper::QueryCounter
extern "C" Q_DECL_EXPORT
void *ritual_get_18QOpenGLQueryHelper12QueryCounter(
    QOpenGLQueryHelper *self) {
  return reinterpret_cast<void *>(self->QueryCounter);
}

//  writes the data member void (*)(GLuint, GLenum)
//      QOpenGLQueryHelper::QueryCounter
extern "C" Q_DECL_EXPORT
void ritual_set_18QOpenGLQueryHelper12QueryCounter(
    QOpenGLQueryHelper *self,
    void *value) {
  self->QueryCounter = reinterpret_cast<void (*)(GLuint, GLenum)>(value);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !QT_CONFIG(opengles2)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !QT_CONFIG(opengles2)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLQueryHelper, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLQueryHelper() {
  return new QMetaType(QMetaType::fromType<QOpenGLQueryHelper>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !QT_CONFIG(opengles2)
