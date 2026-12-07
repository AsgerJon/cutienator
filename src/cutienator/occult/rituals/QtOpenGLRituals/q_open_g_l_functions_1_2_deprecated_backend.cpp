//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost. Edited by hand on 2026-12-06:
//  ritual_cute_functions_1_2_deprecated_backend_init.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)
#include <QtOpenGL/qopenglversionfunctions.h>

//  Version QOpenGLFunctions_1_2_DeprecatedBackend::versionStatus()
extern "C" Q_DECL_EXPORT
QOpenGLVersionFunctionsBackend::Version ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackend13versionStatusEv() {
  return QOpenGLFunctions_1_2_DeprecatedBackend::versionStatus();
}

//  QOpenGLFunctions_1_2_DeprecatedBackend::~QOpenGLFunctions_1_2_DeprecatedB
//      ackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackendD1Ev(
    QOpenGLFunctions_1_2_DeprecatedBackend *self) {
  delete self;
}

//  void QOpenGLFunctions_1_2_DeprecatedBackend::init(), written by hand on
//  2026-12-06. Qt's library has no name for it: Qt writes it in
//  qopenglversionfunctions.cpp by the macro QT_OPENGL_IMPLEMENT, which that
//  file alone defines, and the class is not exported. These are the lines
//  that macro writes: the address of each function of OpenGL 1.2 that only
//  the compatibility profile has the class declares, in the order
//  QT_OPENGL_1_2_DEPRECATED_FUNCTIONS names them, is asked of the backend's
//  context by its name ("gl" and the name) and kept in the array
//  'functions'; both are public members. Where the backend has no context it
//  gives false and asks nothing: Qt would read through a null address.
#include <QtGui/qopenglcontext.h>
#include <cstring>
#define CUTE_GL_FUNCTION_NAME(ret, name, args) "gl" #name "\0"
#define CUTE_GL_FUNCTION_COUNT(ret, name, args) +1
extern "C" Q_DECL_EXPORT
bool ritual_cute_functions_1_2_deprecated_backend_init(
    QOpenGLFunctions_1_2_DeprecatedBackend *self) {
  if (self->context == nullptr)
    return false;
  const char *name =
      QT_OPENGL_1_2_DEPRECATED_FUNCTIONS(CUTE_GL_FUNCTION_NAME);
  const int count =
      QT_OPENGL_1_2_DEPRECATED_FUNCTIONS(CUTE_GL_FUNCTION_COUNT);
  for (int i = 0; i < count; ++i) {
    self->functions[i] = self->context->getProcAddress(name);
    name += std::strlen(name) + 1;
  }
  return true;
}
#undef CUTE_GL_FUNCTION_NAME
#undef CUTE_GL_FUNCTION_COUNT

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  QOpenGLFunctions_1_2_DeprecatedBackend::QOpenGLFunctions_1_2_DeprecatedBa
//      ckend(const QOpenGLFunctions_1_2_DeprecatedBackend &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_1_2_DeprecatedBackend *ritual_ZN38QOpenGLFunctions_1_2_DeprecatedBackendC1ERKS_(
    const QOpenGLFunctions_1_2_DeprecatedBackend *other) {
  return new QOpenGLFunctions_1_2_DeprecatedBackend(*other);
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)
#if !QT_CONFIG(opengles2)

//  the QMetaType of QOpenGLFunctions_1_2_DeprecatedBackend, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctions_1_2_DeprecatedBackend() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctions_1_2_DeprecatedBackend>());
}

#endif  // !QT_CONFIG(opengles2)
#endif  // !defined(QT_NO_OPENGL)
