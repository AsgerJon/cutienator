//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativegeoroutemodel_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qdeclarativegeoroutemodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtLocation/qgeorouterequest.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeorectangle.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>

//  A QDeclarativeGeoRouteQuery that Python can take functions over in. Every QDeclarativeGeoRouteQuery
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQDeclarativeGeoRouteQueryCall0)(const void *, int *);
typedef void (*CuteQDeclarativeGeoRouteQueryCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeGeoRouteQueryCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeGeoRouteQueryCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoRouteQueryCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoRouteQueryCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoRouteQueryCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoRouteQueryCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoRouteQueryCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDeclarativeGeoRouteQuery : public QDeclarativeGeoRouteQuery {
public:
  using QDeclarativeGeoRouteQuery::QDeclarativeGeoRouteQuery;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QDeclarativeGeoRouteQuery::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteQDeclarativeGeoRouteQueryCall0 call = reinterpret_cast<CuteQDeclarativeGeoRouteQueryCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativeGeoRouteQuery::classBegin();
  }

  //  void QDeclarativeGeoRouteQuery::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQDeclarativeGeoRouteQueryCall1 call = reinterpret_cast<CuteQDeclarativeGeoRouteQueryCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativeGeoRouteQuery::componentComplete();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQDeclarativeGeoRouteQueryCall2 call = reinterpret_cast<CuteQDeclarativeGeoRouteQueryCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQDeclarativeGeoRouteQueryCall3 call = reinterpret_cast<CuteQDeclarativeGeoRouteQueryCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQDeclarativeGeoRouteQueryCall4 call = reinterpret_cast<CuteQDeclarativeGeoRouteQueryCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQDeclarativeGeoRouteQueryCall5 call = reinterpret_cast<CuteQDeclarativeGeoRouteQueryCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQDeclarativeGeoRouteQueryCall6 call = reinterpret_cast<CuteQDeclarativeGeoRouteQueryCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQDeclarativeGeoRouteQueryCall7 call = reinterpret_cast<CuteQDeclarativeGeoRouteQueryCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQDeclarativeGeoRouteQueryCall8 call = reinterpret_cast<CuteQDeclarativeGeoRouteQueryCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QDeclarativeGeoRouteQuery::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QDeclarativeGeoRouteQuery::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDeclarativeGeoRouteQuery::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QDeclarativeGeoRouteQuery10metaObjectEv(
    const QDeclarativeGeoRouteQuery *self) {
  return self->metaObject();
}

//  void *QDeclarativeGeoRouteQuery::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QDeclarativeGeoRouteQuery11qt_metacastEPKc(
    QDeclarativeGeoRouteQuery *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDeclarativeGeoRouteQuery::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QDeclarativeGeoRouteQuery11qt_metacallEN11QMetaObject4CallEiPPv(
    QDeclarativeGeoRouteQuery *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDeclarativeGeoRouteQuery::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25QDeclarativeGeoRouteQuery2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDeclarativeGeoRouteQuery::tr(s, c, n));
}

//  QDeclarativeGeoRouteQuery::QDeclarativeGeoRouteQuery(QObject *parent)
extern "C" Q_DECL_EXPORT
QDeclarativeGeoRouteQuery *ritual_ZN25QDeclarativeGeoRouteQueryC1EP7QObject(
    QObject *parent) {
  return new CuteQDeclarativeGeoRouteQuery(parent);
}

//  QDeclarativeGeoRouteQuery::QDeclarativeGeoRouteQuery(const
//      QGeoRouteRequest &request, QObject *parent)
extern "C" Q_DECL_EXPORT
QDeclarativeGeoRouteQuery *ritual_ZN25QDeclarativeGeoRouteQueryC1ERK16QGeoRouteRequestP7QObject(
    const QGeoRouteRequest *request,
    QObject *parent) {
  return new CuteQDeclarativeGeoRouteQuery(*request, parent);
}

//  QDeclarativeGeoRouteQuery::~QDeclarativeGeoRouteQuery()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQueryD1Ev(
    QDeclarativeGeoRouteQuery *self) {
  delete self;
}

//  void QDeclarativeGeoRouteQuery::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery10classBeginEv(
    QDeclarativeGeoRouteQuery *self) {
  self->classBegin();
}

//  void QDeclarativeGeoRouteQuery::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery17componentCompleteEv(
    QDeclarativeGeoRouteQuery *self) {
  self->componentComplete();
}

//  QGeoRouteRequest QDeclarativeGeoRouteQuery::routeRequest() const
extern "C" Q_DECL_EXPORT
QGeoRouteRequest *ritual_ZNK25QDeclarativeGeoRouteQuery12routeRequestEv(
    const QDeclarativeGeoRouteQuery *self) {
  return new QGeoRouteRequest(self->routeRequest());
}

//  void QDeclarativeGeoRouteQuery::setNumberAlternativeRoutes(int
//      numberAlternativeRoutes)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery26setNumberAlternativeRoutesEi(
    QDeclarativeGeoRouteQuery *self,
    int numberAlternativeRoutes) {
  self->setNumberAlternativeRoutes(numberAlternativeRoutes);
}

//  int QDeclarativeGeoRouteQuery::numberAlternativeRoutes() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QDeclarativeGeoRouteQuery23numberAlternativeRoutesEv(
    const QDeclarativeGeoRouteQuery *self) {
  return self->numberAlternativeRoutes();
}

//  QList<int> QDeclarativeGeoRouteQuery::featureTypes() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK25QDeclarativeGeoRouteQuery12featureTypesEv(
    const QDeclarativeGeoRouteQuery *self) {
  return new QList<int>(self->featureTypes());
}

//  QList<QGeoCoordinate> QDeclarativeGeoRouteQuery::waypoints() const
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_ZNK25QDeclarativeGeoRouteQuery9waypointsEv(
    const QDeclarativeGeoRouteQuery *self) {
  return new QList<QGeoCoordinate>(self->waypoints());
}

//  void QDeclarativeGeoRouteQuery::setWaypoints(const QList<QGeoCoordinate>
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery12setWaypointsERK5QListI14QGeoCoordinateE(
    QDeclarativeGeoRouteQuery *self,
    const QList<QGeoCoordinate> *value) {
  self->setWaypoints(*value);
}

//  QList<QGeoRectangle> QDeclarativeGeoRouteQuery::excludedAreas() const
extern "C" Q_DECL_EXPORT
QList<QGeoRectangle> *ritual_ZNK25QDeclarativeGeoRouteQuery13excludedAreasEv(
    const QDeclarativeGeoRouteQuery *self) {
  return new QList<QGeoRectangle>(self->excludedAreas());
}

//  void QDeclarativeGeoRouteQuery::setExcludedAreas(const
//      QList<QGeoRectangle> &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery16setExcludedAreasERK5QListI13QGeoRectangleE(
    QDeclarativeGeoRouteQuery *self,
    const QList<QGeoRectangle> *value) {
  self->setExcludedAreas(*value);
}

//  void QDeclarativeGeoRouteQuery::addWaypoint(const QGeoCoordinate &w)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery11addWaypointERK14QGeoCoordinate(
    QDeclarativeGeoRouteQuery *self,
    const QGeoCoordinate *w) {
  self->addWaypoint(*w);
}

//  void QDeclarativeGeoRouteQuery::removeWaypoint(const QGeoCoordinate
//      &waypoint)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery14removeWaypointERK14QGeoCoordinate(
    QDeclarativeGeoRouteQuery *self,
    const QGeoCoordinate *waypoint) {
  self->removeWaypoint(*waypoint);
}

//  void QDeclarativeGeoRouteQuery::clearWaypoints()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery14clearWaypointsEv(
    QDeclarativeGeoRouteQuery *self) {
  self->clearWaypoints();
}

//  void QDeclarativeGeoRouteQuery::addExcludedArea(const QGeoRectangle
//      &area)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery15addExcludedAreaERK13QGeoRectangle(
    QDeclarativeGeoRouteQuery *self,
    const QGeoRectangle *area) {
  self->addExcludedArea(*area);
}

//  void QDeclarativeGeoRouteQuery::removeExcludedArea(const QGeoRectangle
//      &area)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery18removeExcludedAreaERK13QGeoRectangle(
    QDeclarativeGeoRouteQuery *self,
    const QGeoRectangle *area) {
  self->removeExcludedArea(*area);
}

//  void QDeclarativeGeoRouteQuery::clearExcludedAreas()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery18clearExcludedAreasEv(
    QDeclarativeGeoRouteQuery *self) {
  self->clearExcludedAreas();
}

//  void QDeclarativeGeoRouteQuery::setFeatureWeight(FeatureType featureType,
//      FeatureWeight featureWeight)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery16setFeatureWeightENS_11FeatureTypeENS_13FeatureWeightE(
    QDeclarativeGeoRouteQuery *self,
    QDeclarativeGeoRouteQuery::FeatureType featureType,
    QDeclarativeGeoRouteQuery::FeatureWeight featureWeight) {
  self->setFeatureWeight(featureType, featureWeight);
}

//  int QDeclarativeGeoRouteQuery::featureWeight(FeatureType featureType)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QDeclarativeGeoRouteQuery13featureWeightENS_11FeatureTypeE(
    QDeclarativeGeoRouteQuery *self,
    QDeclarativeGeoRouteQuery::FeatureType featureType) {
  return self->featureWeight(featureType);
}

//  void QDeclarativeGeoRouteQuery::resetFeatureWeights()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery19resetFeatureWeightsEv(
    QDeclarativeGeoRouteQuery *self) {
  self->resetFeatureWeights();
}

//  void QDeclarativeGeoRouteQuery::setTravelModes(TravelModes travelModes)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery14setTravelModesE6QFlagsINS_10TravelModeEE(
    QDeclarativeGeoRouteQuery *self,
    int travelModes) {
  self->setTravelModes(
      QFlags<QDeclarativeGeoRouteQuery::TravelMode>::fromInt(travelModes));
}

//  TravelModes QDeclarativeGeoRouteQuery::travelModes() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QDeclarativeGeoRouteQuery11travelModesEv(
    const QDeclarativeGeoRouteQuery *self) {
  return static_cast<int>(self->travelModes().toInt());
}

//  void QDeclarativeGeoRouteQuery::setSegmentDetail(SegmentDetail
//      segmentDetail)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery16setSegmentDetailENS_13SegmentDetailE(
    QDeclarativeGeoRouteQuery *self,
    QDeclarativeGeoRouteQuery::SegmentDetail segmentDetail) {
  self->setSegmentDetail(segmentDetail);
}

//  SegmentDetail QDeclarativeGeoRouteQuery::segmentDetail() const
extern "C" Q_DECL_EXPORT
QDeclarativeGeoRouteQuery::SegmentDetail ritual_ZNK25QDeclarativeGeoRouteQuery13segmentDetailEv(
    const QDeclarativeGeoRouteQuery *self) {
  return self->segmentDetail();
}

//  void QDeclarativeGeoRouteQuery::setManeuverDetail(ManeuverDetail
//      maneuverDetail)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery17setManeuverDetailENS_14ManeuverDetailE(
    QDeclarativeGeoRouteQuery *self,
    QDeclarativeGeoRouteQuery::ManeuverDetail maneuverDetail) {
  self->setManeuverDetail(maneuverDetail);
}

//  ManeuverDetail QDeclarativeGeoRouteQuery::maneuverDetail() const
extern "C" Q_DECL_EXPORT
QDeclarativeGeoRouteQuery::ManeuverDetail ritual_ZNK25QDeclarativeGeoRouteQuery14maneuverDetailEv(
    const QDeclarativeGeoRouteQuery *self) {
  return self->maneuverDetail();
}

//  void QDeclarativeGeoRouteQuery::setRouteOptimizations(RouteOptimizations
//      optimization)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery21setRouteOptimizationsE6QFlagsINS_17RouteOptimizationEE(
    QDeclarativeGeoRouteQuery *self,
    int optimization) {
  self->setRouteOptimizations(
      QFlags<QDeclarativeGeoRouteQuery::RouteOptimization>::fromInt(optimization));
}

//  RouteOptimizations QDeclarativeGeoRouteQuery::routeOptimizations() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QDeclarativeGeoRouteQuery18routeOptimizationsEv(
    const QDeclarativeGeoRouteQuery *self) {
  return static_cast<int>(self->routeOptimizations().toInt());
}

//  void QDeclarativeGeoRouteQuery::setDepartureTime(const QDateTime
//      &departureTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery16setDepartureTimeERK9QDateTime(
    QDeclarativeGeoRouteQuery *self,
    const QDateTime *departureTime) {
  self->setDepartureTime(*departureTime);
}

//  QDateTime QDeclarativeGeoRouteQuery::departureTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK25QDeclarativeGeoRouteQuery13departureTimeEv(
    const QDeclarativeGeoRouteQuery *self) {
  return new QDateTime(self->departureTime());
}

//  void QDeclarativeGeoRouteQuery::numberAlternativeRoutesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery30numberAlternativeRoutesChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->numberAlternativeRoutesChanged();
}

//  void QDeclarativeGeoRouteQuery::travelModesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery18travelModesChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->travelModesChanged();
}

//  void QDeclarativeGeoRouteQuery::routeOptimizationsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery25routeOptimizationsChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->routeOptimizationsChanged();
}

//  void QDeclarativeGeoRouteQuery::waypointsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery16waypointsChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->waypointsChanged();
}

//  void QDeclarativeGeoRouteQuery::excludedAreasChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery20excludedAreasChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->excludedAreasChanged();
}

//  void QDeclarativeGeoRouteQuery::featureTypesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery19featureTypesChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->featureTypesChanged();
}

//  void QDeclarativeGeoRouteQuery::maneuverDetailChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery21maneuverDetailChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->maneuverDetailChanged();
}

//  void QDeclarativeGeoRouteQuery::segmentDetailChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery20segmentDetailChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->segmentDetailChanged();
}

//  void QDeclarativeGeoRouteQuery::queryDetailsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery19queryDetailsChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->queryDetailsChanged();
}

//  void QDeclarativeGeoRouteQuery::departureTimeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery20departureTimeChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->departureTimeChanged();
}

//  void QDeclarativeGeoRouteQuery::excludedAreaCoordinateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery29excludedAreaCoordinateChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->excludedAreaCoordinateChanged();
}

//  void QDeclarativeGeoRouteQuery::waypointChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery15waypointChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->waypointChanged();
}

//  void QDeclarativeGeoRouteQuery::doCoordinateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QDeclarativeGeoRouteQuery19doCoordinateChangedEv(
    QDeclarativeGeoRouteQuery *self) {
  self->doCoordinateChanged();
}

//  QDeclarativeGeoRouteQuery as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QDeclarativeGeoRouteQuery_QQmlParserStatus(
    QDeclarativeGeoRouteQuery *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQDeclarativeGeoRouteQuery, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDeclarativeGeoRouteQuery(
    QDeclarativeGeoRouteQuery *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDeclarativeGeoRouteQuery *>(self)->take(key, call);
}

//  the method list moc wrote for QDeclarativeGeoRouteQuery, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDeclarativeGeoRouteQuery() {
  return &QDeclarativeGeoRouteQuery::staticMetaObject;
}

//  void QDeclarativeGeoRouteQuery::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QDeclarativeGeoRouteQuery10classBeginEv(
    QDeclarativeGeoRouteQuery *self) {
  self->QDeclarativeGeoRouteQuery::classBegin();
}

//  void QDeclarativeGeoRouteQuery::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QDeclarativeGeoRouteQuery17componentCompleteEv(
    QDeclarativeGeoRouteQuery *self) {
  self->QDeclarativeGeoRouteQuery::componentComplete();
}

//  a QList<int> a ritual of QDeclarativeGeoRouteQuery gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDeclarativeGeoRouteQuery__QList_int(QList<int> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QGeoRouteRequest
//      QDeclarativeGeoRouteQuery::request_
extern "C" Q_DECL_EXPORT
QGeoRouteRequest *ritual_get_25QDeclarativeGeoRouteQuery8request_(
    QDeclarativeGeoRouteQuery *self) {
  return &self->request_;
}

//  writes the data member QGeoRouteRequest
//      QDeclarativeGeoRouteQuery::request_
extern "C" Q_DECL_EXPORT
void ritual_set_25QDeclarativeGeoRouteQuery8request_(
    QDeclarativeGeoRouteQuery *self,
    const QGeoRouteRequest *value) {
  self->request_ = *value;
}

//  reads the data member bool QDeclarativeGeoRouteQuery::complete_
extern "C" Q_DECL_EXPORT
bool ritual_get_25QDeclarativeGeoRouteQuery9complete_(
    QDeclarativeGeoRouteQuery *self) {
  return self->complete_;
}

//  writes the data member bool QDeclarativeGeoRouteQuery::complete_
extern "C" Q_DECL_EXPORT
void ritual_set_25QDeclarativeGeoRouteQuery9complete_(
    QDeclarativeGeoRouteQuery *self,
    bool value) {
  self->complete_ = value;
}

//  reads the data member bool
//      QDeclarativeGeoRouteQuery::m_excludedAreaCoordinateChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_25QDeclarativeGeoRouteQuery31m_excludedAreaCoordinateChanged(
    QDeclarativeGeoRouteQuery *self) {
  return self->m_excludedAreaCoordinateChanged;
}

//  writes the data member bool
//      QDeclarativeGeoRouteQuery::m_excludedAreaCoordinateChanged
extern "C" Q_DECL_EXPORT
void ritual_set_25QDeclarativeGeoRouteQuery31m_excludedAreaCoordinateChanged(
    QDeclarativeGeoRouteQuery *self,
    bool value) {
  self->m_excludedAreaCoordinateChanged = value;
}

//  reads the data member bool QDeclarativeGeoRouteQuery::m_waypointsChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_25QDeclarativeGeoRouteQuery18m_waypointsChanged(
    QDeclarativeGeoRouteQuery *self) {
  return self->m_waypointsChanged;
}

//  writes the data member bool QDeclarativeGeoRouteQuery::m_waypointsChanged
extern "C" Q_DECL_EXPORT
void ritual_set_25QDeclarativeGeoRouteQuery18m_waypointsChanged(
    QDeclarativeGeoRouteQuery *self,
    bool value) {
  self->m_waypointsChanged = value;
}

//  reads the data member QList<QGeoCoordinate>
//      QDeclarativeGeoRouteQuery::m_waypoints
extern "C" Q_DECL_EXPORT
QList<QGeoCoordinate> *ritual_get_25QDeclarativeGeoRouteQuery11m_waypoints(
    QDeclarativeGeoRouteQuery *self) {
  return &self->m_waypoints;
}

//  writes the data member QList<QGeoCoordinate>
//      QDeclarativeGeoRouteQuery::m_waypoints
extern "C" Q_DECL_EXPORT
void ritual_set_25QDeclarativeGeoRouteQuery11m_waypoints(
    QDeclarativeGeoRouteQuery *self,
    const QList<QGeoCoordinate> *value) {
  self->m_waypoints = *value;
}
