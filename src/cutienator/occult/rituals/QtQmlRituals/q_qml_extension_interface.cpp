//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlextensioninterface.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlextensioninterface.h>
#include <cstring>

//  A QQmlExtensionInterface that Python can take functions over in. Every QQmlExtensionInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlExtensionInterfaceCall0)(const void *, QQmlEngine *, const char *, int *);
typedef void (*CuteQQmlExtensionInterfaceCall1)(const void *, const char *, int *);
class CuteQQmlExtensionInterface : public QQmlExtensionInterface {
public:
  using QQmlExtensionInterface::QQmlExtensionInterface;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN22QQmlExtensionInterface16initializeEngineEP10QQmlEnginePKc")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QQmlTypesExtensionInterface13registerTypesEPKc")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QQmlExtensionInterface::initializeEngine(QQmlEngine *engine,
  //      const char *uri)
  void initializeEngine(QQmlEngine *engine, const char *uri) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlExtensionInterfaceCall0 cuteCall = reinterpret_cast<CuteQQmlExtensionInterfaceCall0>(taken[0]);
      cuteCall(this, engine, uri, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQmlTypesExtensionInterface::registerTypes(const char *uri)
  void registerTypes(const char *uri) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlExtensionInterfaceCall1 cuteCall = reinterpret_cast<CuteQQmlExtensionInterfaceCall1>(taken[1]);
      cuteCall(this, uri, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QQmlExtensionInterface::~QQmlExtensionInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlExtensionInterfaceD1Ev(QQmlExtensionInterface *self) {
  delete self;
}

//  void QQmlExtensionInterface::initializeEngine(QQmlEngine *engine, const
//      char *uri)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlExtensionInterface16initializeEngineEP10QQmlEnginePKc(
    QQmlExtensionInterface *self,
    QQmlEngine *engine,
    const char *uri) {
  self->initializeEngine(engine, uri);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QQmlExtensionInterface::QQmlExtensionInterface()
extern "C" Q_DECL_EXPORT
QQmlExtensionInterface *ritual_ZN22QQmlExtensionInterfaceC1Ev() {
  return new CuteQQmlExtensionInterface();
}

//  a Python function taken by a CuteQQmlExtensionInterface, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlExtensionInterface(
    QQmlExtensionInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlExtensionInterface *>(self)->take(key, call);
}

//  the QMetaType of QQmlExtensionInterface, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlExtensionInterface() {
  return new QMetaType(QMetaType::fromType<QQmlExtensionInterface>());
}
