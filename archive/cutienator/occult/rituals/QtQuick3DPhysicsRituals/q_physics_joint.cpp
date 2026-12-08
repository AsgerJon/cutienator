//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qjoint_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/private/qjoint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QPhysicsJoint that Python can take functions over in. Every QPhysicsJoint
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQPhysicsJointCall0)(const void *, physx::PxRigidActor *, physx::PxRigidActor *, const physx::PxTransform *, const physx::PxTransform *, int *);
typedef void (*CuteQPhysicsJointCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPhysicsJointCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPhysicsJointCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPhysicsJointCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPhysicsJointCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPhysicsJointCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPhysicsJointCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPhysicsJointCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPhysicsJoint : public QPhysicsJoint {
public:
  using QPhysicsJoint::QPhysicsJoint;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13QPhysicsJoint16createPhysxJointEPN5physx12PxRigidActorES2_RKNS0_11PxTransformES5_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QPhysicsJoint18setJointPropertiesEv")) {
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

  //  physx::PxJoint *QPhysicsJoint::createPhysxJoint(physx::PxRigidActor
  //      *actorA, physx::PxRigidActor *actorB, const physx::PxTransform
  //      &trfA, const physx::PxTransform &trfB)
  physx::PxJoint *createPhysxJoint(
      physx::PxRigidActor *actorA,
      physx::PxRigidActor *actorB,
      const physx::PxTransform &trfA,
      const physx::PxTransform &trfB) override {
    if (taken[0]) {
      int handled = 0;
      CuteQPhysicsJointCall0 call = reinterpret_cast<CuteQPhysicsJointCall0>(taken[0]);
      void * given = call(this, actorA, actorB, &trfA, &trfB, &handled);
      if (handled) return static_cast<physx::PxJoint *>(given);
    }
    return nullptr;
  }

  //  void QPhysicsJoint::setJointProperties()
  void setJointProperties() override {
    if (taken[1]) {
      int handled = 0;
      CuteQPhysicsJointCall1 call = reinterpret_cast<CuteQPhysicsJointCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQPhysicsJointCall2 call = reinterpret_cast<CuteQPhysicsJointCall2>(taken[2]);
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
      CuteQPhysicsJointCall3 call = reinterpret_cast<CuteQPhysicsJointCall3>(taken[3]);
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
      CuteQPhysicsJointCall4 call = reinterpret_cast<CuteQPhysicsJointCall4>(taken[4]);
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
      CuteQPhysicsJointCall5 call = reinterpret_cast<CuteQPhysicsJointCall5>(taken[5]);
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
      CuteQPhysicsJointCall6 call = reinterpret_cast<CuteQPhysicsJointCall6>(taken[6]);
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
      CuteQPhysicsJointCall7 call = reinterpret_cast<CuteQPhysicsJointCall7>(taken[7]);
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
      CuteQPhysicsJointCall8 call = reinterpret_cast<CuteQPhysicsJointCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QPhysicsJoint::metaObject();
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
    return QPhysicsJoint::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPhysicsJoint::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QPhysicsJoint10metaObjectEv(
    const QPhysicsJoint *self) {
  return self->metaObject();
}

//  void *QPhysicsJoint::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QPhysicsJoint11qt_metacastEPKc(
    QPhysicsJoint *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPhysicsJoint::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QPhysicsJoint11qt_metacallEN11QMetaObject4CallEiPPv(
    QPhysicsJoint *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPhysicsJoint::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QPhysicsJoint2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPhysicsJoint::tr(s, c, n));
}

//  void QPhysicsJoint::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint24qt_qmlMarker_uncreatableEv(
    QPhysicsJoint *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QPhysicsJoint::~QPhysicsJoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJointD1Ev(QPhysicsJoint *self) {
  delete self;
}

//  QAbstractPhysicsBody *QPhysicsJoint::bodyA() const
extern "C" Q_DECL_EXPORT
QAbstractPhysicsBody *ritual_ZNK13QPhysicsJoint5bodyAEv(
    const QPhysicsJoint *self) {
  return self->bodyA();
}

//  void QPhysicsJoint::setBodyA(QAbstractPhysicsBody *newBodyA)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint8setBodyAEP20QAbstractPhysicsBody(
    QPhysicsJoint *self,
    QAbstractPhysicsBody *newBodyA) {
  self->setBodyA(newBodyA);
}

//  QAbstractPhysicsBody *QPhysicsJoint::bodyB() const
extern "C" Q_DECL_EXPORT
QAbstractPhysicsBody *ritual_ZNK13QPhysicsJoint5bodyBEv(
    const QPhysicsJoint *self) {
  return self->bodyB();
}

//  void QPhysicsJoint::setBodyB(QAbstractPhysicsBody *newBodyB)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint8setBodyBEP20QAbstractPhysicsBody(
    QPhysicsJoint *self,
    QAbstractPhysicsBody *newBodyB) {
  self->setBodyB(newBodyB);
}

//  QVector3D QPhysicsJoint::positionA() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK13QPhysicsJoint9positionAEv(const QPhysicsJoint *self) {
  return new QVector3D(self->positionA());
}

//  void QPhysicsJoint::setPositionA(const QVector3D &newPositionA)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint12setPositionAERK9QVector3D(
    QPhysicsJoint *self,
    const QVector3D *newPositionA) {
  self->setPositionA(*newPositionA);
}

//  QVector3D QPhysicsJoint::positionB() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK13QPhysicsJoint9positionBEv(const QPhysicsJoint *self) {
  return new QVector3D(self->positionB());
}

//  void QPhysicsJoint::setPositionB(const QVector3D &newPositionB)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint12setPositionBERK9QVector3D(
    QPhysicsJoint *self,
    const QVector3D *newPositionB) {
  self->setPositionB(*newPositionB);
}

//  QQuaternion QPhysicsJoint::orientationA() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK13QPhysicsJoint12orientationAEv(
    const QPhysicsJoint *self) {
  return new QQuaternion(self->orientationA());
}

//  void QPhysicsJoint::setOrientationA(const QQuaternion &newOrientationA)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint15setOrientationAERK11QQuaternion(
    QPhysicsJoint *self,
    const QQuaternion *newOrientationA) {
  self->setOrientationA(*newOrientationA);
}

//  QQuaternion QPhysicsJoint::orientationB() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK13QPhysicsJoint12orientationBEv(
    const QPhysicsJoint *self) {
  return new QQuaternion(self->orientationB());
}

//  void QPhysicsJoint::setOrientationB(const QQuaternion &newOrientationB)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint15setOrientationBERK11QQuaternion(
    QPhysicsJoint *self,
    const QQuaternion *newOrientationB) {
  self->setOrientationB(*newOrientationB);
}

//  void QPhysicsJoint::updatePhysXBackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint18updatePhysXBackendEv(QPhysicsJoint *self) {
  self->updatePhysXBackend();
}

//  physx::PxJoint *QPhysicsJoint::getPhysXBackend() const
extern "C" Q_DECL_EXPORT
physx::PxJoint *ritual_ZNK13QPhysicsJoint15getPhysXBackendEv(
    const QPhysicsJoint *self) {
  return self->getPhysXBackend();
}

//  void QPhysicsJoint::bodyAChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint12bodyAChangedEv(QPhysicsJoint *self) {
  self->bodyAChanged();
}

//  void QPhysicsJoint::bodyBChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint12bodyBChangedEv(QPhysicsJoint *self) {
  self->bodyBChanged();
}

//  void QPhysicsJoint::positionAChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint16positionAChangedEv(QPhysicsJoint *self) {
  self->positionAChanged();
}

//  void QPhysicsJoint::positionBChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint16positionBChangedEv(QPhysicsJoint *self) {
  self->positionBChanged();
}

//  void QPhysicsJoint::orientationAChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint19orientationAChangedEv(QPhysicsJoint *self) {
  self->orientationAChanged();
}

//  void QPhysicsJoint::orientationBChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint19orientationBChangedEv(QPhysicsJoint *self) {
  self->orientationBChanged();
}

//  physx::PxJoint *QPhysicsJoint::createPhysxJoint(physx::PxRigidActor
//      *actorA, physx::PxRigidActor *actorB, const physx::PxTransform &trfA,
//      const physx::PxTransform &trfB)
extern "C" Q_DECL_EXPORT
physx::PxJoint *ritual_ZN13QPhysicsJoint16createPhysxJointEPN5physx12PxRigidActorES2_RKNS0_11PxTransformES5_(
    QPhysicsJoint *self,
    physx::PxRigidActor *actorA,
    physx::PxRigidActor *actorB,
    const physx::PxTransform *trfA,
    const physx::PxTransform *trfB) {
  return self->createPhysxJoint(actorA, actorB, *trfA, *trfB);
}

//  void QPhysicsJoint::setJointProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint18setJointPropertiesEv(QPhysicsJoint *self) {
  self->setJointProperties();
}

//  void QPhysicsJoint::onBodyDestroyed(QObject *body)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsJoint15onBodyDestroyedEP7QObject(
    QPhysicsJoint *self,
    QObject *body) {
  self->onBodyDestroyed(body);
}

//  a Python function taken by a CuteQPhysicsJoint, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPhysicsJoint(
    QPhysicsJoint *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPhysicsJoint *>(self)->take(key, call);
}

//  the method list moc wrote for QPhysicsJoint, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPhysicsJoint() {
  return &QPhysicsJoint::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QAbstractPhysicsBody * QPhysicsJoint::m_bodyA
extern "C" Q_DECL_EXPORT
QAbstractPhysicsBody *ritual_get_13QPhysicsJoint7m_bodyA(
    QPhysicsJoint *self) {
  return self->m_bodyA;
}

//  writes the data member QAbstractPhysicsBody * QPhysicsJoint::m_bodyA
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsJoint7m_bodyA(
    QPhysicsJoint *self,
    QAbstractPhysicsBody *value) {
  self->m_bodyA = value;
}

//  reads the data member QAbstractPhysicsBody * QPhysicsJoint::m_bodyB
extern "C" Q_DECL_EXPORT
QAbstractPhysicsBody *ritual_get_13QPhysicsJoint7m_bodyB(
    QPhysicsJoint *self) {
  return self->m_bodyB;
}

//  writes the data member QAbstractPhysicsBody * QPhysicsJoint::m_bodyB
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsJoint7m_bodyB(
    QPhysicsJoint *self,
    QAbstractPhysicsBody *value) {
  self->m_bodyB = value;
}

//  reads the data member QVector3D QPhysicsJoint::m_positionA
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QPhysicsJoint11m_positionA(QPhysicsJoint *self) {
  return &self->m_positionA;
}

//  writes the data member QVector3D QPhysicsJoint::m_positionA
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsJoint11m_positionA(
    QPhysicsJoint *self,
    const QVector3D *value) {
  self->m_positionA = *value;
}

//  reads the data member QVector3D QPhysicsJoint::m_positionB
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QPhysicsJoint11m_positionB(QPhysicsJoint *self) {
  return &self->m_positionB;
}

//  writes the data member QVector3D QPhysicsJoint::m_positionB
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsJoint11m_positionB(
    QPhysicsJoint *self,
    const QVector3D *value) {
  self->m_positionB = *value;
}

//  reads the data member QQuaternion QPhysicsJoint::m_orientationA
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_13QPhysicsJoint14m_orientationA(
    QPhysicsJoint *self) {
  return &self->m_orientationA;
}

//  writes the data member QQuaternion QPhysicsJoint::m_orientationA
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsJoint14m_orientationA(
    QPhysicsJoint *self,
    const QQuaternion *value) {
  self->m_orientationA = *value;
}

//  reads the data member QQuaternion QPhysicsJoint::m_orientationB
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_13QPhysicsJoint14m_orientationB(
    QPhysicsJoint *self) {
  return &self->m_orientationB;
}

//  writes the data member QQuaternion QPhysicsJoint::m_orientationB
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsJoint14m_orientationB(
    QPhysicsJoint *self,
    const QQuaternion *value) {
  self->m_orientationB = *value;
}

//  reads the data member physx::PxJoint * QPhysicsJoint::m_joint
extern "C" Q_DECL_EXPORT
physx::PxJoint *ritual_get_13QPhysicsJoint7m_joint(QPhysicsJoint *self) {
  return self->m_joint;
}

//  writes the data member physx::PxJoint * QPhysicsJoint::m_joint
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsJoint7m_joint(
    QPhysicsJoint *self,
    physx::PxJoint *value) {
  self->m_joint = value;
}

//  reads the data member bool QPhysicsJoint::m_needsRebuild
extern "C" Q_DECL_EXPORT
bool ritual_get_13QPhysicsJoint14m_needsRebuild(QPhysicsJoint *self) {
  return self->m_needsRebuild;
}

//  writes the data member bool QPhysicsJoint::m_needsRebuild
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsJoint14m_needsRebuild(
    QPhysicsJoint *self,
    bool value) {
  self->m_needsRebuild = value;
}

//  reads the data member bool QPhysicsJoint::m_dirtyProperties
extern "C" Q_DECL_EXPORT
bool ritual_get_13QPhysicsJoint17m_dirtyProperties(QPhysicsJoint *self) {
  return self->m_dirtyProperties;
}

//  writes the data member bool QPhysicsJoint::m_dirtyProperties
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsJoint17m_dirtyProperties(
    QPhysicsJoint *self,
    bool value) {
  self->m_dirtyProperties = value;
}

//  QList<QPhysicsJoint *>::QList()
extern "C" Q_DECL_EXPORT
QList<QPhysicsJoint *> *ritual_list_make_QPhysicsJoint_ptr() {
  return new QList<QPhysicsJoint *>();
}

//  void QList<QPhysicsJoint *>::append(const QPhysicsJoint * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPhysicsJoint_ptr(
    QList<QPhysicsJoint *> *self,
    QPhysicsJoint *element) {
  self->append(element);
}

//  qsizetype QList<QPhysicsJoint *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPhysicsJoint_ptr(
    const QList<QPhysicsJoint *> *self) {
  return self->size();
}

//  const QPhysicsJoint * &QList<QPhysicsJoint *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPhysicsJoint *ritual_list_at_QPhysicsJoint_ptr(
    const QList<QPhysicsJoint *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QPhysicsJoint *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPhysicsJoint_ptr(QList<QPhysicsJoint *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QPhysicsJoint::QPhysicsJoint()
extern "C" Q_DECL_EXPORT
QPhysicsJoint *ritual_ZN13QPhysicsJointC1Ev() {
  return new CuteQPhysicsJoint();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QPhysicsJoint *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPhysicsJoint_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QPhysicsJoint *>>());
}

//  the QMetaSequence of QList<QPhysicsJoint *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPhysicsJoint_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPhysicsJoint *>>());
}
