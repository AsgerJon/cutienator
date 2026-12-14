//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qsensorbackend.h, Qt 6.12.0. Edited by hand on 2026-11-25:
//  added by hand, instances of templates of the class: 5. Kept as it is when
//  the generator runs again. Edited by hand on 2026-12-14: 11 more
//  instances of 'setReading<T>', one for each other reading class of Qt.
#include <QtSensors/qsensorbackend.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtSensors/qaccelerometer.h>
#include <QtSensors/qgyroscope.h>
#include <QtSensors/qmagnetometer.h>
#include <QtSensors/qlightsensor.h>
#include <QtSensors/qproximitysensor.h>
#include <QtSensors/qambientlightsensor.h>
#include <QtSensors/qambienttemperaturesensor.h>
#include <QtSensors/qcompass.h>
#include <QtSensors/qhumiditysensor.h>
#include <QtSensors/qirproximitysensor.h>
#include <QtSensors/qlidsensor.h>
#include <QtSensors/qorientationsensor.h>
#include <QtSensors/qpressuresensor.h>
#include <QtSensors/qrotationsensor.h>
#include <QtSensors/qtapsensor.h>
#include <QtSensors/qtiltsensor.h>

//  A QSensorBackend that Python can take functions over in. Every QSensorBackend
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSensorBackendCall0)(const void *, int *);
typedef void (*CuteQSensorBackendCall1)(const void *, int *);
typedef bool (*CuteQSensorBackendCall2)(const void *, int, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSensorBackendCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSensorBackendCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSensorBackendCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSensorBackendCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSensorBackendCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSensorBackendCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSensorBackendCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSensorBackend : public QSensorBackend {
public:
  using QSensorBackend::QSensorBackend;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QSensorBackend5startEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QSensorBackend4stopEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QSensorBackend18isFeatureSupportedEN7QSensor7FeatureE")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QSensorBackend::start()
  void start() override {
    if (taken[0]) {
      int handled = 0;
      CuteQSensorBackendCall0 call = reinterpret_cast<CuteQSensorBackendCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QSensorBackend::stop()
  void stop() override {
    if (taken[1]) {
      int handled = 0;
      CuteQSensorBackendCall1 call = reinterpret_cast<CuteQSensorBackendCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  bool QSensorBackend::isFeatureSupported(QSensor::Feature feature)
  //      const
  bool isFeatureSupported(QSensor::Feature feature) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSensorBackendCall2 call = reinterpret_cast<CuteQSensorBackendCall2>(taken[2]);
      bool given = call(this, static_cast<int>(feature), &handled);
      if (handled) return given;
    }
    return QSensorBackend::isFeatureSupported(feature);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQSensorBackendCall3 call = reinterpret_cast<CuteQSensorBackendCall3>(taken[3]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQSensorBackendCall4 call = reinterpret_cast<CuteQSensorBackendCall4>(taken[4]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQSensorBackendCall5 call = reinterpret_cast<CuteQSensorBackendCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQSensorBackendCall6 call = reinterpret_cast<CuteQSensorBackendCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQSensorBackendCall7 call = reinterpret_cast<CuteQSensorBackendCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQSensorBackendCall8 call = reinterpret_cast<CuteQSensorBackendCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQSensorBackendCall9 call = reinterpret_cast<CuteQSensorBackendCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : QSensorBackend::metaObject();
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
    return QSensorBackend::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSensorBackend::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QSensorBackend10metaObjectEv(
    const QSensorBackend *self) {
  return self->metaObject();
}

//  void *QSensorBackend::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QSensorBackend11qt_metacastEPKc(
    QSensorBackend *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSensorBackend::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QSensorBackend11qt_metacallEN11QMetaObject4CallEiPPv(
    QSensorBackend *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSensorBackend::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QSensorBackend2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSensorBackend::tr(s, c, n));
}

//  QSensorBackend::QSensorBackend(QSensor *sensor, QObject *parent)
extern "C" Q_DECL_EXPORT
QSensorBackend *ritual_ZN14QSensorBackendC1EP7QSensorP7QObject(
    QSensor *sensor,
    QObject *parent) {
  return new CuteQSensorBackend(sensor, parent);
}

//  QSensorBackend::~QSensorBackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorBackendD1Ev(QSensorBackend *self) {
  delete self;
}

//  void QSensorBackend::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorBackend5startEv(QSensorBackend *self) {
  self->start();
}

//  void QSensorBackend::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorBackend4stopEv(QSensorBackend *self) {
  self->stop();
}

//  bool QSensorBackend::isFeatureSupported(QSensor::Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QSensorBackend18isFeatureSupportedEN7QSensor7FeatureE(
    const QSensorBackend *self,
    QSensor::Feature feature) {
  return self->isFeatureSupported(feature);
}

//  void QSensorBackend::addDataRate(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorBackend11addDataRateEdd(
    QSensorBackend *self,
    qreal min,
    qreal max) {
  self->addDataRate(min, max);
}

//  void QSensorBackend::setDataRates(const QSensor *otherSensor)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorBackend12setDataRatesEPK7QSensor(
    QSensorBackend *self,
    const QSensor *otherSensor) {
  self->setDataRates(otherSensor);
}

//  void QSensorBackend::addOutputRange(qreal min, qreal max, qreal accuracy)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorBackend14addOutputRangeEddd(
    QSensorBackend *self,
    qreal min,
    qreal max,
    qreal accuracy) {
  self->addOutputRange(min, max, accuracy);
}

//  void QSensorBackend::setDescription(const QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorBackend14setDescriptionERK7QString(
    QSensorBackend *self,
    const QString *description) {
  self->setDescription(*description);
}

//  QSensorReading *QSensorBackend::reading() const
extern "C" Q_DECL_EXPORT
QSensorReading *ritual_ZNK14QSensorBackend7readingEv(
    const QSensorBackend *self) {
  return self->reading();
}

//  QSensor *QSensorBackend::sensor() const
extern "C" Q_DECL_EXPORT
QSensor *ritual_ZNK14QSensorBackend6sensorEv(const QSensorBackend *self) {
  return self->sensor();
}

//  void QSensorBackend::newReadingAvailable()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorBackend19newReadingAvailableEv(QSensorBackend *self) {
  self->newReadingAvailable();
}

//  void QSensorBackend::sensorStopped()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorBackend13sensorStoppedEv(QSensorBackend *self) {
  self->sensorStopped();
}

//  void QSensorBackend::sensorBusy(bool busy)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorBackend10sensorBusyEb(
    QSensorBackend *self,
    bool busy) {
  self->sensorBusy(busy);
}

//  void QSensorBackend::sensorError(int error)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSensorBackend11sensorErrorEi(
    QSensorBackend *self,
    int error) {
  self->sensorError(error);
}




//  a Python function taken by a CuteQSensorBackend, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSensorBackend(
    QSensorBackend *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSensorBackend *>(self)->take(key, call);
}

//  the method list moc wrote for QSensorBackend, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSensorBackend() {
  return &QSensorBackend::staticMetaObject;
}

//  bool QSensorBackend::isFeatureSupported(QSensor::Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QSensorBackend18isFeatureSupportedEN7QSensor7FeatureE(
    const QSensorBackend *self,
    QSensor::Feature feature) {
  return self->QSensorBackend::isFeatureSupported(feature);
}

//  QAccelerometerReading *QSensorBackend::setReading<QAccelerometerReading>(
//      QAccelerometerReading *readingClass)
extern "C" Q_DECL_EXPORT
QAccelerometerReading *ritual_ZN14QSensorBackend10setReadingI21QAccelerometerReadingEEPT_S3_(
    QSensorBackend *self,
    QAccelerometerReading *readingClass) {
  return self->setReading<QAccelerometerReading>(readingClass);
}

//  QGyroscopeReading *QSensorBackend::setReading<QGyroscopeReading>(
//      QGyroscopeReading *readingClass)
extern "C" Q_DECL_EXPORT
QGyroscopeReading *ritual_ZN14QSensorBackend10setReadingI17QGyroscopeReadingEEPT_S3_(
    QSensorBackend *self,
    QGyroscopeReading *readingClass) {
  return self->setReading<QGyroscopeReading>(readingClass);
}

//  QMagnetometerReading *QSensorBackend::setReading<QMagnetometerReading>(
//      QMagnetometerReading *readingClass)
extern "C" Q_DECL_EXPORT
QMagnetometerReading *ritual_ZN14QSensorBackend10setReadingI20QMagnetometerReadingEEPT_S3_(
    QSensorBackend *self,
    QMagnetometerReading *readingClass) {
  return self->setReading<QMagnetometerReading>(readingClass);
}

//  QLightReading *QSensorBackend::setReading<QLightReading>(
//      QLightReading *readingClass)
extern "C" Q_DECL_EXPORT
QLightReading *ritual_ZN14QSensorBackend10setReadingI13QLightReadingEEPT_S3_(
    QSensorBackend *self,
    QLightReading *readingClass) {
  return self->setReading<QLightReading>(readingClass);
}

//  QProximityReading *QSensorBackend::setReading<QProximityReading>(
//      QProximityReading *readingClass)
extern "C" Q_DECL_EXPORT
QProximityReading *ritual_ZN14QSensorBackend10setReadingI17QProximityReadingEEPT_S3_(
    QSensorBackend *self,
    QProximityReading *readingClass) {
  return self->setReading<QProximityReading>(readingClass);
}

//  QAmbientLightReading *QSensorBackend::setReading<QAmbientLightReading>(
//      QAmbientLightReading *readingClass)
extern "C" Q_DECL_EXPORT
QAmbientLightReading *ritual_ZN14QSensorBackend10setReadingI20QAmbientLightReadingEEPT_S3_(
    QSensorBackend *self,
    QAmbientLightReading *readingClass) {
  return self->setReading<QAmbientLightReading>(readingClass);
}

//  QAmbientTemperatureReading *QSensorBackend::setReading<QAmbientTemperatureReading>(
//      QAmbientTemperatureReading *readingClass)
extern "C" Q_DECL_EXPORT
QAmbientTemperatureReading *ritual_ZN14QSensorBackend10setReadingI26QAmbientTemperatureReadingEEPT_S3_(
    QSensorBackend *self,
    QAmbientTemperatureReading *readingClass) {
  return self->setReading<QAmbientTemperatureReading>(readingClass);
}

//  QCompassReading *QSensorBackend::setReading<QCompassReading>(
//      QCompassReading *readingClass)
extern "C" Q_DECL_EXPORT
QCompassReading *ritual_ZN14QSensorBackend10setReadingI15QCompassReadingEEPT_S3_(
    QSensorBackend *self,
    QCompassReading *readingClass) {
  return self->setReading<QCompassReading>(readingClass);
}

//  QHumidityReading *QSensorBackend::setReading<QHumidityReading>(
//      QHumidityReading *readingClass)
extern "C" Q_DECL_EXPORT
QHumidityReading *ritual_ZN14QSensorBackend10setReadingI16QHumidityReadingEEPT_S3_(
    QSensorBackend *self,
    QHumidityReading *readingClass) {
  return self->setReading<QHumidityReading>(readingClass);
}

//  QIRProximityReading *QSensorBackend::setReading<QIRProximityReading>(
//      QIRProximityReading *readingClass)
extern "C" Q_DECL_EXPORT
QIRProximityReading *ritual_ZN14QSensorBackend10setReadingI19QIRProximityReadingEEPT_S3_(
    QSensorBackend *self,
    QIRProximityReading *readingClass) {
  return self->setReading<QIRProximityReading>(readingClass);
}

//  QLidReading *QSensorBackend::setReading<QLidReading>(
//      QLidReading *readingClass)
extern "C" Q_DECL_EXPORT
QLidReading *ritual_ZN14QSensorBackend10setReadingI11QLidReadingEEPT_S3_(
    QSensorBackend *self,
    QLidReading *readingClass) {
  return self->setReading<QLidReading>(readingClass);
}

//  QOrientationReading *QSensorBackend::setReading<QOrientationReading>(
//      QOrientationReading *readingClass)
extern "C" Q_DECL_EXPORT
QOrientationReading *ritual_ZN14QSensorBackend10setReadingI19QOrientationReadingEEPT_S3_(
    QSensorBackend *self,
    QOrientationReading *readingClass) {
  return self->setReading<QOrientationReading>(readingClass);
}

//  QPressureReading *QSensorBackend::setReading<QPressureReading>(
//      QPressureReading *readingClass)
extern "C" Q_DECL_EXPORT
QPressureReading *ritual_ZN14QSensorBackend10setReadingI16QPressureReadingEEPT_S3_(
    QSensorBackend *self,
    QPressureReading *readingClass) {
  return self->setReading<QPressureReading>(readingClass);
}

//  QRotationReading *QSensorBackend::setReading<QRotationReading>(
//      QRotationReading *readingClass)
extern "C" Q_DECL_EXPORT
QRotationReading *ritual_ZN14QSensorBackend10setReadingI16QRotationReadingEEPT_S3_(
    QSensorBackend *self,
    QRotationReading *readingClass) {
  return self->setReading<QRotationReading>(readingClass);
}

//  QTapReading *QSensorBackend::setReading<QTapReading>(
//      QTapReading *readingClass)
extern "C" Q_DECL_EXPORT
QTapReading *ritual_ZN14QSensorBackend10setReadingI11QTapReadingEEPT_S3_(
    QSensorBackend *self,
    QTapReading *readingClass) {
  return self->setReading<QTapReading>(readingClass);
}

//  QTiltReading *QSensorBackend::setReading<QTiltReading>(
//      QTiltReading *readingClass)
extern "C" Q_DECL_EXPORT
QTiltReading *ritual_ZN14QSensorBackend10setReadingI12QTiltReadingEEPT_S3_(
    QSensorBackend *self,
    QTiltReading *readingClass) {
  return self->setReading<QTiltReading>(readingClass);
}
