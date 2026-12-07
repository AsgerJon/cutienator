//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlextensioninterface.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlextensioninterface.h>
#include <cstring>

//  A QQmlTypesExtensionInterface that Python can take functions over in. Every QQmlTypesExtensionInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlTypesExtensionInterfaceCall0)(const void *, const char *, int *);
class CuteQQmlTypesExtensionInterface : public QQmlTypesExtensionInterface {
public:
  using QQmlTypesExtensionInterface::QQmlTypesExtensionInterface;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QQmlTypesExtensionInterface13registerTypesEPKc")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QQmlTypesExtensionInterface::registerTypes(const char *uri)
  void registerTypes(const char *uri) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlTypesExtensionInterfaceCall0 cuteCall = reinterpret_cast<CuteQQmlTypesExtensionInterfaceCall0>(taken[0]);
      cuteCall(this, uri, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QQmlTypesExtensionInterface::~QQmlTypesExtensionInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlTypesExtensionInterfaceD1Ev(
    QQmlTypesExtensionInterface *self) {
  delete self;
}

//  void QQmlTypesExtensionInterface::registerTypes(const char *uri)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlTypesExtensionInterface13registerTypesEPKc(
    QQmlTypesExtensionInterface *self,
    const char *uri) {
  self->registerTypes(uri);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QQmlTypesExtensionInterface::QQmlTypesExtensionInterface()
extern "C" Q_DECL_EXPORT
QQmlTypesExtensionInterface *ritual_ZN27QQmlTypesExtensionInterfaceC1Ev() {
  return new CuteQQmlTypesExtensionInterface();
}

//  a Python function taken by a CuteQQmlTypesExtensionInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlTypesExtensionInterface(
    QQmlTypesExtensionInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlTypesExtensionInterface *>(self)->take(key, call);
}

//  the QMetaType of QQmlTypesExtensionInterface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypesExtensionInterface() {
  return new QMetaType(QMetaType::fromType<QQmlTypesExtensionInterface>());
}
