//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/qnmeasatelliteinfosource.h, Qt 6.12.0. Changes made here
//  are lost, save what 'setDevice' does after Qt's own, written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtPositioning/qnmeasatelliteinfosource.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/qiodevice.h>
#include <QtCore/qpointer.h>
#include <QtPositioning/private/qnmeasatelliteinfosource_p.h>

//  Has a source be as before it first read its device: it says so then as it
//  is started. Its parts are private: only naming them here, where C++ asks
//  for no access, gives them.
namespace {
void cuteLeaveDevice(QNmeaSatelliteInfoSource *source);
template <auto Own, auto Reader, auto Connected>
struct CuteNmeaParts {
  friend void cuteLeaveDevice(QNmeaSatelliteInfoSource *source) {
    auto *const own = source->*Own;
    (own->*Reader).reset();
    own->*Connected = false;
  }
};
template struct CuteNmeaParts<
    &QNmeaSatelliteInfoSource::d, &QNmeaSatelliteInfoSourcePrivate::m_nmeaReader,
    &QNmeaSatelliteInfoSourcePrivate::m_connectedReadyRead>;
}  // namespace

//  Only a class built on QNmeaSatelliteInfoSource may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQNmeaSatelliteInfoSource : QNmeaSatelliteInfoSource {
  using QNmeaSatelliteInfoSource::parseSatellitesInUseFromNmea;
  using QNmeaSatelliteInfoSource::parseSatelliteInfoFromNmea;
};

//  A QNmeaSatelliteInfoSource that Python can take functions over in. Every QNmeaSatelliteInfoSource
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQNmeaSatelliteInfoSourceCall0)(const void *, int, int *);
typedef int (*CuteQNmeaSatelliteInfoSourceCall1)(const void *, int *);
typedef int (*CuteQNmeaSatelliteInfoSourceCall2)(const void *, int *);
typedef bool (*CuteQNmeaSatelliteInfoSourceCall3)(const void *, const QString *, const QVariant *, int *);
typedef const QVariant * (*CuteQNmeaSatelliteInfoSourceCall4)(const void *, const QString *, int *);
typedef void (*CuteQNmeaSatelliteInfoSourceCall5)(const void *, int *);
typedef void (*CuteQNmeaSatelliteInfoSourceCall6)(const void *, int *);
typedef void (*CuteQNmeaSatelliteInfoSourceCall7)(const void *, int, int *);
#if QT_DEPRECATED_SINCE(7, 0)
typedef int (*CuteQNmeaSatelliteInfoSourceCall8)(const void *, const char *, int, QList<int> *, int *);
#endif  // QT_DEPRECATED_SINCE(7, 0)
#if QT_DEPRECATED_SINCE(7, 0)
typedef int (*CuteQNmeaSatelliteInfoSourceCall9)(const void *, const char *, int, QList<QGeoSatelliteInfo> *, QGeoSatelliteInfo::SatelliteSystem *, int *);
#endif  // QT_DEPRECATED_SINCE(7, 0)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNmeaSatelliteInfoSourceCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNmeaSatelliteInfoSourceCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNmeaSatelliteInfoSourceCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNmeaSatelliteInfoSourceCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNmeaSatelliteInfoSourceCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNmeaSatelliteInfoSourceCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNmeaSatelliteInfoSourceCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNmeaSatelliteInfoSource : public QNmeaSatelliteInfoSource {
public:
  using QNmeaSatelliteInfoSource::QNmeaSatelliteInfoSource;
  void *taken[17] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN23QGeoSatelliteInfoSource17setUpdateIntervalEi")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QGeoSatelliteInfoSource21minimumUpdateIntervalEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QGeoSatelliteInfoSource5errorEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QGeoSatelliteInfoSource18setBackendPropertyERK7QStringRK8QVariant")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QGeoSatelliteInfoSource15backendPropertyERK7QString")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QGeoSatelliteInfoSource12startUpdatesEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QGeoSatelliteInfoSource11stopUpdatesEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QGeoSatelliteInfoSource13requestUpdateEi")) {
      taken[7] = call;
      return true;
    }
#if QT_DEPRECATED_SINCE(7, 0)
    if (!std::strcmp(key, "_ZN24QNmeaSatelliteInfoSource28parseSatellitesInUseFromNmeaEPKciR5QListIiE")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_DEPRECATED_SINCE(7, 0)
#if QT_DEPRECATED_SINCE(7, 0)
    if (!std::strcmp(key, "_ZN24QNmeaSatelliteInfoSource26parseSatelliteInfoFromNmeaEPKciR5QListI17QGeoSatelliteInfoERNS3_15SatelliteSystemE")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_DEPRECATED_SINCE(7, 0)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QNmeaSatelliteInfoSource::setUpdateInterval(int msec)
  void setUpdateInterval(int msec) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall0 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall0>(taken[0]);
      cuteCall(this, msec, &cuteHandled);
      if (cuteHandled) return;
    }
    QNmeaSatelliteInfoSource::setUpdateInterval(msec);
  }

  //  int QNmeaSatelliteInfoSource::minimumUpdateInterval() const
  int minimumUpdateInterval() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall1 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNmeaSatelliteInfoSource::minimumUpdateInterval();
  }

  //  Error QNmeaSatelliteInfoSource::error() const
  QGeoSatelliteInfoSource::Error error() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall2 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoSatelliteInfoSource::Error>(cuteGiven);
    }
    return QNmeaSatelliteInfoSource::error();
  }

  //  bool QNmeaSatelliteInfoSource::setBackendProperty(const QString
  //      &name, const QVariant &value)
  bool setBackendProperty(
      const QString &name,
      const QVariant &value) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall3 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &name, &value, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNmeaSatelliteInfoSource::setBackendProperty(name, value);
  }

  //  QVariant QNmeaSatelliteInfoSource::backendProperty(const QString
  //      &name) const
  QVariant backendProperty(const QString &name) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall4 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall4>(taken[4]);
      const QVariant * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNmeaSatelliteInfoSource::backendProperty(name);
  }

  //  void QNmeaSatelliteInfoSource::startUpdates()
  void startUpdates() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall5 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNmeaSatelliteInfoSource::startUpdates();
  }

  //  void QNmeaSatelliteInfoSource::stopUpdates()
  void stopUpdates() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall6 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNmeaSatelliteInfoSource::stopUpdates();
  }

  //  void QNmeaSatelliteInfoSource::requestUpdate(int timeout)
  void requestUpdate(int timeout) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall7 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall7>(taken[7]);
      cuteCall(this, timeout, &cuteHandled);
      if (cuteHandled) return;
    }
    QNmeaSatelliteInfoSource::requestUpdate(timeout);
  }

#if QT_DEPRECATED_SINCE(7, 0)
  //  QGeoSatelliteInfo::SatelliteSystem
  //      QNmeaSatelliteInfoSource::parseSatellitesInUseFromNmea(const char
  //      *data, int size, QList<int> &pnrsInUse)
  QGeoSatelliteInfo::SatelliteSystem parseSatellitesInUseFromNmea(
      const char *data,
      int size,
      QList<int> &pnrsInUse) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall8 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall8>(taken[8]);
      int cuteGiven = cuteCall(this, data, size, &pnrsInUse, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoSatelliteInfo::SatelliteSystem>(cuteGiven);
    }
    return QNmeaSatelliteInfoSource::parseSatellitesInUseFromNmea(data, size, pnrsInUse);
  }
#endif  // QT_DEPRECATED_SINCE(7, 0)

#if QT_DEPRECATED_SINCE(7, 0)
  //  SatelliteInfoParseStatus
  //      QNmeaSatelliteInfoSource::parseSatelliteInfoFromNmea(const char
  //      *data, int size, QList<QGeoSatelliteInfo> &infos,
  //      QGeoSatelliteInfo::SatelliteSystem &system)
  QNmeaSatelliteInfoSource::SatelliteInfoParseStatus parseSatelliteInfoFromNmea(
      const char *data,
      int size,
      QList<QGeoSatelliteInfo> &infos,
      QGeoSatelliteInfo::SatelliteSystem &system) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall9 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall9>(taken[9]);
      int cuteGiven = cuteCall(this, data, size, &infos, &system, &cuteHandled);
      if (cuteHandled) return static_cast<QNmeaSatelliteInfoSource::SatelliteInfoParseStatus>(cuteGiven);
    }
    return QNmeaSatelliteInfoSource::parseSatelliteInfoFromNmea(data, size, infos, system);
  }
#endif  // QT_DEPRECATED_SINCE(7, 0)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall10 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall11 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall12 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall13 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall14 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall15 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall15>(taken[15]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQNmeaSatelliteInfoSourceCall16 cuteCall = reinterpret_cast<CuteQNmeaSatelliteInfoSourceCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QNmeaSatelliteInfoSource::metaObject();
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
    return QNmeaSatelliteInfoSource::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QNmeaSatelliteInfoSource::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QNmeaSatelliteInfoSource10metaObjectEv(
    const QNmeaSatelliteInfoSource *self) {
  return self->metaObject();
}

//  void *QNmeaSatelliteInfoSource::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QNmeaSatelliteInfoSource11qt_metacastEPKc(
    QNmeaSatelliteInfoSource *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QNmeaSatelliteInfoSource::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QNmeaSatelliteInfoSource11qt_metacallEN11QMetaObject4CallEiPPv(
    QNmeaSatelliteInfoSource *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QNmeaSatelliteInfoSource::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QNmeaSatelliteInfoSource2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QNmeaSatelliteInfoSource::tr(s, c, n));
}

//  QNmeaSatelliteInfoSource::QNmeaSatelliteInfoSource(UpdateMode mode,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QNmeaSatelliteInfoSource *ritual_ZN24QNmeaSatelliteInfoSourceC1ENS_10UpdateModeEP7QObject(
    QNmeaSatelliteInfoSource::UpdateMode mode,
    QObject *parent) {
  return new CuteQNmeaSatelliteInfoSource(mode, parent);
}

//  QNmeaSatelliteInfoSource::~QNmeaSatelliteInfoSource()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QNmeaSatelliteInfoSourceD1Ev(
    QNmeaSatelliteInfoSource *self) {
  delete self;
}

//  UpdateMode QNmeaSatelliteInfoSource::updateMode() const
extern "C" Q_DECL_EXPORT
QNmeaSatelliteInfoSource::UpdateMode ritual_ZNK24QNmeaSatelliteInfoSource10updateModeEv(
    const QNmeaSatelliteInfoSource *self) {
  return self->updateMode();
}

//  void QNmeaSatelliteInfoSource::setDevice(QIODevice *source)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QNmeaSatelliteInfoSource9setDeviceEP9QIODevice(
    QNmeaSatelliteInfoSource *self,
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

//  QIODevice *QNmeaSatelliteInfoSource::device() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK24QNmeaSatelliteInfoSource6deviceEv(
    const QNmeaSatelliteInfoSource *self) {
  return self->device();
}

//  void QNmeaSatelliteInfoSource::setUpdateInterval(int msec)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QNmeaSatelliteInfoSource17setUpdateIntervalEi(
    QNmeaSatelliteInfoSource *self,
    int msec) {
  self->setUpdateInterval(msec);
}

//  int QNmeaSatelliteInfoSource::minimumUpdateInterval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QNmeaSatelliteInfoSource21minimumUpdateIntervalEv(
    const QNmeaSatelliteInfoSource *self) {
  return self->minimumUpdateInterval();
}

//  Error QNmeaSatelliteInfoSource::error() const
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoSource::Error ritual_ZNK24QNmeaSatelliteInfoSource5errorEv(
    const QNmeaSatelliteInfoSource *self) {
  return self->error();
}

//  bool QNmeaSatelliteInfoSource::setBackendProperty(const QString &name,
//      const QVariant &value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QNmeaSatelliteInfoSource18setBackendPropertyERK7QStringRK8QVariant(
    QNmeaSatelliteInfoSource *self,
    const QString *name,
    const QVariant *value) {
  return self->setBackendProperty(*name, *value);
}

//  QVariant QNmeaSatelliteInfoSource::backendProperty(const QString &name)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK24QNmeaSatelliteInfoSource15backendPropertyERK7QString(
    const QNmeaSatelliteInfoSource *self,
    const QString *name) {
  return new QVariant(self->backendProperty(*name));
}

//  void QNmeaSatelliteInfoSource::startUpdates()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QNmeaSatelliteInfoSource12startUpdatesEv(
    QNmeaSatelliteInfoSource *self) {
  self->startUpdates();
}

//  void QNmeaSatelliteInfoSource::stopUpdates()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QNmeaSatelliteInfoSource11stopUpdatesEv(
    QNmeaSatelliteInfoSource *self) {
  self->stopUpdates();
}

//  void QNmeaSatelliteInfoSource::requestUpdate(int timeout)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QNmeaSatelliteInfoSource13requestUpdateEi(
    QNmeaSatelliteInfoSource *self,
    int timeout) {
  self->requestUpdate(timeout);
}

#if QT_DEPRECATED_SINCE(7, 0)
//  QGeoSatelliteInfo::SatelliteSystem
//      QNmeaSatelliteInfoSource::parseSatellitesInUseFromNmea(const char
//      *data, int size, QList<int> &pnrsInUse)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo::SatelliteSystem ritual_ZN24QNmeaSatelliteInfoSource28parseSatellitesInUseFromNmeaEPKciR5QListIiE(
    QNmeaSatelliteInfoSource *self,
    const char *data,
    int size,
    QList<int> *pnrsInUse) {
  return self->parseSatellitesInUseFromNmea(data, size, *pnrsInUse);
}
#endif  // QT_DEPRECATED_SINCE(7, 0)

//  QGeoSatelliteInfo::SatelliteSystem
//      QNmeaSatelliteInfoSource::parseSatellitesInUseFromNmea(QByteArrayView
//      data, QList<int> &pnrsInUse)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo::SatelliteSystem ritual_ZN24QNmeaSatelliteInfoSource28parseSatellitesInUseFromNmeaE14QByteArrayViewR5QListIiE(
    QNmeaSatelliteInfoSource *self,
    const QByteArrayView *data,
    QList<int> *pnrsInUse) {
  return self->parseSatellitesInUseFromNmea(*data, *pnrsInUse);
}

#if QT_DEPRECATED_SINCE(7, 0)
//  SatelliteInfoParseStatus
//      QNmeaSatelliteInfoSource::parseSatelliteInfoFromNmea(const char
//      *data, int size, QList<QGeoSatelliteInfo> &infos,
//      QGeoSatelliteInfo::SatelliteSystem &system)
extern "C" Q_DECL_EXPORT
QNmeaSatelliteInfoSource::SatelliteInfoParseStatus ritual_ZN24QNmeaSatelliteInfoSource26parseSatelliteInfoFromNmeaEPKciR5QListI17QGeoSatelliteInfoERNS3_15SatelliteSystemE(
    QNmeaSatelliteInfoSource *self,
    const char *data,
    int size,
    QList<QGeoSatelliteInfo> *infos,
    QGeoSatelliteInfo::SatelliteSystem *system) {
  return self->parseSatelliteInfoFromNmea(data, size, *infos, *system);
}
#endif  // QT_DEPRECATED_SINCE(7, 0)

//  SatelliteInfoParseStatus
//      QNmeaSatelliteInfoSource::parseSatelliteInfoFromNmea(QByteArrayView
//      data, QList<QGeoSatelliteInfo> &infos,
//      QGeoSatelliteInfo::SatelliteSystem &system)
extern "C" Q_DECL_EXPORT
QNmeaSatelliteInfoSource::SatelliteInfoParseStatus ritual_ZN24QNmeaSatelliteInfoSource26parseSatelliteInfoFromNmeaE14QByteArrayViewR5QListI17QGeoSatelliteInfoERNS2_15SatelliteSystemE(
    QNmeaSatelliteInfoSource *self,
    const QByteArrayView *data,
    QList<QGeoSatelliteInfo> *infos,
    QGeoSatelliteInfo::SatelliteSystem *system) {
  return self->parseSatelliteInfoFromNmea(*data, *infos, *system);
}

//  void QNmeaSatelliteInfoSource::setError(QGeoSatelliteInfoSource::Error
//      satelliteError)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QNmeaSatelliteInfoSource8setErrorEN23QGeoSatelliteInfoSource5ErrorE(
    QNmeaSatelliteInfoSource *self,
    QGeoSatelliteInfoSource::Error satelliteError) {
  self->setError(satelliteError);
}

//  a Python function taken by a CuteQNmeaSatelliteInfoSource, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNmeaSatelliteInfoSource(
    QNmeaSatelliteInfoSource *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNmeaSatelliteInfoSource *>(self)->take(key, call);
}

//  the method list moc wrote for QNmeaSatelliteInfoSource, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNmeaSatelliteInfoSource() {
  return &QNmeaSatelliteInfoSource::staticMetaObject;
}

//  void QNmeaSatelliteInfoSource::setUpdateInterval(int msec)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QNmeaSatelliteInfoSource17setUpdateIntervalEi(
    QNmeaSatelliteInfoSource *self,
    int msec) {
  self->QNmeaSatelliteInfoSource::setUpdateInterval(msec);
}

//  int QNmeaSatelliteInfoSource::minimumUpdateInterval() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK24QNmeaSatelliteInfoSource21minimumUpdateIntervalEv(
    const QNmeaSatelliteInfoSource *self) {
  return self->QNmeaSatelliteInfoSource::minimumUpdateInterval();
}

//  Error QNmeaSatelliteInfoSource::error() const
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoSource::Error ritual_own_ZNK24QNmeaSatelliteInfoSource5errorEv(
    const QNmeaSatelliteInfoSource *self) {
  return self->QNmeaSatelliteInfoSource::error();
}

//  bool QNmeaSatelliteInfoSource::setBackendProperty(const QString &name,
//      const QVariant &value)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN24QNmeaSatelliteInfoSource18setBackendPropertyERK7QStringRK8QVariant(
    QNmeaSatelliteInfoSource *self,
    const QString *name,
    const QVariant *value) {
  return self->QNmeaSatelliteInfoSource::setBackendProperty(*name, *value);
}

//  QVariant QNmeaSatelliteInfoSource::backendProperty(const QString &name)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK24QNmeaSatelliteInfoSource15backendPropertyERK7QString(
    const QNmeaSatelliteInfoSource *self,
    const QString *name) {
  return new QVariant(
      self->QNmeaSatelliteInfoSource::backendProperty(
          *name));
}

//  void QNmeaSatelliteInfoSource::startUpdates()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QNmeaSatelliteInfoSource12startUpdatesEv(
    QNmeaSatelliteInfoSource *self) {
  self->QNmeaSatelliteInfoSource::startUpdates();
}

//  void QNmeaSatelliteInfoSource::stopUpdates()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QNmeaSatelliteInfoSource11stopUpdatesEv(
    QNmeaSatelliteInfoSource *self) {
  self->QNmeaSatelliteInfoSource::stopUpdates();
}

//  void QNmeaSatelliteInfoSource::requestUpdate(int timeout)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QNmeaSatelliteInfoSource13requestUpdateEi(
    QNmeaSatelliteInfoSource *self,
    int timeout) {
  self->QNmeaSatelliteInfoSource::requestUpdate(timeout);
}

#if QT_DEPRECATED_SINCE(7, 0)
//  QGeoSatelliteInfo::SatelliteSystem
//      QNmeaSatelliteInfoSource::parseSatellitesInUseFromNmea(const char
//      *data, int size, QList<int> &pnrsInUse)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo::SatelliteSystem ritual_own_ZN24QNmeaSatelliteInfoSource28parseSatellitesInUseFromNmeaEPKciR5QListIiE(
    QNmeaSatelliteInfoSource *self,
    const char *data,
    int size,
    QList<int> *pnrsInUse) {
  return static_cast<OwnQNmeaSatelliteInfoSource *>(self)->OwnQNmeaSatelliteInfoSource::parseSatellitesInUseFromNmea(
      data,
      size,
      *pnrsInUse);
}
#endif  // QT_DEPRECATED_SINCE(7, 0)

#if QT_DEPRECATED_SINCE(7, 0)
//  SatelliteInfoParseStatus
//      QNmeaSatelliteInfoSource::parseSatelliteInfoFromNmea(const char
//      *data, int size, QList<QGeoSatelliteInfo> &infos,
//      QGeoSatelliteInfo::SatelliteSystem &system)
extern "C" Q_DECL_EXPORT
QNmeaSatelliteInfoSource::SatelliteInfoParseStatus ritual_own_ZN24QNmeaSatelliteInfoSource26parseSatelliteInfoFromNmeaEPKciR5QListI17QGeoSatelliteInfoERNS3_15SatelliteSystemE(
    QNmeaSatelliteInfoSource *self,
    const char *data,
    int size,
    QList<QGeoSatelliteInfo> *infos,
    QGeoSatelliteInfo::SatelliteSystem *system) {
  return static_cast<OwnQNmeaSatelliteInfoSource *>(self)->OwnQNmeaSatelliteInfoSource::parseSatelliteInfoFromNmea(
      data,
      size,
      *infos,
      *system);
}
#endif  // QT_DEPRECATED_SINCE(7, 0)
