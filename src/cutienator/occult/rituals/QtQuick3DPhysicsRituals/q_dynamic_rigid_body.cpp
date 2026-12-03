//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qdynamicrigidbody_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qdynamicrigidbody_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qmetaobject.h>
#include <QtQuick3D/qquick3dobject.h>
#include <cstring>

//  A QDynamicRigidBody that Python can take functions over in. Every QDynamicRigidBody
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQDynamicRigidBodyCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDynamicRigidBodyCall1)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDynamicRigidBodyCall2)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQDynamicRigidBodyCall3)(const void *, int *);
typedef void * (*CuteQDynamicRigidBodyCall4)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQDynamicRigidBodyCall5)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQDynamicRigidBodyCall6)(const void *, int *);
typedef void (*CuteQDynamicRigidBodyCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDynamicRigidBodyCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDynamicRigidBodyCall9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDynamicRigidBodyCall10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDynamicRigidBodyCall11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDynamicRigidBodyCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDynamicRigidBody : public QDynamicRigidBody {
public:
  using QDynamicRigidBody::QDynamicRigidBody;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[7] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQuick3DNode::markAllDirty()
  void markAllDirty() override {
    if (taken[0]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall0 call = reinterpret_cast<CuteQDynamicRigidBodyCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DNode::markAllDirty();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QQuick3DNode::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[1]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall1 call = reinterpret_cast<CuteQDynamicRigidBodyCall1>(taken[1]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QQuick3DNode::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QQuick3DNode::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[2]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall2 call = reinterpret_cast<CuteQDynamicRigidBodyCall2>(taken[2]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QQuick3DNode::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuick3DNode::componentComplete()
  void componentComplete() override {
    if (taken[3]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall3 call = reinterpret_cast<CuteQDynamicRigidBodyCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DNode::componentComplete();
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DNode::updateSpatialNode(QSSGRenderGraphObject *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[4]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall4 call = reinterpret_cast<CuteQDynamicRigidBodyCall4>(taken[4]);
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
    if (taken[5]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall5 call = reinterpret_cast<CuteQDynamicRigidBodyCall5>(taken[5]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuick3DNode::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[6]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall6 call = reinterpret_cast<CuteQDynamicRigidBodyCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[7]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall7 call = reinterpret_cast<CuteQDynamicRigidBodyCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall8 call = reinterpret_cast<CuteQDynamicRigidBodyCall8>(taken[8]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall9 call = reinterpret_cast<CuteQDynamicRigidBodyCall9>(taken[9]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall10 call = reinterpret_cast<CuteQDynamicRigidBodyCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall11 call = reinterpret_cast<CuteQDynamicRigidBodyCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQDynamicRigidBodyCall12 call = reinterpret_cast<CuteQDynamicRigidBodyCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QDynamicRigidBody::metaObject();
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
    return QDynamicRigidBody::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDynamicRigidBody::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QDynamicRigidBody10metaObjectEv(
    const QDynamicRigidBody *self) {
  return self->metaObject();
}

//  void *QDynamicRigidBody::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QDynamicRigidBody11qt_metacastEPKc(
    QDynamicRigidBody *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDynamicRigidBody::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QDynamicRigidBody11qt_metacallEN11QMetaObject4CallEiPPv(
    QDynamicRigidBody *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDynamicRigidBody::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QDynamicRigidBody2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDynamicRigidBody::tr(s, c, n));
}

//  QDynamicRigidBody::QDynamicRigidBody()
extern "C" Q_DECL_EXPORT
QDynamicRigidBody *ritual_ZN17QDynamicRigidBodyC1Ev() {
  return new CuteQDynamicRigidBody();
}

//  QDynamicRigidBody::~QDynamicRigidBody()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBodyD1Ev(QDynamicRigidBody *self) {
  delete self;
}

//  float QDynamicRigidBody::mass() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK17QDynamicRigidBody4massEv(const QDynamicRigidBody *self) {
  return self->mass();
}

//  void QDynamicRigidBody::setMass(float mass)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody7setMassEf(
    QDynamicRigidBody *self,
    float mass) {
  self->setMass(mass);
}

//  float QDynamicRigidBody::density() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK17QDynamicRigidBody7densityEv(
    const QDynamicRigidBody *self) {
  return self->density();
}

//  void QDynamicRigidBody::setDensity(float density)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody10setDensityEf(
    QDynamicRigidBody *self,
    float density) {
  self->setDensity(density);
}

//  bool QDynamicRigidBody::isKinematic() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QDynamicRigidBody11isKinematicEv(
    const QDynamicRigidBody *self) {
  return self->isKinematic();
}

//  void QDynamicRigidBody::setIsKinematic(bool isKinematic)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody14setIsKinematicEb(
    QDynamicRigidBody *self,
    bool isKinematic) {
  self->setIsKinematic(isKinematic);
}

//  AxisLock QDynamicRigidBody::linearAxisLock() const
extern "C" Q_DECL_EXPORT
QDynamicRigidBody::AxisLock ritual_ZNK17QDynamicRigidBody14linearAxisLockEv(
    const QDynamicRigidBody *self) {
  return self->linearAxisLock();
}

//  void QDynamicRigidBody::setLinearAxisLock(AxisLock newAxisLockLinear)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody17setLinearAxisLockENS_8AxisLockE(
    QDynamicRigidBody *self,
    QDynamicRigidBody::AxisLock newAxisLockLinear) {
  self->setLinearAxisLock(newAxisLockLinear);
}

//  AxisLock QDynamicRigidBody::angularAxisLock() const
extern "C" Q_DECL_EXPORT
QDynamicRigidBody::AxisLock ritual_ZNK17QDynamicRigidBody15angularAxisLockEv(
    const QDynamicRigidBody *self) {
  return self->angularAxisLock();
}

//  void QDynamicRigidBody::setAngularAxisLock(AxisLock newAxisLockAngular)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody18setAngularAxisLockENS_8AxisLockE(
    QDynamicRigidBody *self,
    QDynamicRigidBody::AxisLock newAxisLockAngular) {
  self->setAngularAxisLock(newAxisLockAngular);
}

//  bool QDynamicRigidBody::gravityEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QDynamicRigidBody14gravityEnabledEv(
    const QDynamicRigidBody *self) {
  return self->gravityEnabled();
}

//  void QDynamicRigidBody::setGravityEnabled(bool gravityEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody17setGravityEnabledEb(
    QDynamicRigidBody *self,
    bool gravityEnabled) {
  self->setGravityEnabled(gravityEnabled);
}

//  void QDynamicRigidBody::applyCentralForce(const QVector3D &force)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody17applyCentralForceERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *force) {
  self->applyCentralForce(*force);
}

//  void QDynamicRigidBody::applyForce(const QVector3D &force, const
//      QVector3D &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody10applyForceERK9QVector3DS2_(
    QDynamicRigidBody *self,
    const QVector3D *force,
    const QVector3D *position) {
  self->applyForce(*force, *position);
}

//  void QDynamicRigidBody::applyTorque(const QVector3D &torque)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody11applyTorqueERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *torque) {
  self->applyTorque(*torque);
}

//  void QDynamicRigidBody::applyCentralImpulse(const QVector3D &impulse)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody19applyCentralImpulseERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *impulse) {
  self->applyCentralImpulse(*impulse);
}

//  void QDynamicRigidBody::applyImpulse(const QVector3D &impulse, const
//      QVector3D &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody12applyImpulseERK9QVector3DS2_(
    QDynamicRigidBody *self,
    const QVector3D *impulse,
    const QVector3D *position) {
  self->applyImpulse(*impulse, *position);
}

//  void QDynamicRigidBody::applyTorqueImpulse(const QVector3D &impulse)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody18applyTorqueImpulseERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *impulse) {
  self->applyTorqueImpulse(*impulse);
}

//  void QDynamicRigidBody::setAngularVelocity(const QVector3D
//      &angularVelocity)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody18setAngularVelocityERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *angularVelocity) {
  self->setAngularVelocity(*angularVelocity);
}

//  void QDynamicRigidBody::setLinearVelocity(const QVector3D
//      &linearVelocity)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody17setLinearVelocityERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *linearVelocity) {
  self->setLinearVelocity(*linearVelocity);
}

//  void QDynamicRigidBody::reset(const QVector3D &position, const QVector3D
//      &eulerRotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody5resetERK9QVector3DS2_(
    QDynamicRigidBody *self,
    const QVector3D *position,
    const QVector3D *eulerRotation) {
  self->reset(*position, *eulerRotation);
}

//  QQueue<QPhysicsCommand *> &QDynamicRigidBody::commandQueue()
extern "C" Q_DECL_EXPORT
QQueue<QPhysicsCommand *> *ritual_ZN17QDynamicRigidBody12commandQueueEv(
    QDynamicRigidBody *self) {
  return &(self->commandQueue());
}

//  void QDynamicRigidBody::updateDefaultDensity(float defaultDensity)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody20updateDefaultDensityEf(
    QDynamicRigidBody *self,
    float defaultDensity) {
  self->updateDefaultDensity(defaultDensity);
}

//  MassMode QDynamicRigidBody::massMode() const
extern "C" Q_DECL_EXPORT
QDynamicRigidBody::MassMode ritual_ZNK17QDynamicRigidBody8massModeEv(
    const QDynamicRigidBody *self) {
  return self->massMode();
}

//  void QDynamicRigidBody::setMassMode(const MassMode newMassMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody11setMassModeENS_8MassModeE(
    QDynamicRigidBody *self,
    const QDynamicRigidBody::MassMode *newMassMode) {
  self->setMassMode(*newMassMode);
}

//  const QVector3D &QDynamicRigidBody::inertiaTensor() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK17QDynamicRigidBody13inertiaTensorEv(
    const QDynamicRigidBody *self) {
  return new QVector3D(self->inertiaTensor());
}

//  void QDynamicRigidBody::setInertiaTensor(const QVector3D
//      &newInertiaTensor)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody16setInertiaTensorERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *newInertiaTensor) {
  self->setInertiaTensor(*newInertiaTensor);
}

//  const QVector3D &QDynamicRigidBody::centerOfMassPosition() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK17QDynamicRigidBody20centerOfMassPositionEv(
    const QDynamicRigidBody *self) {
  return new QVector3D(self->centerOfMassPosition());
}

//  void QDynamicRigidBody::setCenterOfMassPosition(const QVector3D
//      &newCenterOfMassPosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody23setCenterOfMassPositionERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *newCenterOfMassPosition) {
  self->setCenterOfMassPosition(*newCenterOfMassPosition);
}

//  const QQuaternion &QDynamicRigidBody::centerOfMassRotation() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK17QDynamicRigidBody20centerOfMassRotationEv(
    const QDynamicRigidBody *self) {
  return new QQuaternion(self->centerOfMassRotation());
}

//  void QDynamicRigidBody::setCenterOfMassRotation(const QQuaternion
//      &newCenterOfMassRotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody23setCenterOfMassRotationERK11QQuaternion(
    QDynamicRigidBody *self,
    const QQuaternion *newCenterOfMassRotation) {
  self->setCenterOfMassRotation(*newCenterOfMassRotation);
}

//  const QList<float> &QDynamicRigidBody::readInertiaMatrix() const
extern "C" Q_DECL_EXPORT
const QList<float> *ritual_ZNK17QDynamicRigidBody17readInertiaMatrixEv(
    const QDynamicRigidBody *self) {
  return &(self->readInertiaMatrix());
}

//  void QDynamicRigidBody::setInertiaMatrix(const QList<float>
//      &newInertiaMatrix)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody16setInertiaMatrixERK5QListIfE(
    QDynamicRigidBody *self,
    const QList<float> *newInertiaMatrix) {
  self->setInertiaMatrix(*newInertiaMatrix);
}

//  const QMatrix3x3 &QDynamicRigidBody::inertiaMatrix() const
extern "C" Q_DECL_EXPORT
const QMatrix3x3 *ritual_ZNK17QDynamicRigidBody13inertiaMatrixEv(
    const QDynamicRigidBody *self) {
  return &(self->inertiaMatrix());
}

//  void QDynamicRigidBody::setKinematicPosition(const QVector3D &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody20setKinematicPositionERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *position) {
  self->setKinematicPosition(*position);
}

//  QVector3D QDynamicRigidBody::kinematicPosition() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK17QDynamicRigidBody17kinematicPositionEv(
    const QDynamicRigidBody *self) {
  return new QVector3D(self->kinematicPosition());
}

//  void QDynamicRigidBody::setKinematicRotation(const QQuaternion &rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody20setKinematicRotationERK11QQuaternion(
    QDynamicRigidBody *self,
    const QQuaternion *rotation) {
  self->setKinematicRotation(*rotation);
}

//  QQuaternion QDynamicRigidBody::kinematicRotation() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK17QDynamicRigidBody17kinematicRotationEv(
    const QDynamicRigidBody *self) {
  return new QQuaternion(self->kinematicRotation());
}

//  void QDynamicRigidBody::setKinematicEulerRotation(const QVector3D
//      &rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody25setKinematicEulerRotationERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *rotation) {
  self->setKinematicEulerRotation(*rotation);
}

//  QVector3D QDynamicRigidBody::kinematicEulerRotation() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK17QDynamicRigidBody22kinematicEulerRotationEv(
    const QDynamicRigidBody *self) {
  return new QVector3D(self->kinematicEulerRotation());
}

//  void QDynamicRigidBody::setKinematicPivot(const QVector3D &pivot)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody17setKinematicPivotERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *pivot) {
  self->setKinematicPivot(*pivot);
}

//  QVector3D QDynamicRigidBody::kinematicPivot() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK17QDynamicRigidBody14kinematicPivotEv(
    const QDynamicRigidBody *self) {
  return new QVector3D(self->kinematicPivot());
}

//  void QDynamicRigidBody::setIsSleeping(bool newIsSleeping)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody13setIsSleepingEb(
    QDynamicRigidBody *self,
    bool newIsSleeping) {
  self->setIsSleeping(newIsSleeping);
}

//  bool QDynamicRigidBody::isSleeping() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QDynamicRigidBody10isSleepingEv(
    const QDynamicRigidBody *self) {
  return self->isSleeping();
}

//  QAbstractPhysXNode *QDynamicRigidBody::createPhysXBackend()
extern "C" Q_DECL_EXPORT
QAbstractPhysXNode *ritual_ZN17QDynamicRigidBody18createPhysXBackendEv(
    QDynamicRigidBody *self) {
  return self->createPhysXBackend();
}

//  void QDynamicRigidBody::massChanged(float mass)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody11massChangedEf(
    QDynamicRigidBody *self,
    float mass) {
  self->massChanged(mass);
}

//  void QDynamicRigidBody::densityChanged(float density)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody14densityChangedEf(
    QDynamicRigidBody *self,
    float density) {
  self->densityChanged(density);
}

//  void QDynamicRigidBody::isKinematicChanged(bool isKinematic)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody18isKinematicChangedEb(
    QDynamicRigidBody *self,
    bool isKinematic) {
  self->isKinematicChanged(isKinematic);
}

//  void QDynamicRigidBody::linearAxisLockChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody21linearAxisLockChangedEv(
    QDynamicRigidBody *self) {
  self->linearAxisLockChanged();
}

//  void QDynamicRigidBody::angularAxisLockChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody22angularAxisLockChangedEv(
    QDynamicRigidBody *self) {
  self->angularAxisLockChanged();
}

//  void QDynamicRigidBody::gravityEnabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody21gravityEnabledChangedEv(
    QDynamicRigidBody *self) {
  self->gravityEnabledChanged();
}

//  void QDynamicRigidBody::massModeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody15massModeChangedEv(
    QDynamicRigidBody *self) {
  self->massModeChanged();
}

//  void QDynamicRigidBody::inertiaTensorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody20inertiaTensorChangedEv(
    QDynamicRigidBody *self) {
  self->inertiaTensorChanged();
}

//  void QDynamicRigidBody::centerOfMassPositionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody27centerOfMassPositionChangedEv(
    QDynamicRigidBody *self) {
  self->centerOfMassPositionChanged();
}

//  void QDynamicRigidBody::centerOfMassRotationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody27centerOfMassRotationChangedEv(
    QDynamicRigidBody *self) {
  self->centerOfMassRotationChanged();
}

//  void QDynamicRigidBody::inertiaMatrixChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody20inertiaMatrixChangedEv(
    QDynamicRigidBody *self) {
  self->inertiaMatrixChanged();
}

//  void QDynamicRigidBody::kinematicPositionChanged(const QVector3D
//      &kinematicPosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody24kinematicPositionChangedERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *kinematicPosition) {
  self->kinematicPositionChanged(*kinematicPosition);
}

//  void QDynamicRigidBody::kinematicRotationChanged(const QQuaternion
//      &kinematicRotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody24kinematicRotationChangedERK11QQuaternion(
    QDynamicRigidBody *self,
    const QQuaternion *kinematicRotation) {
  self->kinematicRotationChanged(*kinematicRotation);
}

//  void QDynamicRigidBody::kinematicEulerRotationChanged(const QVector3D
//      &kinematicEulerRotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody29kinematicEulerRotationChangedERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *kinematicEulerRotation) {
  self->kinematicEulerRotationChanged(*kinematicEulerRotation);
}

//  void QDynamicRigidBody::kinematicPivotChanged(const QVector3D
//      &kinematicPivot)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody21kinematicPivotChangedERK9QVector3D(
    QDynamicRigidBody *self,
    const QVector3D *kinematicPivot) {
  self->kinematicPivotChanged(*kinematicPivot);
}

//  void QDynamicRigidBody::isSleepingChanged(bool isSleeping)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDynamicRigidBody17isSleepingChangedEb(
    QDynamicRigidBody *self,
    bool isSleeping) {
  self->isSleepingChanged(isSleeping);
}

//  a Python function taken by a CuteQDynamicRigidBody, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDynamicRigidBody(
    QDynamicRigidBody *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDynamicRigidBody *>(self)->take(key, call);
}

//  the method list moc wrote for QDynamicRigidBody, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDynamicRigidBody() {
  return &QDynamicRigidBody::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgutils_p.h>
#include <QtCore/qlist.h>

//  reads the data member float QDynamicRigidBody::m_mass
extern "C" Q_DECL_EXPORT
float ritual_get_17QDynamicRigidBody6m_mass(QDynamicRigidBody *self) {
  return self->m_mass;
}

//  writes the data member float QDynamicRigidBody::m_mass
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody6m_mass(
    QDynamicRigidBody *self,
    float value) {
  self->m_mass = value;
}

//  reads the data member float QDynamicRigidBody::m_density
extern "C" Q_DECL_EXPORT
float ritual_get_17QDynamicRigidBody9m_density(QDynamicRigidBody *self) {
  return self->m_density;
}

//  writes the data member float QDynamicRigidBody::m_density
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody9m_density(
    QDynamicRigidBody *self,
    float value) {
  self->m_density = value;
}

//  reads the data member QVector3D QDynamicRigidBody::m_centerOfMassPosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_17QDynamicRigidBody22m_centerOfMassPosition(
    QDynamicRigidBody *self) {
  return &self->m_centerOfMassPosition;
}

//  writes the data member QVector3D
//      QDynamicRigidBody::m_centerOfMassPosition
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody22m_centerOfMassPosition(
    QDynamicRigidBody *self,
    const QVector3D *value) {
  self->m_centerOfMassPosition = *value;
}

//  reads the data member QQuaternion
//      QDynamicRigidBody::m_centerOfMassRotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_17QDynamicRigidBody22m_centerOfMassRotation(
    QDynamicRigidBody *self) {
  return &self->m_centerOfMassRotation;
}

//  writes the data member QQuaternion
//      QDynamicRigidBody::m_centerOfMassRotation
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody22m_centerOfMassRotation(
    QDynamicRigidBody *self,
    const QQuaternion *value) {
  self->m_centerOfMassRotation = *value;
}

//  reads the data member QList<float> QDynamicRigidBody::m_inertiaMatrixList
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_17QDynamicRigidBody19m_inertiaMatrixList(
    QDynamicRigidBody *self) {
  return &self->m_inertiaMatrixList;
}

//  writes the data member QList<float>
//      QDynamicRigidBody::m_inertiaMatrixList
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody19m_inertiaMatrixList(
    QDynamicRigidBody *self,
    const QList<float> *value) {
  self->m_inertiaMatrixList = *value;
}

//  reads the data member QVector3D QDynamicRigidBody::m_inertiaTensor
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_17QDynamicRigidBody15m_inertiaTensor(
    QDynamicRigidBody *self) {
  return &self->m_inertiaTensor;
}

//  writes the data member QVector3D QDynamicRigidBody::m_inertiaTensor
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody15m_inertiaTensor(
    QDynamicRigidBody *self,
    const QVector3D *value) {
  self->m_inertiaTensor = *value;
}

//  reads the data member bool QDynamicRigidBody::m_isKinematic
extern "C" Q_DECL_EXPORT
bool ritual_get_17QDynamicRigidBody13m_isKinematic(QDynamicRigidBody *self) {
  return self->m_isKinematic;
}

//  writes the data member bool QDynamicRigidBody::m_isKinematic
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody13m_isKinematic(
    QDynamicRigidBody *self,
    bool value) {
  self->m_isKinematic = value;
}

//  reads the data member AxisLock QDynamicRigidBody::m_linearAxisLock
extern "C" Q_DECL_EXPORT
QDynamicRigidBody::AxisLock ritual_get_17QDynamicRigidBody16m_linearAxisLock(
    QDynamicRigidBody *self) {
  return self->m_linearAxisLock;
}

//  writes the data member AxisLock QDynamicRigidBody::m_linearAxisLock
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody16m_linearAxisLock(
    QDynamicRigidBody *self,
    QDynamicRigidBody::AxisLock value) {
  self->m_linearAxisLock = value;
}

//  reads the data member AxisLock QDynamicRigidBody::m_angularAxisLock
extern "C" Q_DECL_EXPORT
QDynamicRigidBody::AxisLock ritual_get_17QDynamicRigidBody17m_angularAxisLock(
    QDynamicRigidBody *self) {
  return self->m_angularAxisLock;
}

//  writes the data member AxisLock QDynamicRigidBody::m_angularAxisLock
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody17m_angularAxisLock(
    QDynamicRigidBody *self,
    QDynamicRigidBody::AxisLock value) {
  self->m_angularAxisLock = value;
}

//  reads the data member bool QDynamicRigidBody::m_gravityEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_17QDynamicRigidBody16m_gravityEnabled(
    QDynamicRigidBody *self) {
  return self->m_gravityEnabled;
}

//  writes the data member bool QDynamicRigidBody::m_gravityEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody16m_gravityEnabled(
    QDynamicRigidBody *self,
    bool value) {
  self->m_gravityEnabled = value;
}

//  reads the data member MassMode QDynamicRigidBody::m_massMode
extern "C" Q_DECL_EXPORT
QDynamicRigidBody::MassMode ritual_get_17QDynamicRigidBody10m_massMode(
    QDynamicRigidBody *self) {
  return self->m_massMode;
}

//  writes the data member MassMode QDynamicRigidBody::m_massMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody10m_massMode(
    QDynamicRigidBody *self,
    QDynamicRigidBody::MassMode value) {
  self->m_massMode = value;
}

//  reads the data member QVector3D QDynamicRigidBody::m_kinematicPosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_17QDynamicRigidBody19m_kinematicPosition(
    QDynamicRigidBody *self) {
  return &self->m_kinematicPosition;
}

//  writes the data member QVector3D QDynamicRigidBody::m_kinematicPosition
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody19m_kinematicPosition(
    QDynamicRigidBody *self,
    const QVector3D *value) {
  self->m_kinematicPosition = *value;
}

//  reads the data member RotationData QDynamicRigidBody::m_kinematicRotation
extern "C" Q_DECL_EXPORT
RotationData *ritual_get_17QDynamicRigidBody19m_kinematicRotation(
    QDynamicRigidBody *self) {
  return &self->m_kinematicRotation;
}

//  writes the data member RotationData
//      QDynamicRigidBody::m_kinematicRotation
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody19m_kinematicRotation(
    QDynamicRigidBody *self,
    const RotationData *value) {
  self->m_kinematicRotation = *value;
}

//  reads the data member QVector3D QDynamicRigidBody::m_kinematicPivot
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_17QDynamicRigidBody16m_kinematicPivot(
    QDynamicRigidBody *self) {
  return &self->m_kinematicPivot;
}

//  writes the data member QVector3D QDynamicRigidBody::m_kinematicPivot
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody16m_kinematicPivot(
    QDynamicRigidBody *self,
    const QVector3D *value) {
  self->m_kinematicPivot = *value;
}

//  reads the data member bool QDynamicRigidBody::m_isSleeping
extern "C" Q_DECL_EXPORT
bool ritual_get_17QDynamicRigidBody12m_isSleeping(QDynamicRigidBody *self) {
  return self->m_isSleeping;
}

//  writes the data member bool QDynamicRigidBody::m_isSleeping
extern "C" Q_DECL_EXPORT
void ritual_set_17QDynamicRigidBody12m_isSleeping(
    QDynamicRigidBody *self,
    bool value) {
  self->m_isSleeping = value;
}
