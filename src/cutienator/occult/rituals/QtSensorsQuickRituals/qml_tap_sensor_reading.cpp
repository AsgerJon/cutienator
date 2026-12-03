//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmltapsensor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtSensorsQuick/6.12.0/QtSensorsQuick/private/qsensorsquickglobal_p.h>
#include <QtSensorsQuick/QtSensorsQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmltapsensor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtSensors/QTapReading>

//  A QmlTapSensorReading that Python can take functions over in. Every QmlTapSensorReading
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQmlTapSensorReadingCall0)(const void *, int *);
typedef void (*CuteQmlTapSensorReadingCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQmlTapSensorReadingCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQmlTapSensorReadingCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlTapSensorReadingCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlTapSensorReadingCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlTapSensorReadingCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlTapSensorReadingCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlTapSensorReadingCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQmlTapSensorReading : public QmlTapSensorReading {
public:
  using QmlTapSensorReading::QmlTapSensorReading;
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

  //  QSensorReading *QmlTapSensorReading::reading() const
  QSensorReading *reading() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQmlTapSensorReadingCall0 call = reinterpret_cast<CuteQmlTapSensorReadingCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSensorReading *>(given);
    }
    return QmlTapSensorReading::reading();
  }

  //  void QmlTapSensorReading::readingUpdate()
  void readingUpdate() override {
    if (taken[1]) {
      int handled = 0;
      CuteQmlTapSensorReadingCall1 call = reinterpret_cast<CuteQmlTapSensorReadingCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QmlTapSensorReading::readingUpdate();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQmlTapSensorReadingCall2 call = reinterpret_cast<CuteQmlTapSensorReadingCall2>(taken[2]);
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
      CuteQmlTapSensorReadingCall3 call = reinterpret_cast<CuteQmlTapSensorReadingCall3>(taken[3]);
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
      CuteQmlTapSensorReadingCall4 call = reinterpret_cast<CuteQmlTapSensorReadingCall4>(taken[4]);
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
      CuteQmlTapSensorReadingCall5 call = reinterpret_cast<CuteQmlTapSensorReadingCall5>(taken[5]);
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
      CuteQmlTapSensorReadingCall6 call = reinterpret_cast<CuteQmlTapSensorReadingCall6>(taken[6]);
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
      CuteQmlTapSensorReadingCall7 call = reinterpret_cast<CuteQmlTapSensorReadingCall7>(taken[7]);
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
      CuteQmlTapSensorReadingCall8 call = reinterpret_cast<CuteQmlTapSensorReadingCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QmlTapSensorReading::metaObject();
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
    return QmlTapSensorReading::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QmlTapSensorReading::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QmlTapSensorReading10metaObjectEv(
    const QmlTapSensorReading *self) {
  return self->metaObject();
}

//  void *QmlTapSensorReading::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QmlTapSensorReading11qt_metacastEPKc(
    QmlTapSensorReading *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QmlTapSensorReading::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QmlTapSensorReading11qt_metacallEN11QMetaObject4CallEiPPv(
    QmlTapSensorReading *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QmlTapSensorReading::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QmlTapSensorReading2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QmlTapSensorReading::tr(s, c, n));
}

//  void QmlTapSensorReading::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QmlTapSensorReading24qt_qmlMarker_uncreatableEv(
    QmlTapSensorReading *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QmlTapSensorReading::QmlTapSensorReading(QTapSensor *sensor)
extern "C" Q_DECL_EXPORT
QmlTapSensorReading *ritual_ZN19QmlTapSensorReadingC1EP10QTapSensor(
    QTapSensor *sensor) {
  return new CuteQmlTapSensorReading(sensor);
}

//  QmlTapSensorReading::~QmlTapSensorReading()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QmlTapSensorReadingD1Ev(QmlTapSensorReading *self) {
  delete self;
}

//  QTapReading::TapDirection QmlTapSensorReading::tapDirection() const
extern "C" Q_DECL_EXPORT
QTapReading::TapDirection ritual_ZNK19QmlTapSensorReading12tapDirectionEv(
    const QmlTapSensorReading *self) {
  return self->tapDirection();
}

//  QBindable<QTapReading::TapDirection>
//      QmlTapSensorReading::bindableTapDirection() const
extern "C" Q_DECL_EXPORT
QBindable<QTapReading::TapDirection> *ritual_ZNK19QmlTapSensorReading20bindableTapDirectionEv(
    const QmlTapSensorReading *self) {
  return new QBindable<QTapReading::TapDirection>(
      self->bindableTapDirection());
}

//  bool QmlTapSensorReading::isDoubleTap() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QmlTapSensorReading11isDoubleTapEv(
    const QmlTapSensorReading *self) {
  return self->isDoubleTap();
}

//  QBindable<bool> QmlTapSensorReading::bindableDoubleTap() const
extern "C" Q_DECL_EXPORT
QBindable<bool> *ritual_ZNK19QmlTapSensorReading17bindableDoubleTapEv(
    const QmlTapSensorReading *self) {
  return new QBindable<bool>(self->bindableDoubleTap());
}

//  void QmlTapSensorReading::tapDirectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QmlTapSensorReading19tapDirectionChangedEv(
    QmlTapSensorReading *self) {
  self->tapDirectionChanged();
}

//  void QmlTapSensorReading::isDoubleTapChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QmlTapSensorReading18isDoubleTapChangedEv(
    QmlTapSensorReading *self) {
  self->isDoubleTapChanged();
}

//  QSensorReading *QmlTapSensorReading::reading() const
extern "C" Q_DECL_EXPORT
QSensorReading *ritual_ZNK19QmlTapSensorReading7readingEv(
    const QmlTapSensorReading *self) {
  return self->reading();
}

//  void QmlTapSensorReading::readingUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QmlTapSensorReading13readingUpdateEv(
    QmlTapSensorReading *self) {
  self->readingUpdate();
}

//  size_t QmlTapSensorReading::_qt_property_m_tapDirection_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN19QmlTapSensorReading34_qt_property_m_tapDirection_offsetEv() {
  return QmlTapSensorReading::_qt_property_m_tapDirection_offset();
}

//  size_t QmlTapSensorReading::_qt_property_m_isDoubleTap_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN19QmlTapSensorReading33_qt_property_m_isDoubleTap_offsetEv() {
  return QmlTapSensorReading::_qt_property_m_isDoubleTap_offset();
}

//  a Python function taken by a CuteQmlTapSensorReading, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QmlTapSensorReading(
    QmlTapSensorReading *self,
    const char *key,
    void *call) {
  return static_cast<CuteQmlTapSensorReading *>(self)->take(key, call);
}

//  the method list moc wrote for QmlTapSensorReading, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QmlTapSensorReading() {
  return &QmlTapSensorReading::staticMetaObject;
}

//  QSensorReading *QmlTapSensorReading::reading() const
extern "C" Q_DECL_EXPORT
QSensorReading *ritual_own_ZNK19QmlTapSensorReading7readingEv(
    const QmlTapSensorReading *self) {
  return self->QmlTapSensorReading::reading();
}

//  void QmlTapSensorReading::readingUpdate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QmlTapSensorReading13readingUpdateEv(
    QmlTapSensorReading *self) {
  self->QmlTapSensorReading::readingUpdate();
}

//  a QBindable<QTapReading::TapDirection> a ritual of QmlTapSensorReading
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QmlTapSensorReading__QBindable_QTapReading_TapDirection(
    QBindable<QTapReading::TapDirection> *self) {
  delete self;
}

//  a QBindable<bool> a ritual of QmlTapSensorReading gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QmlTapSensorReading__QBindable_bool(QBindable<bool> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QTapSensor * QmlTapSensorReading::m_sensor
extern "C" Q_DECL_EXPORT
QTapSensor *ritual_get_19QmlTapSensorReading8m_sensor(
    QmlTapSensorReading *self) {
  return self->m_sensor;
}

//  writes the data member QTapSensor * QmlTapSensorReading::m_sensor
extern "C" Q_DECL_EXPORT
void ritual_set_19QmlTapSensorReading8m_sensor(
    QmlTapSensorReading *self,
    QTapSensor *value) {
  self->m_sensor = value;
}
