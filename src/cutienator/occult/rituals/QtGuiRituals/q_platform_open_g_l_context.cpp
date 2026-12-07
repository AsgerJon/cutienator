//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformopenglcontext.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_OPENGL)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformopenglcontext.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qbytearray.h>
#include <cstring>

//  A QPlatformOpenGLContext that Python can take functions over in. Every QPlatformOpenGLContext
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_OPENGL)
typedef void (*CuteQPlatformOpenGLContextCall0)(const void *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef const QSurfaceFormat * (*CuteQPlatformOpenGLContextCall1)(const void *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef void (*CuteQPlatformOpenGLContextCall2)(const void *, QPlatformSurface *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef GLuint (*CuteQPlatformOpenGLContextCall3)(const void *, QPlatformSurface *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef bool (*CuteQPlatformOpenGLContextCall4)(const void *, QPlatformSurface *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef void (*CuteQPlatformOpenGLContextCall5)(const void *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef void (*CuteQPlatformOpenGLContextCall6)(const void *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef void (*CuteQPlatformOpenGLContextCall7)(const void *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef bool (*CuteQPlatformOpenGLContextCall8)(const void *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef bool (*CuteQPlatformOpenGLContextCall9)(const void *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef void * (*CuteQPlatformOpenGLContextCall10)(const void *, const char *, int *);
#endif  // !defined(QT_NO_OPENGL)
class CuteQPlatformOpenGLContext : public QPlatformOpenGLContext {
public:
  using QPlatformOpenGLContext::QPlatformOpenGLContext;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN22QPlatformOpenGLContext10initializeEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZNK22QPlatformOpenGLContext6formatEv")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN22QPlatformOpenGLContext11swapBuffersEP16QPlatformSurface")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZNK22QPlatformOpenGLContext24defaultFramebufferObjectEP16QPlatformSurface")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN22QPlatformOpenGLContext11makeCurrentEP16QPlatformSurface")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN22QPlatformOpenGLContext11doneCurrentEv")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN22QPlatformOpenGLContext10beginFrameEv")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN22QPlatformOpenGLContext8endFrameEv")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZNK22QPlatformOpenGLContext9isSharingEv")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZNK22QPlatformOpenGLContext7isValidEv")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN22QPlatformOpenGLContext14getProcAddressEPKc")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
    return false;
  }

#if !defined(QT_NO_OPENGL)
  //  void QPlatformOpenGLContext::initialize()
  void initialize() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlatformOpenGLContextCall0 cuteCall = reinterpret_cast<CuteQPlatformOpenGLContextCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformOpenGLContext::initialize();
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  QSurfaceFormat QPlatformOpenGLContext::format() const
  QSurfaceFormat format() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPlatformOpenGLContextCall1 cuteCall = reinterpret_cast<CuteQPlatformOpenGLContextCall1>(taken[1]);
      const QSurfaceFormat * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSurfaceFormat();
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  void QPlatformOpenGLContext::swapBuffers(QPlatformSurface *surface)
  void swapBuffers(QPlatformSurface *surface) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPlatformOpenGLContextCall2 cuteCall = reinterpret_cast<CuteQPlatformOpenGLContextCall2>(taken[2]);
      cuteCall(this, surface, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  GLuint
  //      QPlatformOpenGLContext::defaultFramebufferObject(QPlatformSurface
  //      *surface) const
  GLuint defaultFramebufferObject(QPlatformSurface *surface) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPlatformOpenGLContextCall3 cuteCall = reinterpret_cast<CuteQPlatformOpenGLContextCall3>(taken[3]);
      GLuint cuteGiven = cuteCall(this, surface, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPlatformOpenGLContext::defaultFramebufferObject(surface);
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  bool QPlatformOpenGLContext::makeCurrent(QPlatformSurface *surface)
  bool makeCurrent(QPlatformSurface *surface) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPlatformOpenGLContextCall4 cuteCall = reinterpret_cast<CuteQPlatformOpenGLContextCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, surface, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  void QPlatformOpenGLContext::doneCurrent()
  void doneCurrent() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPlatformOpenGLContextCall5 cuteCall = reinterpret_cast<CuteQPlatformOpenGLContextCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  void QPlatformOpenGLContext::beginFrame()
  void beginFrame() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPlatformOpenGLContextCall6 cuteCall = reinterpret_cast<CuteQPlatformOpenGLContextCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformOpenGLContext::beginFrame();
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  void QPlatformOpenGLContext::endFrame()
  void endFrame() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPlatformOpenGLContextCall7 cuteCall = reinterpret_cast<CuteQPlatformOpenGLContextCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformOpenGLContext::endFrame();
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  bool QPlatformOpenGLContext::isSharing() const
  bool isSharing() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPlatformOpenGLContextCall8 cuteCall = reinterpret_cast<CuteQPlatformOpenGLContextCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPlatformOpenGLContext::isSharing();
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  bool QPlatformOpenGLContext::isValid() const
  bool isValid() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPlatformOpenGLContextCall9 cuteCall = reinterpret_cast<CuteQPlatformOpenGLContextCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPlatformOpenGLContext::isValid();
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  QFunctionPointer QPlatformOpenGLContext::getProcAddress(const char
  //      *procName)
  QFunctionPointer getProcAddress(const char *procName) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPlatformOpenGLContextCall10 cuteCall = reinterpret_cast<CuteQPlatformOpenGLContextCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, procName, &cuteHandled);
      if (cuteHandled) return reinterpret_cast<QFunctionPointer>(cuteGiven);
    }
    return QFunctionPointer();
  }
#endif  // !defined(QT_NO_OPENGL)
};

//  QPlatformOpenGLContextPrivate *QPlatformOpenGLContext::d_func()
extern "C" Q_DECL_EXPORT
QPlatformOpenGLContextPrivate *ritual_ZN22QPlatformOpenGLContext6d_funcEv(
    QPlatformOpenGLContext *self) {
  return self->d_func();
}

//  const QPlatformOpenGLContextPrivate *QPlatformOpenGLContext::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QPlatformOpenGLContextPrivate *ritual_ZNK22QPlatformOpenGLContext6d_funcEv(
    const QPlatformOpenGLContext *self) {
  return self->d_func();
}

//  QPlatformOpenGLContext::~QPlatformOpenGLContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPlatformOpenGLContextD1Ev(QPlatformOpenGLContext *self) {
  delete self;
}

//  void QPlatformOpenGLContext::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPlatformOpenGLContext10initializeEv(
    QPlatformOpenGLContext *self) {
  self->initialize();
}

//  QSurfaceFormat QPlatformOpenGLContext::format() const
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_ZNK22QPlatformOpenGLContext6formatEv(
    const QPlatformOpenGLContext *self) {
  return new QSurfaceFormat(self->format());
}

//  void QPlatformOpenGLContext::swapBuffers(QPlatformSurface *surface)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPlatformOpenGLContext11swapBuffersEP16QPlatformSurface(
    QPlatformOpenGLContext *self,
    QPlatformSurface *surface) {
  self->swapBuffers(surface);
}

//  GLuint QPlatformOpenGLContext::defaultFramebufferObject(QPlatformSurface
//      *surface) const
extern "C" Q_DECL_EXPORT
GLuint ritual_ZNK22QPlatformOpenGLContext24defaultFramebufferObjectEP16QPlatformSurface(
    const QPlatformOpenGLContext *self,
    QPlatformSurface *surface) {
  return self->defaultFramebufferObject(surface);
}

//  bool QPlatformOpenGLContext::makeCurrent(QPlatformSurface *surface)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QPlatformOpenGLContext11makeCurrentEP16QPlatformSurface(
    QPlatformOpenGLContext *self,
    QPlatformSurface *surface) {
  return self->makeCurrent(surface);
}

//  void QPlatformOpenGLContext::doneCurrent()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPlatformOpenGLContext11doneCurrentEv(
    QPlatformOpenGLContext *self) {
  self->doneCurrent();
}

//  void QPlatformOpenGLContext::beginFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPlatformOpenGLContext10beginFrameEv(
    QPlatformOpenGLContext *self) {
  self->beginFrame();
}

//  void QPlatformOpenGLContext::endFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPlatformOpenGLContext8endFrameEv(
    QPlatformOpenGLContext *self) {
  self->endFrame();
}

//  bool QPlatformOpenGLContext::isSharing() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QPlatformOpenGLContext9isSharingEv(
    const QPlatformOpenGLContext *self) {
  return self->isSharing();
}

//  bool QPlatformOpenGLContext::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QPlatformOpenGLContext7isValidEv(
    const QPlatformOpenGLContext *self) {
  return self->isValid();
}

//  QFunctionPointer QPlatformOpenGLContext::getProcAddress(const char
//      *procName)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QPlatformOpenGLContext14getProcAddressEPKc(
    QPlatformOpenGLContext *self,
    const char *procName) {
  return reinterpret_cast<void *>(self->getProcAddress(procName));
}

//  QOpenGLContext *QPlatformOpenGLContext::context() const
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_ZNK22QPlatformOpenGLContext7contextEv(
    const QPlatformOpenGLContext *self) {
  return self->context();
}

//  bool QPlatformOpenGLContext::parseOpenGLVersion(const QByteArray
//      &versionString, int &major, int &minor)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QPlatformOpenGLContext18parseOpenGLVersionERK10QByteArrayRiS3_(
    const QByteArray *versionString,
    int *major,
    int *minor) {
  return QPlatformOpenGLContext::parseOpenGLVersion(
      *versionString,
      *major,
      *minor);
}

//  void QPlatformOpenGLContext::setContext(QOpenGLContext *context)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPlatformOpenGLContext10setContextEP14QOpenGLContext(
    QPlatformOpenGLContext *self,
    QOpenGLContext *context) {
  self->setContext(context);
}

//  a Python function taken by a CuteQPlatformOpenGLContext, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformOpenGLContext(
    QPlatformOpenGLContext *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformOpenGLContext *>(self)->take(key, call);
}

//  void QPlatformOpenGLContext::initialize()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QPlatformOpenGLContext10initializeEv(
    QPlatformOpenGLContext *self) {
  self->QPlatformOpenGLContext::initialize();
}

//  GLuint QPlatformOpenGLContext::defaultFramebufferObject(QPlatformSurface
//      *surface) const
extern "C" Q_DECL_EXPORT
GLuint ritual_own_ZNK22QPlatformOpenGLContext24defaultFramebufferObjectEP16QPlatformSurface(
    const QPlatformOpenGLContext *self,
    QPlatformSurface *surface) {
  return self->QPlatformOpenGLContext::defaultFramebufferObject(surface);
}

//  void QPlatformOpenGLContext::beginFrame()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QPlatformOpenGLContext10beginFrameEv(
    QPlatformOpenGLContext *self) {
  self->QPlatformOpenGLContext::beginFrame();
}

//  void QPlatformOpenGLContext::endFrame()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QPlatformOpenGLContext8endFrameEv(
    QPlatformOpenGLContext *self) {
  self->QPlatformOpenGLContext::endFrame();
}

//  bool QPlatformOpenGLContext::isSharing() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK22QPlatformOpenGLContext9isSharingEv(
    const QPlatformOpenGLContext *self) {
  return self->QPlatformOpenGLContext::isSharing();
}

//  bool QPlatformOpenGLContext::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK22QPlatformOpenGLContext7isValidEv(
    const QPlatformOpenGLContext *self) {
  return self->QPlatformOpenGLContext::isValid();
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)

//  QPlatformOpenGLContext::QPlatformOpenGLContext()
extern "C" Q_DECL_EXPORT
QPlatformOpenGLContext *ritual_ZN22QPlatformOpenGLContextC1Ev() {
  return new CuteQPlatformOpenGLContext();
}

//  the QMetaType of QPlatformOpenGLContext, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformOpenGLContext() {
  return new QMetaType(QMetaType::fromType<QPlatformOpenGLContext>());
}

#endif  // !defined(QT_NO_OPENGL)
