//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopenglcontext_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qopenglcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QOpenGLMultiGroupSharedResource::QOpenGLMultiGroupSharedResource()
extern "C" Q_DECL_EXPORT
QOpenGLMultiGroupSharedResource *ritual_ZN31QOpenGLMultiGroupSharedResourceC1Ev() {
  return new QOpenGLMultiGroupSharedResource();
}

//  QOpenGLMultiGroupSharedResource::~QOpenGLMultiGroupSharedResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QOpenGLMultiGroupSharedResourceD1Ev(
    QOpenGLMultiGroupSharedResource *self) {
  delete self;
}

//  void QOpenGLMultiGroupSharedResource::insert(QOpenGLContext *context,
//      QOpenGLSharedResource *value)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QOpenGLMultiGroupSharedResource6insertEP14QOpenGLContextP21QOpenGLSharedResource(
    QOpenGLMultiGroupSharedResource *self,
    QOpenGLContext *context,
    QOpenGLSharedResource *value) {
  self->insert(context, value);
}

//  void QOpenGLMultiGroupSharedResource::cleanup(QOpenGLContextGroup *group,
//      QOpenGLSharedResource *value)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QOpenGLMultiGroupSharedResource7cleanupEP19QOpenGLContextGroupP21QOpenGLSharedResource(
    QOpenGLMultiGroupSharedResource *self,
    QOpenGLContextGroup *group,
    QOpenGLSharedResource *value) {
  self->cleanup(group, value);
}

//  QOpenGLSharedResource
//      *QOpenGLMultiGroupSharedResource::value(QOpenGLContext *context)
extern "C" Q_DECL_EXPORT
QOpenGLSharedResource *ritual_ZN31QOpenGLMultiGroupSharedResource5valueEP14QOpenGLContext(
    QOpenGLMultiGroupSharedResource *self,
    QOpenGLContext *context) {
  return self->value(context);
}

//  QList<QOpenGLSharedResource *>
//      QOpenGLMultiGroupSharedResource::resources() const
extern "C" Q_DECL_EXPORT
QList<QOpenGLSharedResource *> *ritual_ZNK31QOpenGLMultiGroupSharedResource9resourcesEv(
    const QOpenGLMultiGroupSharedResource *self) {
  return new QList<QOpenGLSharedResource *>(self->resources());
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#include <QtCore/qatomic.h>
#include <QtGui/qopenglcontext.h>

//  reads the data member QAtomicInt QOpenGLMultiGroupSharedResource::active
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_31QOpenGLMultiGroupSharedResource6active(
    QOpenGLMultiGroupSharedResource *self) {
  return &self->active;
}

//  writes the data member QAtomicInt QOpenGLMultiGroupSharedResource::active
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLMultiGroupSharedResource6active(
    QOpenGLMultiGroupSharedResource *self,
    const QAtomicInt *value) {
  self->active = *value;
}

//  reads the data member QList<QOpenGLContextGroup *>
//      QOpenGLMultiGroupSharedResource::m_groups
extern "C" Q_DECL_EXPORT
QList<QOpenGLContextGroup *> *ritual_get_31QOpenGLMultiGroupSharedResource8m_groups(
    QOpenGLMultiGroupSharedResource *self) {
  return &self->m_groups;
}

//  writes the data member QList<QOpenGLContextGroup *>
//      QOpenGLMultiGroupSharedResource::m_groups
extern "C" Q_DECL_EXPORT
void ritual_set_31QOpenGLMultiGroupSharedResource8m_groups(
    QOpenGLMultiGroupSharedResource *self,
    const QList<QOpenGLContextGroup *> *value) {
  self->m_groups = *value;
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)

//  the QMetaType of QOpenGLMultiGroupSharedResource, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLMultiGroupSharedResource() {
  return new QMetaType(QMetaType::fromType<QOpenGLMultiGroupSharedResource>());
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)
