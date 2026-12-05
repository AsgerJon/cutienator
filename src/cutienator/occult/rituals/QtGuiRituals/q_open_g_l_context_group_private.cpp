//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopenglcontext_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/qopenglcontext.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qopenglcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpenGLContextGroup *QOpenGLContextGroupPrivate::q_func()
extern "C" Q_DECL_EXPORT
QOpenGLContextGroup *ritual_ZN26QOpenGLContextGroupPrivate6q_funcEv(
    QOpenGLContextGroupPrivate *self) {
  return self->q_func();
}

//  const QOpenGLContextGroup *QOpenGLContextGroupPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QOpenGLContextGroup *ritual_ZNK26QOpenGLContextGroupPrivate6q_funcEv(
    const QOpenGLContextGroupPrivate *self) {
  return self->q_func();
}

//  QOpenGLContextGroupPrivate::QOpenGLContextGroupPrivate()
extern "C" Q_DECL_EXPORT
QOpenGLContextGroupPrivate *ritual_ZN26QOpenGLContextGroupPrivateC1Ev() {
  return new QOpenGLContextGroupPrivate();
}

//  QOpenGLContextGroupPrivate::~QOpenGLContextGroupPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QOpenGLContextGroupPrivateD1Ev(
    QOpenGLContextGroupPrivate *self) {
  delete self;
}

//  void QOpenGLContextGroupPrivate::addContext(QOpenGLContext *ctx)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QOpenGLContextGroupPrivate10addContextEP14QOpenGLContext(
    QOpenGLContextGroupPrivate *self,
    QOpenGLContext *ctx) {
  self->addContext(ctx);
}

//  void QOpenGLContextGroupPrivate::removeContext(QOpenGLContext *ctx)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QOpenGLContextGroupPrivate13removeContextEP14QOpenGLContext(
    QOpenGLContextGroupPrivate *self,
    QOpenGLContext *ctx) {
  self->removeContext(ctx);
}

//  void QOpenGLContextGroupPrivate::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QOpenGLContextGroupPrivate7cleanupEv(
    QOpenGLContextGroupPrivate *self) {
  self->cleanup();
}

//  void QOpenGLContextGroupPrivate::deletePendingResources(QOpenGLContext
//      *ctx)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QOpenGLContextGroupPrivate22deletePendingResourcesEP14QOpenGLContext(
    QOpenGLContextGroupPrivate *self,
    QOpenGLContext *ctx) {
  self->deletePendingResources(ctx);
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#include <QtCore/qatomic.h>
#include <QtCore/qlist.h>

//  reads the data member QOpenGLContext *
//      QOpenGLContextGroupPrivate::m_context
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_26QOpenGLContextGroupPrivate9m_context(
    QOpenGLContextGroupPrivate *self) {
  return self->m_context;
}

//  writes the data member QOpenGLContext *
//      QOpenGLContextGroupPrivate::m_context
extern "C" Q_DECL_EXPORT
void ritual_set_26QOpenGLContextGroupPrivate9m_context(
    QOpenGLContextGroupPrivate *self,
    QOpenGLContext *value) {
  self->m_context = value;
}

//  reads the data member QList<QOpenGLContext *>
//      QOpenGLContextGroupPrivate::m_shares
extern "C" Q_DECL_EXPORT
QList<QOpenGLContext *> *ritual_get_26QOpenGLContextGroupPrivate8m_shares(
    QOpenGLContextGroupPrivate *self) {
  return &self->m_shares;
}

//  writes the data member QList<QOpenGLContext *>
//      QOpenGLContextGroupPrivate::m_shares
extern "C" Q_DECL_EXPORT
void ritual_set_26QOpenGLContextGroupPrivate8m_shares(
    QOpenGLContextGroupPrivate *self,
    const QList<QOpenGLContext *> *value) {
  self->m_shares = *value;
}

//  reads the data member QAtomicInt QOpenGLContextGroupPrivate::m_refs
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_26QOpenGLContextGroupPrivate6m_refs(
    QOpenGLContextGroupPrivate *self) {
  return &self->m_refs;
}

//  writes the data member QAtomicInt QOpenGLContextGroupPrivate::m_refs
extern "C" Q_DECL_EXPORT
void ritual_set_26QOpenGLContextGroupPrivate6m_refs(
    QOpenGLContextGroupPrivate *self,
    const QAtomicInt *value) {
  self->m_refs = *value;
}

//  reads the data member QList<QOpenGLSharedResource *>
//      QOpenGLContextGroupPrivate::m_sharedResources
extern "C" Q_DECL_EXPORT
QList<QOpenGLSharedResource *> *ritual_get_26QOpenGLContextGroupPrivate17m_sharedResources(
    QOpenGLContextGroupPrivate *self) {
  return &self->m_sharedResources;
}

//  writes the data member QList<QOpenGLSharedResource *>
//      QOpenGLContextGroupPrivate::m_sharedResources
extern "C" Q_DECL_EXPORT
void ritual_set_26QOpenGLContextGroupPrivate17m_sharedResources(
    QOpenGLContextGroupPrivate *self,
    const QList<QOpenGLSharedResource *> *value) {
  self->m_sharedResources = *value;
}

//  reads the data member QList<QOpenGLSharedResource *>
//      QOpenGLContextGroupPrivate::m_pendingDeletion
extern "C" Q_DECL_EXPORT
QList<QOpenGLSharedResource *> *ritual_get_26QOpenGLContextGroupPrivate17m_pendingDeletion(
    QOpenGLContextGroupPrivate *self) {
  return &self->m_pendingDeletion;
}

//  writes the data member QList<QOpenGLSharedResource *>
//      QOpenGLContextGroupPrivate::m_pendingDeletion
extern "C" Q_DECL_EXPORT
void ritual_set_26QOpenGLContextGroupPrivate17m_pendingDeletion(
    QOpenGLContextGroupPrivate *self,
    const QList<QOpenGLSharedResource *> *value) {
  self->m_pendingDeletion = *value;
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)

//  reads the data member QHash<QOpenGLMultiGroupSharedResource *,
//      QOpenGLSharedResource *> QOpenGLContextGroupPrivate::m_resources
extern "C" Q_DECL_EXPORT
QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *> *ritual_get_26QOpenGLContextGroupPrivate11m_resources(
    QOpenGLContextGroupPrivate *self) {
  return &self->m_resources;
}

//  writes the data member QHash<QOpenGLMultiGroupSharedResource *,
//      QOpenGLSharedResource *> QOpenGLContextGroupPrivate::m_resources
extern "C" Q_DECL_EXPORT
void ritual_set_26QOpenGLContextGroupPrivate11m_resources(
    QOpenGLContextGroupPrivate *self,
    const QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *> *value) {
  self->m_resources = *value;
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)
