//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopenglvertexarrayobject_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglvertexarrayobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpenGLVertexArrayObjectHelper::QOpenGLVertexArrayObjectHelper(QOpenGLCon
//      text *context)
extern "C" Q_DECL_EXPORT
QOpenGLVertexArrayObjectHelper *ritual_ZN30QOpenGLVertexArrayObjectHelperC1EP14QOpenGLContext(
    QOpenGLContext *context) {
  return new QOpenGLVertexArrayObjectHelper(context);
}

//  void QOpenGLVertexArrayObjectHelper::initializeFromContext(QOpenGLContext
//      *context)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOpenGLVertexArrayObjectHelper21initializeFromContextEP14QOpenGLContext(
    QOpenGLVertexArrayObjectHelper *self,
    QOpenGLContext *context) {
  self->initializeFromContext(context);
}

//  QOpenGLVertexArrayObjectHelper *QOpenGLVertexArrayObjectHelper::vertexArr
//      ayObjectHelperForContext(QOpenGLContext *context)
extern "C" Q_DECL_EXPORT
QOpenGLVertexArrayObjectHelper *ritual_ZN30QOpenGLVertexArrayObjectHelper33vertexArrayObjectHelperForContextEP14QOpenGLContext(
    QOpenGLContext *context) {
  return QOpenGLVertexArrayObjectHelper::vertexArrayObjectHelperForContext(
      context);
}

//  bool QOpenGLVertexArrayObjectHelper::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QOpenGLVertexArrayObjectHelper7isValidEv(
    const QOpenGLVertexArrayObjectHelper *self) {
  return self->isValid();
}

//  void QOpenGLVertexArrayObjectHelper::glGenVertexArrays(GLsizei n, GLuint
//      *arrays) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK30QOpenGLVertexArrayObjectHelper17glGenVertexArraysEiPj(
    const QOpenGLVertexArrayObjectHelper *self,
    GLsizei n,
    GLuint *arrays) {
  self->glGenVertexArrays(n, arrays);
}

//  void QOpenGLVertexArrayObjectHelper::glDeleteVertexArrays(GLsizei n,
//      const GLuint *arrays) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK30QOpenGLVertexArrayObjectHelper20glDeleteVertexArraysEiPKj(
    const QOpenGLVertexArrayObjectHelper *self,
    GLsizei n,
    const GLuint *arrays) {
  self->glDeleteVertexArrays(n, arrays);
}

//  void QOpenGLVertexArrayObjectHelper::glBindVertexArray(GLuint array)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK30QOpenGLVertexArrayObjectHelper17glBindVertexArrayEj(
    const QOpenGLVertexArrayObjectHelper *self,
    GLuint array) {
  self->glBindVertexArray(array);
}

//  GLboolean QOpenGLVertexArrayObjectHelper::glIsVertexArray(GLuint array)
//      const
extern "C" Q_DECL_EXPORT
GLboolean ritual_ZNK30QOpenGLVertexArrayObjectHelper15glIsVertexArrayEj(
    const QOpenGLVertexArrayObjectHelper *self,
    GLuint array) {
  return self->glIsVertexArray(array);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qt_GenVertexArrays_t
//      QOpenGLVertexArrayObjectHelper::GenVertexArrays
extern "C" Q_DECL_EXPORT
void *ritual_get_30QOpenGLVertexArrayObjectHelper15GenVertexArrays(
    QOpenGLVertexArrayObjectHelper *self) {
  return reinterpret_cast<void *>(self->GenVertexArrays);
}

//  writes the data member qt_GenVertexArrays_t
//      QOpenGLVertexArrayObjectHelper::GenVertexArrays
extern "C" Q_DECL_EXPORT
void ritual_set_30QOpenGLVertexArrayObjectHelper15GenVertexArrays(
    QOpenGLVertexArrayObjectHelper *self,
    void *value) {
  self->GenVertexArrays = reinterpret_cast<QOpenGLVertexArrayObjectHelper::qt_GenVertexArrays_t>(value);
}

//  reads the data member qt_DeleteVertexArrays_t
//      QOpenGLVertexArrayObjectHelper::DeleteVertexArrays
extern "C" Q_DECL_EXPORT
void *ritual_get_30QOpenGLVertexArrayObjectHelper18DeleteVertexArrays(
    QOpenGLVertexArrayObjectHelper *self) {
  return reinterpret_cast<void *>(self->DeleteVertexArrays);
}

//  writes the data member qt_DeleteVertexArrays_t
//      QOpenGLVertexArrayObjectHelper::DeleteVertexArrays
extern "C" Q_DECL_EXPORT
void ritual_set_30QOpenGLVertexArrayObjectHelper18DeleteVertexArrays(
    QOpenGLVertexArrayObjectHelper *self,
    void *value) {
  self->DeleteVertexArrays = reinterpret_cast<QOpenGLVertexArrayObjectHelper::qt_DeleteVertexArrays_t>(value);
}

//  reads the data member qt_BindVertexArray_t
//      QOpenGLVertexArrayObjectHelper::BindVertexArray
extern "C" Q_DECL_EXPORT
void *ritual_get_30QOpenGLVertexArrayObjectHelper15BindVertexArray(
    QOpenGLVertexArrayObjectHelper *self) {
  return reinterpret_cast<void *>(self->BindVertexArray);
}

//  writes the data member qt_BindVertexArray_t
//      QOpenGLVertexArrayObjectHelper::BindVertexArray
extern "C" Q_DECL_EXPORT
void ritual_set_30QOpenGLVertexArrayObjectHelper15BindVertexArray(
    QOpenGLVertexArrayObjectHelper *self,
    void *value) {
  self->BindVertexArray = reinterpret_cast<QOpenGLVertexArrayObjectHelper::qt_BindVertexArray_t>(value);
}

//  reads the data member qt_IsVertexArray_t
//      QOpenGLVertexArrayObjectHelper::IsVertexArray
extern "C" Q_DECL_EXPORT
void *ritual_get_30QOpenGLVertexArrayObjectHelper13IsVertexArray(
    QOpenGLVertexArrayObjectHelper *self) {
  return reinterpret_cast<void *>(self->IsVertexArray);
}

//  writes the data member qt_IsVertexArray_t
//      QOpenGLVertexArrayObjectHelper::IsVertexArray
extern "C" Q_DECL_EXPORT
void ritual_set_30QOpenGLVertexArrayObjectHelper13IsVertexArray(
    QOpenGLVertexArrayObjectHelper *self,
    void *value) {
  self->IsVertexArray = reinterpret_cast<QOpenGLVertexArrayObjectHelper::qt_IsVertexArray_t>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLVertexArrayObjectHelper, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLVertexArrayObjectHelper() {
  return new QMetaType(QMetaType::fromType<QOpenGLVertexArrayObjectHelper>());
}
