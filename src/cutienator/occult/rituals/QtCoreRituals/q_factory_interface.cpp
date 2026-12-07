//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qfactoryinterface.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qfactoryinterface.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QFactoryInterface that Python can take functions over in. Every QFactoryInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QString> * (*CuteQFactoryInterfaceCall0)(const void *, int *);
class CuteQFactoryInterface : public QFactoryInterface {
public:
  using QFactoryInterface::QFactoryInterface;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK17QFactoryInterface4keysEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  QStringList QFactoryInterface::keys() const
  QStringList keys() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFactoryInterfaceCall0 cuteCall = reinterpret_cast<CuteQFactoryInterfaceCall0>(taken[0]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }
};

//  QFactoryInterface::~QFactoryInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFactoryInterfaceD1Ev(QFactoryInterface *self) {
  delete self;
}

//  QStringList QFactoryInterface::keys() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK17QFactoryInterface4keysEv(
    const QFactoryInterface *self) {
  return new QList<QString>(self->keys());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QFactoryInterface::QFactoryInterface()
extern "C" Q_DECL_EXPORT
QFactoryInterface *ritual_ZN17QFactoryInterfaceC1Ev() {
  return new CuteQFactoryInterface();
}

//  a Python function taken by a CuteQFactoryInterface, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFactoryInterface(
    QFactoryInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFactoryInterface *>(self)->take(key, call);
}

//  the QMetaType of QFactoryInterface, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFactoryInterface() {
  return new QMetaType(QMetaType::fromType<QFactoryInterface>());
}
