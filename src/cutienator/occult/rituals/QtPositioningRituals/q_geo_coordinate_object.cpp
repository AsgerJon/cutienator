//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeocoordinateobject_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioning/6.12.0/QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/6.12.0/QtPositioning/private/qgeocoordinateobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtPositioning/QGeoCoordinate>

//  A QGeoCoordinateObject that Python can take functions over in. Every QGeoCoordinateObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoCoordinateObjectCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoCoordinateObjectCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoCoordinateObjectCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoCoordinateObjectCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoCoordinateObjectCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoCoordinateObjectCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoCoordinateObjectCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGeoCoordinateObject : public QGeoCoordinateObject {
public:
  using QGeoCoordinateObject::QGeoCoordinateObject;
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
      int handled = 0;
      CuteQGeoCoordinateObjectCall0 call = reinterpret_cast<CuteQGeoCoordinateObjectCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQGeoCoordinateObjectCall1 call = reinterpret_cast<CuteQGeoCoordinateObjectCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQGeoCoordinateObjectCall2 call = reinterpret_cast<CuteQGeoCoordinateObjectCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQGeoCoordinateObjectCall3 call = reinterpret_cast<CuteQGeoCoordinateObjectCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQGeoCoordinateObjectCall4 call = reinterpret_cast<CuteQGeoCoordinateObjectCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQGeoCoordinateObjectCall5 call = reinterpret_cast<CuteQGeoCoordinateObjectCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQGeoCoordinateObjectCall6 call = reinterpret_cast<CuteQGeoCoordinateObjectCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QGeoCoordinateObject::metaObject();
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
    return QGeoCoordinateObject::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGeoCoordinateObject::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QGeoCoordinateObject10metaObjectEv(
    const QGeoCoordinateObject *self) {
  return self->metaObject();
}

//  void *QGeoCoordinateObject::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QGeoCoordinateObject11qt_metacastEPKc(
    QGeoCoordinateObject *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGeoCoordinateObject::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QGeoCoordinateObject11qt_metacallEN11QMetaObject4CallEiPPv(
    QGeoCoordinateObject *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGeoCoordinateObject::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QGeoCoordinateObject2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGeoCoordinateObject::tr(s, c, n));
}

//  QGeoCoordinateObject::QGeoCoordinateObject(QObject *parent)
extern "C" Q_DECL_EXPORT
QGeoCoordinateObject *ritual_ZN20QGeoCoordinateObjectC1EP7QObject(
    QObject *parent) {
  return new CuteQGeoCoordinateObject(parent);
}

//  QGeoCoordinateObject::QGeoCoordinateObject(const QGeoCoordinate &c,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QGeoCoordinateObject *ritual_ZN20QGeoCoordinateObjectC1ERK14QGeoCoordinateP7QObject(
    const QGeoCoordinate *c,
    QObject *parent) {
  return new CuteQGeoCoordinateObject(*c, parent);
}

//  QGeoCoordinateObject::~QGeoCoordinateObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoCoordinateObjectD1Ev(QGeoCoordinateObject *self) {
  delete self;
}

//  bool QGeoCoordinateObject::operator==(const QGeoCoordinate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QGeoCoordinateObjecteqERK14QGeoCoordinate(
    const QGeoCoordinateObject *self,
    const QGeoCoordinate *other) {
  return self->operator==(*other);
}

//  bool QGeoCoordinateObject::operator==(const QGeoCoordinateObject &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QGeoCoordinateObjecteqERKS_(
    const QGeoCoordinateObject *self,
    const QGeoCoordinateObject *other) {
  return self->operator==(*other);
}

//  bool QGeoCoordinateObject::operator!=(const QGeoCoordinate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QGeoCoordinateObjectneERK14QGeoCoordinate(
    const QGeoCoordinateObject *self,
    const QGeoCoordinate *other) {
  return self->operator!=(*other);
}

//  bool QGeoCoordinateObject::operator!=(const QGeoCoordinateObject &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QGeoCoordinateObjectneERKS_(
    const QGeoCoordinateObject *self,
    const QGeoCoordinateObject *other) {
  return self->operator!=(*other);
}

//  QGeoCoordinate QGeoCoordinateObject::coordinate() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK20QGeoCoordinateObject10coordinateEv(
    const QGeoCoordinateObject *self) {
  return new QGeoCoordinate(self->coordinate());
}

//  void QGeoCoordinateObject::setCoordinate(const QGeoCoordinate &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoCoordinateObject13setCoordinateERK14QGeoCoordinate(
    QGeoCoordinateObject *self,
    const QGeoCoordinate *c) {
  self->setCoordinate(*c);
}

//  QBindable<QGeoCoordinate> QGeoCoordinateObject::bindableCoordinate()
extern "C" Q_DECL_EXPORT
QBindable<QGeoCoordinate> *ritual_ZN20QGeoCoordinateObject18bindableCoordinateEv(
    QGeoCoordinateObject *self) {
  return new QBindable<QGeoCoordinate>(self->bindableCoordinate());
}

//  void QGeoCoordinateObject::coordinateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoCoordinateObject17coordinateChangedEv(
    QGeoCoordinateObject *self) {
  self->coordinateChanged();
}

//  size_t QGeoCoordinateObject::_qt_property_m_coordinate_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN20QGeoCoordinateObject32_qt_property_m_coordinate_offsetEv() {
  return QGeoCoordinateObject::_qt_property_m_coordinate_offset();
}

//  a Python function taken by a CuteQGeoCoordinateObject, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoCoordinateObject(
    QGeoCoordinateObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoCoordinateObject *>(self)->take(key, call);
}

//  the method list moc wrote for QGeoCoordinateObject, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoCoordinateObject() {
  return &QGeoCoordinateObject::staticMetaObject;
}

//  a QBindable<QGeoCoordinate> a ritual of QGeoCoordinateObject gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoCoordinateObject__QBindable_QGeoCoordinate(
    QBindable<QGeoCoordinate> *self) {
  delete self;
}
