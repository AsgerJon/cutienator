//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>
#include <QtCore/qmetatype.h>

//  Version QOpenGLFunctions_1_3_CoreBackend::versionStatus()
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend::Version ritual_ZN32QOpenGLFunctions_1_3_CoreBackend13versionStatusEv() {
  return QOpenGLFunctions_1_3_CoreBackend::versionStatus();
}

//  QOpenGLFunctions_1_3_CoreBackend::QOpenGLFunctions_1_3_CoreBackend(const
//      QOpenGLFunctions_1_3_CoreBackend &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_3_CoreBackend *ritual_ZN32QOpenGLFunctions_1_3_CoreBackendC1ERKS_(
    const QOpenGLFunctions_1_3_CoreBackend *other) {
  return new QOpenGLFunctions_1_3_CoreBackend(*other);
}

//  QOpenGLFunctions_1_3_CoreBackend::~QOpenGLFunctions_1_3_CoreBackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_1_3_CoreBackendD1Ev(
    QOpenGLFunctions_1_3_CoreBackend *self) {
  delete self;
}

//  the QMetaType of QOpenGLFunctions_1_3_CoreBackend, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_3_CoreBackend() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_3_CoreBackend>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
