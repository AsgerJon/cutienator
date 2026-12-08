//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>
#include <QtCore/qmetatype.h>

//  Version QOpenGLFunctions_4_5_DeprecatedBackend::versionStatus()
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend::Version ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackend13versionStatusEv() {
  return QOpenGLFunctions_4_5_DeprecatedBackend::versionStatus();
}

//  QOpenGLFunctions_4_5_DeprecatedBackend::QOpenGLFunctions_4_5_DeprecatedBa
//      ckend(const QOpenGLFunctions_4_5_DeprecatedBackend &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_4_5_DeprecatedBackend *ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackendC1ERKS_(
    const QOpenGLFunctions_4_5_DeprecatedBackend *other) {
  return new QOpenGLFunctions_4_5_DeprecatedBackend(*other);
}

//  QOpenGLFunctions_4_5_DeprecatedBackend::~QOpenGLFunctions_4_5_DeprecatedB
//      ackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_4_5_DeprecatedBackendD1Ev(
    QOpenGLFunctions_4_5_DeprecatedBackend *self) {
  delete self;
}

//  the QMetaType of QOpenGLFunctions_4_5_DeprecatedBackend, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_4_5_DeprecatedBackend() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_4_5_DeprecatedBackend>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
