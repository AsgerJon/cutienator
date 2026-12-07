//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qnetworkproxy.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#if !defined(QT_NO_NETWORKPROXY)
#include <QtNetwork/qnetworkproxy.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QNetworkProxyFactory that Python can take functions over in. Every QNetworkProxyFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_NETWORKPROXY)
typedef const QList<QNetworkProxy> * (*CuteQNetworkProxyFactoryCall0)(const void *, const QNetworkProxyQuery *, int *);
#endif  // !defined(QT_NO_NETWORKPROXY)
class CuteQNetworkProxyFactory : public QNetworkProxyFactory {
public:
  using QNetworkProxyFactory::QNetworkProxyFactory;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_NETWORKPROXY)
    if (!std::strcmp(key, "_ZN20QNetworkProxyFactory10queryProxyERK18QNetworkProxyQuery")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_NETWORKPROXY)
    return false;
  }

#if !defined(QT_NO_NETWORKPROXY)
  //  QList<QNetworkProxy> QNetworkProxyFactory::queryProxy(const
  //      QNetworkProxyQuery &query)
  QList<QNetworkProxy> queryProxy(const QNetworkProxyQuery &query) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNetworkProxyFactoryCall0 cuteCall = reinterpret_cast<CuteQNetworkProxyFactoryCall0>(taken[0]);
      const QList<QNetworkProxy> * cuteGiven = cuteCall(this, &query, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QNetworkProxy>();
  }
#endif  // !defined(QT_NO_NETWORKPROXY)
};

//  QNetworkProxyFactory::~QNetworkProxyFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QNetworkProxyFactoryD1Ev(QNetworkProxyFactory *self) {
  delete self;
}

//  QList<QNetworkProxy> QNetworkProxyFactory::queryProxy(const
//      QNetworkProxyQuery &query)
extern "C" Q_DECL_EXPORT
QList<QNetworkProxy> *ritual_ZN20QNetworkProxyFactory10queryProxyERK18QNetworkProxyQuery(
    QNetworkProxyFactory *self,
    const QNetworkProxyQuery *query) {
  return new QList<QNetworkProxy>(self->queryProxy(*query));
}

//  bool QNetworkProxyFactory::usesSystemConfiguration()
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QNetworkProxyFactory23usesSystemConfigurationEv() {
  return QNetworkProxyFactory::usesSystemConfiguration();
}

//  void QNetworkProxyFactory::setUseSystemConfiguration(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QNetworkProxyFactory25setUseSystemConfigurationEb(
    bool enable) {
  QNetworkProxyFactory::setUseSystemConfiguration(enable);
}

//  void
//      QNetworkProxyFactory::setApplicationProxyFactory(QNetworkProxyFactory
//      *factory)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QNetworkProxyFactory26setApplicationProxyFactoryEPS_(
    QNetworkProxyFactory *factory) {
  QNetworkProxyFactory::setApplicationProxyFactory(factory);
}

//  QList<QNetworkProxy> QNetworkProxyFactory::proxyForQuery(const
//      QNetworkProxyQuery &query)
extern "C" Q_DECL_EXPORT
QList<QNetworkProxy> *ritual_ZN20QNetworkProxyFactory13proxyForQueryERK18QNetworkProxyQuery(
    const QNetworkProxyQuery *query) {
  return new QList<QNetworkProxy>(
      QNetworkProxyFactory::proxyForQuery(
          *query));
}

//  QList<QNetworkProxy> QNetworkProxyFactory::systemProxyForQuery(const
//      QNetworkProxyQuery &query)
extern "C" Q_DECL_EXPORT
QList<QNetworkProxy> *ritual_ZN20QNetworkProxyFactory19systemProxyForQueryERK18QNetworkProxyQuery(
    const QNetworkProxyQuery *query) {
  return new QList<QNetworkProxy>(
      QNetworkProxyFactory::systemProxyForQuery(
          *query));
}

#endif  // !defined(QT_NO_NETWORKPROXY)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_NETWORKPROXY)

//  QNetworkProxyFactory::QNetworkProxyFactory()
extern "C" Q_DECL_EXPORT
QNetworkProxyFactory *ritual_ZN20QNetworkProxyFactoryC1Ev() {
  return new CuteQNetworkProxyFactory();
}

//  a Python function taken by a CuteQNetworkProxyFactory, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNetworkProxyFactory(
    QNetworkProxyFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNetworkProxyFactory *>(self)->take(key, call);
}

//  the QMetaType of QNetworkProxyFactory, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNetworkProxyFactory() {
  return new QMetaType(QMetaType::fromType<QNetworkProxyFactory>());
}

#endif  // !defined(QT_NO_NETWORKPROXY)
