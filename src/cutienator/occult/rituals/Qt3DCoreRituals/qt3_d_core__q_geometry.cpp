//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/qgeometry.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteAttributesTold', 'cuteBoundingTold', 'cuteNameBounding',
//  'CuteQt3DCore_QGeometry', 'CutePlacedQt3DCore_QGeometry',
//  'ritual_cute_placed_size_Qt3DCore_QGeometry',
//  'ritual_cute_place_Qt3DCore_QGeometry', 'attributes',
//  'boundingVolumePositionAttribute', 'setBoundingVolumePositionAttribute',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <Qt3DCore/qgeometry.h>
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QList>
#include <Qt3DCore/Qt3DCore>

//  Of cute_points.cpp.
QList<Qt3DCore::QAttribute *> cuteAttributesTold(
    const Qt3DCore::QGeometry *geometry);
Qt3DCore::QAttribute *cuteBoundingTold(const Qt3DCore::QGeometry *geometry);
void cuteNameBounding(
    Qt3DCore::QGeometry *geometry, Qt3DCore::QAttribute *attribute);

//  A Qt3DCore::QGeometry that Python can take functions over in. Every Qt3DCore::QGeometry
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QGeometryCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QGeometryCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QGeometryCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QGeometryCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QGeometryCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QGeometryCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QGeometryCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DCore_QGeometry : public Qt3DCore::QGeometry {
public:
  using Qt3DCore::QGeometry::QGeometry;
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
      CuteQt3DCore_QGeometryCall0 call = reinterpret_cast<CuteQt3DCore_QGeometryCall0>(taken[0]);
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
      CuteQt3DCore_QGeometryCall1 call = reinterpret_cast<CuteQt3DCore_QGeometryCall1>(taken[1]);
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
      CuteQt3DCore_QGeometryCall2 call = reinterpret_cast<CuteQt3DCore_QGeometryCall2>(taken[2]);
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
      CuteQt3DCore_QGeometryCall3 call = reinterpret_cast<CuteQt3DCore_QGeometryCall3>(taken[3]);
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
      CuteQt3DCore_QGeometryCall4 call = reinterpret_cast<CuteQt3DCore_QGeometryCall4>(taken[4]);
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
      CuteQt3DCore_QGeometryCall5 call = reinterpret_cast<CuteQt3DCore_QGeometryCall5>(taken[5]);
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
      CuteQt3DCore_QGeometryCall6 call = reinterpret_cast<CuteQt3DCore_QGeometryCall6>(taken[6]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return Qt3DCore::QGeometry::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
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
    return Qt3DCore::QGeometry::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DCore::QGeometry::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8Qt3DCore9QGeometry10metaObjectEv(
    const Qt3DCore::QGeometry *self) {
  return self->metaObject();
}

//  void *Qt3DCore::QGeometry::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8Qt3DCore9QGeometry11qt_metacastEPKc(
    Qt3DCore::QGeometry *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DCore::QGeometry::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8Qt3DCore9QGeometry11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DCore::QGeometry *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DCore::QGeometry::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8Qt3DCore9QGeometry2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DCore::QGeometry::tr(s, c, n));
}

//  Qt3DCore::QGeometry::QGeometry(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometry *ritual_ZN8Qt3DCore9QGeometryC1EPNS_5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DCore_QGeometry(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQt3DCore_QGeometry final : public CuteQt3DCore_QGeometry {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQt3DCore_QGeometry(CuteEnd end)
      : CuteQt3DCore_QGeometry(static_cast<Qt3DCore::QNode *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQt3DCore_QGeometry() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_Qt3DCore_QGeometry(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQt3DCore_QGeometry));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometry *ritual_cute_place_Qt3DCore_QGeometry(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQt3DCore_QGeometry(
      reinterpret_cast<CutePlacedQt3DCore_QGeometry::CuteEnd>(end));
}

//  Qt3DCore::QGeometry::~QGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore9QGeometryD1Ev(Qt3DCore::QGeometry *self) {
  delete self;
}

//  QList<QAttribute *> Qt3DCore::QGeometry::attributes() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QAttribute *> *ritual_ZNK8Qt3DCore9QGeometry10attributesEv(
    const Qt3DCore::QGeometry *self) {
  return new QList<Qt3DCore::QAttribute *>(cuteAttributesTold(self));
}

//  void Qt3DCore::QGeometry::addAttribute(Qt3DCore::QAttribute *attribute)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore9QGeometry12addAttributeEPNS_10QAttributeE(
    Qt3DCore::QGeometry *self,
    Qt3DCore::QAttribute *attribute) {
  self->addAttribute(attribute);
}

//  void Qt3DCore::QGeometry::removeAttribute(Qt3DCore::QAttribute
//      *attribute)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore9QGeometry15removeAttributeEPNS_10QAttributeE(
    Qt3DCore::QGeometry *self,
    Qt3DCore::QAttribute *attribute) {
  self->removeAttribute(attribute);
}

//  QAttribute *Qt3DCore::QGeometry::boundingVolumePositionAttribute() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_ZNK8Qt3DCore9QGeometry31boundingVolumePositionAttributeEv(
    const Qt3DCore::QGeometry *self) {
  return cuteBoundingTold(self);
}

//  QVector3D Qt3DCore::QGeometry::minExtent() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore9QGeometry9minExtentEv(
    const Qt3DCore::QGeometry *self) {
  return new QVector3D(self->minExtent());
}

//  QVector3D Qt3DCore::QGeometry::maxExtent() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore9QGeometry9maxExtentEv(
    const Qt3DCore::QGeometry *self) {
  return new QVector3D(self->maxExtent());
}

//  void Qt3DCore::QGeometry::setBoundingVolumePositionAttribute(QAttribute
//      *boundingVolumePositionAttribute)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore9QGeometry34setBoundingVolumePositionAttributeEPNS_10QAttributeE(
    Qt3DCore::QGeometry *self,
    Qt3DCore::QAttribute *boundingVolumePositionAttribute) {
  cuteNameBounding(self, boundingVolumePositionAttribute);
}

//  void
//      Qt3DCore::QGeometry::boundingVolumePositionAttributeChanged(QAttribut
//      e *boundingVolumePositionAttribute)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore9QGeometry38boundingVolumePositionAttributeChangedEPNS_10QAttributeE(
    Qt3DCore::QGeometry *self,
    Qt3DCore::QAttribute *boundingVolumePositionAttribute) {
  self->boundingVolumePositionAttributeChanged(
      boundingVolumePositionAttribute);
}

//  void Qt3DCore::QGeometry::minExtentChanged(const QVector3D &minExtent)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore9QGeometry16minExtentChangedERK9QVector3D(
    Qt3DCore::QGeometry *self,
    const QVector3D *minExtent) {
  self->minExtentChanged(*minExtent);
}

//  void Qt3DCore::QGeometry::maxExtentChanged(const QVector3D &maxExtent)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore9QGeometry16maxExtentChangedERK9QVector3D(
    Qt3DCore::QGeometry *self,
    const QVector3D *maxExtent) {
  self->maxExtentChanged(*maxExtent);
}




//  a Python function taken by a CuteQt3DCore_QGeometry, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QGeometry(
    Qt3DCore::QGeometry *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QGeometry *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DCore::QGeometry, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DCore_QGeometry() {
  return &Qt3DCore::QGeometry::staticMetaObject;
}

//  a QList<Qt3DCore::QAttribute *> a ritual of Qt3DCore::QGeometry gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DCore_QGeometry__QList_Qt3DCore_QAttribute(
    QList<Qt3DCore::QAttribute *> *self) {
  delete self;
}
