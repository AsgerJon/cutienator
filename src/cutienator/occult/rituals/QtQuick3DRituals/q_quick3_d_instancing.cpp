//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/qquick3dinstancing.h, Qt 6.12.0. Edited by hand on 2026-12-22:
//  ritual_cute_placed_size_QQuick3DInstancing and
//  ritual_cute_place_QQuick3DInstancing added, for a class of Python that is
//  a type of QML (the ledger's P197). By hand on 2026-12-24 (P291): how many
//  rows 'getInstanceBuffer' has. Kept as they are when RitualGenerator writes
//  the file again.
#include <QtQml/qqml.h>
#include <QtQuick3D/qquick3dinstancing.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qcolor.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qdebug.h>
#include <cstring>

//  Only a class built on QQuick3DInstancing may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuick3DInstancing : QQuick3DInstancing {
  using QQuick3DInstancing::updateSpatialNode;
};

//  A QQuick3DInstancing that Python can take functions over in. Every QQuick3DInstancing
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QByteArray * (*CuteQQuick3DInstancingCall0)(const void *, int *, int *);
typedef void * (*CuteQQuick3DInstancingCall1)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQQuick3DInstancingCall2)(const void *, int *);
typedef void (*CuteQQuick3DInstancingCall3)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQQuick3DInstancingCall4)(const void *, int *);
typedef void (*CuteQQuick3DInstancingCall5)(const void *, int *);
typedef void (*CuteQQuick3DInstancingCall6)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DInstancingCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DInstancingCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DInstancingCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DInstancingCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DInstancingCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DInstancingCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DInstancingCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DInstancing : public QQuick3DInstancing {
public:
  using QQuick3DInstancing::QQuick3DInstancing;
  void *taken[14] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18QQuick3DInstancing17getInstanceBufferEPi")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[6] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QByteArray QQuick3DInstancing::getInstanceBuffer(int *instanceCount)
  QByteArray getInstanceBuffer(int *instanceCount) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall0 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall0>(taken[0]);
      const QByteArray * cuteGiven = cuteCall(this, instanceCount, &cuteHandled);
      //  By hand on 2026-12-24 (the ledger's P291): Qt reads as many rows
      //  as the program says there are.
      if (cuteHandled && cuteGiven) {
        const auto most = int(
            cuteGiven->size() / qsizetype(sizeof(InstanceTableEntry)));
        if (instanceCount && *instanceCount > most) {
          qWarning().noquote()
              << "The table 'getInstanceBuffer' of this"
              << metaObject()->className() << "gave has" << most
              << "rows, and it said" << *instanceCount
              << "- those that are not there are not drawn.";
          *instanceCount = most;
        }
        return *cuteGiven;
      }
    }
    return QByteArray();
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DInstancing::updateSpatialNode(QSSGRenderGraphObject
  //      *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall1 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, node, &cuteHandled);
      if (cuteHandled) return static_cast<QSSGRenderGraphObject *>(cuteGiven);
    }
    return QQuick3DInstancing::updateSpatialNode(node);
  }

  //  void QQuick3DObject::markAllDirty()
  void markAllDirty() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall2 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::markAllDirty();
  }

  //  void QQuick3DObject::itemChange(ItemChange a0, const ItemChangeData
  //      &a1)
  void itemChange(
      QQuick3DObject::ItemChange a0,
      const QQuick3DObject::ItemChangeData &a1) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall3 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall3>(taken[3]);
      cuteCall(this, static_cast<int>(a0), &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall4 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::componentComplete()
  void componentComplete() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall5 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::componentComplete();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall6 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall7 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall8 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall9 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall10 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall11 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall12 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall12>(taken[12]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuick3DInstancingCall13 cuteCall = reinterpret_cast<CuteQQuick3DInstancingCall13>(taken[13]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DInstancing::metaObject();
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
    return QQuick3DInstancing::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DInstancing::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QQuick3DInstancing10metaObjectEv(
    const QQuick3DInstancing *self) {
  return self->metaObject();
}

//  void *QQuick3DInstancing::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QQuick3DInstancing11qt_metacastEPKc(
    QQuick3DInstancing *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DInstancing::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QQuick3DInstancing11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DInstancing *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DInstancing::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QQuick3DInstancing2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DInstancing::tr(s, c, n));
}

//  QQuick3DInstancing::QQuick3DInstancing(QQuick3DObject *parent)
extern "C" Q_DECL_EXPORT
QQuick3DInstancing *ritual_ZN18QQuick3DInstancingC1EP14QQuick3DObject(
    QQuick3DObject *parent) {
  return new CuteQQuick3DInstancing(parent);
}

//  By hand on 2026-12-22 (the ledger's P197): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that is
//  a type of QML. It is to QML what Qt's own 'QQmlPrivate::QQmlElement' is:
//  as it goes, QML lets go of it first, by the function 'end' a ritual of
//  QtQml hands over, and its memory is given back without its size, as QML
//  keeps more behind it.
class CutePlacedQQuick3DInstancing final
    : public CuteQQuick3DInstancing {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQQuick3DInstancing(CuteEnd end)
      : CuteQQuick3DInstancing(nullptr), cuteEnd(end) {}
  ~CutePlacedQQuick3DInstancing() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. How many bytes into it its
//  QQmlParserStatus begins is written to 'status', as 'qmlRegisterType' of
//  C++ finds it: by it QML says when the object is complete.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QQuick3DInstancing(int *status) {
  *status = QQmlPrivate::StaticCastSelector<
      QQuick3DInstancing, QQmlParserStatus>::cast();
  return static_cast<int>(sizeof(CutePlacedQQuick3DInstancing));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QQuick3DInstancing *ritual_cute_place_QQuick3DInstancing(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQQuick3DInstancing(
      reinterpret_cast<CutePlacedQQuick3DInstancing::CuteEnd>(end));
}

//  QQuick3DInstancing::~QQuick3DInstancing()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancingD1Ev(QQuick3DInstancing *self) {
  delete self;
}

//  QByteArray QQuick3DInstancing::instanceBuffer(int *instanceCount)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN18QQuick3DInstancing14instanceBufferEPi(
    QQuick3DInstancing *self,
    int *instanceCount) {
  return new QByteArray(self->instanceBuffer(instanceCount));
}

//  int QQuick3DInstancing::instanceCountOverride() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQuick3DInstancing21instanceCountOverrideEv(
    const QQuick3DInstancing *self) {
  return self->instanceCountOverride();
}

//  bool QQuick3DInstancing::hasTransparency() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQuick3DInstancing15hasTransparencyEv(
    const QQuick3DInstancing *self) {
  return self->hasTransparency();
}

//  bool QQuick3DInstancing::depthSortingEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQuick3DInstancing19depthSortingEnabledEv(
    const QQuick3DInstancing *self) {
  return self->depthSortingEnabled();
}

//  QVector3D QQuick3DInstancing::shadowBoundsMinimum() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK18QQuick3DInstancing19shadowBoundsMinimumEv(
    const QQuick3DInstancing *self) {
  return new QVector3D(self->shadowBoundsMinimum());
}

//  QVector3D QQuick3DInstancing::shadowBoundsMaximum() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK18QQuick3DInstancing19shadowBoundsMaximumEv(
    const QQuick3DInstancing *self) {
  return new QVector3D(self->shadowBoundsMaximum());
}

//  QVector3D QQuick3DInstancing::instancePosition(int index)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN18QQuick3DInstancing16instancePositionEi(
    QQuick3DInstancing *self,
    int index) {
  return new QVector3D(self->instancePosition(index));
}

//  QVector3D QQuick3DInstancing::instanceScale(int index)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN18QQuick3DInstancing13instanceScaleEi(
    QQuick3DInstancing *self,
    int index) {
  return new QVector3D(self->instanceScale(index));
}

//  QQuaternion QQuick3DInstancing::instanceRotation(int index)
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZN18QQuick3DInstancing16instanceRotationEi(
    QQuick3DInstancing *self,
    int index) {
  return new QQuaternion(self->instanceRotation(index));
}

//  QColor QQuick3DInstancing::instanceColor(int index)
extern "C" Q_DECL_EXPORT
QColor *ritual_ZN18QQuick3DInstancing13instanceColorEi(
    QQuick3DInstancing *self,
    int index) {
  return new QColor(self->instanceColor(index));
}

//  QVector4D QQuick3DInstancing::instanceCustomData(int index)
extern "C" Q_DECL_EXPORT
QVector4D *ritual_ZN18QQuick3DInstancing18instanceCustomDataEi(
    QQuick3DInstancing *self,
    int index) {
  return new QVector4D(self->instanceCustomData(index));
}

//  void QQuick3DInstancing::setInstanceCountOverride(int
//      instanceCountOverride)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing24setInstanceCountOverrideEi(
    QQuick3DInstancing *self,
    int instanceCountOverride) {
  self->setInstanceCountOverride(instanceCountOverride);
}

//  void QQuick3DInstancing::setHasTransparency(bool hasTransparency)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing18setHasTransparencyEb(
    QQuick3DInstancing *self,
    bool hasTransparency) {
  self->setHasTransparency(hasTransparency);
}

//  void QQuick3DInstancing::setDepthSortingEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing22setDepthSortingEnabledEb(
    QQuick3DInstancing *self,
    bool enabled) {
  self->setDepthSortingEnabled(enabled);
}

//  void QQuick3DInstancing::setShadowBoundsMinimum(const QVector3D
//      &newShadowBoundsMinimum)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing22setShadowBoundsMinimumERK9QVector3D(
    QQuick3DInstancing *self,
    const QVector3D *newShadowBoundsMinimum) {
  self->setShadowBoundsMinimum(*newShadowBoundsMinimum);
}

//  void QQuick3DInstancing::setShadowBoundsMaximum(const QVector3D
//      &newShadowBoundsMinimum)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing22setShadowBoundsMaximumERK9QVector3D(
    QQuick3DInstancing *self,
    const QVector3D *newShadowBoundsMinimum) {
  self->setShadowBoundsMaximum(*newShadowBoundsMinimum);
}

//  void QQuick3DInstancing::instanceTableChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing20instanceTableChangedEv(
    QQuick3DInstancing *self) {
  self->instanceTableChanged();
}

//  void QQuick3DInstancing::instanceNodeDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing17instanceNodeDirtyEv(
    QQuick3DInstancing *self) {
  self->instanceNodeDirty();
}

//  void QQuick3DInstancing::instanceCountOverrideChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing28instanceCountOverrideChangedEv(
    QQuick3DInstancing *self) {
  self->instanceCountOverrideChanged();
}

//  void QQuick3DInstancing::hasTransparencyChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing22hasTransparencyChangedEv(
    QQuick3DInstancing *self) {
  self->hasTransparencyChanged();
}

//  void QQuick3DInstancing::depthSortingEnabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing26depthSortingEnabledChangedEv(
    QQuick3DInstancing *self) {
  self->depthSortingEnabledChanged();
}

//  void QQuick3DInstancing::shadowBoundsMinimumChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing26shadowBoundsMinimumChangedEv(
    QQuick3DInstancing *self) {
  self->shadowBoundsMinimumChanged();
}

//  void QQuick3DInstancing::shadowBoundsMaximumChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing26shadowBoundsMaximumChangedEv(
    QQuick3DInstancing *self) {
  self->shadowBoundsMaximumChanged();
}

//  QByteArray QQuick3DInstancing::getInstanceBuffer(int *instanceCount)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN18QQuick3DInstancing17getInstanceBufferEPi(
    QQuick3DInstancing *self,
    int *instanceCount) {
  return new QByteArray(self->getInstanceBuffer(instanceCount));
}

//  void QQuick3DInstancing::markDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DInstancing9markDirtyEv(QQuick3DInstancing *self) {
  self->markDirty();
}

//  InstanceTableEntry QQuick3DInstancing::calculateTableEntry(const
//      QVector3D &position, const QVector3D &scale, const QVector3D
//      &eulerRotation, const QColor &color, const QVector4D &customData)
extern "C" Q_DECL_EXPORT
QQuick3DInstancing::InstanceTableEntry *ritual_ZN18QQuick3DInstancing19calculateTableEntryERK9QVector3DS2_S2_RK6QColorRK9QVector4D(
    const QVector3D *position,
    const QVector3D *scale,
    const QVector3D *eulerRotation,
    const QColor *color,
    const QVector4D *customData) {
  return new QQuick3DInstancing::InstanceTableEntry(
      QQuick3DInstancing::calculateTableEntry(
          *position,
          *scale,
          *eulerRotation,
          *color,
          *customData));
}

//  InstanceTableEntry
//      QQuick3DInstancing::calculateTableEntryFromQuaternion(const QVector3D
//      &position, const QVector3D &scale, const QQuaternion &rotation, const
//      QColor &color, const QVector4D &customData)
extern "C" Q_DECL_EXPORT
QQuick3DInstancing::InstanceTableEntry *ritual_ZN18QQuick3DInstancing33calculateTableEntryFromQuaternionERK9QVector3DS2_RK11QQuaternionRK6QColorRK9QVector4D(
    const QVector3D *position,
    const QVector3D *scale,
    const QQuaternion *rotation,
    const QColor *color,
    const QVector4D *customData) {
  return new QQuick3DInstancing::InstanceTableEntry(
      QQuick3DInstancing::calculateTableEntryFromQuaternion(
          *position,
          *scale,
          *rotation,
          *color,
          *customData));
}

//  a Python function taken by a CuteQQuick3DInstancing, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DInstancing(
    QQuick3DInstancing *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DInstancing *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DInstancing, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DInstancing() {
  return &QQuick3DInstancing::staticMetaObject;
}

//  QSSGRenderGraphObject
//      *QQuick3DInstancing::updateSpatialNode(QSSGRenderGraphObject *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_own_ZN18QQuick3DInstancing17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DInstancing *self,
    QSSGRenderGraphObject *node) {
  return static_cast<OwnQQuick3DInstancing *>(self)->OwnQQuick3DInstancing::updateSpatialNode(
      node);
}
