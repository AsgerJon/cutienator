//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost. Edited by hand on 2026-12-07:
//  ritual_cute_functions_private_functions_backend, with the code of Qt
//  it needs copied from Qt's source (see the end of the file).
#include <QtOpenGL/qtopenglglobal.h>
#include <QtCore/private/qglobal_p.h>
#if !defined(QT_NO_OPENGL)
#include <QtCore/private/qglobal_p.h>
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

//  Added by hand on 2026-12-07, for
//  QAbstractOpenGLFunctionsPrivate.functionsBackend: Qt's
//  'QOpenGLVersionFunctionsBackend
//  *QAbstractOpenGLFunctionsPrivate::functionsBackend(QOpenGLContext
//  *context, QOpenGLVersionFunctionsBackend::Version v)'. Qt's library has
//  no name for it (the class is not exported), nor for the 'init()' of
//  the backends it makes, which the inline constructor of each backend
//  calls: both are copied from Qt's source below, as Qt wrote them, beside
//  the copies of 'forContext' and 'backend' RitualGenerator's CopyExpert
//  put above.
#if !defined(QT_NO_OPENGL)
#include <QtOpenGL/qopenglversionfunctions.h>
#include <QtOpenGL/private/qopenglversionfunctions_p.h>
#include <QtGui/qopenglcontext.h>
#include <cstring>

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) 2013 Klaralvdalens Datakonsult AB (KDAB),
//  Copyright (C) 2016 The Qt Company Ltd. It stays under the license
//  of the file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only

#if !QT_CONFIG(opengles2)
//  from src/opengl/qopenglversionfunctions.cpp, lines 40 to 56 and 303
//  to 332, as _ZN32QOpenGLFunctions_1_0_CoreBackend4initEv and the 26
//  others. Copied by hand on 2026-12-07: the 'init()' of each of the 27
//  backends, which Qt writes by its macro QT_OPENGL_IMPLEMENT, defined in
//  that file alone. The macros are here under names of ours, the class
//  is named by the part of its name Qt's QT_OPENGL_VERSIONS names it by,
//  'inline' is put before the function, and 'strlen' is 'std::strlen'.
#define CUTE_QT_OPENGL_COUNT_FUNCTIONS(ret, name, args) +1
#define CUTE_QT_OPENGL_FUNCTION_NAMES(ret, name, args) \
    "gl"#name"\0"
#define CUTE_QT_OPENGL_IMPLEMENT(X, FUNCTIONS) \
inline void QOpenGLFunctions_##X##Backend::init() \
{ \
    const char *names = FUNCTIONS(CUTE_QT_OPENGL_FUNCTION_NAMES); \
    const char *name = names; \
    for (int i = 0; i < FUNCTIONS(CUTE_QT_OPENGL_COUNT_FUNCTIONS); \
         ++i) { \
        functions[i] = context->getProcAddress(name); \
        name += std::strlen(name) + 1; \
    } \
}

CUTE_QT_OPENGL_IMPLEMENT(1_0_Core, QT_OPENGL_1_0_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(1_1_Core, QT_OPENGL_1_1_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(1_2_Core, QT_OPENGL_1_2_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(1_3_Core, QT_OPENGL_1_3_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(1_4_Core, QT_OPENGL_1_4_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(1_5_Core, QT_OPENGL_1_5_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(2_0_Core, QT_OPENGL_2_0_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(2_1_Core, QT_OPENGL_2_1_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(3_0_Core, QT_OPENGL_3_0_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(3_1_Core, QT_OPENGL_3_1_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(3_2_Core, QT_OPENGL_3_2_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(3_3_Core, QT_OPENGL_3_3_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(4_0_Core, QT_OPENGL_4_0_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(4_1_Core, QT_OPENGL_4_1_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(4_2_Core, QT_OPENGL_4_2_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(4_3_Core, QT_OPENGL_4_3_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(4_4_Core, QT_OPENGL_4_4_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(4_5_Core, QT_OPENGL_4_5_FUNCTIONS)

CUTE_QT_OPENGL_IMPLEMENT(1_0_Deprecated,
                         QT_OPENGL_1_0_DEPRECATED_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(1_1_Deprecated,
                         QT_OPENGL_1_1_DEPRECATED_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(1_2_Deprecated,
                         QT_OPENGL_1_2_DEPRECATED_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(1_3_Deprecated,
                         QT_OPENGL_1_3_DEPRECATED_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(1_4_Deprecated,
                         QT_OPENGL_1_4_DEPRECATED_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(2_0_Deprecated,
                         QT_OPENGL_2_0_DEPRECATED_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(3_0_Deprecated,
                         QT_OPENGL_3_0_DEPRECATED_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(3_3_Deprecated,
                         QT_OPENGL_3_3_DEPRECATED_FUNCTIONS)
CUTE_QT_OPENGL_IMPLEMENT(4_5_Deprecated,
                         QT_OPENGL_4_5_DEPRECATED_FUNCTIONS)

#undef CUTE_QT_OPENGL_IMPLEMENT
#undef CUTE_QT_OPENGL_FUNCTION_NAMES
#undef CUTE_QT_OPENGL_COUNT_FUNCTIONS
#endif  // !QT_CONFIG(opengles2)

//  from src/opengl/qopenglversionfunctions.cpp, line 112, as
//  'QAbstractOpenGLFunctionsPrivate::functionsBackend'. Copied by hand on
//  2026-12-07.
inline QOpenGLVersionFunctionsBackend *QAbstractOpenGLFunctionsPrivate::functionsBackend(QOpenGLContext *context, QOpenGLVersionFunctionsBackend::Version v)
{
    Q_ASSERT(context);
    return QOpenGLContextVersionData::forContext(context)->functionsStorage.backend(context, v);
}
//  -----------------------------------------------------------------------

//  QOpenGLVersionFunctionsBackend
//      *QAbstractOpenGLFunctionsPrivate::functionsBackend(QOpenGLContext
//      *context, QOpenGLVersionFunctionsBackend::Version v), written by
//  hand on 2026-12-07 on the copies above. The version comes as its
//  number: Python refuses OpenGLVersionBackendCount, which Qt marks as
//  never reached, and no context, which Qt asserts there is. The backend
//  is the one the context keeps for that version, made at the first ask
//  (the same one Qt's own QOpenGLFunctions_* classes are given): the
//  context's version data holds it, and Qt removes it with the context.
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend *
ritual_cute_functions_private_functions_backend(
    QOpenGLContext *context,
    int v) {
  return QAbstractOpenGLFunctionsPrivate::functionsBackend(
      context, static_cast<QOpenGLVersionFunctionsBackend::Version>(v));
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)

//  the QMetaType of QAbstractOpenGLFunctionsPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractOpenGLFunctionsPrivate() {
  return new QMetaType(QMetaType::fromType<QAbstractOpenGLFunctionsPrivate>());
}

#endif  // !defined(QT_NO_OPENGL)
