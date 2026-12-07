//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglvertexarrayobject.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtOpenGL/qopenglvertexarrayobject.h>

//  QOpenGLVertexArrayObject::Binder::Binder(QOpenGLVertexArrayObject *v)
extern "C" Q_DECL_EXPORT
QOpenGLVertexArrayObject::Binder *ritual_ZN24QOpenGLVertexArrayObject6BinderC1EPS_(
    QOpenGLVertexArrayObject *v) {
  return new QOpenGLVertexArrayObject::Binder(v);
}

//  QOpenGLVertexArrayObject::Binder::~Binder()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpenGLVertexArrayObject6BinderD1Ev(
    QOpenGLVertexArrayObject::Binder *self) {
  delete self;
}

//  void QOpenGLVertexArrayObject::Binder::release()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpenGLVertexArrayObject6Binder7releaseEv(
    QOpenGLVertexArrayObject::Binder *self) {
  self->release();
}

//  void QOpenGLVertexArrayObject::Binder::rebind()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpenGLVertexArrayObject6Binder6rebindEv(
    QOpenGLVertexArrayObject::Binder *self) {
  self->rebind();
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)

//  reads the data member QOpenGLVertexArrayObject *
//      QOpenGLVertexArrayObject::Binder::vao
extern "C" Q_DECL_EXPORT
QOpenGLVertexArrayObject *ritual_get_24QOpenGLVertexArrayObject6Binder3vao(
    QOpenGLVertexArrayObject::Binder *self) {
  return self->vao;
}

//  writes the data member QOpenGLVertexArrayObject *
//      QOpenGLVertexArrayObject::Binder::vao
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGLVertexArrayObject6Binder3vao(
    QOpenGLVertexArrayObject::Binder *self,
    QOpenGLVertexArrayObject *value) {
  self->vao = value;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)

//  the QMetaType of QOpenGLVertexArrayObject::Binder, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLVertexArrayObject_Binder() {
  return new QMetaType(QMetaType::fromType<QOpenGLVertexArrayObject::Binder>());
}

#endif  // !defined(QT_NO_OPENGL)
