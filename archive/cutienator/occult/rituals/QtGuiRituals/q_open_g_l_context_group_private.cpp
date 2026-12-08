//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopenglcontext_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/qopenglcontext.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qopenglcontext_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QOpenGLContextGroupPrivate that Python can take functions over in. Every QOpenGLContextGroupPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQOpenGLContextGroupPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQOpenGLContextGroupPrivate : public QOpenGLContextGroupPrivate {
public:
  using QOpenGLContextGroupPrivate::QOpenGLContextGroupPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQOpenGLContextGroupPrivateCall0 cuteCall = reinterpret_cast<CuteQOpenGLContextGroupPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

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
  return new CuteQOpenGLContextGroupPrivate();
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)

//  a Python function taken by a CuteQOpenGLContextGroupPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpenGLContextGroupPrivate(
    QOpenGLContextGroupPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpenGLContextGroupPrivate *>(self)->take(key, call);
}

//  the QMetaType of QOpenGLContextGroupPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLContextGroupPrivate() {
  return new QMetaType(QMetaType::fromType<QOpenGLContextGroupPrivate>());
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)
