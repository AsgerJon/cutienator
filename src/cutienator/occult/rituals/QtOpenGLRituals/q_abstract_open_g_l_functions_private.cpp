//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtOpenGL/qtopenglglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if !defined(QT_NO_OPENGL)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtOpenGL/qopenglversionfunctions.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/qopenglversionfunctions.h>
#include <QtOpenGL/private/qopenglversionfunctions_p.h>
#include <QtGui/qopenglcontext.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/opengl/qopenglversionfunctions.cpp, line 35, as _ZN25QOpenGLContextVersionData10forContextEP14QOpenGLContext
inline QOpenGLContextVersionData *QOpenGLContextVersionData::forContext(QOpenGLContext *context)
{
    QOpenGLContextPrivate *context_d = QOpenGLContextPrivate::get(context);
    if (context_d->versionFunctions == nullptr)
        context_d->versionFunctions = new QOpenGLContextVersionData;

    return static_cast<QOpenGLContextVersionData *>(context_d->versionFunctions);
}

//  from src/opengl/qopenglversionfunctions.cpp, line 82, as _ZN30QOpenGLVersionFunctionsStorage7backendEP14QOpenGLContextN30QOpenGLVersionFunctionsBackend7VersionE
inline QOpenGLVersionFunctionsBackend *QOpenGLVersionFunctionsStorage::backend(QOpenGLContext *context, QOpenGLVersionFunctionsBackend::Version v)
{
#if QT_CONFIG(opengles2)
    Q_UNUSED(context);
    Q_UNUSED(v);
    return 0;
#else
    if (!backends) {
        backends = new QOpenGLVersionFunctionsBackend *[QOpenGLVersionFunctionsBackend::OpenGLVersionBackendCount];
        memset(backends, 0, sizeof(QOpenGLVersionFunctionsBackend *)*QOpenGLVersionFunctionsBackend::OpenGLVersionBackendCount);
    }
    if (backends[v])
        return backends[v];

    switch(v) {
#define VERSION_ENUM(X) QOpenGLVersionFunctionsBackend::OpenGL_##X
#define CREATE_BACKEND(X) \
    case VERSION_ENUM(X): \
        backends[VERSION_ENUM(X)] = new QOpenGLFunctions_##X##Backend(context); \
        break;
    QT_OPENGL_VERSIONS(CREATE_BACKEND)
    case QOpenGLVersionFunctionsBackend::OpenGLVersionBackendCount:
        Q_UNREACHABLE();
    }
    // the storage keeps one ref
    ++backends[v]->refs;
    return backends[v];
#endif
}

//  from src/opengl/qopenglversionfunctions.cpp, line 58, as _ZN30QOpenGLVersionFunctionsStorageC1Ev
inline QOpenGLVersionFunctionsStorage::QOpenGLVersionFunctionsStorage()
    : backends(nullptr)
{
}

//  from src/opengl/qopenglversionfunctions.cpp, line 23, as _ZN25QOpenGLContextVersionDataD1Ev
inline QOpenGLContextVersionData::~QOpenGLContextVersionData()
{
    for (auto *f : std::as_const(externalFunctions)) {
        auto *fp = QAbstractOpenGLFunctionsPrivate::get(f);
        fp->owningContext = nullptr;
        fp->initialized = false;
    }
    externalFunctions.clear();
    qDeleteAll(functions);
    functions.clear();
}

//  from src/opengl/qopenglversionfunctions.cpp, line 63, as _ZN30QOpenGLVersionFunctionsStorageD1Ev
inline QOpenGLVersionFunctionsStorage::~QOpenGLVersionFunctionsStorage()
{
#if !QT_CONFIG(opengles2)
    if (backends) {

        int i = 0;

#define DELETE_BACKEND(X) \
        if (backends[i] && !--backends[i]->refs) \
            delete static_cast<QOpenGLFunctions_##X##Backend*>(backends[i]); \
        ++i;

        QT_OPENGL_VERSIONS(DELETE_BACKEND)
#undef DELETE_BACKEND
        delete[] backends;
    }
#endif
}

//  from src/opengl/qopenglversionfunctions.cpp, line 118, as _ZN31QAbstractOpenGLFunctionsPrivate23insertExternalFunctionsEP14QOpenGLContextP24QAbstractOpenGLFunctions
inline void QAbstractOpenGLFunctionsPrivate::insertExternalFunctions(QOpenGLContext *context, QAbstractOpenGLFunctions *f)
{
    Q_ASSERT(context);
    QOpenGLContextVersionData::forContext(context)->externalFunctions.insert(f);
}

//  from src/opengl/qopenglversionfunctions.cpp, line 124, as _ZN31QAbstractOpenGLFunctionsPrivate23removeExternalFunctionsEP14QOpenGLContextP24QAbstractOpenGLFunctions
inline void QAbstractOpenGLFunctionsPrivate::removeExternalFunctions(QOpenGLContext *context, QAbstractOpenGLFunctions *f)
{
    Q_ASSERT(context);
    QOpenGLContextVersionData::forContext(context)->externalFunctions.remove(f);
}
//  -----------------------------------------------------------------------

//  QAbstractOpenGLFunctionsPrivate::QAbstractOpenGLFunctionsPrivate()
extern "C" Q_DECL_EXPORT
QAbstractOpenGLFunctionsPrivate *ritual_ZN31QAbstractOpenGLFunctionsPrivateC1Ev() {
  return new QAbstractOpenGLFunctionsPrivate();
}

//  void
//      QAbstractOpenGLFunctionsPrivate::insertExternalFunctions(QOpenGLConte
//      xt *context, QAbstractOpenGLFunctions *f)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QAbstractOpenGLFunctionsPrivate23insertExternalFunctionsEP14QOpenGLContextP24QAbstractOpenGLFunctions(
    QOpenGLContext *context,
    QAbstractOpenGLFunctions *f) {
  QAbstractOpenGLFunctionsPrivate::insertExternalFunctions(context, f);
}

//  void
//      QAbstractOpenGLFunctionsPrivate::removeExternalFunctions(QOpenGLConte
//      xt *context, QAbstractOpenGLFunctions *f)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QAbstractOpenGLFunctionsPrivate23removeExternalFunctionsEP14QOpenGLContextP24QAbstractOpenGLFunctions(
    QOpenGLContext *context,
    QAbstractOpenGLFunctions *f) {
  QAbstractOpenGLFunctionsPrivate::removeExternalFunctions(context, f);
}

//  QAbstractOpenGLFunctionsPrivate
//      *QAbstractOpenGLFunctionsPrivate::get(QAbstractOpenGLFunctions *q)
extern "C" Q_DECL_EXPORT
QAbstractOpenGLFunctionsPrivate *ritual_ZN31QAbstractOpenGLFunctionsPrivate3getEP24QAbstractOpenGLFunctions(
    QAbstractOpenGLFunctions *q) {
  return QAbstractOpenGLFunctionsPrivate::get(q);
}

//  QAbstractOpenGLFunctionsPrivate::~QAbstractOpenGLFunctionsPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QAbstractOpenGLFunctionsPrivateD1Ev(
    QAbstractOpenGLFunctionsPrivate *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)

//  QAbstractOpenGLFunctionsPrivate::QAbstractOpenGLFunctionsPrivate(const
//      QAbstractOpenGLFunctionsPrivate &other)
extern "C" Q_DECL_EXPORT
QAbstractOpenGLFunctionsPrivate *ritual_ZN31QAbstractOpenGLFunctionsPrivateC1ERKS_(
    const QAbstractOpenGLFunctionsPrivate *other) {
  return new QAbstractOpenGLFunctionsPrivate(*other);
}

//  reads the data member QOpenGLContext *
//      QAbstractOpenGLFunctionsPrivate::owningContext
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_31QAbstractOpenGLFunctionsPrivate13owningContext(
    QAbstractOpenGLFunctionsPrivate *self) {
  return self->owningContext;
}

//  writes the data member QOpenGLContext *
//      QAbstractOpenGLFunctionsPrivate::owningContext
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstractOpenGLFunctionsPrivate13owningContext(
    QAbstractOpenGLFunctionsPrivate *self,
    QOpenGLContext *value) {
  self->owningContext = value;
}

//  reads the data member bool QAbstractOpenGLFunctionsPrivate::initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_31QAbstractOpenGLFunctionsPrivate11initialized(
    QAbstractOpenGLFunctionsPrivate *self) {
  return self->initialized;
}

//  writes the data member bool QAbstractOpenGLFunctionsPrivate::initialized
extern "C" Q_DECL_EXPORT
void ritual_set_31QAbstractOpenGLFunctionsPrivate11initialized(
    QAbstractOpenGLFunctionsPrivate *self,
    bool value) {
  self->initialized = value;
}

#endif  // !defined(QT_NO_OPENGL)
