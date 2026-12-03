//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlsensor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtSensorsQuick/6.12.0/QtSensorsQuick/private/qsensorsquickglobal_p.h>
#include <QtSensorsQuick/QtSensorsQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QBindable>

//  A QmlSensor that Python can take functions over in. Every QmlSensor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQmlSensorCall0)(const void *, int *);
typedef void (*CuteQmlSensorCall1)(const void *, int *);
typedef void * (*CuteQmlSensorCall2)(const void *, int *);
typedef void (*CuteQmlSensorCall3)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQmlSensorCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQmlSensorCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlSensorCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlSensorCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlSensorCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlSensorCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlSensorCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQmlSensor : public QmlSensor {
public:
  using QmlSensor::QmlSensor;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK9QmlSensor6sensorEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QmlSensor13createReadingEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QSensor *QmlSensor::sensor() const
  QSensor *sensor() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQmlSensorCall0 call = reinterpret_cast<CuteQmlSensorCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSensor *>(given);
    }
    return {};
  }

  //  void QmlSensor::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQmlSensorCall1 call = reinterpret_cast<CuteQmlSensorCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QmlSensor::componentComplete();
  }

  //  QmlSensorReading *QmlSensor::createReading() const
  QmlSensorReading *createReading() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQmlSensorCall2 call = reinterpret_cast<CuteQmlSensorCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QmlSensorReading *>(given);
    }
    return {};
  }

  //  void QmlSensor::classBegin()
  void classBegin() override {
    if (taken[3]) {
      int handled = 0;
      CuteQmlSensorCall3 call = reinterpret_cast<CuteQmlSensorCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QmlSensor::classBegin();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQmlSensorCall4 call = reinterpret_cast<CuteQmlSensorCall4>(taken[4]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQmlSensorCall5 call = reinterpret_cast<CuteQmlSensorCall5>(taken[5]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQmlSensorCall6 call = reinterpret_cast<CuteQmlSensorCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQmlSensorCall7 call = reinterpret_cast<CuteQmlSensorCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQmlSensorCall8 call = reinterpret_cast<CuteQmlSensorCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQmlSensorCall9 call = reinterpret_cast<CuteQmlSensorCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQmlSensorCall10 call = reinterpret_cast<CuteQmlSensorCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QmlSensor::metaObject();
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
    return QmlSensor::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QmlSensor::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QmlSensor10metaObjectEv(
    const QmlSensor *self) {
  return self->metaObject();
}

//  void *QmlSensor::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QmlSensor11qt_metacastEPKc(QmlSensor *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QmlSensor::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QmlSensor11qt_metacallEN11QMetaObject4CallEiPPv(
    QmlSensor *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QmlSensor::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QmlSensor2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QmlSensor::tr(s, c, n));
}

//  QmlSensorPrivate *QmlSensor::d_func()
extern "C" Q_DECL_EXPORT
QmlSensorPrivate *ritual_ZN9QmlSensor6d_funcEv(QmlSensor *self) {
  return self->d_func();
}

//  const QmlSensorPrivate *QmlSensor::d_func() const
extern "C" Q_DECL_EXPORT
const QmlSensorPrivate *ritual_ZNK9QmlSensor6d_funcEv(
    const QmlSensor *self) {
  return self->d_func();
}

//  void QmlSensor::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor24qt_qmlMarker_uncreatableEv(QmlSensor *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QmlSensor::QmlSensor(QObject *parent)
extern "C" Q_DECL_EXPORT
QmlSensor *ritual_ZN9QmlSensorC1EP7QObject(QObject *parent) {
  return new CuteQmlSensor(parent);
}

//  QmlSensor::~QmlSensor()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensorD1Ev(QmlSensor *self) {
  delete self;
}

//  QByteArray QmlSensor::identifier() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK9QmlSensor10identifierEv(const QmlSensor *self) {
  return new QByteArray(self->identifier());
}

//  void QmlSensor::setIdentifier(const QByteArray &identifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor13setIdentifierERK10QByteArray(
    QmlSensor *self,
    const QByteArray *identifier) {
  self->setIdentifier(*identifier);
}

//  QByteArray QmlSensor::type() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK9QmlSensor4typeEv(const QmlSensor *self) {
  return new QByteArray(self->type());
}

//  bool QmlSensor::isConnectedToBackend() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QmlSensor20isConnectedToBackendEv(const QmlSensor *self) {
  return self->isConnectedToBackend();
}

//  bool QmlSensor::isBusy() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QmlSensor6isBusyEv(const QmlSensor *self) {
  return self->isBusy();
}

//  void QmlSensor::setActive(bool active)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor9setActiveEb(QmlSensor *self, bool active) {
  self->setActive(active);
}

//  bool QmlSensor::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QmlSensor8isActiveEv(const QmlSensor *self) {
  return self->isActive();
}

//  bool QmlSensor::isAlwaysOn() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QmlSensor10isAlwaysOnEv(const QmlSensor *self) {
  return self->isAlwaysOn();
}

//  void QmlSensor::setAlwaysOn(bool alwaysOn)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor11setAlwaysOnEb(QmlSensor *self, bool alwaysOn) {
  self->setAlwaysOn(alwaysOn);
}

//  bool QmlSensor::skipDuplicates() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QmlSensor14skipDuplicatesEv(const QmlSensor *self) {
  return self->skipDuplicates();
}

//  void QmlSensor::setSkipDuplicates(bool skipDuplicates)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor17setSkipDuplicatesEb(
    QmlSensor *self,
    bool skipDuplicates) {
  self->setSkipDuplicates(skipDuplicates);
}

//  QQmlListProperty<QmlSensorRange> QmlSensor::availableDataRates() const
extern "C" Q_DECL_EXPORT
QQmlListProperty<QmlSensorRange> *ritual_ZNK9QmlSensor18availableDataRatesEv(
    const QmlSensor *self) {
  return new QQmlListProperty<QmlSensorRange>(self->availableDataRates());
}

//  int QmlSensor::dataRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QmlSensor8dataRateEv(const QmlSensor *self) {
  return self->dataRate();
}

//  void QmlSensor::setDataRate(int rate)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor11setDataRateEi(QmlSensor *self, int rate) {
  self->setDataRate(rate);
}

//  QQmlListProperty<QmlSensorOutputRange> QmlSensor::outputRanges() const
extern "C" Q_DECL_EXPORT
QQmlListProperty<QmlSensorOutputRange> *ritual_ZNK9QmlSensor12outputRangesEv(
    const QmlSensor *self) {
  return new QQmlListProperty<QmlSensorOutputRange>(self->outputRanges());
}

//  int QmlSensor::outputRange() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QmlSensor11outputRangeEv(const QmlSensor *self) {
  return self->outputRange();
}

//  void QmlSensor::setOutputRange(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor14setOutputRangeEi(QmlSensor *self, int index) {
  self->setOutputRange(index);
}

//  QString QmlSensor::description() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QmlSensor11descriptionEv(const QmlSensor *self) {
  return new QString(self->description());
}

//  int QmlSensor::error() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QmlSensor5errorEv(const QmlSensor *self) {
  return self->error();
}

//  QmlSensorReading *QmlSensor::reading() const
extern "C" Q_DECL_EXPORT
QmlSensorReading *ritual_ZNK9QmlSensor7readingEv(const QmlSensor *self) {
  return self->reading();
}

//  QBindable<QmlSensorReading *> QmlSensor::bindableReading() const
extern "C" Q_DECL_EXPORT
QBindable<QmlSensorReading *> *ritual_ZNK9QmlSensor15bindableReadingEv(
    const QmlSensor *self) {
  return new QBindable<QmlSensorReading *>(self->bindableReading());
}

//  bool QmlSensor::isFeatureSupported(Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QmlSensor18isFeatureSupportedENS_7FeatureE(
    const QmlSensor *self,
    QmlSensor::Feature feature) {
  return self->isFeatureSupported(feature);
}

//  AxesOrientationMode QmlSensor::axesOrientationMode() const
extern "C" Q_DECL_EXPORT
QmlSensor::AxesOrientationMode ritual_ZNK9QmlSensor19axesOrientationModeEv(
    const QmlSensor *self) {
  return self->axesOrientationMode();
}

//  void QmlSensor::setAxesOrientationMode(AxesOrientationMode
//      axesOrientationMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor22setAxesOrientationModeENS_19AxesOrientationModeE(
    QmlSensor *self,
    QmlSensor::AxesOrientationMode axesOrientationMode) {
  self->setAxesOrientationMode(axesOrientationMode);
}

//  int QmlSensor::currentOrientation() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QmlSensor18currentOrientationEv(const QmlSensor *self) {
  return self->currentOrientation();
}

//  int QmlSensor::userOrientation() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QmlSensor15userOrientationEv(const QmlSensor *self) {
  return self->userOrientation();
}

//  void QmlSensor::setUserOrientation(int userOrientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor18setUserOrientationEi(
    QmlSensor *self,
    int userOrientation) {
  self->setUserOrientation(userOrientation);
}

//  int QmlSensor::maxBufferSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QmlSensor13maxBufferSizeEv(const QmlSensor *self) {
  return self->maxBufferSize();
}

//  int QmlSensor::efficientBufferSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QmlSensor19efficientBufferSizeEv(const QmlSensor *self) {
  return self->efficientBufferSize();
}

//  int QmlSensor::bufferSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QmlSensor10bufferSizeEv(const QmlSensor *self) {
  return self->bufferSize();
}

//  void QmlSensor::setBufferSize(int bufferSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor13setBufferSizeEi(QmlSensor *self, int bufferSize) {
  self->setBufferSize(bufferSize);
}

//  QSensor *QmlSensor::sensor() const
extern "C" Q_DECL_EXPORT
QSensor *ritual_ZNK9QmlSensor6sensorEv(const QmlSensor *self) {
  return self->sensor();
}

//  void QmlSensor::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor17componentCompleteEv(QmlSensor *self) {
  self->componentComplete();
}

//  bool QmlSensor::start()
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QmlSensor5startEv(QmlSensor *self) {
  return self->start();
}

//  void QmlSensor::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor4stopEv(QmlSensor *self) {
  self->stop();
}

//  void QmlSensor::identifierChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor17identifierChangedEv(QmlSensor *self) {
  self->identifierChanged();
}

//  void QmlSensor::connectedToBackendChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor25connectedToBackendChangedEv(QmlSensor *self) {
  self->connectedToBackendChanged();
}

//  void QmlSensor::availableDataRatesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor25availableDataRatesChangedEv(QmlSensor *self) {
  self->availableDataRatesChanged();
}

//  void QmlSensor::dataRateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor15dataRateChangedEv(QmlSensor *self) {
  self->dataRateChanged();
}

//  void QmlSensor::readingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor14readingChangedEv(QmlSensor *self) {
  self->readingChanged();
}

//  void QmlSensor::activeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor13activeChangedEv(QmlSensor *self) {
  self->activeChanged();
}

//  void QmlSensor::outputRangesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor19outputRangesChangedEv(QmlSensor *self) {
  self->outputRangesChanged();
}

//  void QmlSensor::outputRangeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor18outputRangeChangedEv(QmlSensor *self) {
  self->outputRangeChanged();
}

//  void QmlSensor::descriptionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor18descriptionChangedEv(QmlSensor *self) {
  self->descriptionChanged();
}

//  void QmlSensor::errorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor12errorChangedEv(QmlSensor *self) {
  self->errorChanged();
}

//  void QmlSensor::alwaysOnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor15alwaysOnChangedEv(QmlSensor *self) {
  self->alwaysOnChanged();
}

//  void QmlSensor::busyChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor11busyChangedEv(QmlSensor *self) {
  self->busyChanged();
}

//  void QmlSensor::skipDuplicatesChanged(bool skipDuplicates)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor21skipDuplicatesChangedEb(
    QmlSensor *self,
    bool skipDuplicates) {
  self->skipDuplicatesChanged(skipDuplicates);
}

//  void QmlSensor::axesOrientationModeChanged(AxesOrientationMode
//      axesOrientationMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor26axesOrientationModeChangedENS_19AxesOrientationModeE(
    QmlSensor *self,
    QmlSensor::AxesOrientationMode axesOrientationMode) {
  self->axesOrientationModeChanged(axesOrientationMode);
}

//  void QmlSensor::currentOrientationChanged(int currentOrientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor25currentOrientationChangedEi(
    QmlSensor *self,
    int currentOrientation) {
  self->currentOrientationChanged(currentOrientation);
}

//  void QmlSensor::userOrientationChanged(int userOrientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor22userOrientationChangedEi(
    QmlSensor *self,
    int userOrientation) {
  self->userOrientationChanged(userOrientation);
}

//  void QmlSensor::maxBufferSizeChanged(int maxBufferSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor20maxBufferSizeChangedEi(
    QmlSensor *self,
    int maxBufferSize) {
  self->maxBufferSizeChanged(maxBufferSize);
}

//  void QmlSensor::efficientBufferSizeChanged(int efficientBufferSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor26efficientBufferSizeChangedEi(
    QmlSensor *self,
    int efficientBufferSize) {
  self->efficientBufferSizeChanged(efficientBufferSize);
}

//  void QmlSensor::bufferSizeChanged(int bufferSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor17bufferSizeChangedEi(
    QmlSensor *self,
    int bufferSize) {
  self->bufferSizeChanged(bufferSize);
}

//  QmlSensorReading *QmlSensor::createReading() const
extern "C" Q_DECL_EXPORT
QmlSensorReading *ritual_ZNK9QmlSensor13createReadingEv(
    const QmlSensor *self) {
  return self->createReading();
}

//  void QmlSensor::updateReading()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor13updateReadingEv(QmlSensor *self) {
  self->updateReading();
}

//  void QmlSensor::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QmlSensor10classBeginEv(QmlSensor *self) {
  self->classBegin();
}

//  size_t QmlSensor::_qt_property_m_reading_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN9QmlSensor29_qt_property_m_reading_offsetEv() {
  return QmlSensor::_qt_property_m_reading_offset();
}

//  QmlSensor as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QmlSensor_QQmlParserStatus(QmlSensor *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQmlSensor, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QmlSensor(QmlSensor *self, const char *key, void *call) {
  return static_cast<CuteQmlSensor *>(self)->take(key, call);
}

//  the method list moc wrote for QmlSensor, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QmlSensor() {
  return &QmlSensor::staticMetaObject;
}

//  void QmlSensor::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QmlSensor17componentCompleteEv(QmlSensor *self) {
  self->QmlSensor::componentComplete();
}

//  void QmlSensor::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QmlSensor10classBeginEv(QmlSensor *self) {
  self->QmlSensor::classBegin();
}

//  a QQmlListProperty<QmlSensorRange> a ritual of QmlSensor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QmlSensor__QQmlListProperty_QmlSensorRange(
    QQmlListProperty<QmlSensorRange> *self) {
  delete self;
}

//  a QQmlListProperty<QmlSensorOutputRange> a ritual of QmlSensor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QmlSensor__QQmlListProperty_QmlSensorOutputRange(
    QQmlListProperty<QmlSensorOutputRange> *self) {
  delete self;
}

//  a QBindable<QmlSensorReading *> a ritual of QmlSensor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QmlSensor__QBindable_QmlSensorReading(
    QBindable<QmlSensorReading *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QmlSensor::m_componentComplete
extern "C" Q_DECL_EXPORT
bool ritual_get_9QmlSensor19m_componentComplete(QmlSensor *self) {
  return self->m_componentComplete;
}

//  writes the data member bool QmlSensor::m_componentComplete
extern "C" Q_DECL_EXPORT
void ritual_set_9QmlSensor19m_componentComplete(
    QmlSensor *self,
    bool value) {
  self->m_componentComplete = value;
}

//  reads the data member bool QmlSensor::m_activateOnComplete
extern "C" Q_DECL_EXPORT
bool ritual_get_9QmlSensor20m_activateOnComplete(QmlSensor *self) {
  return self->m_activateOnComplete;
}

//  writes the data member bool QmlSensor::m_activateOnComplete
extern "C" Q_DECL_EXPORT
void ritual_set_9QmlSensor20m_activateOnComplete(
    QmlSensor *self,
    bool value) {
  self->m_activateOnComplete = value;
}
