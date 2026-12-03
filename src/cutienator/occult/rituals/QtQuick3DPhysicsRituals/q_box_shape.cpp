//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qboxshape_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qboxshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qmetaobject.h>
#include <QtQuick3D/qquick3dobject.h>
#include <cstring>

//  A QBoxShape that Python can take functions over in. Every QBoxShape
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQBoxShapeCall0)(const void *, int *);
typedef bool (*CuteQBoxShapeCall1)(const void *, int *);
typedef void (*CuteQBoxShapeCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxShapeCall3)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxShapeCall4)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxShapeCall5)(const void *, int *);
typedef void * (*CuteQBoxShapeCall6)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQBoxShapeCall7)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQBoxShapeCall8)(const void *, int *);
typedef void (*CuteQBoxShapeCall9)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBoxShapeCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBoxShapeCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxShapeCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxShapeCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxShapeCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBoxShape : public QBoxShape {
public:
  using QBoxShape::QBoxShape;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN23QAbstractCollisionShape16getPhysXGeometryEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QAbstractCollisionShape13isStaticShapeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[9] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  physx::PxGeometry *QBoxShape::getPhysXGeometry()
  physx::PxGeometry *getPhysXGeometry() override {
    if (taken[0]) {
      int handled = 0;
      CuteQBoxShapeCall0 call = reinterpret_cast<CuteQBoxShapeCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<physx::PxGeometry *>(given);
    }
    return QBoxShape::getPhysXGeometry();
  }

  //  bool QBoxShape::isStaticShape() const
  bool isStaticShape() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQBoxShapeCall1 call = reinterpret_cast<CuteQBoxShapeCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QBoxShape::isStaticShape();
  }

  //  void QQuick3DNode::markAllDirty()
  void markAllDirty() override {
    if (taken[2]) {
      int handled = 0;
      CuteQBoxShapeCall2 call = reinterpret_cast<CuteQBoxShapeCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DNode::markAllDirty();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QQuick3DNode::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[3]) {
      int handled = 0;
      CuteQBoxShapeCall3 call = reinterpret_cast<CuteQBoxShapeCall3>(taken[3]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QQuick3DNode::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QQuick3DNode::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[4]) {
      int handled = 0;
      CuteQBoxShapeCall4 call = reinterpret_cast<CuteQBoxShapeCall4>(taken[4]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QQuick3DNode::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuick3DNode::componentComplete()
  void componentComplete() override {
    if (taken[5]) {
      int handled = 0;
      CuteQBoxShapeCall5 call = reinterpret_cast<CuteQBoxShapeCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DNode::componentComplete();
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DNode::updateSpatialNode(QSSGRenderGraphObject *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[6]) {
      int handled = 0;
      CuteQBoxShapeCall6 call = reinterpret_cast<CuteQBoxShapeCall6>(taken[6]);
      void * given = call(this, node, &handled);
      if (handled) return static_cast<QSSGRenderGraphObject *>(given);
    }
    return QQuick3DNode::updateSpatialNode(node);
  }

  //  void QQuick3DNode::itemChange(ItemChange a0, const ItemChangeData
  //      &a1)
  void itemChange(
      QQuick3DObject::ItemChange a0,
      const QQuick3DObject::ItemChangeData &a1) override {
    if (taken[7]) {
      int handled = 0;
      CuteQBoxShapeCall7 call = reinterpret_cast<CuteQBoxShapeCall7>(taken[7]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuick3DNode::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[8]) {
      int handled = 0;
      CuteQBoxShapeCall8 call = reinterpret_cast<CuteQBoxShapeCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[9]) {
      int handled = 0;
      CuteQBoxShapeCall9 call = reinterpret_cast<CuteQBoxShapeCall9>(taken[9]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQBoxShapeCall10 call = reinterpret_cast<CuteQBoxShapeCall10>(taken[10]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQBoxShapeCall11 call = reinterpret_cast<CuteQBoxShapeCall11>(taken[11]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQBoxShapeCall12 call = reinterpret_cast<CuteQBoxShapeCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQBoxShapeCall13 call = reinterpret_cast<CuteQBoxShapeCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[14]) {
      int handled = 0;
      CuteQBoxShapeCall14 call = reinterpret_cast<CuteQBoxShapeCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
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
    return cuteClassMeta ? cuteClassMeta : QBoxShape::metaObject();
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
    return QBoxShape::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBoxShape::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QBoxShape10metaObjectEv(
    const QBoxShape *self) {
  return self->metaObject();
}

//  void *QBoxShape::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QBoxShape11qt_metacastEPKc(QBoxShape *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBoxShape::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QBoxShape11qt_metacallEN11QMetaObject4CallEiPPv(
    QBoxShape *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBoxShape::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QBoxShape2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBoxShape::tr(s, c, n));
}

//  QBoxShape::QBoxShape()
extern "C" Q_DECL_EXPORT
QBoxShape *ritual_ZN9QBoxShapeC1Ev() {
  return new CuteQBoxShape();
}

//  QBoxShape::~QBoxShape()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QBoxShapeD1Ev(QBoxShape *self) {
  delete self;
}

//  QVector3D QBoxShape::extents() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK9QBoxShape7extentsEv(const QBoxShape *self) {
  return new QVector3D(self->extents());
}

//  physx::PxGeometry *QBoxShape::getPhysXGeometry()
extern "C" Q_DECL_EXPORT
physx::PxGeometry *ritual_ZN9QBoxShape16getPhysXGeometryEv(QBoxShape *self) {
  return self->getPhysXGeometry();
}

//  bool QBoxShape::isStaticShape() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QBoxShape13isStaticShapeEv(const QBoxShape *self) {
  return self->isStaticShape();
}

//  void QBoxShape::setExtents(QVector3D extents)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QBoxShape10setExtentsE9QVector3D(
    QBoxShape *self,
    const QVector3D *extents) {
  self->setExtents(*extents);
}

//  void QBoxShape::extentsChanged(QVector3D extents)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QBoxShape14extentsChangedE9QVector3D(
    QBoxShape *self,
    const QVector3D *extents) {
  self->extentsChanged(*extents);
}

//  void QBoxShape::updatePhysXGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QBoxShape19updatePhysXGeometryEv(QBoxShape *self) {
  self->updatePhysXGeometry();
}

//  a Python function taken by a CuteQBoxShape, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBoxShape(QBoxShape *self, const char *key, void *call) {
  return static_cast<CuteQBoxShape *>(self)->take(key, call);
}

//  the method list moc wrote for QBoxShape, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBoxShape() {
  return &QBoxShape::staticMetaObject;
}

//  physx::PxGeometry *QBoxShape::getPhysXGeometry()
extern "C" Q_DECL_EXPORT
physx::PxGeometry *ritual_own_ZN9QBoxShape16getPhysXGeometryEv(
    QBoxShape *self) {
  return self->QBoxShape::getPhysXGeometry();
}

//  bool QBoxShape::isStaticShape() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QBoxShape13isStaticShapeEv(const QBoxShape *self) {
  return self->QBoxShape::isStaticShape();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member physx::PxBoxGeometry * QBoxShape::m_physXGeometry
extern "C" Q_DECL_EXPORT
physx::PxBoxGeometry *ritual_get_9QBoxShape15m_physXGeometry(
    QBoxShape *self) {
  return self->m_physXGeometry;
}

//  writes the data member physx::PxBoxGeometry * QBoxShape::m_physXGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_9QBoxShape15m_physXGeometry(
    QBoxShape *self,
    physx::PxBoxGeometry *value) {
  self->m_physXGeometry = value;
}

//  reads the data member QVector3D QBoxShape::m_extents
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_9QBoxShape9m_extents(QBoxShape *self) {
  return &self->m_extents;
}

//  writes the data member QVector3D QBoxShape::m_extents
extern "C" Q_DECL_EXPORT
void ritual_set_9QBoxShape9m_extents(
    QBoxShape *self,
    const QVector3D *value) {
  self->m_extents = *value;
}
