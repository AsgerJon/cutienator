//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DPhysi
//  cs/6.12.0/QtQuick3DPhysics/private/qabstractcollisionshape_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/private/qabstractcollisionshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtQuick3D/qquick3dobject.h>
#include <cstring>

//  A QAbstractCollisionShape that Python can take functions over in. Every QAbstractCollisionShape
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQAbstractCollisionShapeCall0)(const void *, int *);
typedef bool (*CuteQAbstractCollisionShapeCall1)(const void *, int *);
typedef void (*CuteQAbstractCollisionShapeCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractCollisionShapeCall3)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractCollisionShapeCall4)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractCollisionShapeCall5)(const void *, int *);
typedef void * (*CuteQAbstractCollisionShapeCall6)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQAbstractCollisionShapeCall7)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQAbstractCollisionShapeCall8)(const void *, int *);
typedef void (*CuteQAbstractCollisionShapeCall9)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractCollisionShapeCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractCollisionShapeCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractCollisionShapeCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractCollisionShapeCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractCollisionShapeCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractCollisionShape : public QAbstractCollisionShape {
public:
  using QAbstractCollisionShape::QAbstractCollisionShape;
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

  //  physx::PxGeometry *QAbstractCollisionShape::getPhysXGeometry()
  physx::PxGeometry *getPhysXGeometry() override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractCollisionShapeCall0 call = reinterpret_cast<CuteQAbstractCollisionShapeCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<physx::PxGeometry *>(given);
    }
    return {};
  }

  //  bool QAbstractCollisionShape::isStaticShape() const
  bool isStaticShape() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstractCollisionShapeCall1 call = reinterpret_cast<CuteQAbstractCollisionShapeCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  void QQuick3DNode::markAllDirty()
  void markAllDirty() override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstractCollisionShapeCall2 call = reinterpret_cast<CuteQAbstractCollisionShapeCall2>(taken[2]);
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
      CuteQAbstractCollisionShapeCall3 call = reinterpret_cast<CuteQAbstractCollisionShapeCall3>(taken[3]);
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
      CuteQAbstractCollisionShapeCall4 call = reinterpret_cast<CuteQAbstractCollisionShapeCall4>(taken[4]);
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
      CuteQAbstractCollisionShapeCall5 call = reinterpret_cast<CuteQAbstractCollisionShapeCall5>(taken[5]);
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
      CuteQAbstractCollisionShapeCall6 call = reinterpret_cast<CuteQAbstractCollisionShapeCall6>(taken[6]);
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
      CuteQAbstractCollisionShapeCall7 call = reinterpret_cast<CuteQAbstractCollisionShapeCall7>(taken[7]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuick3DNode::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[8]) {
      int handled = 0;
      CuteQAbstractCollisionShapeCall8 call = reinterpret_cast<CuteQAbstractCollisionShapeCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[9]) {
      int handled = 0;
      CuteQAbstractCollisionShapeCall9 call = reinterpret_cast<CuteQAbstractCollisionShapeCall9>(taken[9]);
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
      CuteQAbstractCollisionShapeCall10 call = reinterpret_cast<CuteQAbstractCollisionShapeCall10>(taken[10]);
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
      CuteQAbstractCollisionShapeCall11 call = reinterpret_cast<CuteQAbstractCollisionShapeCall11>(taken[11]);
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
      CuteQAbstractCollisionShapeCall12 call = reinterpret_cast<CuteQAbstractCollisionShapeCall12>(taken[12]);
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
      CuteQAbstractCollisionShapeCall13 call = reinterpret_cast<CuteQAbstractCollisionShapeCall13>(taken[13]);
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
      CuteQAbstractCollisionShapeCall14 call = reinterpret_cast<CuteQAbstractCollisionShapeCall14>(taken[14]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractCollisionShape::metaObject();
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
    return QAbstractCollisionShape::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractCollisionShape::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QAbstractCollisionShape10metaObjectEv(
    const QAbstractCollisionShape *self) {
  return self->metaObject();
}

//  void *QAbstractCollisionShape::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QAbstractCollisionShape11qt_metacastEPKc(
    QAbstractCollisionShape *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractCollisionShape::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QAbstractCollisionShape11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractCollisionShape *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractCollisionShape::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QAbstractCollisionShape2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractCollisionShape::tr(s, c, n));
}

//  void QAbstractCollisionShape::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractCollisionShape24qt_qmlMarker_uncreatableEv(
    QAbstractCollisionShape *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QAbstractCollisionShape::QAbstractCollisionShape(QQuick3DNode *parent)
extern "C" Q_DECL_EXPORT
QAbstractCollisionShape *ritual_ZN23QAbstractCollisionShapeC1EP12QQuick3DNode(
    QQuick3DNode *parent) {
  return new CuteQAbstractCollisionShape(parent);
}

//  QAbstractCollisionShape::~QAbstractCollisionShape()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractCollisionShapeD1Ev(QAbstractCollisionShape *self) {
  delete self;
}

//  physx::PxGeometry *QAbstractCollisionShape::getPhysXGeometry()
extern "C" Q_DECL_EXPORT
physx::PxGeometry *ritual_ZN23QAbstractCollisionShape16getPhysXGeometryEv(
    QAbstractCollisionShape *self) {
  return self->getPhysXGeometry();
}

//  bool QAbstractCollisionShape::enableDebugDraw() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QAbstractCollisionShape15enableDebugDrawEv(
    const QAbstractCollisionShape *self) {
  return self->enableDebugDraw();
}

//  bool QAbstractCollisionShape::isStaticShape() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QAbstractCollisionShape13isStaticShapeEv(
    const QAbstractCollisionShape *self) {
  return self->isStaticShape();
}

//  void QAbstractCollisionShape::setEnableDebugDraw(bool enableDebugDraw)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractCollisionShape18setEnableDebugDrawEb(
    QAbstractCollisionShape *self,
    bool enableDebugDraw) {
  self->setEnableDebugDraw(enableDebugDraw);
}

//  void QAbstractCollisionShape::enableDebugDrawChanged(bool
//      enableDebugDraw)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractCollisionShape22enableDebugDrawChangedEb(
    QAbstractCollisionShape *self,
    bool enableDebugDraw) {
  self->enableDebugDrawChanged(enableDebugDraw);
}

//  void QAbstractCollisionShape::needsRebuild(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractCollisionShape12needsRebuildEP7QObject(
    QAbstractCollisionShape *self,
    QObject *a0) {
  self->needsRebuild(a0);
}

//  void QAbstractCollisionShape::handleScaleChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QAbstractCollisionShape17handleScaleChangeEv(
    QAbstractCollisionShape *self) {
  self->handleScaleChange();
}

//  a Python function taken by a CuteQAbstractCollisionShape, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractCollisionShape(
    QAbstractCollisionShape *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractCollisionShape *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractCollisionShape, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractCollisionShape() {
  return &QAbstractCollisionShape::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  reads the data member bool QAbstractCollisionShape::m_scaleDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_23QAbstractCollisionShape12m_scaleDirty(
    QAbstractCollisionShape *self) {
  return self->m_scaleDirty;
}

//  writes the data member bool QAbstractCollisionShape::m_scaleDirty
extern "C" Q_DECL_EXPORT
void ritual_set_23QAbstractCollisionShape12m_scaleDirty(
    QAbstractCollisionShape *self,
    bool value) {
  self->m_scaleDirty = value;
}

//  reads the data member QVector3D QAbstractCollisionShape::m_prevScale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_23QAbstractCollisionShape11m_prevScale(
    QAbstractCollisionShape *self) {
  return &self->m_prevScale;
}

//  writes the data member QVector3D QAbstractCollisionShape::m_prevScale
extern "C" Q_DECL_EXPORT
void ritual_set_23QAbstractCollisionShape11m_prevScale(
    QAbstractCollisionShape *self,
    const QVector3D *value) {
  self->m_prevScale = *value;
}

//  reads the data member bool QAbstractCollisionShape::m_enableDebugDraw
extern "C" Q_DECL_EXPORT
bool ritual_get_23QAbstractCollisionShape17m_enableDebugDraw(
    QAbstractCollisionShape *self) {
  return self->m_enableDebugDraw;
}

//  writes the data member bool QAbstractCollisionShape::m_enableDebugDraw
extern "C" Q_DECL_EXPORT
void ritual_set_23QAbstractCollisionShape17m_enableDebugDraw(
    QAbstractCollisionShape *self,
    bool value) {
  self->m_enableDebugDraw = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QAbstractCollisionShape *>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractCollisionShape *> *ritual_list_make_QAbstractCollisionShape_ptr() {
  return new QList<QAbstractCollisionShape *>();
}

//  void QList<QAbstractCollisionShape *>::append(const
//      QAbstractCollisionShape * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractCollisionShape_ptr(
    QList<QAbstractCollisionShape *> *self,
    QAbstractCollisionShape *element) {
  self->append(element);
}

//  qsizetype QList<QAbstractCollisionShape *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractCollisionShape_ptr(
    const QList<QAbstractCollisionShape *> *self) {
  return self->size();
}

//  const QAbstractCollisionShape * &QList<QAbstractCollisionShape
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QAbstractCollisionShape *ritual_list_at_QAbstractCollisionShape_ptr(
    const QList<QAbstractCollisionShape *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QAbstractCollisionShape *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractCollisionShape_ptr(
    QList<QAbstractCollisionShape *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QAbstractCollisionShape *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAbstractCollisionShape_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QAbstractCollisionShape *>>());
}

//  the QMetaSequence of QList<QAbstractCollisionShape *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAbstractCollisionShape_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAbstractCollisionShape *>>());
}
