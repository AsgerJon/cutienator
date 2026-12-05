//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicsworld_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicsworld_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QPhysicsWorld that Python can take functions over in. Every QPhysicsWorld
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQPhysicsWorldCall0)(const void *, int *);
typedef void (*CuteQPhysicsWorldCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPhysicsWorldCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPhysicsWorldCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPhysicsWorldCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPhysicsWorldCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPhysicsWorldCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPhysicsWorldCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPhysicsWorldCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPhysicsWorld : public QPhysicsWorld {
public:
  using QPhysicsWorld::QPhysicsWorld;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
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

  //  void QPhysicsWorld::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteQPhysicsWorldCall0 call = reinterpret_cast<CuteQPhysicsWorldCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QPhysicsWorld::classBegin();
  }

  //  void QPhysicsWorld::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQPhysicsWorldCall1 call = reinterpret_cast<CuteQPhysicsWorldCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QPhysicsWorld::componentComplete();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQPhysicsWorldCall2 call = reinterpret_cast<CuteQPhysicsWorldCall2>(taken[2]);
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
      CuteQPhysicsWorldCall3 call = reinterpret_cast<CuteQPhysicsWorldCall3>(taken[3]);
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
      CuteQPhysicsWorldCall4 call = reinterpret_cast<CuteQPhysicsWorldCall4>(taken[4]);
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
      CuteQPhysicsWorldCall5 call = reinterpret_cast<CuteQPhysicsWorldCall5>(taken[5]);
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
      CuteQPhysicsWorldCall6 call = reinterpret_cast<CuteQPhysicsWorldCall6>(taken[6]);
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
      CuteQPhysicsWorldCall7 call = reinterpret_cast<CuteQPhysicsWorldCall7>(taken[7]);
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
      CuteQPhysicsWorldCall8 call = reinterpret_cast<CuteQPhysicsWorldCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QPhysicsWorld::metaObject();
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
    return QPhysicsWorld::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPhysicsWorld::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QPhysicsWorld10metaObjectEv(
    const QPhysicsWorld *self) {
  return self->metaObject();
}

//  void *QPhysicsWorld::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QPhysicsWorld11qt_metacastEPKc(
    QPhysicsWorld *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPhysicsWorld::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QPhysicsWorld11qt_metacallEN11QMetaObject4CallEiPPv(
    QPhysicsWorld *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPhysicsWorld::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QPhysicsWorld2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPhysicsWorld::tr(s, c, n));
}

//  QPhysicsWorld::QPhysicsWorld(QObject *parent)
extern "C" Q_DECL_EXPORT
QPhysicsWorld *ritual_ZN13QPhysicsWorldC1EP7QObject(QObject *parent) {
  return new CuteQPhysicsWorld(parent);
}

//  QPhysicsWorld::~QPhysicsWorld()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorldD1Ev(QPhysicsWorld *self) {
  delete self;
}

//  void QPhysicsWorld::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld10classBeginEv(QPhysicsWorld *self) {
  self->classBegin();
}

//  void QPhysicsWorld::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld17componentCompleteEv(QPhysicsWorld *self) {
  self->componentComplete();
}

//  QVector3D QPhysicsWorld::gravity() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK13QPhysicsWorld7gravityEv(const QPhysicsWorld *self) {
  return new QVector3D(self->gravity());
}

//  bool QPhysicsWorld::running() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QPhysicsWorld7runningEv(const QPhysicsWorld *self) {
  return self->running();
}

//  bool QPhysicsWorld::forceDebugDraw() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QPhysicsWorld14forceDebugDrawEv(const QPhysicsWorld *self) {
  return self->forceDebugDraw();
}

//  bool QPhysicsWorld::enableCCD() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QPhysicsWorld9enableCCDEv(const QPhysicsWorld *self) {
  return self->enableCCD();
}

//  float QPhysicsWorld::typicalLength() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QPhysicsWorld13typicalLengthEv(const QPhysicsWorld *self) {
  return self->typicalLength();
}

//  float QPhysicsWorld::typicalSpeed() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QPhysicsWorld12typicalSpeedEv(const QPhysicsWorld *self) {
  return self->typicalSpeed();
}

//  float QPhysicsWorld::defaultDensity() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QPhysicsWorld14defaultDensityEv(
    const QPhysicsWorld *self) {
  return self->defaultDensity();
}

//  float QPhysicsWorld::minimumTimestep() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QPhysicsWorld15minimumTimestepEv(
    const QPhysicsWorld *self) {
  return self->minimumTimestep();
}

//  float QPhysicsWorld::maximumTimestep() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QPhysicsWorld15maximumTimestepEv(
    const QPhysicsWorld *self) {
  return self->maximumTimestep();
}

//  bool QPhysicsWorld::isNodeRemoved(QAbstractPhysicsNode *object)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QPhysicsWorld13isNodeRemovedEP20QAbstractPhysicsNode(
    QPhysicsWorld *self,
    QAbstractPhysicsNode *object) {
  return self->isNodeRemoved(object);
}

//  QPhysicsWorld *QPhysicsWorld::getWorld(QQuick3DNode *node)
extern "C" Q_DECL_EXPORT
QPhysicsWorld *ritual_ZN13QPhysicsWorld8getWorldEP12QQuick3DNode(
    QQuick3DNode *node) {
  return QPhysicsWorld::getWorld(node);
}

//  QPhysicsWorld *QPhysicsWorld::getWorld(QPhysicsJoint *joint)
extern "C" Q_DECL_EXPORT
QPhysicsWorld *ritual_ZN13QPhysicsWorld8getWorldEP13QPhysicsJoint(
    QPhysicsJoint *joint) {
  return QPhysicsWorld::getWorld(joint);
}

//  void QPhysicsWorld::registerNode(QAbstractPhysicsNode *physicsNode)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld12registerNodeEP20QAbstractPhysicsNode(
    QAbstractPhysicsNode *physicsNode) {
  QPhysicsWorld::registerNode(physicsNode);
}

//  void QPhysicsWorld::deregisterNode(QAbstractPhysicsNode *physicsNode)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld14deregisterNodeEP20QAbstractPhysicsNode(
    QAbstractPhysicsNode *physicsNode) {
  QPhysicsWorld::deregisterNode(physicsNode);
}

//  void QPhysicsWorld::registerJoint(QPhysicsJoint *joint)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld13registerJointEP13QPhysicsJoint(
    QPhysicsJoint *joint) {
  QPhysicsWorld::registerJoint(joint);
}

//  void QPhysicsWorld::deregisterJoint(QPhysicsJoint *joint)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld15deregisterJointEP13QPhysicsJoint(
    QPhysicsJoint *joint) {
  QPhysicsWorld::deregisterJoint(joint);
}

//  void QPhysicsWorld::registerContact(QAbstractPhysicsNode *sender,
//      QAbstractPhysicsNode *receiver, const QVector<QVector3D> &positions,
//      const QVector<QVector3D> &impulses, const QVector<QVector3D>
//      &normals)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld15registerContactEP20QAbstractPhysicsNodeS1_RK5QListI9QVector3DES6_S6_(
    QPhysicsWorld *self,
    QAbstractPhysicsNode *sender,
    QAbstractPhysicsNode *receiver,
    const QVector<QVector3D> *positions,
    const QVector<QVector3D> *impulses,
    const QVector<QVector3D> *normals) {
  self->registerContact(sender, receiver, *positions, *impulses, *normals);
}

//  QQuick3DNode *QPhysicsWorld::viewport() const
extern "C" Q_DECL_EXPORT
QQuick3DNode *ritual_ZNK13QPhysicsWorld8viewportEv(
    const QPhysicsWorld *self) {
  return self->viewport();
}

//  void QPhysicsWorld::setHasIndividualDebugDraw()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld25setHasIndividualDebugDrawEv(
    QPhysicsWorld *self) {
  self->setHasIndividualDebugDraw();
}

//  physx::PxControllerManager *QPhysicsWorld::controllerManager()
extern "C" Q_DECL_EXPORT
physx::PxControllerManager *ritual_ZN13QPhysicsWorld17controllerManagerEv(
    QPhysicsWorld *self) {
  return self->controllerManager();
}

//  QQuick3DNode *QPhysicsWorld::scene() const
extern "C" Q_DECL_EXPORT
QQuick3DNode *ritual_ZNK13QPhysicsWorld5sceneEv(const QPhysicsWorld *self) {
  return self->scene();
}

//  int QPhysicsWorld::numThreads() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QPhysicsWorld10numThreadsEv(const QPhysicsWorld *self) {
  return self->numThreads();
}

//  bool QPhysicsWorld::reportKinematicKinematicCollisions() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QPhysicsWorld34reportKinematicKinematicCollisionsEv(
    const QPhysicsWorld *self) {
  return self->reportKinematicKinematicCollisions();
}

//  void QPhysicsWorld::setReportKinematicKinematicCollisions(bool
//      newReportKinematicKinematicCollisions)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld37setReportKinematicKinematicCollisionsEb(
    QPhysicsWorld *self,
    bool newReportKinematicKinematicCollisions) {
  self->setReportKinematicKinematicCollisions(
      newReportKinematicKinematicCollisions);
}

//  bool QPhysicsWorld::reportStaticKinematicCollisions() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QPhysicsWorld31reportStaticKinematicCollisionsEv(
    const QPhysicsWorld *self) {
  return self->reportStaticKinematicCollisions();
}

//  void QPhysicsWorld::setReportStaticKinematicCollisions(bool
//      newReportStaticKinematicCollisions)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld34setReportStaticKinematicCollisionsEb(
    QPhysicsWorld *self,
    bool newReportStaticKinematicCollisions) {
  self->setReportStaticKinematicCollisions(
      newReportStaticKinematicCollisions);
}

//  void QPhysicsWorld::cleanupRemovedJoints()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld20cleanupRemovedJointsEv(QPhysicsWorld *self) {
  self->cleanupRemovedJoints();
}

//  void QPhysicsWorld::setGravity(QVector3D gravity)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld10setGravityE9QVector3D(
    QPhysicsWorld *self,
    const QVector3D *gravity) {
  self->setGravity(*gravity);
}

//  void QPhysicsWorld::setRunning(bool running)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld10setRunningEb(
    QPhysicsWorld *self,
    bool running) {
  self->setRunning(running);
}

//  void QPhysicsWorld::setForceDebugDraw(bool forceDebugDraw)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld17setForceDebugDrawEb(
    QPhysicsWorld *self,
    bool forceDebugDraw) {
  self->setForceDebugDraw(forceDebugDraw);
}

//  void QPhysicsWorld::setEnableCCD(bool enableCCD)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld12setEnableCCDEb(
    QPhysicsWorld *self,
    bool enableCCD) {
  self->setEnableCCD(enableCCD);
}

//  void QPhysicsWorld::setTypicalLength(float typicalLength)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16setTypicalLengthEf(
    QPhysicsWorld *self,
    float typicalLength) {
  self->setTypicalLength(typicalLength);
}

//  void QPhysicsWorld::setTypicalSpeed(float typicalSpeed)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld15setTypicalSpeedEf(
    QPhysicsWorld *self,
    float typicalSpeed) {
  self->setTypicalSpeed(typicalSpeed);
}

//  void QPhysicsWorld::setDefaultDensity(float defaultDensity)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld17setDefaultDensityEf(
    QPhysicsWorld *self,
    float defaultDensity) {
  self->setDefaultDensity(defaultDensity);
}

//  void QPhysicsWorld::setViewport(QQuick3DNode *viewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld11setViewportEP12QQuick3DNode(
    QPhysicsWorld *self,
    QQuick3DNode *viewport) {
  self->setViewport(viewport);
}

//  void QPhysicsWorld::setMinimumTimestep(float minTimestep)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld18setMinimumTimestepEf(
    QPhysicsWorld *self,
    float minTimestep) {
  self->setMinimumTimestep(minTimestep);
}

//  void QPhysicsWorld::setMaximumTimestep(float maxTimestep)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld18setMaximumTimestepEf(
    QPhysicsWorld *self,
    float maxTimestep) {
  self->setMaximumTimestep(maxTimestep);
}

//  void QPhysicsWorld::setScene(QQuick3DNode *newScene)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld8setSceneEP12QQuick3DNode(
    QPhysicsWorld *self,
    QQuick3DNode *newScene) {
  self->setScene(newScene);
}

//  void QPhysicsWorld::setNumThreads(int newNumThreads)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld13setNumThreadsEi(
    QPhysicsWorld *self,
    int newNumThreads) {
  self->setNumThreads(newNumThreads);
}

//  void QPhysicsWorld::gravityChanged(QVector3D gravity)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld14gravityChangedE9QVector3D(
    QPhysicsWorld *self,
    const QVector3D *gravity) {
  self->gravityChanged(*gravity);
}

//  void QPhysicsWorld::runningChanged(bool running)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld14runningChangedEb(
    QPhysicsWorld *self,
    bool running) {
  self->runningChanged(running);
}

//  void QPhysicsWorld::enableCCDChanged(bool enableCCD)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16enableCCDChangedEb(
    QPhysicsWorld *self,
    bool enableCCD) {
  self->enableCCDChanged(enableCCD);
}

//  void QPhysicsWorld::forceDebugDrawChanged(bool forceDebugDraw)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld21forceDebugDrawChangedEb(
    QPhysicsWorld *self,
    bool forceDebugDraw) {
  self->forceDebugDrawChanged(forceDebugDraw);
}

//  void QPhysicsWorld::typicalLengthChanged(float typicalLength)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld20typicalLengthChangedEf(
    QPhysicsWorld *self,
    float typicalLength) {
  self->typicalLengthChanged(typicalLength);
}

//  void QPhysicsWorld::typicalSpeedChanged(float typicalSpeed)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld19typicalSpeedChangedEf(
    QPhysicsWorld *self,
    float typicalSpeed) {
  self->typicalSpeedChanged(typicalSpeed);
}

//  void QPhysicsWorld::defaultDensityChanged(float defaultDensity)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld21defaultDensityChangedEf(
    QPhysicsWorld *self,
    float defaultDensity) {
  self->defaultDensityChanged(defaultDensity);
}

//  void QPhysicsWorld::viewportChanged(QQuick3DNode *viewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld15viewportChangedEP12QQuick3DNode(
    QPhysicsWorld *self,
    QQuick3DNode *viewport) {
  self->viewportChanged(viewport);
}

//  void QPhysicsWorld::minimumTimestepChanged(float minimumTimestep)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld22minimumTimestepChangedEf(
    QPhysicsWorld *self,
    float minimumTimestep) {
  self->minimumTimestepChanged(minimumTimestep);
}

//  void QPhysicsWorld::maximumTimestepChanged(float maxTimestep)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld22maximumTimestepChangedEf(
    QPhysicsWorld *self,
    float maxTimestep) {
  self->maximumTimestepChanged(maxTimestep);
}

//  void QPhysicsWorld::frameDone(float timestep)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld9frameDoneEf(
    QPhysicsWorld *self,
    float timestep) {
  self->frameDone(timestep);
}

//  void QPhysicsWorld::sceneChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld12sceneChangedEv(QPhysicsWorld *self) {
  self->sceneChanged();
}

//  void QPhysicsWorld::numThreadsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld17numThreadsChangedEv(QPhysicsWorld *self) {
  self->numThreadsChanged();
}

//  void QPhysicsWorld::reportKinematicKinematicCollisionsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld41reportKinematicKinematicCollisionsChangedEv(
    QPhysicsWorld *self) {
  self->reportKinematicKinematicCollisionsChanged();
}

//  void QPhysicsWorld::reportStaticKinematicCollisionsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld38reportStaticKinematicCollisionsChangedEv(
    QPhysicsWorld *self) {
  self->reportStaticKinematicCollisionsChanged();
}

//  void QPhysicsWorld::simulateFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld13simulateFrameEv(QPhysicsWorld *self) {
  self->simulateFrame();
}

//  void QPhysicsWorld::frameFinished(float deltaTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld13frameFinishedEf(
    QPhysicsWorld *self,
    float deltaTime) {
  self->frameFinished(deltaTime);
}

//  void QPhysicsWorld::frameFinishedDesignStudio()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld25frameFinishedDesignStudioEv(
    QPhysicsWorld *self) {
  self->frameFinishedDesignStudio();
}

//  void QPhysicsWorld::initPhysics()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld11initPhysicsEv(QPhysicsWorld *self) {
  self->initPhysics();
}

//  void QPhysicsWorld::cleanupRemovedNodes()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld19cleanupRemovedNodesEv(QPhysicsWorld *self) {
  self->cleanupRemovedNodes();
}

//  void QPhysicsWorld::updateDebugDraw()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld15updateDebugDrawEv(QPhysicsWorld *self) {
  self->updateDebugDraw();
}

//  void QPhysicsWorld::updateDebugDrawDesignStudio()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld27updateDebugDrawDesignStudioEv(
    QPhysicsWorld *self) {
  self->updateDebugDrawDesignStudio();
}

//  void QPhysicsWorld::setupDebugMaterials(QQuick3DNode *sceneNode)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld19setupDebugMaterialsEP12QQuick3DNode(
    QPhysicsWorld *self,
    QQuick3DNode *sceneNode) {
  self->setupDebugMaterials(sceneNode);
}

//  void QPhysicsWorld::disableDebugDraw()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16disableDebugDrawEv(QPhysicsWorld *self) {
  self->disableDebugDraw();
}

//  void QPhysicsWorld::matchOrphanNodes()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16matchOrphanNodesEv(QPhysicsWorld *self) {
  self->matchOrphanNodes();
}

//  void QPhysicsWorld::matchOrphanJoints()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld17matchOrphanJointsEv(QPhysicsWorld *self) {
  self->matchOrphanJoints();
}

//  void QPhysicsWorld::findPhysicsNodes()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld16findPhysicsNodesEv(QPhysicsWorld *self) {
  self->findPhysicsNodes();
}

//  void QPhysicsWorld::emitContactCallbacks()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPhysicsWorld20emitContactCallbacksEv(QPhysicsWorld *self) {
  self->emitContactCallbacks();
}

//  physx::PxPhysics *QPhysicsWorld::getPhysics()
extern "C" Q_DECL_EXPORT
physx::PxPhysics *ritual_ZN13QPhysicsWorld10getPhysicsEv() {
  return QPhysicsWorld::getPhysics();
}

//  physx::PxCooking *QPhysicsWorld::getCooking()
extern "C" Q_DECL_EXPORT
physx::PxCooking *ritual_ZN13QPhysicsWorld10getCookingEv() {
  return QPhysicsWorld::getCooking();
}

//  QPhysicsWorld as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QPhysicsWorld_QQmlParserStatus(
    QPhysicsWorld *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQPhysicsWorld, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPhysicsWorld(
    QPhysicsWorld *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPhysicsWorld *>(self)->take(key, call);
}

//  the method list moc wrote for QPhysicsWorld, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPhysicsWorld() {
  return &QPhysicsWorld::staticMetaObject;
}

//  void QPhysicsWorld::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QPhysicsWorld10classBeginEv(QPhysicsWorld *self) {
  self->QPhysicsWorld::classBegin();
}

//  void QPhysicsWorld::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QPhysicsWorld17componentCompleteEv(QPhysicsWorld *self) {
  self->QPhysicsWorld::componentComplete();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qjoint_p.h>
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qabstractphysicsnode_p.h>
#include <QtQuick3D/QtQuick3D>
#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3dprincipledmaterial_p.h>
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QPhysicsJoint *> QPhysicsWorld::m_joints
extern "C" Q_DECL_EXPORT
QList<QPhysicsJoint *> *ritual_get_13QPhysicsWorld8m_joints(
    QPhysicsWorld *self) {
  return &self->m_joints;
}

//  writes the data member QList<QPhysicsJoint *> QPhysicsWorld::m_joints
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld8m_joints(
    QPhysicsWorld *self,
    const QList<QPhysicsJoint *> *value) {
  self->m_joints = *value;
}

//  reads the data member QList<QAbstractPhysicsNode *>
//      QPhysicsWorld::m_newPhysicsNodes
extern "C" Q_DECL_EXPORT
QList<QAbstractPhysicsNode *> *ritual_get_13QPhysicsWorld17m_newPhysicsNodes(
    QPhysicsWorld *self) {
  return &self->m_newPhysicsNodes;
}

//  writes the data member QList<QAbstractPhysicsNode *>
//      QPhysicsWorld::m_newPhysicsNodes
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld17m_newPhysicsNodes(
    QPhysicsWorld *self,
    const QList<QAbstractPhysicsNode *> *value) {
  self->m_newPhysicsNodes = *value;
}

//  reads the data member QVector3D QPhysicsWorld::m_gravity
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QPhysicsWorld9m_gravity(QPhysicsWorld *self) {
  return &self->m_gravity;
}

//  writes the data member QVector3D QPhysicsWorld::m_gravity
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld9m_gravity(
    QPhysicsWorld *self,
    const QVector3D *value) {
  self->m_gravity = *value;
}

//  reads the data member float QPhysicsWorld::m_typicalLength
extern "C" Q_DECL_EXPORT
float ritual_get_13QPhysicsWorld15m_typicalLength(QPhysicsWorld *self) {
  return self->m_typicalLength;
}

//  writes the data member float QPhysicsWorld::m_typicalLength
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld15m_typicalLength(
    QPhysicsWorld *self,
    float value) {
  self->m_typicalLength = value;
}

//  reads the data member float QPhysicsWorld::m_typicalSpeed
extern "C" Q_DECL_EXPORT
float ritual_get_13QPhysicsWorld14m_typicalSpeed(QPhysicsWorld *self) {
  return self->m_typicalSpeed;
}

//  writes the data member float QPhysicsWorld::m_typicalSpeed
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld14m_typicalSpeed(
    QPhysicsWorld *self,
    float value) {
  self->m_typicalSpeed = value;
}

//  reads the data member float QPhysicsWorld::m_defaultDensity
extern "C" Q_DECL_EXPORT
float ritual_get_13QPhysicsWorld16m_defaultDensity(QPhysicsWorld *self) {
  return self->m_defaultDensity;
}

//  writes the data member float QPhysicsWorld::m_defaultDensity
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld16m_defaultDensity(
    QPhysicsWorld *self,
    float value) {
  self->m_defaultDensity = value;
}

//  reads the data member float QPhysicsWorld::m_minTimestep
extern "C" Q_DECL_EXPORT
float ritual_get_13QPhysicsWorld13m_minTimestep(QPhysicsWorld *self) {
  return self->m_minTimestep;
}

//  writes the data member float QPhysicsWorld::m_minTimestep
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld13m_minTimestep(
    QPhysicsWorld *self,
    float value) {
  self->m_minTimestep = value;
}

//  reads the data member float QPhysicsWorld::m_maxTimestep
extern "C" Q_DECL_EXPORT
float ritual_get_13QPhysicsWorld13m_maxTimestep(QPhysicsWorld *self) {
  return self->m_maxTimestep;
}

//  writes the data member float QPhysicsWorld::m_maxTimestep
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld13m_maxTimestep(
    QPhysicsWorld *self,
    float value) {
  self->m_maxTimestep = value;
}

//  reads the data member bool QPhysicsWorld::m_running
extern "C" Q_DECL_EXPORT
bool ritual_get_13QPhysicsWorld9m_running(QPhysicsWorld *self) {
  return self->m_running;
}

//  writes the data member bool QPhysicsWorld::m_running
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld9m_running(QPhysicsWorld *self, bool value) {
  self->m_running = value;
}

//  reads the data member bool QPhysicsWorld::m_forceDebugDraw
extern "C" Q_DECL_EXPORT
bool ritual_get_13QPhysicsWorld16m_forceDebugDraw(QPhysicsWorld *self) {
  return self->m_forceDebugDraw;
}

//  writes the data member bool QPhysicsWorld::m_forceDebugDraw
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld16m_forceDebugDraw(
    QPhysicsWorld *self,
    bool value) {
  self->m_forceDebugDraw = value;
}

//  reads the data member bool QPhysicsWorld::m_hasIndividualDebugDraw
extern "C" Q_DECL_EXPORT
bool ritual_get_13QPhysicsWorld24m_hasIndividualDebugDraw(
    QPhysicsWorld *self) {
  return self->m_hasIndividualDebugDraw;
}

//  writes the data member bool QPhysicsWorld::m_hasIndividualDebugDraw
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld24m_hasIndividualDebugDraw(
    QPhysicsWorld *self,
    bool value) {
  self->m_hasIndividualDebugDraw = value;
}

//  reads the data member bool QPhysicsWorld::m_physicsInitialized
extern "C" Q_DECL_EXPORT
bool ritual_get_13QPhysicsWorld20m_physicsInitialized(QPhysicsWorld *self) {
  return self->m_physicsInitialized;
}

//  writes the data member bool QPhysicsWorld::m_physicsInitialized
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld20m_physicsInitialized(
    QPhysicsWorld *self,
    bool value) {
  self->m_physicsInitialized = value;
}

//  reads the data member bool QPhysicsWorld::m_enableCCD
extern "C" Q_DECL_EXPORT
bool ritual_get_13QPhysicsWorld11m_enableCCD(QPhysicsWorld *self) {
  return self->m_enableCCD;
}

//  writes the data member bool QPhysicsWorld::m_enableCCD
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld11m_enableCCD(
    QPhysicsWorld *self,
    bool value) {
  self->m_enableCCD = value;
}

//  reads the data member QPhysXWorld * QPhysicsWorld::m_physx
extern "C" Q_DECL_EXPORT
QPhysXWorld *ritual_get_13QPhysicsWorld7m_physx(QPhysicsWorld *self) {
  return self->m_physx;
}

//  writes the data member QPhysXWorld * QPhysicsWorld::m_physx
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld7m_physx(
    QPhysicsWorld *self,
    QPhysXWorld *value) {
  self->m_physx = value;
}

//  reads the data member QQuick3DNode * QPhysicsWorld::m_viewport
extern "C" Q_DECL_EXPORT
QQuick3DNode *ritual_get_13QPhysicsWorld10m_viewport(QPhysicsWorld *self) {
  return self->m_viewport;
}

//  writes the data member QQuick3DNode * QPhysicsWorld::m_viewport
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld10m_viewport(
    QPhysicsWorld *self,
    QQuick3DNode *value) {
  self->m_viewport = value;
}

//  reads the data member QVector<QQuick3DPrincipledMaterial *>
//      QPhysicsWorld::m_debugMaterials
extern "C" Q_DECL_EXPORT
QList<QQuick3DPrincipledMaterial *> *ritual_get_13QPhysicsWorld16m_debugMaterials(
    QPhysicsWorld *self) {
  return &self->m_debugMaterials;
}

//  writes the data member QVector<QQuick3DPrincipledMaterial *>
//      QPhysicsWorld::m_debugMaterials
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld16m_debugMaterials(
    QPhysicsWorld *self,
    const QList<QQuick3DPrincipledMaterial *> *value) {
  self->m_debugMaterials = *value;
}

//  reads the data member FrameAnimator * QPhysicsWorld::m_frameAnimator
extern "C" Q_DECL_EXPORT
FrameAnimator *ritual_get_13QPhysicsWorld15m_frameAnimator(
    QPhysicsWorld *self) {
  return self->m_frameAnimator;
}

//  writes the data member FrameAnimator * QPhysicsWorld::m_frameAnimator
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld15m_frameAnimator(
    QPhysicsWorld *self,
    FrameAnimator *value) {
  self->m_frameAnimator = value;
}

//  reads the data member QQuick3DNode * QPhysicsWorld::m_scene
extern "C" Q_DECL_EXPORT
QQuick3DNode *ritual_get_13QPhysicsWorld7m_scene(QPhysicsWorld *self) {
  return self->m_scene;
}

//  writes the data member QQuick3DNode * QPhysicsWorld::m_scene
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld7m_scene(
    QPhysicsWorld *self,
    QQuick3DNode *value) {
  self->m_scene = value;
}

//  reads the data member bool QPhysicsWorld::m_inDesignStudio
extern "C" Q_DECL_EXPORT
bool ritual_get_13QPhysicsWorld16m_inDesignStudio(QPhysicsWorld *self) {
  return self->m_inDesignStudio;
}

//  writes the data member bool QPhysicsWorld::m_inDesignStudio
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld16m_inDesignStudio(
    QPhysicsWorld *self,
    bool value) {
  self->m_inDesignStudio = value;
}

//  reads the data member int QPhysicsWorld::m_numThreads
extern "C" Q_DECL_EXPORT
int ritual_get_13QPhysicsWorld12m_numThreads(QPhysicsWorld *self) {
  return self->m_numThreads;
}

//  writes the data member int QPhysicsWorld::m_numThreads
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld12m_numThreads(
    QPhysicsWorld *self,
    int value) {
  self->m_numThreads = value;
}

//  reads the data member bool
//      QPhysicsWorld::m_reportKinematicKinematicCollisions
extern "C" Q_DECL_EXPORT
bool ritual_get_13QPhysicsWorld36m_reportKinematicKinematicCollisions(
    QPhysicsWorld *self) {
  return self->m_reportKinematicKinematicCollisions;
}

//  writes the data member bool
//      QPhysicsWorld::m_reportKinematicKinematicCollisions
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld36m_reportKinematicKinematicCollisions(
    QPhysicsWorld *self,
    bool value) {
  self->m_reportKinematicKinematicCollisions = value;
}

//  reads the data member bool
//      QPhysicsWorld::m_reportStaticKinematicCollisions
extern "C" Q_DECL_EXPORT
bool ritual_get_13QPhysicsWorld33m_reportStaticKinematicCollisions(
    QPhysicsWorld *self) {
  return self->m_reportStaticKinematicCollisions;
}

//  writes the data member bool
//      QPhysicsWorld::m_reportStaticKinematicCollisions
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld33m_reportStaticKinematicCollisions(
    QPhysicsWorld *self,
    bool value) {
  self->m_reportStaticKinematicCollisions = value;
}

//  reads the data member QElapsedTimer QPhysicsWorld::m_timer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_13QPhysicsWorld7m_timer(QPhysicsWorld *self) {
  return &self->m_timer;
}

//  writes the data member QElapsedTimer QPhysicsWorld::m_timer
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld7m_timer(
    QPhysicsWorld *self,
    const QElapsedTimer *value) {
  self->m_timer = *value;
}

//  reads the data member float QPhysicsWorld::m_currTimeStep
extern "C" Q_DECL_EXPORT
float ritual_get_13QPhysicsWorld14m_currTimeStep(QPhysicsWorld *self) {
  return self->m_currTimeStep;
}

//  writes the data member float QPhysicsWorld::m_currTimeStep
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld14m_currTimeStep(
    QPhysicsWorld *self,
    float value) {
  self->m_currTimeStep = value;
}

//  reads the data member QList<float> QPhysicsWorld::m_frameTimings
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_13QPhysicsWorld14m_frameTimings(
    QPhysicsWorld *self) {
  return &self->m_frameTimings;
}

//  writes the data member QList<float> QPhysicsWorld::m_frameTimings
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld14m_frameTimings(
    QPhysicsWorld *self,
    const QList<float> *value) {
  self->m_frameTimings = *value;
}

//  reads the data member bool QPhysicsWorld::m_frameFetched
extern "C" Q_DECL_EXPORT
bool ritual_get_13QPhysicsWorld14m_frameFetched(QPhysicsWorld *self) {
  return self->m_frameFetched;
}

//  writes the data member bool QPhysicsWorld::m_frameFetched
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld14m_frameFetched(
    QPhysicsWorld *self,
    bool value) {
  self->m_frameFetched = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSet<QAbstractPhysicsNode *>
//      QPhysicsWorld::m_removedPhysicsNodes
extern "C" Q_DECL_EXPORT
QSet<QAbstractPhysicsNode *> *ritual_get_13QPhysicsWorld21m_removedPhysicsNodes(
    QPhysicsWorld *self) {
  return &self->m_removedPhysicsNodes;
}

//  writes the data member QSet<QAbstractPhysicsNode *>
//      QPhysicsWorld::m_removedPhysicsNodes
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld21m_removedPhysicsNodes(
    QPhysicsWorld *self,
    const QSet<QAbstractPhysicsNode *> *value) {
  self->m_removedPhysicsNodes = *value;
}

//  reads the data member QList<BodyContact>
//      QPhysicsWorld::m_registeredContacts
extern "C" Q_DECL_EXPORT
QList<QPhysicsWorld::BodyContact> *ritual_get_13QPhysicsWorld20m_registeredContacts(
    QPhysicsWorld *self) {
  return &self->m_registeredContacts;
}

//  writes the data member QList<BodyContact>
//      QPhysicsWorld::m_registeredContacts
extern "C" Q_DECL_EXPORT
void ritual_set_13QPhysicsWorld20m_registeredContacts(
    QPhysicsWorld *self,
    const QList<QPhysicsWorld::BodyContact> *value) {
  self->m_registeredContacts = *value;
}
