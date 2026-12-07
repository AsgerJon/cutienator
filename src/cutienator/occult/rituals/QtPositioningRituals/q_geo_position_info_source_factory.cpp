//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/qgeopositioninfosourcefactory.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtPositioning/qgeopositioninfosourcefactory.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QGeoPositionInfoSourceFactory that Python can take functions over in. Every QGeoPositionInfoSourceFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQGeoPositionInfoSourceFactoryCall0)(const void *, QObject *, const QMap<QString, QVariant> *, int *);
typedef void * (*CuteQGeoPositionInfoSourceFactoryCall1)(const void *, QObject *, const QMap<QString, QVariant> *, int *);
typedef void * (*CuteQGeoPositionInfoSourceFactoryCall2)(const void *, QObject *, const QMap<QString, QVariant> *, int *);
class CuteQGeoPositionInfoSourceFactory : public QGeoPositionInfoSourceFactory {
public:
  using QGeoPositionInfoSourceFactory::QGeoPositionInfoSourceFactory;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN29QGeoPositionInfoSourceFactory18positionInfoSourceEP7QObjectRK4QMapI7QString8QVariantE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QGeoPositionInfoSourceFactory19satelliteInfoSourceEP7QObjectRK4QMapI7QString8QVariantE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QGeoPositionInfoSourceFactory11areaMonitorEP7QObjectRK4QMapI7QString8QVariantE")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  QGeoPositionInfoSource
  //      *QGeoPositionInfoSourceFactory::positionInfoSource(QObject
  //      *parent, const QVariantMap &parameters)
  QGeoPositionInfoSource *positionInfoSource(
      QObject *parent,
      const QVariantMap &parameters) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGeoPositionInfoSourceFactoryCall0 cuteCall = reinterpret_cast<CuteQGeoPositionInfoSourceFactoryCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, parent, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoPositionInfoSource *>(cuteGiven);
    }
    return nullptr;
  }

  //  QGeoSatelliteInfoSource
  //      *QGeoPositionInfoSourceFactory::satelliteInfoSource(QObject
  //      *parent, const QVariantMap &parameters)
  QGeoSatelliteInfoSource *satelliteInfoSource(
      QObject *parent,
      const QVariantMap &parameters) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGeoPositionInfoSourceFactoryCall1 cuteCall = reinterpret_cast<CuteQGeoPositionInfoSourceFactoryCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, parent, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoSatelliteInfoSource *>(cuteGiven);
    }
    return nullptr;
  }

  //  QGeoAreaMonitorSource
  //      *QGeoPositionInfoSourceFactory::areaMonitor(QObject *parent,
  //      const QVariantMap &parameters)
  QGeoAreaMonitorSource *areaMonitor(
      QObject *parent,
      const QVariantMap &parameters) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGeoPositionInfoSourceFactoryCall2 cuteCall = reinterpret_cast<CuteQGeoPositionInfoSourceFactoryCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, parent, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoAreaMonitorSource *>(cuteGiven);
    }
    return nullptr;
  }
};

//  QGeoPositionInfoSourceFactory::~QGeoPositionInfoSourceFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoPositionInfoSourceFactoryD1Ev(
    QGeoPositionInfoSourceFactory *self) {
  delete self;
}

//  QGeoPositionInfoSource
//      *QGeoPositionInfoSourceFactory::positionInfoSource(QObject *parent,
//      const QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
QGeoPositionInfoSource *ritual_ZN29QGeoPositionInfoSourceFactory18positionInfoSourceEP7QObjectRK4QMapI7QString8QVariantE(
    QGeoPositionInfoSourceFactory *self,
    QObject *parent,
    const QMap<QString, QVariant> *parameters) {
  return self->positionInfoSource(parent, *parameters);
}

//  QGeoSatelliteInfoSource
//      *QGeoPositionInfoSourceFactory::satelliteInfoSource(QObject *parent,
//      const QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoSource *ritual_ZN29QGeoPositionInfoSourceFactory19satelliteInfoSourceEP7QObjectRK4QMapI7QString8QVariantE(
    QGeoPositionInfoSourceFactory *self,
    QObject *parent,
    const QMap<QString, QVariant> *parameters) {
  return self->satelliteInfoSource(parent, *parameters);
}

//  QGeoAreaMonitorSource *QGeoPositionInfoSourceFactory::areaMonitor(QObject
//      *parent, const QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
QGeoAreaMonitorSource *ritual_ZN29QGeoPositionInfoSourceFactory11areaMonitorEP7QObjectRK4QMapI7QString8QVariantE(
    QGeoPositionInfoSourceFactory *self,
    QObject *parent,
    const QMap<QString, QVariant> *parameters) {
  return self->areaMonitor(parent, *parameters);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QGeoPositionInfoSourceFactory::QGeoPositionInfoSourceFactory()
extern "C" Q_DECL_EXPORT
QGeoPositionInfoSourceFactory *ritual_ZN29QGeoPositionInfoSourceFactoryC1Ev() {
  return new CuteQGeoPositionInfoSourceFactory();
}

//  a Python function taken by a CuteQGeoPositionInfoSourceFactory, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoPositionInfoSourceFactory(
    QGeoPositionInfoSourceFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoPositionInfoSourceFactory *>(self)->take(key, call);
}

//  the QMetaType of QGeoPositionInfoSourceFactory, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoPositionInfoSourceFactory() {
  return new QMetaType(QMetaType::fromType<QGeoPositionInfoSourceFactory>());
}
