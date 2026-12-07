//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtOpenGL/qopenglversionfunctions.h>

//  QOpenGLVersionFunctionsBackend::QOpenGLVersionFunctionsBackend(QOpenGLCon
//      text *ctx)
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend *ritual_ZN30QOpenGLVersionFunctionsBackendC1EP14QOpenGLContext(
    QOpenGLContext *ctx) {
  return new QOpenGLVersionFunctionsBackend(ctx);
}

//  QOpenGLVersionFunctionsBackend::~QOpenGLVersionFunctionsBackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOpenGLVersionFunctionsBackendD1Ev(
    QOpenGLVersionFunctionsBackend *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#include <QtCore/qatomic.h>

//  QOpenGLVersionFunctionsBackend::QOpenGLVersionFunctionsBackend(const
//      QOpenGLVersionFunctionsBackend &other)
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend *ritual_ZN30QOpenGLVersionFunctionsBackendC1ERKS_(
    const QOpenGLVersionFunctionsBackend *other) {
  return new QOpenGLVersionFunctionsBackend(*other);
}

//  reads the data member QOpenGLContext *
//      QOpenGLVersionFunctionsBackend::context
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_30QOpenGLVersionFunctionsBackend7context(
    QOpenGLVersionFunctionsBackend *self) {
  return self->context;
}

//  writes the data member QOpenGLContext *
//      QOpenGLVersionFunctionsBackend::context
extern "C" Q_DECL_EXPORT
void ritual_set_30QOpenGLVersionFunctionsBackend7context(
    QOpenGLVersionFunctionsBackend *self,
    QOpenGLContext *value) {
  self->context = value;
}

//  reads the data member QAtomicInt QOpenGLVersionFunctionsBackend::refs
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_30QOpenGLVersionFunctionsBackend4refs(
    QOpenGLVersionFunctionsBackend *self) {
  return &self->refs;
}

//  writes the data member QAtomicInt QOpenGLVersionFunctionsBackend::refs
extern "C" Q_DECL_EXPORT
void ritual_set_30QOpenGLVersionFunctionsBackend4refs(
    QOpenGLVersionFunctionsBackend *self,
    const QAtomicInt *value) {
  self->refs = *value;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)

//  the QMetaType of QOpenGLVersionFunctionsBackend, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLVersionFunctionsBackend() {
  return new QMetaType(QMetaType::fromType<QOpenGLVersionFunctionsBackend>());
}

#endif  // !defined(QT_NO_OPENGL)
