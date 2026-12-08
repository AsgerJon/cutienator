//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qdeclarativegeolocation_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/private/qdeclarativegeolocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtPositioning/qgeolocation.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeoshape.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QBindable>
#include <QtPositioning/QGeoCoordinate>
#include <QtPositioning/QGeoShape>
#include <QtCore/QVariantMap>

//  A QDeclarativeGeoLocation that Python can take functions over in. Every QDeclarativeGeoLocation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeGeoLocationCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeGeoLocationCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoLocationCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoLocationCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoLocationCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoLocationCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoLocationCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDeclarativeGeoLocation : public QDeclarativeGeoLocation {
public:
  using QDeclarativeGeoLocation::QDeclarativeGeoLocation;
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
      CuteQDeclarativeGeoLocationCall0 call = reinterpret_cast<CuteQDeclarativeGeoLocationCall0>(taken[0]);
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
      CuteQDeclarativeGeoLocationCall1 call = reinterpret_cast<CuteQDeclarativeGeoLocationCall1>(taken[1]);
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
      CuteQDeclarativeGeoLocationCall2 call = reinterpret_cast<CuteQDeclarativeGeoLocationCall2>(taken[2]);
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
      CuteQDeclarativeGeoLocationCall3 call = reinterpret_cast<CuteQDeclarativeGeoLocationCall3>(taken[3]);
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
      CuteQDeclarativeGeoLocationCall4 call = reinterpret_cast<CuteQDeclarativeGeoLocationCall4>(taken[4]);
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
      CuteQDeclarativeGeoLocationCall5 call = reinterpret_cast<CuteQDeclarativeGeoLocationCall5>(taken[5]);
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
      CuteQDeclarativeGeoLocationCall6 call = reinterpret_cast<CuteQDeclarativeGeoLocationCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QDeclarativeGeoLocation::metaObject();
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
    return QDeclarativeGeoLocation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDeclarativeGeoLocation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QDeclarativeGeoLocation10metaObjectEv(
    const QDeclarativeGeoLocation *self) {
  return self->metaObject();
}

//  void *QDeclarativeGeoLocation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QDeclarativeGeoLocation11qt_metacastEPKc(
    QDeclarativeGeoLocation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDeclarativeGeoLocation::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QDeclarativeGeoLocation11qt_metacallEN11QMetaObject4CallEiPPv(
    QDeclarativeGeoLocation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDeclarativeGeoLocation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QDeclarativeGeoLocation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDeclarativeGeoLocation::tr(s, c, n));
}

//  QDeclarativeGeoLocation::QDeclarativeGeoLocation(QObject *parent)
extern "C" Q_DECL_EXPORT
QDeclarativeGeoLocation *ritual_ZN23QDeclarativeGeoLocationC1EP7QObject(
    QObject *parent) {
  return new CuteQDeclarativeGeoLocation(parent);
}

//  QDeclarativeGeoLocation::QDeclarativeGeoLocation(const QGeoLocation &src,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QDeclarativeGeoLocation *ritual_ZN23QDeclarativeGeoLocationC1ERK12QGeoLocationP7QObject(
    const QGeoLocation *src,
    QObject *parent) {
  return new CuteQDeclarativeGeoLocation(*src, parent);
}

//  QDeclarativeGeoLocation::~QDeclarativeGeoLocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDeclarativeGeoLocationD1Ev(QDeclarativeGeoLocation *self) {
  delete self;
}

//  QGeoLocation QDeclarativeGeoLocation::location() const
extern "C" Q_DECL_EXPORT
QGeoLocation *ritual_ZNK23QDeclarativeGeoLocation8locationEv(
    const QDeclarativeGeoLocation *self) {
  return new QGeoLocation(self->location());
}

//  void QDeclarativeGeoLocation::setLocation(const QGeoLocation &src)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDeclarativeGeoLocation11setLocationERK12QGeoLocation(
    QDeclarativeGeoLocation *self,
    const QGeoLocation *src) {
  self->setLocation(*src);
}

//  QDeclarativeGeoAddress *QDeclarativeGeoLocation::address() const
extern "C" Q_DECL_EXPORT
QDeclarativeGeoAddress *ritual_ZNK23QDeclarativeGeoLocation7addressEv(
    const QDeclarativeGeoLocation *self) {
  return self->address();
}

//  void QDeclarativeGeoLocation::setAddress(QDeclarativeGeoAddress *address)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDeclarativeGeoLocation10setAddressEP22QDeclarativeGeoAddress(
    QDeclarativeGeoLocation *self,
    QDeclarativeGeoAddress *address) {
  self->setAddress(address);
}

//  QBindable<QDeclarativeGeoAddress *>
//      QDeclarativeGeoLocation::bindableAddress()
extern "C" Q_DECL_EXPORT
QBindable<QDeclarativeGeoAddress *> *ritual_ZN23QDeclarativeGeoLocation15bindableAddressEv(
    QDeclarativeGeoLocation *self) {
  return new QBindable<QDeclarativeGeoAddress *>(self->bindableAddress());
}

//  QGeoCoordinate QDeclarativeGeoLocation::coordinate() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK23QDeclarativeGeoLocation10coordinateEv(
    const QDeclarativeGeoLocation *self) {
  return new QGeoCoordinate(self->coordinate());
}

//  void QDeclarativeGeoLocation::setCoordinate(const QGeoCoordinate
//      coordinate)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDeclarativeGeoLocation13setCoordinateE14QGeoCoordinate(
    QDeclarativeGeoLocation *self,
    const QGeoCoordinate *coordinate) {
  self->setCoordinate(*coordinate);
}

//  QBindable<QGeoCoordinate> QDeclarativeGeoLocation::bindableCoordinate()
extern "C" Q_DECL_EXPORT
QBindable<QGeoCoordinate> *ritual_ZN23QDeclarativeGeoLocation18bindableCoordinateEv(
    QDeclarativeGeoLocation *self) {
  return new QBindable<QGeoCoordinate>(self->bindableCoordinate());
}

//  QGeoShape QDeclarativeGeoLocation::boundingShape() const
extern "C" Q_DECL_EXPORT
QGeoShape *ritual_ZNK23QDeclarativeGeoLocation13boundingShapeEv(
    const QDeclarativeGeoLocation *self) {
  return new QGeoShape(self->boundingShape());
}

//  void QDeclarativeGeoLocation::setBoundingShape(const QGeoShape
//      &boundingShape)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDeclarativeGeoLocation16setBoundingShapeERK9QGeoShape(
    QDeclarativeGeoLocation *self,
    const QGeoShape *boundingShape) {
  self->setBoundingShape(*boundingShape);
}

//  QBindable<QGeoShape> QDeclarativeGeoLocation::bindableBoundingShape()
extern "C" Q_DECL_EXPORT
QBindable<QGeoShape> *ritual_ZN23QDeclarativeGeoLocation21bindableBoundingShapeEv(
    QDeclarativeGeoLocation *self) {
  return new QBindable<QGeoShape>(self->bindableBoundingShape());
}

//  QVariantMap QDeclarativeGeoLocation::extendedAttributes() const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK23QDeclarativeGeoLocation18extendedAttributesEv(
    const QDeclarativeGeoLocation *self) {
  return new QMap<QString, QVariant>(self->extendedAttributes());
}

//  void QDeclarativeGeoLocation::setExtendedAttributes(const QVariantMap
//      &attributes)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDeclarativeGeoLocation21setExtendedAttributesERK4QMapI7QString8QVariantE(
    QDeclarativeGeoLocation *self,
    const QMap<QString, QVariant> *attributes) {
  self->setExtendedAttributes(*attributes);
}

//  QBindable<QVariantMap>
//      QDeclarativeGeoLocation::bindableExtendedAttributes()
extern "C" Q_DECL_EXPORT
QBindable<QVariantMap> *ritual_ZN23QDeclarativeGeoLocation26bindableExtendedAttributesEv(
    QDeclarativeGeoLocation *self) {
  return new QBindable<QVariantMap>(self->bindableExtendedAttributes());
}

//  void QDeclarativeGeoLocation::setLocationInternal(const QGeoLocation
//      &src)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDeclarativeGeoLocation19setLocationInternalERK12QGeoLocation(
    QDeclarativeGeoLocation *self,
    const QGeoLocation *src) {
  self->setLocationInternal(*src);
}

//  size_t QDeclarativeGeoLocation::_qt_property_m_address_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN23QDeclarativeGeoLocation29_qt_property_m_address_offsetEv() {
  return QDeclarativeGeoLocation::_qt_property_m_address_offset();
}

//  size_t QDeclarativeGeoLocation::_qt_property_m_boundingShape_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN23QDeclarativeGeoLocation35_qt_property_m_boundingShape_offsetEv() {
  return QDeclarativeGeoLocation::_qt_property_m_boundingShape_offset();
}

//  size_t QDeclarativeGeoLocation::_qt_property_m_coordinate_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN23QDeclarativeGeoLocation32_qt_property_m_coordinate_offsetEv() {
  return QDeclarativeGeoLocation::_qt_property_m_coordinate_offset();
}

//  size_t
//      QDeclarativeGeoLocation::_qt_property_m_extendedAttributes_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN23QDeclarativeGeoLocation40_qt_property_m_extendedAttributes_offsetEv() {
  return QDeclarativeGeoLocation::_qt_property_m_extendedAttributes_offset();
}

//  a Python function taken by a CuteQDeclarativeGeoLocation, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDeclarativeGeoLocation(
    QDeclarativeGeoLocation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDeclarativeGeoLocation *>(self)->take(key, call);
}

//  the method list moc wrote for QDeclarativeGeoLocation, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDeclarativeGeoLocation() {
  return &QDeclarativeGeoLocation::staticMetaObject;
}

//  a QBindable<QDeclarativeGeoAddress *> a ritual of QDeclarativeGeoLocation
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDeclarativeGeoLocation__QBindable_QDeclarativeGeoAddress(
    QBindable<QDeclarativeGeoAddress *> *self) {
  delete self;
}

//  a QBindable<QGeoCoordinate> a ritual of QDeclarativeGeoLocation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDeclarativeGeoLocation__QBindable_QGeoCoordinate(
    QBindable<QGeoCoordinate> *self) {
  delete self;
}

//  a QBindable<QGeoShape> a ritual of QDeclarativeGeoLocation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDeclarativeGeoLocation__QBindable_QGeoShape(
    QBindable<QGeoShape> *self) {
  delete self;
}

//  a QBindable<QVariantMap> a ritual of QDeclarativeGeoLocation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDeclarativeGeoLocation__QBindable_QVariantMap(
    QBindable<QVariantMap> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QDeclarativeGeoLocation *>::QList()
extern "C" Q_DECL_EXPORT
QList<QDeclarativeGeoLocation *> *ritual_list_make_QDeclarativeGeoLocation_ptr() {
  return new QList<QDeclarativeGeoLocation *>();
}

//  void QList<QDeclarativeGeoLocation *>::append(const
//      QDeclarativeGeoLocation * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QDeclarativeGeoLocation_ptr(
    QList<QDeclarativeGeoLocation *> *self,
    QDeclarativeGeoLocation *element) {
  self->append(element);
}

//  qsizetype QList<QDeclarativeGeoLocation *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QDeclarativeGeoLocation_ptr(
    const QList<QDeclarativeGeoLocation *> *self) {
  return self->size();
}

//  const QDeclarativeGeoLocation * &QList<QDeclarativeGeoLocation
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QDeclarativeGeoLocation *ritual_list_at_QDeclarativeGeoLocation_ptr(
    const QList<QDeclarativeGeoLocation *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QDeclarativeGeoLocation *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QDeclarativeGeoLocation_ptr(
    QList<QDeclarativeGeoLocation *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QDeclarativeGeoLocation *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QDeclarativeGeoLocation_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QDeclarativeGeoLocation *>>());
}

//  the QMetaSequence of QList<QDeclarativeGeoLocation *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QDeclarativeGeoLocation_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QDeclarativeGeoLocation *>>());
}
