//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qgeoserviceproviderfactory.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtLocation/qgeoserviceproviderfactory.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QGeoServiceProviderFactory that Python can take functions over in. Every QGeoServiceProviderFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQGeoServiceProviderFactoryCall0)(const void *, const QMap<QString, QVariant> *, QGeoServiceProvider::Error *, QString *, int *);
typedef void * (*CuteQGeoServiceProviderFactoryCall1)(const void *, const QMap<QString, QVariant> *, QGeoServiceProvider::Error *, QString *, int *);
typedef void * (*CuteQGeoServiceProviderFactoryCall2)(const void *, const QMap<QString, QVariant> *, QGeoServiceProvider::Error *, QString *, int *);
typedef void * (*CuteQGeoServiceProviderFactoryCall3)(const void *, const QMap<QString, QVariant> *, QGeoServiceProvider::Error *, QString *, int *);
typedef void (*CuteQGeoServiceProviderFactoryCall4)(const void *, QQmlEngine *, int *);
class CuteQGeoServiceProviderFactory : public QGeoServiceProviderFactory {
public:
  using QGeoServiceProviderFactory::QGeoServiceProviderFactory;
  CuteQGeoServiceProviderFactory(const QGeoServiceProviderFactory & other) : QGeoServiceProviderFactory(other) {}
  void *taken[5] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK26QGeoServiceProviderFactory28createGeocodingManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QGeoServiceProviderFactory26createMappingManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QGeoServiceProviderFactory26createRoutingManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QGeoServiceProviderFactory24createPlaceManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QGeoServiceProviderFactory12setQmlEngineEP10QQmlEngine")) {
      taken[4] = call;
      return true;
    }
    return false;
  }

  //  QGeoCodingManagerEngine
  //      *QGeoServiceProviderFactory::createGeocodingManagerEngine(const
  //      QVariantMap &parameters, QGeoServiceProvider::Error *error,
  //      QString *errorString) const
  QGeoCodingManagerEngine *createGeocodingManagerEngine(
      const QVariantMap &parameters,
      QGeoServiceProvider::Error *error,
      QString *errorString) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGeoServiceProviderFactoryCall0 cuteCall = reinterpret_cast<CuteQGeoServiceProviderFactoryCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &parameters, error, errorString, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoCodingManagerEngine *>(cuteGiven);
    }
    return QGeoServiceProviderFactory::createGeocodingManagerEngine(parameters, error, errorString);
  }

  //  QGeoMappingManagerEngine
  //      *QGeoServiceProviderFactory::createMappingManagerEngine(const
  //      QVariantMap &parameters, QGeoServiceProvider::Error *error,
  //      QString *errorString) const
  QGeoMappingManagerEngine *createMappingManagerEngine(
      const QVariantMap &parameters,
      QGeoServiceProvider::Error *error,
      QString *errorString) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGeoServiceProviderFactoryCall1 cuteCall = reinterpret_cast<CuteQGeoServiceProviderFactoryCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &parameters, error, errorString, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoMappingManagerEngine *>(cuteGiven);
    }
    return QGeoServiceProviderFactory::createMappingManagerEngine(parameters, error, errorString);
  }

  //  QGeoRoutingManagerEngine
  //      *QGeoServiceProviderFactory::createRoutingManagerEngine(const
  //      QVariantMap &parameters, QGeoServiceProvider::Error *error,
  //      QString *errorString) const
  QGeoRoutingManagerEngine *createRoutingManagerEngine(
      const QVariantMap &parameters,
      QGeoServiceProvider::Error *error,
      QString *errorString) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGeoServiceProviderFactoryCall2 cuteCall = reinterpret_cast<CuteQGeoServiceProviderFactoryCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &parameters, error, errorString, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoRoutingManagerEngine *>(cuteGiven);
    }
    return QGeoServiceProviderFactory::createRoutingManagerEngine(parameters, error, errorString);
  }

  //  QPlaceManagerEngine
  //      *QGeoServiceProviderFactory::createPlaceManagerEngine(const
  //      QVariantMap &parameters, QGeoServiceProvider::Error *error,
  //      QString *errorString) const
  QPlaceManagerEngine *createPlaceManagerEngine(
      const QVariantMap &parameters,
      QGeoServiceProvider::Error *error,
      QString *errorString) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQGeoServiceProviderFactoryCall3 cuteCall = reinterpret_cast<CuteQGeoServiceProviderFactoryCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &parameters, error, errorString, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceManagerEngine *>(cuteGiven);
    }
    return QGeoServiceProviderFactory::createPlaceManagerEngine(parameters, error, errorString);
  }

  //  void QGeoServiceProviderFactory::setQmlEngine(QQmlEngine *engine)
  void setQmlEngine(QQmlEngine *engine) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQGeoServiceProviderFactoryCall4 cuteCall = reinterpret_cast<CuteQGeoServiceProviderFactoryCall4>(taken[4]);
      cuteCall(this, engine, &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoServiceProviderFactory::setQmlEngine(engine);
  }
};

//  QGeoServiceProviderFactory::~QGeoServiceProviderFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGeoServiceProviderFactoryD1Ev(
    QGeoServiceProviderFactory *self) {
  delete self;
}

//  QGeoCodingManagerEngine
//      *QGeoServiceProviderFactory::createGeocodingManagerEngine(const
//      QVariantMap &parameters, QGeoServiceProvider::Error *error, QString
//      *errorString) const
extern "C" Q_DECL_EXPORT
QGeoCodingManagerEngine *ritual_ZNK26QGeoServiceProviderFactory28createGeocodingManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_(
    const QGeoServiceProviderFactory *self,
    const QMap<QString, QVariant> *parameters,
    QGeoServiceProvider::Error *error,
    QString *errorString) {
  return self->createGeocodingManagerEngine(*parameters, error, errorString);
}

//  QGeoMappingManagerEngine
//      *QGeoServiceProviderFactory::createMappingManagerEngine(const
//      QVariantMap &parameters, QGeoServiceProvider::Error *error, QString
//      *errorString) const
extern "C" Q_DECL_EXPORT
QGeoMappingManagerEngine *ritual_ZNK26QGeoServiceProviderFactory26createMappingManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_(
    const QGeoServiceProviderFactory *self,
    const QMap<QString, QVariant> *parameters,
    QGeoServiceProvider::Error *error,
    QString *errorString) {
  return self->createMappingManagerEngine(*parameters, error, errorString);
}

//  QGeoRoutingManagerEngine
//      *QGeoServiceProviderFactory::createRoutingManagerEngine(const
//      QVariantMap &parameters, QGeoServiceProvider::Error *error, QString
//      *errorString) const
extern "C" Q_DECL_EXPORT
QGeoRoutingManagerEngine *ritual_ZNK26QGeoServiceProviderFactory26createRoutingManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_(
    const QGeoServiceProviderFactory *self,
    const QMap<QString, QVariant> *parameters,
    QGeoServiceProvider::Error *error,
    QString *errorString) {
  return self->createRoutingManagerEngine(*parameters, error, errorString);
}

//  QPlaceManagerEngine
//      *QGeoServiceProviderFactory::createPlaceManagerEngine(const
//      QVariantMap &parameters, QGeoServiceProvider::Error *error, QString
//      *errorString) const
extern "C" Q_DECL_EXPORT
QPlaceManagerEngine *ritual_ZNK26QGeoServiceProviderFactory24createPlaceManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_(
    const QGeoServiceProviderFactory *self,
    const QMap<QString, QVariant> *parameters,
    QGeoServiceProvider::Error *error,
    QString *errorString) {
  return self->createPlaceManagerEngine(*parameters, error, errorString);
}

//  void QGeoServiceProviderFactory::setQmlEngine(QQmlEngine *engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGeoServiceProviderFactory12setQmlEngineEP10QQmlEngine(
    QGeoServiceProviderFactory *self,
    QQmlEngine *engine) {
  self->setQmlEngine(engine);
}

//  a Python function taken by a CuteQGeoServiceProviderFactory, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoServiceProviderFactory(
    QGeoServiceProviderFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoServiceProviderFactory *>(self)->take(key, call);
}

//  void QGeoServiceProviderFactory::setQmlEngine(QQmlEngine *engine)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QGeoServiceProviderFactory12setQmlEngineEP10QQmlEngine(
    QGeoServiceProviderFactory *self,
    QQmlEngine *engine) {
  self->QGeoServiceProviderFactory::setQmlEngine(engine);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoServiceProviderFactory::QGeoServiceProviderFactory()
extern "C" Q_DECL_EXPORT
QGeoServiceProviderFactory *ritual_ZN26QGeoServiceProviderFactoryC1Ev() {
  return new CuteQGeoServiceProviderFactory();
}

//  QGeoServiceProviderFactory::QGeoServiceProviderFactory(const
//      QGeoServiceProviderFactory &other)
extern "C" Q_DECL_EXPORT
QGeoServiceProviderFactory *ritual_ZN26QGeoServiceProviderFactoryC1ERKS_(
    const QGeoServiceProviderFactory *other) {
  return new CuteQGeoServiceProviderFactory(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QGeoCodingManagerEngine
//      *QGeoServiceProviderFactory::createGeocodingManagerEngine(const
//      QVariantMap &parameters, QGeoServiceProvider::Error *error, QString
//      *errorString) const
extern "C" Q_DECL_EXPORT
QGeoCodingManagerEngine *ritual_own_ZNK26QGeoServiceProviderFactory28createGeocodingManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_(
    const QGeoServiceProviderFactory *self,
    const QMap<QString, QVariant> *parameters,
    QGeoServiceProvider::Error *error,
    QString *errorString) {
  return self->QGeoServiceProviderFactory::createGeocodingManagerEngine(
      *parameters,
      error,
      errorString);
}

//  QGeoMappingManagerEngine
//      *QGeoServiceProviderFactory::createMappingManagerEngine(const
//      QVariantMap &parameters, QGeoServiceProvider::Error *error, QString
//      *errorString) const
extern "C" Q_DECL_EXPORT
QGeoMappingManagerEngine *ritual_own_ZNK26QGeoServiceProviderFactory26createMappingManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_(
    const QGeoServiceProviderFactory *self,
    const QMap<QString, QVariant> *parameters,
    QGeoServiceProvider::Error *error,
    QString *errorString) {
  return self->QGeoServiceProviderFactory::createMappingManagerEngine(
      *parameters,
      error,
      errorString);
}

//  QGeoRoutingManagerEngine
//      *QGeoServiceProviderFactory::createRoutingManagerEngine(const
//      QVariantMap &parameters, QGeoServiceProvider::Error *error, QString
//      *errorString) const
extern "C" Q_DECL_EXPORT
QGeoRoutingManagerEngine *ritual_own_ZNK26QGeoServiceProviderFactory26createRoutingManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_(
    const QGeoServiceProviderFactory *self,
    const QMap<QString, QVariant> *parameters,
    QGeoServiceProvider::Error *error,
    QString *errorString) {
  return self->QGeoServiceProviderFactory::createRoutingManagerEngine(
      *parameters,
      error,
      errorString);
}

//  QPlaceManagerEngine
//      *QGeoServiceProviderFactory::createPlaceManagerEngine(const
//      QVariantMap &parameters, QGeoServiceProvider::Error *error, QString
//      *errorString) const
extern "C" Q_DECL_EXPORT
QPlaceManagerEngine *ritual_own_ZNK26QGeoServiceProviderFactory24createPlaceManagerEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_(
    const QGeoServiceProviderFactory *self,
    const QMap<QString, QVariant> *parameters,
    QGeoServiceProvider::Error *error,
    QString *errorString) {
  return self->QGeoServiceProviderFactory::createPlaceManagerEngine(
      *parameters,
      error,
      errorString);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoServiceProviderFactory, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoServiceProviderFactory() {
  return new QMetaType(QMetaType::fromType<QGeoServiceProviderFactory>());
}
