//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/qtorusgeometry.h, Qt 6.12.0. Changes made here are lost, save
//  the look at some properties ('cuteChecked'), written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <Qt3DExtras/qtorusgeometry.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DExtras::QTorusGeometry that Python can take functions over in. Every Qt3DExtras::QTorusGeometry
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_QTorusGeometryCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_QTorusGeometryCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QTorusGeometryCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QTorusGeometryCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QTorusGeometryCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QTorusGeometryCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QTorusGeometryCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DExtras_QTorusGeometry : public Qt3DExtras::QTorusGeometry {
public:
  using Qt3DExtras::QTorusGeometry::QTorusGeometry;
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
      CuteQt3DExtras_QTorusGeometryCall0 cuteCall = reinterpret_cast<CuteQt3DExtras_QTorusGeometryCall0>(taken[0]);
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
      CuteQt3DExtras_QTorusGeometryCall1 cuteCall = reinterpret_cast<CuteQt3DExtras_QTorusGeometryCall1>(taken[1]);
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
      CuteQt3DExtras_QTorusGeometryCall2 cuteCall = reinterpret_cast<CuteQt3DExtras_QTorusGeometryCall2>(taken[2]);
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
      CuteQt3DExtras_QTorusGeometryCall3 cuteCall = reinterpret_cast<CuteQt3DExtras_QTorusGeometryCall3>(taken[3]);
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
      CuteQt3DExtras_QTorusGeometryCall4 cuteCall = reinterpret_cast<CuteQt3DExtras_QTorusGeometryCall4>(taken[4]);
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
      CuteQt3DExtras_QTorusGeometryCall5 cuteCall = reinterpret_cast<CuteQt3DExtras_QTorusGeometryCall5>(taken[5]);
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
      CuteQt3DExtras_QTorusGeometryCall6 cuteCall = reinterpret_cast<CuteQt3DExtras_QTorusGeometryCall6>(taken[6]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : Qt3DExtras::QTorusGeometry::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
                       cuteArguments))
      return -1;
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
    return Qt3DExtras::QTorusGeometry::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DExtras::QTorusGeometry::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DExtras14QTorusGeometry10metaObjectEv(
    const Qt3DExtras::QTorusGeometry *self) {
  return self->metaObject();
}

//  void *Qt3DExtras::QTorusGeometry::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DExtras14QTorusGeometry11qt_metacastEPKc(
    Qt3DExtras::QTorusGeometry *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DExtras::QTorusGeometry::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DExtras14QTorusGeometry11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DExtras::QTorusGeometry *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DExtras::QTorusGeometry::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DExtras14QTorusGeometry2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DExtras::QTorusGeometry::tr(s, c, n));
}

//  Qt3DExtras::QTorusGeometry::QTorusGeometry(QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTorusGeometry *ritual_ZN10Qt3DExtras14QTorusGeometryC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DExtras_QTorusGeometry(parent);
}

//  Qt3DExtras::QTorusGeometry::~QTorusGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras14QTorusGeometryD1Ev(
    Qt3DExtras::QTorusGeometry *self) {
  delete self;
}

//  void Qt3DExtras::QTorusGeometry::updateVertices()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras14QTorusGeometry14updateVerticesEv(
    Qt3DExtras::QTorusGeometry *self) {
  self->updateVertices();
}

//  void Qt3DExtras::QTorusGeometry::updateIndices()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras14QTorusGeometry13updateIndicesEv(
    Qt3DExtras::QTorusGeometry *self) {
  self->updateIndices();
}

//  int Qt3DExtras::QTorusGeometry::rings() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DExtras14QTorusGeometry5ringsEv(
    const Qt3DExtras::QTorusGeometry *self) {
  return self->rings();
}

//  int Qt3DExtras::QTorusGeometry::slices() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DExtras14QTorusGeometry6slicesEv(
    const Qt3DExtras::QTorusGeometry *self) {
  return self->slices();
}

//  float Qt3DExtras::QTorusGeometry::radius() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DExtras14QTorusGeometry6radiusEv(
    const Qt3DExtras::QTorusGeometry *self) {
  return self->radius();
}

//  float Qt3DExtras::QTorusGeometry::minorRadius() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DExtras14QTorusGeometry11minorRadiusEv(
    const Qt3DExtras::QTorusGeometry *self) {
  return self->minorRadius();
}

//  Qt3DCore::QAttribute *Qt3DExtras::QTorusGeometry::positionAttribute()
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_ZNK10Qt3DExtras14QTorusGeometry17positionAttributeEv(
    const Qt3DExtras::QTorusGeometry *self) {
  return self->positionAttribute();
}

//  Qt3DCore::QAttribute *Qt3DExtras::QTorusGeometry::normalAttribute() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_ZNK10Qt3DExtras14QTorusGeometry15normalAttributeEv(
    const Qt3DExtras::QTorusGeometry *self) {
  return self->normalAttribute();
}

//  Qt3DCore::QAttribute *Qt3DExtras::QTorusGeometry::texCoordAttribute()
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_ZNK10Qt3DExtras14QTorusGeometry17texCoordAttributeEv(
    const Qt3DExtras::QTorusGeometry *self) {
  return self->texCoordAttribute();
}

//  Qt3DCore::QAttribute *Qt3DExtras::QTorusGeometry::indexAttribute() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_ZNK10Qt3DExtras14QTorusGeometry14indexAttributeEv(
    const Qt3DExtras::QTorusGeometry *self) {
  return self->indexAttribute();
}

//  void Qt3DExtras::QTorusGeometry::setRings(int rings)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras14QTorusGeometry8setRingsEi(
    Qt3DExtras::QTorusGeometry *self,
    int rings) {
  self->setRings(rings);
}

//  void Qt3DExtras::QTorusGeometry::setSlices(int slices)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras14QTorusGeometry9setSlicesEi(
    Qt3DExtras::QTorusGeometry *self,
    int slices) {
  self->setSlices(slices);
}

//  void Qt3DExtras::QTorusGeometry::setRadius(float radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras14QTorusGeometry9setRadiusEf(
    Qt3DExtras::QTorusGeometry *self,
    float radius) {
  self->setRadius(radius);
}

//  void Qt3DExtras::QTorusGeometry::setMinorRadius(float minorRadius)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras14QTorusGeometry14setMinorRadiusEf(
    Qt3DExtras::QTorusGeometry *self,
    float minorRadius) {
  self->setMinorRadius(minorRadius);
}

//  void Qt3DExtras::QTorusGeometry::radiusChanged(float radius)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras14QTorusGeometry13radiusChangedEf(
    Qt3DExtras::QTorusGeometry *self,
    float radius) {
  self->radiusChanged(radius);
}

//  void Qt3DExtras::QTorusGeometry::ringsChanged(int rings)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras14QTorusGeometry12ringsChangedEi(
    Qt3DExtras::QTorusGeometry *self,
    int rings) {
  self->ringsChanged(rings);
}

//  void Qt3DExtras::QTorusGeometry::slicesChanged(int slices)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras14QTorusGeometry13slicesChangedEi(
    Qt3DExtras::QTorusGeometry *self,
    int slices) {
  self->slicesChanged(slices);
}

//  void Qt3DExtras::QTorusGeometry::minorRadiusChanged(float minorRadius)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras14QTorusGeometry18minorRadiusChangedEf(
    Qt3DExtras::QTorusGeometry *self,
    float minorRadius) {
  self->minorRadiusChanged(minorRadius);
}

//  a Python function taken by a CuteQt3DExtras_QTorusGeometry, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QTorusGeometry(
    Qt3DExtras::QTorusGeometry *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QTorusGeometry *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DExtras::QTorusGeometry, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DExtras_QTorusGeometry() {
  return &Qt3DExtras::QTorusGeometry::staticMetaObject;
}
