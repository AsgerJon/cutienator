//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlambientlightsensor_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtSensorsQuick/6.12.0/QtSensorsQuick/private/qsensorsquickglobal_p.h>
#include <QtSensorsQuick/QtSensorsQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlambientlightsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtSensors/QAmbientLightReading>

//  A QmlAmbientLightSensorReading that Python can take functions over in. Every QmlAmbientLightSensorReading
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQmlAmbientLightSensorReadingCall0)(const void *, int *);
typedef void (*CuteQmlAmbientLightSensorReadingCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQmlAmbientLightSensorReadingCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQmlAmbientLightSensorReadingCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlAmbientLightSensorReadingCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlAmbientLightSensorReadingCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlAmbientLightSensorReadingCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlAmbientLightSensorReadingCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlAmbientLightSensorReadingCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQmlAmbientLightSensorReading : public QmlAmbientLightSensorReading {
public:
  using QmlAmbientLightSensorReading::QmlAmbientLightSensorReading;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK16QmlSensorReading7readingEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QmlSensorReading13readingUpdateEv")) {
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

  //  QSensorReading *QmlAmbientLightSensorReading::reading() const
  QSensorReading *reading() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQmlAmbientLightSensorReadingCall0 call = reinterpret_cast<CuteQmlAmbientLightSensorReadingCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSensorReading *>(given);
    }
    return QmlAmbientLightSensorReading::reading();
  }

  //  void QmlAmbientLightSensorReading::readingUpdate()
  void readingUpdate() override {
    if (taken[1]) {
      int handled = 0;
      CuteQmlAmbientLightSensorReadingCall1 call = reinterpret_cast<CuteQmlAmbientLightSensorReadingCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QmlAmbientLightSensorReading::readingUpdate();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQmlAmbientLightSensorReadingCall2 call = reinterpret_cast<CuteQmlAmbientLightSensorReadingCall2>(taken[2]);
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
      CuteQmlAmbientLightSensorReadingCall3 call = reinterpret_cast<CuteQmlAmbientLightSensorReadingCall3>(taken[3]);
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
      CuteQmlAmbientLightSensorReadingCall4 call = reinterpret_cast<CuteQmlAmbientLightSensorReadingCall4>(taken[4]);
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
      CuteQmlAmbientLightSensorReadingCall5 call = reinterpret_cast<CuteQmlAmbientLightSensorReadingCall5>(taken[5]);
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
      CuteQmlAmbientLightSensorReadingCall6 call = reinterpret_cast<CuteQmlAmbientLightSensorReadingCall6>(taken[6]);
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
      CuteQmlAmbientLightSensorReadingCall7 call = reinterpret_cast<CuteQmlAmbientLightSensorReadingCall7>(taken[7]);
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
      CuteQmlAmbientLightSensorReadingCall8 call = reinterpret_cast<CuteQmlAmbientLightSensorReadingCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QmlAmbientLightSensorReading::metaObject();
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
    return QmlAmbientLightSensorReading::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QmlAmbientLightSensorReading::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QmlAmbientLightSensorReading10metaObjectEv(
    const QmlAmbientLightSensorReading *self) {
  return self->metaObject();
}

//  void *QmlAmbientLightSensorReading::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QmlAmbientLightSensorReading11qt_metacastEPKc(
    QmlAmbientLightSensorReading *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QmlAmbientLightSensorReading::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QmlAmbientLightSensorReading11qt_metacallEN11QMetaObject4CallEiPPv(
    QmlAmbientLightSensorReading *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QmlAmbientLightSensorReading::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QmlAmbientLightSensorReading2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QmlAmbientLightSensorReading::tr(s, c, n));
}

//  void QmlAmbientLightSensorReading::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QmlAmbientLightSensorReading24qt_qmlMarker_uncreatableEv(
    QmlAmbientLightSensorReading *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QmlAmbientLightSensorReading::QmlAmbientLightSensorReading(QAmbientLightS
//      ensor *sensor)
extern "C" Q_DECL_EXPORT
QmlAmbientLightSensorReading *ritual_ZN28QmlAmbientLightSensorReadingC1EP19QAmbientLightSensor(
    QAmbientLightSensor *sensor) {
  return new CuteQmlAmbientLightSensorReading(sensor);
}

//  QmlAmbientLightSensorReading::~QmlAmbientLightSensorReading()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QmlAmbientLightSensorReadingD1Ev(
    QmlAmbientLightSensorReading *self) {
  delete self;
}

//  QAmbientLightReading::LightLevel
//      QmlAmbientLightSensorReading::lightLevel() const
extern "C" Q_DECL_EXPORT
QAmbientLightReading::LightLevel ritual_ZNK28QmlAmbientLightSensorReading10lightLevelEv(
    const QmlAmbientLightSensorReading *self) {
  return self->lightLevel();
}

//  QBindable<QAmbientLightReading::LightLevel>
//      QmlAmbientLightSensorReading::bindableLightLevel() const
extern "C" Q_DECL_EXPORT
QBindable<QAmbientLightReading::LightLevel> *ritual_ZNK28QmlAmbientLightSensorReading18bindableLightLevelEv(
    const QmlAmbientLightSensorReading *self) {
  return new QBindable<QAmbientLightReading::LightLevel>(
      self->bindableLightLevel());
}

//  void QmlAmbientLightSensorReading::lightLevelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QmlAmbientLightSensorReading17lightLevelChangedEv(
    QmlAmbientLightSensorReading *self) {
  self->lightLevelChanged();
}

//  QSensorReading *QmlAmbientLightSensorReading::reading() const
extern "C" Q_DECL_EXPORT
QSensorReading *ritual_ZNK28QmlAmbientLightSensorReading7readingEv(
    const QmlAmbientLightSensorReading *self) {
  return self->reading();
}

//  void QmlAmbientLightSensorReading::readingUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QmlAmbientLightSensorReading13readingUpdateEv(
    QmlAmbientLightSensorReading *self) {
  self->readingUpdate();
}

//  size_t QmlAmbientLightSensorReading::_qt_property_m_lightLevel_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN28QmlAmbientLightSensorReading32_qt_property_m_lightLevel_offsetEv() {
  return QmlAmbientLightSensorReading::_qt_property_m_lightLevel_offset();
}

//  a Python function taken by a CuteQmlAmbientLightSensorReading, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QmlAmbientLightSensorReading(
    QmlAmbientLightSensorReading *self,
    const char *key,
    void *call) {
  return static_cast<CuteQmlAmbientLightSensorReading *>(self)->take(key, call);
}

//  the method list moc wrote for QmlAmbientLightSensorReading, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QmlAmbientLightSensorReading() {
  return &QmlAmbientLightSensorReading::staticMetaObject;
}

//  QSensorReading *QmlAmbientLightSensorReading::reading() const
extern "C" Q_DECL_EXPORT
QSensorReading *ritual_own_ZNK28QmlAmbientLightSensorReading7readingEv(
    const QmlAmbientLightSensorReading *self) {
  return self->QmlAmbientLightSensorReading::reading();
}

//  void QmlAmbientLightSensorReading::readingUpdate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN28QmlAmbientLightSensorReading13readingUpdateEv(
    QmlAmbientLightSensorReading *self) {
  self->QmlAmbientLightSensorReading::readingUpdate();
}

//  a QBindable<QAmbientLightReading::LightLevel> a ritual of
//      QmlAmbientLightSensorReading gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QmlAmbientLightSensorReading__QBindable_QAmbientLightReading_LightLevel(
    QBindable<QAmbientLightReading::LightLevel> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QAmbientLightSensor *
//      QmlAmbientLightSensorReading::m_sensor
extern "C" Q_DECL_EXPORT
QAmbientLightSensor *ritual_get_28QmlAmbientLightSensorReading8m_sensor(
    QmlAmbientLightSensorReading *self) {
  return self->m_sensor;
}

//  writes the data member QAmbientLightSensor *
//      QmlAmbientLightSensorReading::m_sensor
extern "C" Q_DECL_EXPORT
void ritual_set_28QmlAmbientLightSensorReading8m_sensor(
    QmlAmbientLightSensorReading *self,
    QAmbientLightSensor *value) {
  self->m_sensor = value;
}
