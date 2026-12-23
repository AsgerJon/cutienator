//  Written by hand on 2026-12-22 (the ledger's P207): whether the functions
//  of the classes of QtOpenGL can call OpenGL, which Qt does not look at, or
//  not in each of them. See 'GlUgly', which asks before each call, and says
//  what the answers mean. And which class an object really is of that Qt
//  hands out as a QAbstractOpenGLFunctions.
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtGui/qopenglcontext.h>
#include <QtOpenGL/qopenglbuffer.h>
#include <QtOpenGL/qopenglframebufferobject.h>
#include <QtOpenGL/qopenglshaderprogram.h>
#include <QtOpenGL/qopengltexture.h>
#include <QtOpenGL/qopengltextureblitter.h>
#include <QtOpenGL/qopengltimerquery.h>
#include <QtOpenGL/qopenglversionfunctions.h>
#include <QtOpenGL/qopenglvertexarrayobject.h>

#include <typeinfo>

//  0 where OpenGL can be called; 1 where the object was not made ready, or
//  has nothing of OpenGL behind it; 2 where no context is current on this
//  thread; 3 where both are so.
static int cuteLook(bool ready) {
  return (ready ? 0 : 1) | (QOpenGLContext::currentContext() ? 0 : 2);
}

//  8 where the context 'self' was made in is gone, and with it what 'self'
//  calls OpenGL through; 10 where no context is current either. In the
//  rituals below 'context' watches the context 'self' was made in, or for a
//  QOpenGLTextureBlitter its group, and is null for one that was never made;
//  see 'GlUgly._noteMade'.
static int cuteGone() {
  return QOpenGLContext::currentContext() ? 8 : 10;
}

//  8 as well, where the context 'self' belongs to is gone, and 'self' with
//  it, which 'context' watches, or null for one that belongs to none.
extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_QAbstractOpenGLFunctions(
    const QAbstractOpenGLFunctions *self,
    const QPointer<QObject> *context) {
  if (context && context->isNull())
    return 8;
  return cuteLook(self && self->isInitialized());
}

//  'programId' makes the program where there is none yet, as 'create' and
//  what adds a shader do. It is not asked without a context: Qt would note
//  that the program was made, and never make it. One that is linked has one.
extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_QOpenGLShaderProgram(
    const QOpenGLShaderProgram *self,
    const QPointer<QObject> *) {
  if (!self || !QOpenGLContext::currentContext())
    return self && self->isLinked() ? 2 : 3;
  return self->programId() ? 0 : 1;
}

//  For a function of Qt that looks itself whether there is a program: 0
//  where a context is current; 2 where none is, and there is a program, or
//  was, so that Qt would call OpenGL; 3 where none is and there never was
//  one. 8 and 10 where the context it was made in is gone, and with it the
//  functions the levels of tessellation are set by; the others look. No
//  program is made here: 'link' and 'bind' give false without one.
extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_made_QOpenGLShaderProgram(
    const QOpenGLShaderProgram *self,
    const QPointer<QObject> *context) {
  const bool gone = context && context->isNull();
  if (QOpenGLContext::currentContext())
    return gone ? cuteGone() : 0;
  if (self && (self->isLinked() || !self->shaders().isEmpty()))
    return 2;
  if (gone)
    return cuteGone();
  return context ? 2 : 3;
}

extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_QOpenGLShader(
    const QOpenGLShader *self,
    const QPointer<QObject> *) {
  return cuteLook(self && self->shaderId());
}

extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_QOpenGLTexture(
    const QOpenGLTexture *self,
    const QPointer<QObject> *context) {
  const bool ready = self && self->isCreated();
  if (ready && context && context->isNull())
    return cuteGone();
  return cuteLook(ready);
}

extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_QOpenGLBuffer(
    const QOpenGLBuffer *self,
    const QPointer<QObject> *) {
  return cuteLook(self && self->isCreated());
}

extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_QOpenGLFramebufferObject(
    const QOpenGLFramebufferObject *self,
    const QPointer<QObject> *) {
  return cuteLook(self && self->isValid());
}

//  'bind' and 'release' of one that was destroyed go on calling OpenGL, with
//  the number 0, and through what the context removed once that is gone: 2
//  and not 3 for such a one where no context is current.
extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_QOpenGLVertexArrayObject(
    const QOpenGLVertexArrayObject *self,
    const QPointer<QObject> *context) {
  if (context && context->isNull())
    return cuteGone();
  const int answer = cuteLook(self && self->isCreated());
  return context && answer == 3 ? 2 : answer;
}

//  16 for one that was made and destroyed: 'destroy' takes the vertex array
//  object it was constructed with, and Qt goes on asking that.
extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_QOpenGLTextureBlitter(
    const QOpenGLTextureBlitter *self,
    const QPointer<QObject> *context) {
  const bool ready = self && self->isCreated();
  if (!ready && context)
    return 16;
  if (context && context->isNull())
    return cuteGone();
  return cuteLook(ready);
}

//  Qt for OpenGL ES has it not. That of QOpenGLTimeMonitor is in
//  q_open_g_l_time_monitor.cpp, whose Cute++ class it asks.
#if !QT_CONFIG(opengles2)
extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_QOpenGLTimerQuery(
    const QOpenGLTimerQuery *self,
    const QPointer<QObject> *) {
  return cuteLook(self && self->isCreated());
}
#endif  // !QT_CONFIG(opengles2)

//  The name of the class 'self' is of, as the compiler has it, as
//  '25QOpenGLFunctions_3_3_Core'.
extern "C" Q_DECL_EXPORT
const char *ritual_cute_class_name_QAbstractOpenGLFunctions(
    const QAbstractOpenGLFunctions *self) {
  return typeid(*self).name();
}
#endif  // !defined(QT_NO_OPENGL)
