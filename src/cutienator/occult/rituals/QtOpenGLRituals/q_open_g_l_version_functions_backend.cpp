//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtOpenGL/qopenglversionfunctions.h>
#include <QtCore/qatomic.h>
#include <QtCore/qmetatype.h>

//  QOpenGLVersionFunctionsBackend::QOpenGLVersionFunctionsBackend(QOpenGLCon
//      text *ctx)
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend *ritual_ZN30QOpenGLVersionFunctionsBackendC1EP14QOpenGLContext(
    QOpenGLContext *ctx) {
  return new QOpenGLVersionFunctionsBackend(ctx);
}

//  QOpenGLVersionFunctionsBackend::QOpenGLVersionFunctionsBackend(const
//      QOpenGLVersionFunctionsBackend &other)
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend *ritual_ZN30QOpenGLVersionFunctionsBackendC1ERKS_(
    const QOpenGLVersionFunctionsBackend *other) {
  return new QOpenGLVersionFunctionsBackend(*other);
}

//  QOpenGLVersionFunctionsBackend::~QOpenGLVersionFunctionsBackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOpenGLVersionFunctionsBackendD1Ev(
    QOpenGLVersionFunctionsBackend *self) {
  delete self;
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

//  the QMetaType of QOpenGLVersionFunctionsBackend, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLVersionFunctionsBackend() {
  return new QMetaType(QMetaType::fromType<QOpenGLVersionFunctionsBackend>());
}

#endif  // !defined(QT_NO_OPENGL)
