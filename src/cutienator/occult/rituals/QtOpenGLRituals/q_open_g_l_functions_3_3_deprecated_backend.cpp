//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  Version QOpenGLFunctions_3_3_DeprecatedBackend::versionStatus()
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend::Version ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackend13versionStatusEv() {
  return QOpenGLFunctions_3_3_DeprecatedBackend::versionStatus();
}

//  QOpenGLFunctions_3_3_DeprecatedBackend::~QOpenGLFunctions_3_3_DeprecatedB
//      ackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackendD1Ev(
    QOpenGLFunctions_3_3_DeprecatedBackend *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_3_3_DeprecatedBackend::QOpenGLFunctions_3_3_DeprecatedBa
//      ckend(const QOpenGLFunctions_3_3_DeprecatedBackend &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_3_3_DeprecatedBackend *ritual_ZN38QOpenGLFunctions_3_3_DeprecatedBackendC1ERKS_(
    const QOpenGLFunctions_3_3_DeprecatedBackend *other) {
  return new QOpenGLFunctions_3_3_DeprecatedBackend(*other);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
