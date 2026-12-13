//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qsensor.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_sensor_rates_size and ritual_cute_sensor_rate_at, written by
//  hand on 2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qsensor.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QSensor that Python can take functions over in. Every QSensor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSensorCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSensorCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSensorCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSensorCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSensorCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSensorCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSensorCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSensor : public QSensor {
public:
  using QSensor::QSensor;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSensorCall0 cuteCall = reinterpret_cast<CuteQSensorCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSensorCall1 cuteCall = reinterpret_cast<CuteQSensorCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSensorCall2 cuteCall = reinterpret_cast<CuteQSensorCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSensorCall3 cuteCall = reinterpret_cast<CuteQSensorCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSensorCall4 cuteCall = reinterpret_cast<CuteQSensorCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSensorCall5 cuteCall = reinterpret_cast<CuteQSensorCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSensorCall6 cuteCall = reinterpret_cast<CuteQSensorCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QSensor::metaObject();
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
    return QSensor::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSensor::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK7QSensor10metaObjectEv(const QSensor *self) {
  return self->metaObject();
}

//  void *QSensor::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN7QSensor11qt_metacastEPKc(QSensor *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSensor::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QSensor11qt_metacallEN11QMetaObject4CallEiPPv(
    QSensor *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSensor::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QSensor2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QSensor::tr(s, c, n));
}

//  QSensor::QSensor(const QByteArray &type, QObject *parent)
extern "C" Q_DECL_EXPORT
QSensor *ritual_ZN7QSensorC1ERK10QByteArrayP7QObject(
    const QByteArray *type,
    QObject *parent) {
  return new CuteQSensor(*type, parent);
}

//  QSensor::~QSensor()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensorD1Ev(QSensor *self) {
  delete self;
}

//  QByteArray QSensor::identifier() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK7QSensor10identifierEv(const QSensor *self) {
  return new QByteArray(self->identifier());
}

//  void QSensor::setIdentifier(const QByteArray &identifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor13setIdentifierERK10QByteArray(
    QSensor *self,
    const QByteArray *identifier) {
  self->setIdentifier(*identifier);
}

//  QByteArray QSensor::type() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK7QSensor4typeEv(const QSensor *self) {
  return new QByteArray(self->type());
}

//  bool QSensor::connectToBackend()
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QSensor16connectToBackendEv(QSensor *self) {
  return self->connectToBackend();
}

//  bool QSensor::isConnectedToBackend() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QSensor20isConnectedToBackendEv(const QSensor *self) {
  return self->isConnectedToBackend();
}

//  bool QSensor::isBusy() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QSensor6isBusyEv(const QSensor *self) {
  return self->isBusy();
}

//  void QSensor::setActive(bool active)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor9setActiveEb(QSensor *self, bool active) {
  self->setActive(active);
}

//  bool QSensor::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QSensor8isActiveEv(const QSensor *self) {
  return self->isActive();
}

//  bool QSensor::isAlwaysOn() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QSensor10isAlwaysOnEv(const QSensor *self) {
  return self->isAlwaysOn();
}

//  void QSensor::setAlwaysOn(bool alwaysOn)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor11setAlwaysOnEb(QSensor *self, bool alwaysOn) {
  self->setAlwaysOn(alwaysOn);
}

//  bool QSensor::skipDuplicates() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QSensor14skipDuplicatesEv(const QSensor *self) {
  return self->skipDuplicates();
}

//  void QSensor::setSkipDuplicates(bool skipDuplicates)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor17setSkipDuplicatesEb(
    QSensor *self,
    bool skipDuplicates) {
  self->setSkipDuplicates(skipDuplicates);
}

//  qrangelist QSensor::availableDataRates() const
extern "C" Q_DECL_EXPORT
qrangelist *ritual_ZNK7QSensor18availableDataRatesEv(const QSensor *self) {
  return new qrangelist(self->availableDataRates());
}

//  int QSensor::dataRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSensor8dataRateEv(const QSensor *self) {
  return self->dataRate();
}

//  void QSensor::setDataRate(int rate)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor11setDataRateEi(QSensor *self, int rate) {
  self->setDataRate(rate);
}

//  qoutputrangelist QSensor::outputRanges() const
extern "C" Q_DECL_EXPORT
QList<qoutputrange> *ritual_ZNK7QSensor12outputRangesEv(
    const QSensor *self) {
  return new QList<qoutputrange>(self->outputRanges());
}

//  int QSensor::outputRange() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSensor11outputRangeEv(const QSensor *self) {
  return self->outputRange();
}

//  void QSensor::setOutputRange(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor14setOutputRangeEi(QSensor *self, int index) {
  self->setOutputRange(index);
}

//  QString QSensor::description() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QSensor11descriptionEv(const QSensor *self) {
  return new QString(self->description());
}

//  int QSensor::error() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSensor5errorEv(const QSensor *self) {
  return self->error();
}

//  void QSensor::addFilter(QSensorFilter *filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor9addFilterEP13QSensorFilter(
    QSensor *self,
    QSensorFilter *filter) {
  self->addFilter(filter);
}

//  void QSensor::removeFilter(QSensorFilter *filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor12removeFilterEP13QSensorFilter(
    QSensor *self,
    QSensorFilter *filter) {
  self->removeFilter(filter);
}

//  QList<QSensorFilter *> QSensor::filters() const
extern "C" Q_DECL_EXPORT
QList<QSensorFilter *> *ritual_ZNK7QSensor7filtersEv(const QSensor *self) {
  return new QList<QSensorFilter *>(self->filters());
}

//  QSensorReading *QSensor::reading() const
extern "C" Q_DECL_EXPORT
QSensorReading *ritual_ZNK7QSensor7readingEv(const QSensor *self) {
  return self->reading();
}

//  QList<QByteArray> QSensor::sensorTypes()
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZN7QSensor11sensorTypesEv() {
  return new QList<QByteArray>(QSensor::sensorTypes());
}

//  QList<QByteArray> QSensor::sensorsForType(const QByteArray &type)
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZN7QSensor14sensorsForTypeERK10QByteArray(
    const QByteArray *type) {
  return new QList<QByteArray>(QSensor::sensorsForType(*type));
}

//  QByteArray QSensor::defaultSensorForType(const QByteArray &type)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN7QSensor20defaultSensorForTypeERK10QByteArray(
    const QByteArray *type) {
  return new QByteArray(QSensor::defaultSensorForType(*type));
}

//  bool QSensor::isFeatureSupported(Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QSensor18isFeatureSupportedENS_7FeatureE(
    const QSensor *self,
    QSensor::Feature feature) {
  return self->isFeatureSupported(feature);
}

//  AxesOrientationMode QSensor::axesOrientationMode() const
extern "C" Q_DECL_EXPORT
QSensor::AxesOrientationMode ritual_ZNK7QSensor19axesOrientationModeEv(
    const QSensor *self) {
  return self->axesOrientationMode();
}

//  void QSensor::setAxesOrientationMode(AxesOrientationMode
//      axesOrientationMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor22setAxesOrientationModeENS_19AxesOrientationModeE(
    QSensor *self,
    QSensor::AxesOrientationMode axesOrientationMode) {
  self->setAxesOrientationMode(axesOrientationMode);
}

//  int QSensor::currentOrientation() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSensor18currentOrientationEv(const QSensor *self) {
  return self->currentOrientation();
}

//  void QSensor::setCurrentOrientation(int currentOrientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor21setCurrentOrientationEi(
    QSensor *self,
    int currentOrientation) {
  self->setCurrentOrientation(currentOrientation);
}

//  int QSensor::userOrientation() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSensor15userOrientationEv(const QSensor *self) {
  return self->userOrientation();
}

//  void QSensor::setUserOrientation(int userOrientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor18setUserOrientationEi(
    QSensor *self,
    int userOrientation) {
  self->setUserOrientation(userOrientation);
}

//  int QSensor::maxBufferSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSensor13maxBufferSizeEv(const QSensor *self) {
  return self->maxBufferSize();
}

//  void QSensor::setMaxBufferSize(int maxBufferSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor16setMaxBufferSizeEi(
    QSensor *self,
    int maxBufferSize) {
  self->setMaxBufferSize(maxBufferSize);
}

//  int QSensor::efficientBufferSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSensor19efficientBufferSizeEv(const QSensor *self) {
  return self->efficientBufferSize();
}

//  void QSensor::setEfficientBufferSize(int efficientBufferSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor22setEfficientBufferSizeEi(
    QSensor *self,
    int efficientBufferSize) {
  self->setEfficientBufferSize(efficientBufferSize);
}

//  int QSensor::bufferSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QSensor10bufferSizeEv(const QSensor *self) {
  return self->bufferSize();
}

//  void QSensor::setBufferSize(int bufferSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor13setBufferSizeEi(QSensor *self, int bufferSize) {
  self->setBufferSize(bufferSize);
}

//  bool QSensor::start()
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QSensor5startEv(QSensor *self) {
  return self->start();
}

//  void QSensor::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor4stopEv(QSensor *self) {
  self->stop();
}

//  void QSensor::busyChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor11busyChangedEv(QSensor *self) {
  self->busyChanged();
}

//  void QSensor::activeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor13activeChangedEv(QSensor *self) {
  self->activeChanged();
}

//  void QSensor::readingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor14readingChangedEv(QSensor *self) {
  self->readingChanged();
}

//  void QSensor::sensorError(int error)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor11sensorErrorEi(QSensor *self, int error) {
  self->sensorError(error);
}

//  void QSensor::availableSensorsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor23availableSensorsChangedEv(QSensor *self) {
  self->availableSensorsChanged();
}

//  void QSensor::alwaysOnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor15alwaysOnChangedEv(QSensor *self) {
  self->alwaysOnChanged();
}

//  void QSensor::dataRateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor15dataRateChangedEv(QSensor *self) {
  self->dataRateChanged();
}

//  void QSensor::skipDuplicatesChanged(bool skipDuplicates)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor21skipDuplicatesChangedEb(
    QSensor *self,
    bool skipDuplicates) {
  self->skipDuplicatesChanged(skipDuplicates);
}

//  void QSensor::axesOrientationModeChanged(AxesOrientationMode
//      axesOrientationMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor26axesOrientationModeChangedENS_19AxesOrientationModeE(
    QSensor *self,
    QSensor::AxesOrientationMode axesOrientationMode) {
  self->axesOrientationModeChanged(axesOrientationMode);
}

//  void QSensor::currentOrientationChanged(int currentOrientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor25currentOrientationChangedEi(
    QSensor *self,
    int currentOrientation) {
  self->currentOrientationChanged(currentOrientation);
}

//  void QSensor::userOrientationChanged(int userOrientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor22userOrientationChangedEi(
    QSensor *self,
    int userOrientation) {
  self->userOrientationChanged(userOrientation);
}

//  void QSensor::maxBufferSizeChanged(int maxBufferSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor20maxBufferSizeChangedEi(
    QSensor *self,
    int maxBufferSize) {
  self->maxBufferSizeChanged(maxBufferSize);
}

//  void QSensor::efficientBufferSizeChanged(int efficientBufferSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor26efficientBufferSizeChangedEi(
    QSensor *self,
    int efficientBufferSize) {
  self->efficientBufferSizeChanged(efficientBufferSize);
}

//  void QSensor::bufferSizeChanged(int bufferSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor17bufferSizeChangedEi(QSensor *self, int bufferSize) {
  self->bufferSizeChanged(bufferSize);
}

//  void QSensor::identifierChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSensor17identifierChangedEv(QSensor *self) {
  self->identifierChanged();
}

//  QSensorBackend *QSensor::backend() const
extern "C" Q_DECL_EXPORT
QSensorBackend *ritual_ZNK7QSensor7backendEv(const QSensor *self) {
  return self->backend();
}

//  a Python function taken by a CuteQSensor, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSensor(QSensor *self, const char *key, void *call) {
  return static_cast<CuteQSensor *>(self)->take(key, call);
}

//  the method list moc wrote for QSensor, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSensor() {
  return &QSensor::staticMetaObject;
}

//  a qrangelist a ritual of QSensor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSensor__qrangelist(qrangelist *self) {
  delete self;
}

//  Written by hand on 2026-12-12, for QSensor.availableDataRates: the
//  number of ranges in the qrangelist 'availableDataRates' gave. Python
//  reads the list range by range, as no cute QList holds a QPair, and
//  removes it with ritual_drop_QSensor__qrangelist.
extern "C" Q_DECL_EXPORT
long long ritual_cute_sensor_rates_size(const qrangelist *list) {
  return list->size();
}

//  Written by hand on 2026-12-12, for QSensor.availableDataRates: the range
//  at 'index' of the qrangelist 'availableDataRates' gave, its first rate
//  written at 'bounds' and its second after it, two of C's int, as Qt's
//  qrange, a QPair<int, int>, holds them.
extern "C" Q_DECL_EXPORT
void ritual_cute_sensor_rate_at(
    const qrangelist *list,
    long long index,
    int *bounds) {
  const qrange &range = list->at(index);
  bounds[0] = range.first;
  bounds[1] = range.second;
}
