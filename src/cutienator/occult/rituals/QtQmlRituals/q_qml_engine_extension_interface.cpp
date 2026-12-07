//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlextensioninterface.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlextensioninterface.h>
#include <cstring>

//  A QQmlEngineExtensionInterface that Python can take functions over in. Every QQmlEngineExtensionInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlEngineExtensionInterfaceCall0)(const void *, QQmlEngine *, const char *, int *);
class CuteQQmlEngineExtensionInterface : public QQmlEngineExtensionInterface {
public:
  using QQmlEngineExtensionInterface::QQmlEngineExtensionInterface;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN28QQmlEngineExtensionInterface16initializeEngineEP10QQmlEnginePKc")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QQmlEngineExtensionInterface::initializeEngine(QQmlEngine
  //      *engine, const char *uri)
  void initializeEngine(QQmlEngine *engine, const char *uri) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlEngineExtensionInterfaceCall0 cuteCall = reinterpret_cast<CuteQQmlEngineExtensionInterfaceCall0>(taken[0]);
      cuteCall(this, engine, uri, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QQmlEngineExtensionInterface::~QQmlEngineExtensionInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlEngineExtensionInterfaceD1Ev(
    QQmlEngineExtensionInterface *self) {
  delete self;
}

//  void QQmlEngineExtensionInterface::initializeEngine(QQmlEngine *engine,
//      const char *uri)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlEngineExtensionInterface16initializeEngineEP10QQmlEnginePKc(
    QQmlEngineExtensionInterface *self,
    QQmlEngine *engine,
    const char *uri) {
  self->initializeEngine(engine, uri);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QQmlEngineExtensionInterface::QQmlEngineExtensionInterface()
extern "C" Q_DECL_EXPORT
QQmlEngineExtensionInterface *ritual_ZN28QQmlEngineExtensionInterfaceC1Ev() {
  return new CuteQQmlEngineExtensionInterface();
}

//  a Python function taken by a CuteQQmlEngineExtensionInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlEngineExtensionInterface(
    QQmlEngineExtensionInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlEngineExtensionInterface *>(self)->take(key, call);
}

//  the QMetaType of QQmlEngineExtensionInterface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlEngineExtensionInterface() {
  return new QMetaType(QMetaType::fromType<QQmlEngineExtensionInterface>());
}
