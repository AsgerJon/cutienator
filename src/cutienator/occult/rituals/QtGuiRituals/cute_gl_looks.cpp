//  Written by hand on 2026-12-22 (the ledger's P207): whether a function of
//  a QOpenGLFunctions can call OpenGL, which Qt does not look at: it calls
//  through nothing where 'initializeOpenGLFunctions' never ran, and through
//  what is gone after its context. See 'GlUgly', which asks before each
//  call, and says what the answers mean. And, added on 2026-12-22 (the
//  ledger's P217), whether the current context has a function at all.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtGui/qopenglcontext.h>
#include <QtGui/qopenglfunctions.h>

#include <cstring>

//  0 where it can; 1 where 'self' was never made ready; 2 where no context
//  is current on this thread; 3 where both are so; 4 where it was made ready
//  in a context that shares nothing with the current one, and may be gone; 8
//  where the context 'self' belongs to is gone, and 'self' with it, which
//  'context' watches, or null for one that belongs to none. What a new
//  QOpenGLFunctions on the current context calls through is what 'self' has
//  to call through.
extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_QOpenGLFunctions(
    const QOpenGLFunctions *self,
    const QPointer<QObject> *context) {
  if (context && context->isNull())
    return 8;
  const int unmade = self && self->d_ptr ? 0 : 1;
  QOpenGLContext *current = QOpenGLContext::currentContext();
  if (!current)
    return unmade | 2;
  if (unmade)
    return 1;
  return QOpenGLFunctions(current).d_ptr == self->d_ptr ? 0 : 4;
}

//  Whether a QOpenGLFunctions has something to call for the function of
//  OpenGL of a name, as 'glDispatchCompute', in the current context: Qt
//  looks for the name, and for it with one of five endings, and calls
//  through nothing where none is found. For six names it has a function of
//  its own then, but for Qt built for OpenGL ES.
extern "C" Q_DECL_EXPORT
bool ritual_cute_gl_has_function(const char *name) {
  QOpenGLContext *current = QOpenGLContext::currentContext();
  if (!current)
    return false;
  const QByteArray plain(name);
  for (const char *ending : {"", "ARB", "OES", "EXT", "ANGLE", "NV"}) {
    if (current->getProcAddress(plain + ending))
      return true;
  }
#if !QT_CONFIG(opengles2)
  for (const char *own : {"glClearDepthf", "glDepthRangef",
                          "glGetShaderPrecisionFormat", "glIsProgram",
                          "glIsShader", "glReleaseShaderCompiler"}) {
    if (!std::strcmp(name, own))
      return true;
  }
#endif
  return false;
}
#endif  // !defined(QT_NO_OPENGL)
