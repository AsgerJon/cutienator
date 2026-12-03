//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlgyroscope_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtSensorsQuick/6.12.0/QtSensorsQuick/private/qsensorsquickglobal_p.h>
#include <QtSensorsQuick/QtSensorsQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlgyroscope_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QBindable>

//  A QmlGyroscopeReading that Python can take functions over in. Every QmlGyroscopeReading
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQmlGyroscopeReadingCall0)(const void *, int *);
typedef void (*CuteQmlGyroscopeReadingCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQmlGyroscopeReadingCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQmlGyroscopeReadingCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlGyroscopeReadingCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlGyroscopeReadingCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlGyroscopeReadingCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlGyroscopeReadingCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQmlGyroscopeReadingCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQmlGyroscopeReading : public QmlGyroscopeReading {
public:
  using QmlGyroscopeReading::QmlGyroscopeReading;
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

  //  QSensorReading *QmlGyroscopeReading::reading() const
  QSensorReading *reading() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQmlGyroscopeReadingCall0 call = reinterpret_cast<CuteQmlGyroscopeReadingCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSensorReading *>(given);
    }
    return QmlGyroscopeReading::reading();
  }

  //  void QmlGyroscopeReading::readingUpdate()
  void readingUpdate() override {
    if (taken[1]) {
      int handled = 0;
      CuteQmlGyroscopeReadingCall1 call = reinterpret_cast<CuteQmlGyroscopeReadingCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QmlGyroscopeReading::readingUpdate();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQmlGyroscopeReadingCall2 call = reinterpret_cast<CuteQmlGyroscopeReadingCall2>(taken[2]);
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
      CuteQmlGyroscopeReadingCall3 call = reinterpret_cast<CuteQmlGyroscopeReadingCall3>(taken[3]);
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
      CuteQmlGyroscopeReadingCall4 call = reinterpret_cast<CuteQmlGyroscopeReadingCall4>(taken[4]);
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
      CuteQmlGyroscopeReadingCall5 call = reinterpret_cast<CuteQmlGyroscopeReadingCall5>(taken[5]);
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
      CuteQmlGyroscopeReadingCall6 call = reinterpret_cast<CuteQmlGyroscopeReadingCall6>(taken[6]);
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
      CuteQmlGyroscopeReadingCall7 call = reinterpret_cast<CuteQmlGyroscopeReadingCall7>(taken[7]);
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
      CuteQmlGyroscopeReadingCall8 call = reinterpret_cast<CuteQmlGyroscopeReadingCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QmlGyroscopeReading::metaObject();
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
    return QmlGyroscopeReading::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QmlGyroscopeReading::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QmlGyroscopeReading10metaObjectEv(
    const QmlGyroscopeReading *self) {
  return self->metaObject();
}

//  void *QmlGyroscopeReading::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QmlGyroscopeReading11qt_metacastEPKc(
    QmlGyroscopeReading *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QmlGyroscopeReading::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QmlGyroscopeReading11qt_metacallEN11QMetaObject4CallEiPPv(
    QmlGyroscopeReading *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QmlGyroscopeReading::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QmlGyroscopeReading2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QmlGyroscopeReading::tr(s, c, n));
}

//  void QmlGyroscopeReading::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QmlGyroscopeReading24qt_qmlMarker_uncreatableEv(
    QmlGyroscopeReading *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QmlGyroscopeReading::QmlGyroscopeReading(QGyroscope *sensor)
extern "C" Q_DECL_EXPORT
QmlGyroscopeReading *ritual_ZN19QmlGyroscopeReadingC1EP10QGyroscope(
    QGyroscope *sensor) {
  return new CuteQmlGyroscopeReading(sensor);
}

//  QmlGyroscopeReading::~QmlGyroscopeReading()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QmlGyroscopeReadingD1Ev(QmlGyroscopeReading *self) {
  delete self;
}

//  qreal QmlGyroscopeReading::x() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK19QmlGyroscopeReading1xEv(const QmlGyroscopeReading *self) {
  return self->x();
}

//  QBindable<qreal> QmlGyroscopeReading::bindableX() const
extern "C" Q_DECL_EXPORT
QBindable<qreal> *ritual_ZNK19QmlGyroscopeReading9bindableXEv(
    const QmlGyroscopeReading *self) {
  return new QBindable<qreal>(self->bindableX());
}

//  qreal QmlGyroscopeReading::y() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK19QmlGyroscopeReading1yEv(const QmlGyroscopeReading *self) {
  return self->y();
}

//  QBindable<qreal> QmlGyroscopeReading::bindableY() const
extern "C" Q_DECL_EXPORT
QBindable<qreal> *ritual_ZNK19QmlGyroscopeReading9bindableYEv(
    const QmlGyroscopeReading *self) {
  return new QBindable<qreal>(self->bindableY());
}

//  qreal QmlGyroscopeReading::z() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK19QmlGyroscopeReading1zEv(const QmlGyroscopeReading *self) {
  return self->z();
}

//  QBindable<qreal> QmlGyroscopeReading::bindableZ() const
extern "C" Q_DECL_EXPORT
QBindable<qreal> *ritual_ZNK19QmlGyroscopeReading9bindableZEv(
    const QmlGyroscopeReading *self) {
  return new QBindable<qreal>(self->bindableZ());
}

//  void QmlGyroscopeReading::xChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QmlGyroscopeReading8xChangedEv(QmlGyroscopeReading *self) {
  self->xChanged();
}

//  void QmlGyroscopeReading::yChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QmlGyroscopeReading8yChangedEv(QmlGyroscopeReading *self) {
  self->yChanged();
}

//  void QmlGyroscopeReading::zChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QmlGyroscopeReading8zChangedEv(QmlGyroscopeReading *self) {
  self->zChanged();
}

//  QSensorReading *QmlGyroscopeReading::reading() const
extern "C" Q_DECL_EXPORT
QSensorReading *ritual_ZNK19QmlGyroscopeReading7readingEv(
    const QmlGyroscopeReading *self) {
  return self->reading();
}

//  void QmlGyroscopeReading::readingUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QmlGyroscopeReading13readingUpdateEv(
    QmlGyroscopeReading *self) {
  self->readingUpdate();
}

//  size_t QmlGyroscopeReading::_qt_property_m_x_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN19QmlGyroscopeReading23_qt_property_m_x_offsetEv() {
  return QmlGyroscopeReading::_qt_property_m_x_offset();
}

//  size_t QmlGyroscopeReading::_qt_property_m_y_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN19QmlGyroscopeReading23_qt_property_m_y_offsetEv() {
  return QmlGyroscopeReading::_qt_property_m_y_offset();
}

//  size_t QmlGyroscopeReading::_qt_property_m_z_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN19QmlGyroscopeReading23_qt_property_m_z_offsetEv() {
  return QmlGyroscopeReading::_qt_property_m_z_offset();
}

//  a Python function taken by a CuteQmlGyroscopeReading, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QmlGyroscopeReading(
    QmlGyroscopeReading *self,
    const char *key,
    void *call) {
  return static_cast<CuteQmlGyroscopeReading *>(self)->take(key, call);
}

//  the method list moc wrote for QmlGyroscopeReading, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QmlGyroscopeReading() {
  return &QmlGyroscopeReading::staticMetaObject;
}

//  QSensorReading *QmlGyroscopeReading::reading() const
extern "C" Q_DECL_EXPORT
QSensorReading *ritual_own_ZNK19QmlGyroscopeReading7readingEv(
    const QmlGyroscopeReading *self) {
  return self->QmlGyroscopeReading::reading();
}

//  void QmlGyroscopeReading::readingUpdate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QmlGyroscopeReading13readingUpdateEv(
    QmlGyroscopeReading *self) {
  self->QmlGyroscopeReading::readingUpdate();
}

//  a QBindable<qreal> a ritual of QmlGyroscopeReading gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QmlGyroscopeReading__QBindable_qreal(
    QBindable<qreal> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QGyroscope * QmlGyroscopeReading::m_sensor
extern "C" Q_DECL_EXPORT
QGyroscope *ritual_get_19QmlGyroscopeReading8m_sensor(
    QmlGyroscopeReading *self) {
  return self->m_sensor;
}

//  writes the data member QGyroscope * QmlGyroscopeReading::m_sensor
extern "C" Q_DECL_EXPORT
void ritual_set_19QmlGyroscopeReading8m_sensor(
    QmlGyroscopeReading *self,
    QGyroscope *value) {
  self->m_sensor = value;
}
