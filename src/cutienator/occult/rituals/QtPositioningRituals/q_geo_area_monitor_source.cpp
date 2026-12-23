//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/qgeoareamonitorsource.h, Qt 6.12.0. Changes made here are
//  lost, save what 'setPositionInfoSource' does after Qt's own, written by
//  hand on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtPositioning/qgeoareamonitorsource.h>
#include <QtCore/qstring.h>
#include <QtPositioning/qgeoareamonitorinfo.h>
#include <QtPositioning/qgeoshape.h>
#include <QtCore/qvariant.h>
#include <QtPositioning/qgeopositioninfo.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <functional>
#include <QtCore/qcoreevent.h>
#include <QtCore/qpointer.h>
#include <QtPositioning/qgeopositioninfosource.h>

//  By hand on 2026-12-23 (the ledger's P251): runs 'work' in the place of a
//  removal a program asked for by 'deleteLater', where Qt removes the object
//  itself as it is given another, and would remove one again that is gone.
//  'work' has it removed.
namespace {
struct CuteInPlaceOfRemoval final : QObject {
  std::function<bool()> work;

  CuteInPlaceOfRemoval(QObject *watched, std::function<bool()> given)
      : work(std::move(given)) {
    //  Qt takes a filter of the same thread alone.
    if (watched->thread() == thread())
      watched->installEventFilter(this);
    QObject::connect(watched, &QObject::destroyed, this,
                     &QObject::deleteLater, Qt::DirectConnection);
  }

  bool eventFilter(QObject *, QEvent *event) override {
    return event->type() == QEvent::DeferredDelete && work();
  }
};
}  // namespace

//  A QGeoAreaMonitorSource that Python can take functions over in. Every QGeoAreaMonitorSource
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGeoAreaMonitorSourceCall0)(const void *, QGeoPositionInfoSource *, int *);
typedef void * (*CuteQGeoAreaMonitorSourceCall1)(const void *, int *);
typedef int (*CuteQGeoAreaMonitorSourceCall2)(const void *, int *);
typedef int (*CuteQGeoAreaMonitorSourceCall3)(const void *, int *);
typedef bool (*CuteQGeoAreaMonitorSourceCall4)(const void *, const QGeoAreaMonitorInfo *, int *);
typedef bool (*CuteQGeoAreaMonitorSourceCall5)(const void *, const QGeoAreaMonitorInfo *, int *);
typedef bool (*CuteQGeoAreaMonitorSourceCall6)(const void *, const QGeoAreaMonitorInfo *, const char *, int *);
typedef const QList<QGeoAreaMonitorInfo> * (*CuteQGeoAreaMonitorSourceCall7)(const void *, int *);
typedef const QList<QGeoAreaMonitorInfo> * (*CuteQGeoAreaMonitorSourceCall8)(const void *, const QGeoShape *, int *);
typedef bool (*CuteQGeoAreaMonitorSourceCall9)(const void *, const QString *, const QVariant *, int *);
typedef const QVariant * (*CuteQGeoAreaMonitorSourceCall10)(const void *, const QString *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoAreaMonitorSourceCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoAreaMonitorSourceCall12)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoAreaMonitorSourceCall13)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoAreaMonitorSourceCall14)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoAreaMonitorSourceCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoAreaMonitorSourceCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoAreaMonitorSourceCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGeoAreaMonitorSource : public QGeoAreaMonitorSource {
public:
  using QGeoAreaMonitorSource::QGeoAreaMonitorSource;
  void *taken[18] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN21QGeoAreaMonitorSource21setPositionInfoSourceEP22QGeoPositionInfoSource")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QGeoAreaMonitorSource18positionInfoSourceEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QGeoAreaMonitorSource5errorEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QGeoAreaMonitorSource28supportedAreaMonitorFeaturesEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QGeoAreaMonitorSource15startMonitoringERK19QGeoAreaMonitorInfo")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QGeoAreaMonitorSource14stopMonitoringERK19QGeoAreaMonitorInfo")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QGeoAreaMonitorSource13requestUpdateERK19QGeoAreaMonitorInfoPKc")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QGeoAreaMonitorSource14activeMonitorsEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QGeoAreaMonitorSource14activeMonitorsERK9QGeoShape")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QGeoAreaMonitorSource18setBackendPropertyERK7QStringRK8QVariant")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QGeoAreaMonitorSource15backendPropertyERK7QString")) {
      taken[10] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void
  //      QGeoAreaMonitorSource::setPositionInfoSource(QGeoPositionInfoSour
  //      ce *source)
  void setPositionInfoSource(QGeoPositionInfoSource *source) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall0 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall0>(taken[0]);
      cuteCall(this, source, &cuteHandled);
      if (cuteHandled) return;
    }
    QGeoAreaMonitorSource::setPositionInfoSource(source);
  }

  //  QGeoPositionInfoSource *QGeoAreaMonitorSource::positionInfoSource()
  //      const
  QGeoPositionInfoSource *positionInfoSource() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall1 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoPositionInfoSource *>(cuteGiven);
    }
    return QGeoAreaMonitorSource::positionInfoSource();
  }

  //  Error QGeoAreaMonitorSource::error() const
  QGeoAreaMonitorSource::Error error() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall2 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QGeoAreaMonitorSource::Error>(cuteGiven);
    }
    return QGeoAreaMonitorSource::Error();
  }

  //  AreaMonitorFeatures
  //      QGeoAreaMonitorSource::supportedAreaMonitorFeatures() const
  QGeoAreaMonitorSource::AreaMonitorFeatures supportedAreaMonitorFeatures() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall3 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QGeoAreaMonitorSource::AreaMonitorFeature>::fromInt(cuteGiven);
    }
    return QGeoAreaMonitorSource::AreaMonitorFeatures();
  }

  //  bool QGeoAreaMonitorSource::startMonitoring(const QGeoAreaMonitorInfo
  //      &monitor)
  bool startMonitoring(const QGeoAreaMonitorInfo &monitor) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall4 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &monitor, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QGeoAreaMonitorSource::stopMonitoring(const QGeoAreaMonitorInfo
  //      &monitor)
  bool stopMonitoring(const QGeoAreaMonitorInfo &monitor) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall5 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &monitor, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QGeoAreaMonitorSource::requestUpdate(const QGeoAreaMonitorInfo
  //      &monitor, const char *signal)
  bool requestUpdate(
      const QGeoAreaMonitorInfo &monitor,
      const char *signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall6 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &monitor, signal, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QList<QGeoAreaMonitorInfo> QGeoAreaMonitorSource::activeMonitors()
  //      const
  QList<QGeoAreaMonitorInfo> activeMonitors() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall7 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall7>(taken[7]);
      const QList<QGeoAreaMonitorInfo> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QGeoAreaMonitorInfo>();
  }

  //  QList<QGeoAreaMonitorInfo>
  //      QGeoAreaMonitorSource::activeMonitors(const QGeoShape
  //      &lookupArea) const
  QList<QGeoAreaMonitorInfo> activeMonitors(
      const QGeoShape &lookupArea) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall8 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall8>(taken[8]);
      const QList<QGeoAreaMonitorInfo> * cuteGiven = cuteCall(this, &lookupArea, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QGeoAreaMonitorInfo>();
  }

  //  bool QGeoAreaMonitorSource::setBackendProperty(const QString &name,
  //      const QVariant &value)
  bool setBackendProperty(
      const QString &name,
      const QVariant &value) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall9 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &name, &value, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGeoAreaMonitorSource::setBackendProperty(name, value);
  }

  //  QVariant QGeoAreaMonitorSource::backendProperty(const QString &name)
  //      const
  QVariant backendProperty(const QString &name) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall10 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall10>(taken[10]);
      const QVariant * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGeoAreaMonitorSource::backendProperty(name);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall11 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall12 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall13 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall14 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall15 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall16 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall16>(taken[16]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQGeoAreaMonitorSourceCall17 cuteCall = reinterpret_cast<CuteQGeoAreaMonitorSourceCall17>(taken[17]);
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
    return cuteClassMeta ? cuteClassMeta : QGeoAreaMonitorSource::metaObject();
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
    return QGeoAreaMonitorSource::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGeoAreaMonitorSource::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QGeoAreaMonitorSource10metaObjectEv(
    const QGeoAreaMonitorSource *self) {
  return self->metaObject();
}

//  void *QGeoAreaMonitorSource::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QGeoAreaMonitorSource11qt_metacastEPKc(
    QGeoAreaMonitorSource *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGeoAreaMonitorSource::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QGeoAreaMonitorSource11qt_metacallEN11QMetaObject4CallEiPPv(
    QGeoAreaMonitorSource *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGeoAreaMonitorSource::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QGeoAreaMonitorSource2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGeoAreaMonitorSource::tr(s, c, n));
}

//  QGeoAreaMonitorSource::QGeoAreaMonitorSource(QObject *parent)
extern "C" Q_DECL_EXPORT
QGeoAreaMonitorSource *ritual_ZN21QGeoAreaMonitorSourceC1EP7QObject(
    QObject *parent) {
  return new CuteQGeoAreaMonitorSource(parent);
}

//  QGeoAreaMonitorSource::~QGeoAreaMonitorSource()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGeoAreaMonitorSourceD1Ev(QGeoAreaMonitorSource *self) {
  delete self;
}

//  QGeoAreaMonitorSource *QGeoAreaMonitorSource::createDefaultSource(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QGeoAreaMonitorSource *ritual_ZN21QGeoAreaMonitorSource19createDefaultSourceEP7QObject(
    QObject *parent) {
  return QGeoAreaMonitorSource::createDefaultSource(parent);
}

//  QGeoAreaMonitorSource *QGeoAreaMonitorSource::createSource(const QString
//      &sourceName, QObject *parent)
extern "C" Q_DECL_EXPORT
QGeoAreaMonitorSource *ritual_ZN21QGeoAreaMonitorSource12createSourceERK7QStringP7QObject(
    const QString *sourceName,
    QObject *parent) {
  return QGeoAreaMonitorSource::createSource(*sourceName, parent);
}

//  QStringList QGeoAreaMonitorSource::availableSources()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN21QGeoAreaMonitorSource16availableSourcesEv() {
  return new QList<QString>(QGeoAreaMonitorSource::availableSources());
}

//  void QGeoAreaMonitorSource::setPositionInfoSource(QGeoPositionInfoSource
//      *source)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGeoAreaMonitorSource21setPositionInfoSourceEP22QGeoPositionInfoSource(
    QGeoAreaMonitorSource *self,
    QGeoPositionInfoSource *source) {
  self->setPositionInfoSource(source);
  if (source)
    new CuteInPlaceOfRemoval(source, [monitor = QPointer(self), source] {
      if (!monitor || monitor->positionInfoSource() != source)
        return false;
      monitor->setPositionInfoSource(nullptr);
      return true;
    });
}

//  QGeoPositionInfoSource *QGeoAreaMonitorSource::positionInfoSource() const
extern "C" Q_DECL_EXPORT
QGeoPositionInfoSource *ritual_ZNK21QGeoAreaMonitorSource18positionInfoSourceEv(
    const QGeoAreaMonitorSource *self) {
  return self->positionInfoSource();
}

//  QString QGeoAreaMonitorSource::sourceName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QGeoAreaMonitorSource10sourceNameEv(
    const QGeoAreaMonitorSource *self) {
  return new QString(self->sourceName());
}

//  Error QGeoAreaMonitorSource::error() const
extern "C" Q_DECL_EXPORT
QGeoAreaMonitorSource::Error ritual_ZNK21QGeoAreaMonitorSource5errorEv(
    const QGeoAreaMonitorSource *self) {
  return self->error();
}

//  AreaMonitorFeatures QGeoAreaMonitorSource::supportedAreaMonitorFeatures()
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QGeoAreaMonitorSource28supportedAreaMonitorFeaturesEv(
    const QGeoAreaMonitorSource *self) {
  return static_cast<int>(self->supportedAreaMonitorFeatures().toInt());
}

//  bool QGeoAreaMonitorSource::startMonitoring(const QGeoAreaMonitorInfo
//      &monitor)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QGeoAreaMonitorSource15startMonitoringERK19QGeoAreaMonitorInfo(
    QGeoAreaMonitorSource *self,
    const QGeoAreaMonitorInfo *monitor) {
  return self->startMonitoring(*monitor);
}

//  bool QGeoAreaMonitorSource::stopMonitoring(const QGeoAreaMonitorInfo
//      &monitor)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QGeoAreaMonitorSource14stopMonitoringERK19QGeoAreaMonitorInfo(
    QGeoAreaMonitorSource *self,
    const QGeoAreaMonitorInfo *monitor) {
  return self->stopMonitoring(*monitor);
}

//  bool QGeoAreaMonitorSource::requestUpdate(const QGeoAreaMonitorInfo
//      &monitor, const char *signal)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QGeoAreaMonitorSource13requestUpdateERK19QGeoAreaMonitorInfoPKc(
    QGeoAreaMonitorSource *self,
    const QGeoAreaMonitorInfo *monitor,
    const char *signal) {
  return self->requestUpdate(*monitor, signal);
}

//  QList<QGeoAreaMonitorInfo> QGeoAreaMonitorSource::activeMonitors() const
extern "C" Q_DECL_EXPORT
QList<QGeoAreaMonitorInfo> *ritual_ZNK21QGeoAreaMonitorSource14activeMonitorsEv(
    const QGeoAreaMonitorSource *self) {
  return new QList<QGeoAreaMonitorInfo>(self->activeMonitors());
}

//  QList<QGeoAreaMonitorInfo> QGeoAreaMonitorSource::activeMonitors(const
//      QGeoShape &lookupArea) const
extern "C" Q_DECL_EXPORT
QList<QGeoAreaMonitorInfo> *ritual_ZNK21QGeoAreaMonitorSource14activeMonitorsERK9QGeoShape(
    const QGeoAreaMonitorSource *self,
    const QGeoShape *lookupArea) {
  return new QList<QGeoAreaMonitorInfo>(self->activeMonitors(*lookupArea));
}

//  bool QGeoAreaMonitorSource::setBackendProperty(const QString &name, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QGeoAreaMonitorSource18setBackendPropertyERK7QStringRK8QVariant(
    QGeoAreaMonitorSource *self,
    const QString *name,
    const QVariant *value) {
  return self->setBackendProperty(*name, *value);
}

//  QVariant QGeoAreaMonitorSource::backendProperty(const QString &name)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK21QGeoAreaMonitorSource15backendPropertyERK7QString(
    const QGeoAreaMonitorSource *self,
    const QString *name) {
  return new QVariant(self->backendProperty(*name));
}

//  void QGeoAreaMonitorSource::areaEntered(const QGeoAreaMonitorInfo
//      &monitor, const QGeoPositionInfo &update)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGeoAreaMonitorSource11areaEnteredERK19QGeoAreaMonitorInfoRK16QGeoPositionInfo(
    QGeoAreaMonitorSource *self,
    const QGeoAreaMonitorInfo *monitor,
    const QGeoPositionInfo *update) {
  self->areaEntered(*monitor, *update);
}

//  void QGeoAreaMonitorSource::areaExited(const QGeoAreaMonitorInfo
//      &monitor, const QGeoPositionInfo &update)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGeoAreaMonitorSource10areaExitedERK19QGeoAreaMonitorInfoRK16QGeoPositionInfo(
    QGeoAreaMonitorSource *self,
    const QGeoAreaMonitorInfo *monitor,
    const QGeoPositionInfo *update) {
  self->areaExited(*monitor, *update);
}

//  void QGeoAreaMonitorSource::monitorExpired(const QGeoAreaMonitorInfo
//      &monitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGeoAreaMonitorSource14monitorExpiredERK19QGeoAreaMonitorInfo(
    QGeoAreaMonitorSource *self,
    const QGeoAreaMonitorInfo *monitor) {
  self->monitorExpired(*monitor);
}

//  void QGeoAreaMonitorSource::errorOccurred(QGeoAreaMonitorSource::Error
//      error)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGeoAreaMonitorSource13errorOccurredENS_5ErrorE(
    QGeoAreaMonitorSource *self,
    QGeoAreaMonitorSource::Error error) {
  self->errorOccurred(error);
}

//  a Python function taken by a CuteQGeoAreaMonitorSource, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoAreaMonitorSource(
    QGeoAreaMonitorSource *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoAreaMonitorSource *>(self)->take(key, call);
}

//  the method list moc wrote for QGeoAreaMonitorSource, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoAreaMonitorSource() {
  return &QGeoAreaMonitorSource::staticMetaObject;
}

//  void QGeoAreaMonitorSource::setPositionInfoSource(QGeoPositionInfoSource
//      *source)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QGeoAreaMonitorSource21setPositionInfoSourceEP22QGeoPositionInfoSource(
    QGeoAreaMonitorSource *self,
    QGeoPositionInfoSource *source) {
  self->QGeoAreaMonitorSource::setPositionInfoSource(source);
}

//  QGeoPositionInfoSource *QGeoAreaMonitorSource::positionInfoSource() const
extern "C" Q_DECL_EXPORT
QGeoPositionInfoSource *ritual_own_ZNK21QGeoAreaMonitorSource18positionInfoSourceEv(
    const QGeoAreaMonitorSource *self) {
  return self->QGeoAreaMonitorSource::positionInfoSource();
}

//  bool QGeoAreaMonitorSource::setBackendProperty(const QString &name, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN21QGeoAreaMonitorSource18setBackendPropertyERK7QStringRK8QVariant(
    QGeoAreaMonitorSource *self,
    const QString *name,
    const QVariant *value) {
  return self->QGeoAreaMonitorSource::setBackendProperty(*name, *value);
}

//  QVariant QGeoAreaMonitorSource::backendProperty(const QString &name)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK21QGeoAreaMonitorSource15backendPropertyERK7QString(
    const QGeoAreaMonitorSource *self,
    const QString *name) {
  return new QVariant(self->QGeoAreaMonitorSource::backendProperty(*name));
}
