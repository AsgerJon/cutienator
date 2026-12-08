//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/barinstancing_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/barinstancing_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on BarInstancing may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnBarInstancing : BarInstancing {
  using BarInstancing::getInstanceBuffer;
};

//  A BarInstancing that Python can take functions over in. Every BarInstancing
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QByteArray * (*CuteBarInstancingCall0)(const void *, int *, int *);
typedef void * (*CuteBarInstancingCall1)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteBarInstancingCall2)(const void *, int *);
typedef void (*CuteBarInstancingCall3)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteBarInstancingCall4)(const void *, int *);
typedef void (*CuteBarInstancingCall5)(const void *, int *);
typedef void (*CuteBarInstancingCall6)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteBarInstancingCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteBarInstancingCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBarInstancingCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBarInstancingCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBarInstancingCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBarInstancingCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBarInstancingCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteBarInstancing : public BarInstancing {
public:
  using BarInstancing::BarInstancing;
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

  //  QByteArray BarInstancing::getInstanceBuffer(int *instanceCount)
  QByteArray getInstanceBuffer(int *instanceCount) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteBarInstancingCall0 cuteCall = reinterpret_cast<CuteBarInstancingCall0>(taken[0]);
      const QByteArray * cuteGiven = cuteCall(this, instanceCount, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return BarInstancing::getInstanceBuffer(instanceCount);
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DInstancing::updateSpatialNode(QSSGRenderGraphObject
  //      *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteBarInstancingCall1 cuteCall = reinterpret_cast<CuteBarInstancingCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, node, &cuteHandled);
      if (cuteHandled) return static_cast<QSSGRenderGraphObject *>(cuteGiven);
    }
    return QQuick3DInstancing::updateSpatialNode(node);
  }

  //  void QQuick3DObject::markAllDirty()
  void markAllDirty() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteBarInstancingCall2 cuteCall = reinterpret_cast<CuteBarInstancingCall2>(taken[2]);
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
      CuteBarInstancingCall3 cuteCall = reinterpret_cast<CuteBarInstancingCall3>(taken[3]);
      cuteCall(this, static_cast<int>(a0), &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteBarInstancingCall4 cuteCall = reinterpret_cast<CuteBarInstancingCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::componentComplete()
  void componentComplete() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteBarInstancingCall5 cuteCall = reinterpret_cast<CuteBarInstancingCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::componentComplete();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteBarInstancingCall6 cuteCall = reinterpret_cast<CuteBarInstancingCall6>(taken[6]);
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
      CuteBarInstancingCall7 cuteCall = reinterpret_cast<CuteBarInstancingCall7>(taken[7]);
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
      CuteBarInstancingCall8 cuteCall = reinterpret_cast<CuteBarInstancingCall8>(taken[8]);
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
      CuteBarInstancingCall9 cuteCall = reinterpret_cast<CuteBarInstancingCall9>(taken[9]);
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
      CuteBarInstancingCall10 cuteCall = reinterpret_cast<CuteBarInstancingCall10>(taken[10]);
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
      CuteBarInstancingCall11 cuteCall = reinterpret_cast<CuteBarInstancingCall11>(taken[11]);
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
      CuteBarInstancingCall12 cuteCall = reinterpret_cast<CuteBarInstancingCall12>(taken[12]);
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
      CuteBarInstancingCall13 cuteCall = reinterpret_cast<CuteBarInstancingCall13>(taken[13]);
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
    return cuteClassMeta ? cuteClassMeta : BarInstancing::metaObject();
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
    return BarInstancing::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *BarInstancing::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13BarInstancing10metaObjectEv(
    const BarInstancing *self) {
  return self->metaObject();
}

//  void *BarInstancing::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13BarInstancing11qt_metacastEPKc(
    BarInstancing *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int BarInstancing::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13BarInstancing11qt_metacallEN11QMetaObject4CallEiPPv(
    BarInstancing *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString BarInstancing::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13BarInstancing2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(BarInstancing::tr(s, c, n));
}

//  BarInstancing::BarInstancing()
extern "C" Q_DECL_EXPORT
BarInstancing *ritual_ZN13BarInstancingC1Ev() {
  return new CuteBarInstancing();
}

//  BarInstancing::~BarInstancing()
extern "C" Q_DECL_EXPORT
void ritual_ZN13BarInstancingD1Ev(BarInstancing *self) {
  delete self;
}

//  QList<BarItemHolder *> BarInstancing::dataArray() const
extern "C" Q_DECL_EXPORT
QList<BarItemHolder *> *ritual_ZNK13BarInstancing9dataArrayEv(
    const BarInstancing *self) {
  return new QList<BarItemHolder *>(self->dataArray());
}

//  void BarInstancing::setDataArray(const QList<BarItemHolder *>
//      &newDataArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN13BarInstancing12setDataArrayERK5QListIP13BarItemHolderE(
    BarInstancing *self,
    const QList<BarItemHolder *> *newDataArray) {
  self->setDataArray(*newDataArray);
}

//  void BarInstancing::markDataDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN13BarInstancing13markDataDirtyEv(BarInstancing *self) {
  self->markDataDirty();
}

//  bool BarInstancing::transparency() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13BarInstancing12transparencyEv(const BarInstancing *self) {
  return self->transparency();
}

//  void BarInstancing::setTransparency(bool newTransparencyValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN13BarInstancing15setTransparencyEb(
    BarInstancing *self,
    bool newTransparencyValue) {
  self->setTransparency(newTransparencyValue);
}

//  void BarInstancing::clearDataArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN13BarInstancing14clearDataArrayEv(BarInstancing *self) {
  self->clearDataArray();
}

//  QByteArray BarInstancing::getInstanceBuffer(int *instanceCount)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN13BarInstancing17getInstanceBufferEPi(
    BarInstancing *self,
    int *instanceCount) {
  return new QByteArray(self->getInstanceBuffer(instanceCount));
}

//  a Python function taken by a CuteBarInstancing, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_BarInstancing(
    BarInstancing *self,
    const char *key,
    void *call) {
  return static_cast<CuteBarInstancing *>(self)->take(key, call);
}

//  the method list moc wrote for BarInstancing, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_BarInstancing() {
  return &BarInstancing::staticMetaObject;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  reads the data member QByteArray BarInstancing::m_instanceData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13BarInstancing14m_instanceData(BarInstancing *self) {
  return &self->m_instanceData;
}

//  writes the data member QByteArray BarInstancing::m_instanceData
extern "C" Q_DECL_EXPORT
void ritual_set_13BarInstancing14m_instanceData(
    BarInstancing *self,
    const QByteArray *value) {
  self->m_instanceData = *value;
}

//  reads the data member QList<BarItemHolder *> BarInstancing::m_dataArray
extern "C" Q_DECL_EXPORT
QList<BarItemHolder *> *ritual_get_13BarInstancing11m_dataArray(
    BarInstancing *self) {
  return &self->m_dataArray;
}

//  writes the data member QList<BarItemHolder *> BarInstancing::m_dataArray
extern "C" Q_DECL_EXPORT
void ritual_set_13BarInstancing11m_dataArray(
    BarInstancing *self,
    const QList<BarItemHolder *> *value) {
  self->m_dataArray = *value;
}

//  reads the data member int BarInstancing::m_instanceCount
extern "C" Q_DECL_EXPORT
int ritual_get_13BarInstancing15m_instanceCount(BarInstancing *self) {
  return self->m_instanceCount;
}

//  writes the data member int BarInstancing::m_instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_13BarInstancing15m_instanceCount(
    BarInstancing *self,
    int value) {
  self->m_instanceCount = value;
}

//  reads the data member bool BarInstancing::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_13BarInstancing7m_dirty(BarInstancing *self) {
  return self->m_dirty;
}

//  writes the data member bool BarInstancing::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_13BarInstancing7m_dirty(BarInstancing *self, bool value) {
  self->m_dirty = value;
}

//  reads the data member bool BarInstancing::m_transparency
extern "C" Q_DECL_EXPORT
bool ritual_get_13BarInstancing14m_transparency(BarInstancing *self) {
  return self->m_transparency;
}

//  writes the data member bool BarInstancing::m_transparency
extern "C" Q_DECL_EXPORT
void ritual_set_13BarInstancing14m_transparency(
    BarInstancing *self,
    bool value) {
  self->m_transparency = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  QByteArray BarInstancing::getInstanceBuffer(int *instanceCount)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_own_ZN13BarInstancing17getInstanceBufferEPi(
    BarInstancing *self,
    int *instanceCount) {
  return new QByteArray(
      static_cast<OwnBarInstancing *>(self)->OwnBarInstancing::getInstanceBuffer(
          instanceCount));
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
