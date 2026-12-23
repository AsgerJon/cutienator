//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/qnmeapositioninfosource.h, Qt 6.12.0. Changes made here are
//  lost, save what 'setDevice' does after Qt's own, written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtPositioning/qnmeapositioninfosource.h>
#include <QtCore/qstring.h>
#include <QtPositioning/qgeopositioninfo.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/qiodevice.h>
#include <QtCore/qpointer.h>
#include <QtPositioning/private/qnmeapositioninfosource_p.h>

//  Has a source be as before it first read its device: it says so then as it
//  is started. Its parts are private: only naming them here, where C++ asks
//  for no access, gives them.
namespace {
void cuteLeaveDevice(QNmeaPositionInfoSource *source);
template <auto Own, auto Reader, auto Connected>
struct CuteNmeaParts {
  friend void cuteLeaveDevice(QNmeaPositionInfoSource *source) {
    auto *const own = source->*Own;
    delete (own->*Reader);
    own->*Reader = nullptr;
    own->*Connected = false;
  }
};
template struct CuteNmeaParts<
    &QNmeaPositionInfoSource::d, &QNmeaPositionInfoSourcePrivate::m_nmeaReader,
    &QNmeaPositionInfoSourcePrivate::m_connectedReadyRead>;
}  // namespace

//  Only a class built on QNmeaPositionInfoSource may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQNmeaPositionInfoSource : QNmeaPositionInfoSource {
  using QNmeaPositionInfoSource::parsePosInfoFromNmeaData;
};

//  A QNmeaPositionInfoSource that Python can take functions over in. Every QNmeaPositionInfoSource
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQNmeaPositionInfoSourceCall0)(const void *, int, int *);
typedef const QGeoPositionInfo * (*CuteQNmeaPositionInfoSourceCall1)(const void *, bool, int *);
typedef int (*CuteQNmeaPositionInfoSourceCall2)(const void *, int *);
typedef int (*CuteQNmeaPositionInfoSourceCall3)(const void *, int *);
typedef int (*CuteQNmeaPositionInfoSourceCall4)(const void *, int *);
typedef void (*CuteQNmeaPositionInfoSourceCall5)(const void *, int *);
typedef void (*CuteQNmeaPositionInfoSourceCall6)(const void *, int *);
typedef void (*CuteQNmeaPositionInfoSourceCall7)(const void *, int, int *);
#if QT_DEPRECATED_SINCE(7, 0)
typedef bool (*CuteQNmeaPositionInfoSourceCall8)(const void *, const char *, int, QGeoPositionInfo *, bool *, int *);
#endif  // QT_DEPRECATED_SINCE(7, 0)
typedef void (*CuteQNmeaPositionInfoSourceCall9)(const void *, int, int *);
typedef bool (*CuteQNmeaPositionInfoSourceCall10)(const void *, const QString *, const QVariant *, int *);
typedef const QVariant * (*CuteQNmeaPositionInfoSourceCall11)(const void *, const QString *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNmeaPositionInfoSourceCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNmeaPositionInfoSourceCall13)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNmeaPositionInfoSourceCall14)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNmeaPositionInfoSourceCall15)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNmeaPositionInfoSourceCall16)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNmeaPositionInfoSourceCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNmeaPositionInfoSourceCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNmeaPositionInfoSource : public QNmeaPositionInfoSource {
public:
  using QNmeaPositionInfoSource::QNmeaPositionInfoSource;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN22QGeoPositionInfoSource17setUpdateIntervalEi")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QGeoPositionInfoSource17lastKnownPositionEb")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QGeoPositionInfoSource27supportedPositioningMethodsEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QGeoPositionInfoSource21minimumUpdateIntervalEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QGeoPositionInfoSource5errorEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QGeoPositionInfoSource12startUpdatesEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QGeoPositionInfoSource11stopUpdatesEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QGeoPositionInfoSource13requestUpdateEi")) {
      taken[7] = call;
      return true;
    }
#if QT_DEPRECATED_SINCE(7, 0)
    if (!std::strcmp(key, "_ZN23QNmeaPositionInfoSource24parsePosInfoFromNmeaDataEPKciP16QGeoPositionInfoPb")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_DEPRECATED_SINCE(7, 0)
    if (!std::strcmp(key, "_ZN22QGeoPositionInfoSource30setPreferredPositioningMethodsE6QFlagsINS_17PositioningMethodEE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QGeoPositionInfoSource18setBackendPropertyERK7QStringRK8QVariant")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QGeoPositionInfoSource15backendPropertyERK7QString")) {
      taken[11] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QNmeaPositionInfoSource::setUpdateInterval(int msec)
  void setUpdateInterval(int msec) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall0 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall0>(taken[0]);
      cuteCall(this, msec, &cuteHandled);
      if (cuteHandled) return;
    }
    QNmeaPositionInfoSource::setUpdateInterval(msec);
  }

  //  QGeoPositionInfo QNmeaPositionInfoSource::lastKnownPosition(bool
  //      fromSatellitePositioningMethodsOnly) const
  QGeoPositionInfo lastKnownPosition(
      bool fromSatellitePositioningMethodsOnly) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall1 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall1>(taken[1]);
      const QGeoPositionInfo * cuteGiven = cuteCall(this, fromSatellitePositioningMethodsOnly, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNmeaPositionInfoSource::lastKnownPosition(fromSatellitePositioningMethodsOnly);
  }

  //  PositioningMethods
  //      QNmeaPositionInfoSource::supportedPositioningMethods() const
  QGeoPositionInfoSource::PositioningMethods supportedPositioningMethods() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall2 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QGeoPositionInfoSource::PositioningMethod>::fromInt(cuteGiven);
    }
    return QNmeaPositionInfoSource::supportedPositioningMethods();
  }

  //  int QNmeaPositionInfoSource::minimumUpdateInterval() const
  int minimumUpdateInterval() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall3 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNmeaPositionInfoSource::minimumUpdateInterval();
  }

  //  Error QNmeaPositionInfoSource::error() const
  QGeoPositionInfoSource::Error error() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall4 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoPositionInfoSource::Error>(cuteGiven);
    }
    return QNmeaPositionInfoSource::error();
  }

  //  void QNmeaPositionInfoSource::startUpdates()
  void startUpdates() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall5 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNmeaPositionInfoSource::startUpdates();
  }

  //  void QNmeaPositionInfoSource::stopUpdates()
  void stopUpdates() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall6 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNmeaPositionInfoSource::stopUpdates();
  }

  //  void QNmeaPositionInfoSource::requestUpdate(int timeout)
  void requestUpdate(int timeout) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall7 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall7>(taken[7]);
      cuteCall(this, timeout, &cuteHandled);
      if (cuteHandled) return;
    }
    QNmeaPositionInfoSource::requestUpdate(timeout);
  }

#if QT_DEPRECATED_SINCE(7, 0)
  //  bool QNmeaPositionInfoSource::parsePosInfoFromNmeaData(const char
  //      *data, int size, QGeoPositionInfo *posInfo, bool *hasFix)
  bool parsePosInfoFromNmeaData(
      const char *data,
      int size,
      QGeoPositionInfo *posInfo,
      bool *hasFix) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall8 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, data, size, posInfo, hasFix, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNmeaPositionInfoSource::parsePosInfoFromNmeaData(data, size, posInfo, hasFix);
  }
#endif  // QT_DEPRECATED_SINCE(7, 0)

  //  void QGeoPositionInfoSource::setPreferredPositioningMethods(Positioni
  //      ngMethods methods)
  void setPreferredPositioningMethods(
      QGeoPositionInfoSource::PositioningMethods methods) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall9 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall9>(taken[9]);
      cuteCall(this, static_cast<int>(methods.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoPositionInfoSource::setPreferredPositioningMethods(methods);
  }

  //  bool QGeoPositionInfoSource::setBackendProperty(const QString &name,
  //      const QVariant &value)
  bool setBackendProperty(
      const QString &name,
      const QVariant &value) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall10 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &name, &value, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGeoPositionInfoSource::setBackendProperty(name, value);
  }

  //  QVariant QGeoPositionInfoSource::backendProperty(const QString &name)
  //      const
  QVariant backendProperty(const QString &name) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall11 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall11>(taken[11]);
      const QVariant * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGeoPositionInfoSource::backendProperty(name);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall12 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall13 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall14 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall15 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall16 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall17 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall17>(taken[17]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQNmeaPositionInfoSourceCall18 cuteCall = reinterpret_cast<CuteQNmeaPositionInfoSourceCall18>(taken[18]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return cuteClassMeta ? cuteClassMeta : QNmeaPositionInfoSource::metaObject();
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
    return QNmeaPositionInfoSource::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QNmeaPositionInfoSource::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QNmeaPositionInfoSource10metaObjectEv(
    const QNmeaPositionInfoSource *self) {
  return self->metaObject();
}

//  void *QNmeaPositionInfoSource::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QNmeaPositionInfoSource11qt_metacastEPKc(
    QNmeaPositionInfoSource *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QNmeaPositionInfoSource::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QNmeaPositionInfoSource11qt_metacallEN11QMetaObject4CallEiPPv(
    QNmeaPositionInfoSource *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QNmeaPositionInfoSource::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QNmeaPositionInfoSource2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QNmeaPositionInfoSource::tr(s, c, n));
}

//  QNmeaPositionInfoSource::QNmeaPositionInfoSource(UpdateMode updateMode,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QNmeaPositionInfoSource *ritual_ZN23QNmeaPositionInfoSourceC1ENS_10UpdateModeEP7QObject(
    QNmeaPositionInfoSource::UpdateMode updateMode,
    QObject *parent) {
  return new CuteQNmeaPositionInfoSource(updateMode, parent);
}

//  QNmeaPositionInfoSource::~QNmeaPositionInfoSource()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNmeaPositionInfoSourceD1Ev(QNmeaPositionInfoSource *self) {
  delete self;
}

//  void QNmeaPositionInfoSource::setUserEquivalentRangeError(double uere)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNmeaPositionInfoSource27setUserEquivalentRangeErrorEd(
    QNmeaPositionInfoSource *self,
    double uere) {
  self->setUserEquivalentRangeError(uere);
}

//  double QNmeaPositionInfoSource::userEquivalentRangeError() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK23QNmeaPositionInfoSource24userEquivalentRangeErrorEv(
    const QNmeaPositionInfoSource *self) {
  return self->userEquivalentRangeError();
}

//  UpdateMode QNmeaPositionInfoSource::updateMode() const
extern "C" Q_DECL_EXPORT
QNmeaPositionInfoSource::UpdateMode ritual_ZNK23QNmeaPositionInfoSource10updateModeEv(
    const QNmeaPositionInfoSource *self) {
  return self->updateMode();
}

//  void QNmeaPositionInfoSource::setDevice(QIODevice *source)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNmeaPositionInfoSource9setDeviceEP9QIODevice(
    QNmeaPositionInfoSource *self,
    QIODevice *source) {
  self->setDevice(source);
  //  By hand on 2026-12-23 (the ledger's P251): Qt knows as its device goes,
  //  and reads it all the same, as it starts and in a simulation.
  if (source)
    QObject::connect(
        source, &QObject::destroyed, self,
        [self, source = QPointer(source)] {
          self->stopUpdates();
          if (!self->device() || self->device() == source)
            cuteLeaveDevice(self);
        },
        Qt::DirectConnection);
}

//  QIODevice *QNmeaPositionInfoSource::device() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK23QNmeaPositionInfoSource6deviceEv(
    const QNmeaPositionInfoSource *self) {
  return self->device();
}

//  void QNmeaPositionInfoSource::setUpdateInterval(int msec)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNmeaPositionInfoSource17setUpdateIntervalEi(
    QNmeaPositionInfoSource *self,
    int msec) {
  self->setUpdateInterval(msec);
}

//  QGeoPositionInfo QNmeaPositionInfoSource::lastKnownPosition(bool
//      fromSatellitePositioningMethodsOnly) const
extern "C" Q_DECL_EXPORT
QGeoPositionInfo *ritual_ZNK23QNmeaPositionInfoSource17lastKnownPositionEb(
    const QNmeaPositionInfoSource *self,
    bool fromSatellitePositioningMethodsOnly) {
  return new QGeoPositionInfo(
      self->lastKnownPosition(
          fromSatellitePositioningMethodsOnly));
}

//  PositioningMethods QNmeaPositionInfoSource::supportedPositioningMethods()
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QNmeaPositionInfoSource27supportedPositioningMethodsEv(
    const QNmeaPositionInfoSource *self) {
  return static_cast<int>(self->supportedPositioningMethods().toInt());
}

//  int QNmeaPositionInfoSource::minimumUpdateInterval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QNmeaPositionInfoSource21minimumUpdateIntervalEv(
    const QNmeaPositionInfoSource *self) {
  return self->minimumUpdateInterval();
}

//  Error QNmeaPositionInfoSource::error() const
extern "C" Q_DECL_EXPORT
QGeoPositionInfoSource::Error ritual_ZNK23QNmeaPositionInfoSource5errorEv(
    const QNmeaPositionInfoSource *self) {
  return self->error();
}

//  void QNmeaPositionInfoSource::startUpdates()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNmeaPositionInfoSource12startUpdatesEv(
    QNmeaPositionInfoSource *self) {
  self->startUpdates();
}

//  void QNmeaPositionInfoSource::stopUpdates()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNmeaPositionInfoSource11stopUpdatesEv(
    QNmeaPositionInfoSource *self) {
  self->stopUpdates();
}

//  void QNmeaPositionInfoSource::requestUpdate(int timeout)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNmeaPositionInfoSource13requestUpdateEi(
    QNmeaPositionInfoSource *self,
    int timeout) {
  self->requestUpdate(timeout);
}

#if QT_DEPRECATED_SINCE(7, 0)
//  bool QNmeaPositionInfoSource::parsePosInfoFromNmeaData(const char *data,
//      int size, QGeoPositionInfo *posInfo, bool *hasFix)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QNmeaPositionInfoSource24parsePosInfoFromNmeaDataEPKciP16QGeoPositionInfoPb(
    QNmeaPositionInfoSource *self,
    const char *data,
    int size,
    QGeoPositionInfo *posInfo,
    bool *hasFix) {
  return self->parsePosInfoFromNmeaData(data, size, posInfo, hasFix);
}
#endif  // QT_DEPRECATED_SINCE(7, 0)

//  bool QNmeaPositionInfoSource::parsePosInfoFromNmeaData(QByteArrayView
//      data, QGeoPositionInfo *posInfo, bool *hasFix)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QNmeaPositionInfoSource24parsePosInfoFromNmeaDataE14QByteArrayViewP16QGeoPositionInfoPb(
    QNmeaPositionInfoSource *self,
    const QByteArrayView *data,
    QGeoPositionInfo *posInfo,
    bool *hasFix) {
  return self->parsePosInfoFromNmeaData(*data, posInfo, hasFix);
}

//  void QNmeaPositionInfoSource::setError(QGeoPositionInfoSource::Error
//      positionError)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNmeaPositionInfoSource8setErrorEN22QGeoPositionInfoSource5ErrorE(
    QNmeaPositionInfoSource *self,
    QGeoPositionInfoSource::Error positionError) {
  self->setError(positionError);
}

//  a Python function taken by a CuteQNmeaPositionInfoSource, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNmeaPositionInfoSource(
    QNmeaPositionInfoSource *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNmeaPositionInfoSource *>(self)->take(key, call);
}

//  the method list moc wrote for QNmeaPositionInfoSource, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNmeaPositionInfoSource() {
  return &QNmeaPositionInfoSource::staticMetaObject;
}

//  void QNmeaPositionInfoSource::setUpdateInterval(int msec)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QNmeaPositionInfoSource17setUpdateIntervalEi(
    QNmeaPositionInfoSource *self,
    int msec) {
  self->QNmeaPositionInfoSource::setUpdateInterval(msec);
}

//  QGeoPositionInfo QNmeaPositionInfoSource::lastKnownPosition(bool
//      fromSatellitePositioningMethodsOnly) const
extern "C" Q_DECL_EXPORT
QGeoPositionInfo *ritual_own_ZNK23QNmeaPositionInfoSource17lastKnownPositionEb(
    const QNmeaPositionInfoSource *self,
    bool fromSatellitePositioningMethodsOnly) {
  return new QGeoPositionInfo(
      self->QNmeaPositionInfoSource::lastKnownPosition(
          fromSatellitePositioningMethodsOnly));
}

//  PositioningMethods QNmeaPositionInfoSource::supportedPositioningMethods()
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QNmeaPositionInfoSource27supportedPositioningMethodsEv(
    const QNmeaPositionInfoSource *self) {
  return static_cast<int>(
      self->QNmeaPositionInfoSource::supportedPositioningMethods().toInt());
}

//  int QNmeaPositionInfoSource::minimumUpdateInterval() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QNmeaPositionInfoSource21minimumUpdateIntervalEv(
    const QNmeaPositionInfoSource *self) {
  return self->QNmeaPositionInfoSource::minimumUpdateInterval();
}

//  Error QNmeaPositionInfoSource::error() const
extern "C" Q_DECL_EXPORT
QGeoPositionInfoSource::Error ritual_own_ZNK23QNmeaPositionInfoSource5errorEv(
    const QNmeaPositionInfoSource *self) {
  return self->QNmeaPositionInfoSource::error();
}

//  void QNmeaPositionInfoSource::startUpdates()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QNmeaPositionInfoSource12startUpdatesEv(
    QNmeaPositionInfoSource *self) {
  self->QNmeaPositionInfoSource::startUpdates();
}

//  void QNmeaPositionInfoSource::stopUpdates()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QNmeaPositionInfoSource11stopUpdatesEv(
    QNmeaPositionInfoSource *self) {
  self->QNmeaPositionInfoSource::stopUpdates();
}

//  void QNmeaPositionInfoSource::requestUpdate(int timeout)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QNmeaPositionInfoSource13requestUpdateEi(
    QNmeaPositionInfoSource *self,
    int timeout) {
  self->QNmeaPositionInfoSource::requestUpdate(timeout);
}

#if QT_DEPRECATED_SINCE(7, 0)
//  bool QNmeaPositionInfoSource::parsePosInfoFromNmeaData(const char *data,
//      int size, QGeoPositionInfo *posInfo, bool *hasFix)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN23QNmeaPositionInfoSource24parsePosInfoFromNmeaDataEPKciP16QGeoPositionInfoPb(
    QNmeaPositionInfoSource *self,
    const char *data,
    int size,
    QGeoPositionInfo *posInfo,
    bool *hasFix) {
  return static_cast<OwnQNmeaPositionInfoSource *>(self)->OwnQNmeaPositionInfoSource::parsePosInfoFromNmeaData(
      data,
      size,
      posInfo,
      hasFix);
}
#endif  // QT_DEPRECATED_SINCE(7, 0)
