//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlnetworkaccessmanagerfactory.h, Qt 6.12.0. Changes made here are
//  lost, save 'CuteQQmlNetworkAccessManagerFactory', written by hand on
//  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtQml/qtqmlglobal.h>
#if QT_CONFIG(qml_network)
#include <QtQml/QtQml>
#include <QtQml/qqmlnetworkaccessmanagerfactory.h>
#include <QtNetwork/qnetworkaccessmanager.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QQmlNetworkAccessManagerFactory that Python can take functions over in. Every QQmlNetworkAccessManagerFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_network)
typedef void * (*CuteQQmlNetworkAccessManagerFactoryCall0)(const void *, QObject *, int *);
#endif  // QT_CONFIG(qml_network)
class CuteQQmlNetworkAccessManagerFactory : public QQmlNetworkAccessManagerFactory {
public:
  using QQmlNetworkAccessManagerFactory::QQmlNetworkAccessManagerFactory;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_network)
    if (!std::strcmp(key, "_ZN31QQmlNetworkAccessManagerFactory6createEP7QObject")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_network)
    return false;
  }

#if QT_CONFIG(qml_network)
  //  QNetworkAccessManager
  //      *QQmlNetworkAccessManagerFactory::create(QObject *parent)
  QNetworkAccessManager *create(QObject *parent) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlNetworkAccessManagerFactoryCall0 cuteCall = reinterpret_cast<CuteQQmlNetworkAccessManagerFactoryCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, parent, &cuteHandled);
      if (cuteHandled && cuteGiven)
        return static_cast<QNetworkAccessManager *>(cuteGiven);
    }
    //  By hand on 2026-12-24 (the ledger's P280): Qt calls what it is given
    //  without a look, also where the function of the program raised.
    return new QNetworkAccessManager(parent);
  }
#endif  // QT_CONFIG(qml_network)
};

//  QQmlNetworkAccessManagerFactory::~QQmlNetworkAccessManagerFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQmlNetworkAccessManagerFactoryD1Ev(
    QQmlNetworkAccessManagerFactory *self) {
  delete self;
}

//  QNetworkAccessManager *QQmlNetworkAccessManagerFactory::create(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QNetworkAccessManager *ritual_ZN31QQmlNetworkAccessManagerFactory6createEP7QObject(
    QQmlNetworkAccessManagerFactory *self,
    QObject *parent) {
  return self->create(parent);
}

//  QQmlNetworkAccessManagerFactory::QQmlNetworkAccessManagerFactory()
extern "C" Q_DECL_EXPORT
QQmlNetworkAccessManagerFactory *ritual_ZN31QQmlNetworkAccessManagerFactoryC1Ev() {
  return new CuteQQmlNetworkAccessManagerFactory();
}

//  a Python function taken by a CuteQQmlNetworkAccessManagerFactory, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlNetworkAccessManagerFactory(
    QQmlNetworkAccessManagerFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlNetworkAccessManagerFactory *>(self)->take(key, call);
}

//  the QMetaType of QQmlNetworkAccessManagerFactory, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlNetworkAccessManagerFactory() {
  return new QMetaType(QMetaType::fromType<QQmlNetworkAccessManagerFactory>());
}

#endif  // QT_CONFIG(qml_network)
