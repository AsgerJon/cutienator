//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgrendererinterface.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgrendererinterface.h>
#include <cstring>

//  A QSGRendererInterface that Python can take functions over in. Every QSGRendererInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSGRendererInterfaceCall0)(const void *, int *);
typedef void * (*CuteQSGRendererInterfaceCall1)(const void *, QQuickWindow *, int, int *);
typedef void * (*CuteQSGRendererInterfaceCall2)(const void *, QQuickWindow *, const char *, int *);
typedef int (*CuteQSGRendererInterfaceCall3)(const void *, int *);
typedef int (*CuteQSGRendererInterfaceCall4)(const void *, int *);
typedef int (*CuteQSGRendererInterfaceCall5)(const void *, int *);
class CuteQSGRendererInterface : public QSGRendererInterface {
public:
  using QSGRendererInterface::QSGRendererInterface;
  void *taken[6] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK20QSGRendererInterface11graphicsApiEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QSGRendererInterface11getResourceEP12QQuickWindowNS_8ResourceE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QSGRendererInterface11getResourceEP12QQuickWindowPKc")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QSGRendererInterface10shaderTypeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QSGRendererInterface21shaderCompilationTypeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QSGRendererInterface16shaderSourceTypeEv")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  GraphicsApi QSGRendererInterface::graphicsApi() const
  QSGRendererInterface::GraphicsApi graphicsApi() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGRendererInterfaceCall0 cuteCall = reinterpret_cast<CuteQSGRendererInterfaceCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGRendererInterface::GraphicsApi>(cuteGiven);
    }
    return QSGRendererInterface::GraphicsApi();
  }

  //  void *QSGRendererInterface::getResource(QQuickWindow *window,
  //      Resource resource) const
  void *getResource(
      QQuickWindow *window,
      QSGRendererInterface::Resource resource) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGRendererInterfaceCall1 cuteCall = reinterpret_cast<CuteQSGRendererInterfaceCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, window, static_cast<int>(resource), &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QSGRendererInterface::getResource(window, resource);
  }

  //  void *QSGRendererInterface::getResource(QQuickWindow *window, const
  //      char *resource) const
  void *getResource(
      QQuickWindow *window,
      const char *resource) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSGRendererInterfaceCall2 cuteCall = reinterpret_cast<CuteQSGRendererInterfaceCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, window, resource, &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QSGRendererInterface::getResource(window, resource);
  }

  //  ShaderType QSGRendererInterface::shaderType() const
  QSGRendererInterface::ShaderType shaderType() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSGRendererInterfaceCall3 cuteCall = reinterpret_cast<CuteQSGRendererInterfaceCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGRendererInterface::ShaderType>(cuteGiven);
    }
    return QSGRendererInterface::ShaderType();
  }

  //  ShaderCompilationTypes QSGRendererInterface::shaderCompilationType()
  //      const
  QSGRendererInterface::ShaderCompilationTypes shaderCompilationType() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSGRendererInterfaceCall4 cuteCall = reinterpret_cast<CuteQSGRendererInterfaceCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QSGRendererInterface::ShaderCompilationType>::fromInt(cuteGiven);
    }
    return QSGRendererInterface::ShaderCompilationTypes();
  }

  //  ShaderSourceTypes QSGRendererInterface::shaderSourceType() const
  QSGRendererInterface::ShaderSourceTypes shaderSourceType() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSGRendererInterfaceCall5 cuteCall = reinterpret_cast<CuteQSGRendererInterfaceCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QSGRendererInterface::ShaderSourceType>::fromInt(cuteGiven);
    }
    return QSGRendererInterface::ShaderSourceTypes();
  }
};

//  QSGRendererInterface::~QSGRendererInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSGRendererInterfaceD1Ev(QSGRendererInterface *self) {
  delete self;
}

//  GraphicsApi QSGRendererInterface::graphicsApi() const
extern "C" Q_DECL_EXPORT
QSGRendererInterface::GraphicsApi ritual_ZNK20QSGRendererInterface11graphicsApiEv(
    const QSGRendererInterface *self) {
  return self->graphicsApi();
}

//  void *QSGRendererInterface::getResource(QQuickWindow *window, Resource
//      resource) const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK20QSGRendererInterface11getResourceEP12QQuickWindowNS_8ResourceE(
    const QSGRendererInterface *self,
    QQuickWindow *window,
    QSGRendererInterface::Resource resource) {
  return self->getResource(window, resource);
}

//  void *QSGRendererInterface::getResource(QQuickWindow *window, const char
//      *resource) const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK20QSGRendererInterface11getResourceEP12QQuickWindowPKc(
    const QSGRendererInterface *self,
    QQuickWindow *window,
    const char *resource) {
  return self->getResource(window, resource);
}

//  ShaderType QSGRendererInterface::shaderType() const
extern "C" Q_DECL_EXPORT
QSGRendererInterface::ShaderType ritual_ZNK20QSGRendererInterface10shaderTypeEv(
    const QSGRendererInterface *self) {
  return self->shaderType();
}

//  ShaderCompilationTypes QSGRendererInterface::shaderCompilationType()
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QSGRendererInterface21shaderCompilationTypeEv(
    const QSGRendererInterface *self) {
  return static_cast<int>(self->shaderCompilationType().toInt());
}

//  ShaderSourceTypes QSGRendererInterface::shaderSourceType() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QSGRendererInterface16shaderSourceTypeEv(
    const QSGRendererInterface *self) {
  return static_cast<int>(self->shaderSourceType().toInt());
}

//  bool QSGRendererInterface::isApiRhiBased(GraphicsApi api)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QSGRendererInterface13isApiRhiBasedENS_11GraphicsApiE(
    QSGRendererInterface::GraphicsApi api) {
  return QSGRendererInterface::isApiRhiBased(api);
}

//  a Python function taken by a CuteQSGRendererInterface, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGRendererInterface(
    QSGRendererInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGRendererInterface *>(self)->take(key, call);
}

//  void *QSGRendererInterface::getResource(QQuickWindow *window, Resource
//      resource) const
extern "C" Q_DECL_EXPORT
void *ritual_own_ZNK20QSGRendererInterface11getResourceEP12QQuickWindowNS_8ResourceE(
    const QSGRendererInterface *self,
    QQuickWindow *window,
    QSGRendererInterface::Resource resource) {
  return self->QSGRendererInterface::getResource(window, resource);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGRendererInterface::QSGRendererInterface()
extern "C" Q_DECL_EXPORT
QSGRendererInterface *ritual_ZN20QSGRendererInterfaceC1Ev() {
  return new CuteQSGRendererInterface();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  void *QSGRendererInterface::getResource(QQuickWindow *window, const char
//      *resource) const
extern "C" Q_DECL_EXPORT
void *ritual_own_ZNK20QSGRendererInterface11getResourceEP12QQuickWindowPKc(
    const QSGRendererInterface *self,
    QQuickWindow *window,
    const char *resource) {
  return self->QSGRendererInterface::getResource(window, resource);
}

//  the QMetaType of QSGRendererInterface, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRendererInterface() {
  return new QMetaType(QMetaType::fromType<QSGRendererInterface>());
}
