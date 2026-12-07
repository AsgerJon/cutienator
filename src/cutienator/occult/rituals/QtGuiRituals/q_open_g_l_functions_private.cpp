//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qopenglfunctions.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteGLProcAddress', 'ritual_cute_open_gl_functions_private_init',
//  written by hand on 2026-12-06 and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtGui/qopenglfunctions.h>

//  QOpenGLFunctionsPrivate::~QOpenGLFunctionsPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QOpenGLFunctionsPrivateD1Ev(QOpenGLFunctionsPrivate *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)

//  QOpenGLFunctionsPrivate::QOpenGLFunctionsPrivate(const
//      QOpenGLFunctionsPrivate &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctionsPrivate *ritual_ZN23QOpenGLFunctionsPrivateC1ERKS_(
    const QOpenGLFunctionsPrivate *other) {
  return new QOpenGLFunctionsPrivate(*other);
}

#endif  // !defined(QT_NO_OPENGL)

//  Written by hand on 2026-12-06, for QOpenGLFunctionsPrivate.init: Qt's
//  'void QOpenGLFunctionsPrivate::init(QOpenGLContext *context)', which
//  Qt's library has no name for: QOpenGLFunctionsPrivate is not exported.
//  Qt writes it in qopenglfunctions.cpp with its macro QT_OPENGL_IMPLEMENT,
//  on macros of that file and on its static helper getProcAddress, none
//  of which reaches a file apart from it, so the copy RitualGenerator made
//  did not compile. Here the helper is copied as cuteGLProcAddress, the
//  list of names is made as Qt's file makes it, of the macro
//  QT_OPENGL_FUNCTIONS of qopenglfunctions.h, and init is a free function
//  filling the public 'functions' of the C++ object in their order, as
//  Qt's member does.
#if !defined(QT_NO_OPENGL)
#include <QtGui/qopenglcontext.h>
#include <cstring>

//  Qt's 'static QFunctionPointer getProcAddress(QOpenGLContext *context,
//  const char *funcName)' of qopenglfunctions.cpp, copied: it asks the
//  context for the function by its name, and where the context has none
//  of that name, by its name with each of the common extensions after it.
static QFunctionPointer cuteGLProcAddress(
    QOpenGLContext *context,
    const char *funcName) {
  QFunctionPointer function = context->getProcAddress(funcName);

  static const struct {
    const char *name;
    int len;  // includes trailing \0
  } extensions[] = {
      { "ARB", 4 },
      { "OES", 4 },
      { "EXT", 4 },
      { "ANGLE", 6 },
      { "NV", 3 },
  };

  if (!function) {
    char fn[512];
    size_t size = strlen(funcName);
    Q_ASSERT(size < 500);
    memcpy(fn, funcName, size);
    char *ext = fn + size;

    for (const auto &e : extensions) {
      memcpy(ext, e.name, e.len);
      function = context->getProcAddress(fn);
      if (function)
        break;
    }
  }

  return function;
}

//  The two macros of qopenglfunctions.cpp that QT_OPENGL_IMPLEMENT hands
//  QT_OPENGL_FUNCTIONS: the name of each function, after 'gl', each with
//  its zero byte, and one more for each function, to count them.
#define CUTE_GL_FUNCTION_NAMES(ret, name, args) "gl" #name "\0"
#define CUTE_GL_COUNT_FUNCTIONS(ret, name, args) +1

extern "C" Q_DECL_EXPORT
void ritual_cute_open_gl_functions_private_init(
    QOpenGLFunctionsPrivate *self,
    QOpenGLContext *context) {
  const char *names = QT_OPENGL_FUNCTIONS(CUTE_GL_FUNCTION_NAMES);
  const char *name = names;
  for (int i = 0; i < QT_OPENGL_FUNCTIONS(CUTE_GL_COUNT_FUNCTIONS); ++i) {
    self->functions[i] = cuteGLProcAddress(context, name);
    name += strlen(name) + 1;
  }
}

#undef CUTE_GL_FUNCTION_NAMES
#undef CUTE_GL_COUNT_FUNCTIONS

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)

//  the QMetaType of QOpenGLFunctionsPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctionsPrivate() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctionsPrivate>());
}

#endif  // !defined(QT_NO_OPENGL)
