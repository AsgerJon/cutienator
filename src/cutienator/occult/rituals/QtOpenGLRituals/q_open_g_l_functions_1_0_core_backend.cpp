//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  Version QOpenGLFunctions_1_0_CoreBackend::versionStatus()
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend::Version ritual_ZN32QOpenGLFunctions_1_0_CoreBackend13versionStatusEv() {
  return QOpenGLFunctions_1_0_CoreBackend::versionStatus();
}

//  QOpenGLFunctions_1_0_CoreBackend::~QOpenGLFunctions_1_0_CoreBackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLFunctions_1_0_CoreBackendD1Ev(
    QOpenGLFunctions_1_0_CoreBackend *self) {
  delete self;
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_0_CoreBackend::QOpenGLFunctions_1_0_CoreBackend(const
//      QOpenGLFunctions_1_0_CoreBackend &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_0_CoreBackend *ritual_ZN32QOpenGLFunctions_1_0_CoreBackendC1ERKS_(
    const QOpenGLFunctions_1_0_CoreBackend *other) {
  return new QOpenGLFunctions_1_0_CoreBackend(*other);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
