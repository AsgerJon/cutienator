//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>
#include <QtCore/qmetatype.h>

//  Version QOpenGLFunctions_4_0_CoreBackend::versionStatus()
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend::Version ritual_ZN32QOpenGLFunctions_4_0_CoreBackend13versionStatusEv() {
  return QOpenGLFunctions_4_0_CoreBackend::versionStatus();
}

//  QOpenGLFunctions_4_0_CoreBackend::QOpenGLFunctions_4_0_CoreBackend(const
//      QOpenGLFunctions_4_0_CoreBackend &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_0_CoreBackend *ritual_ZN32QOpenGLFunctions_4_0_CoreBackendC1ERKS_(
    const QOpenGLFunctions_4_0_CoreBackend *other) {
  return new QOpenGLFunctions_4_0_CoreBackend(*other);
}

//  QOpenGLFunctions_4_0_CoreBackend::~QOpenGLFunctions_4_0_CoreBackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_4_0_CoreBackendD1Ev(
    QOpenGLFunctions_4_0_CoreBackend *self) {
  delete self;
}

//  the QMetaType of QOpenGLFunctions_4_0_CoreBackend, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_4_0_CoreBackend() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_4_0_CoreBackend>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
