//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>
#include <QtCore/qmetatype.h>

//  Version QOpenGLFunctions_1_2_DeprecatedBackend::versionStatus()
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend::Version ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackend13versionStatusEv() {
  return QOpenGLFunctions_1_2_DeprecatedBackend::versionStatus();
}

//  QOpenGLFunctions_1_2_DeprecatedBackend::QOpenGLFunctions_1_2_DeprecatedBa
//      ckend(const QOpenGLFunctions_1_2_DeprecatedBackend &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_2_DeprecatedBackend *ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackendC1ERKS_(
    const QOpenGLFunctions_1_2_DeprecatedBackend *other) {
  return new QOpenGLFunctions_1_2_DeprecatedBackend(*other);
}

//  QOpenGLFunctions_1_2_DeprecatedBackend::~QOpenGLFunctions_1_2_DeprecatedB
//      ackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackendD1Ev(
    QOpenGLFunctions_1_2_DeprecatedBackend *self) {
  delete self;
}

//  the QMetaType of QOpenGLFunctions_1_2_DeprecatedBackend, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_2_DeprecatedBackend() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_2_DeprecatedBackend>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
