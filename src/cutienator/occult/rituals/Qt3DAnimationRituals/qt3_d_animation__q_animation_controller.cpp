//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/qanimationcontroller.h, Qt 6.12.0. Changes made here are
//  lost, save what 'setAnimationGroups', 'addAnimationGroup' and 'setEntity'
//  do after Qt's own, written by hand on 2026-12-23, and the look at some
//  properties ('cuteChecked'), written by hand on 2026-12-23, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <Qt3DAnimation/qanimationcontroller.h>
#include <QtCore/qstring.h>
#include <QtCore/QList>
#include <Qt3DAnimation/Qt3DAnimation>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Of the ritual file of QAnimationGroup.
void cuteFollowAnimations(Qt3DAnimation::QAnimationGroup *self);

//  By hand on 2026-12-23 (the ledger's P251): Qt reads through the address of
//  a group that is gone. A second look at the same one does nothing.
static void cuteFollowGroup(Qt3DAnimation::QAnimationController *self,
                            Qt3DAnimation::QAnimationGroup *group) {
  if (group)
    QObject::connect(
        group, &QObject::destroyed, self,
        [self, group] { self->removeAnimationGroup(group); },
        Qt::DirectConnection);
}

//  A Qt3DAnimation::QAnimationController that Python can take functions over in. Every Qt3DAnimation::QAnimationController
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QAnimationControllerCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QAnimationControllerCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAnimationControllerCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAnimationControllerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAnimationControllerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAnimationControllerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAnimationControllerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DAnimation_QAnimationController : public Qt3DAnimation::QAnimationController {
public:
  using Qt3DAnimation::QAnimationController::QAnimationController;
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
      CuteQt3DAnimation_QAnimationControllerCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationControllerCall0>(taken[0]);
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
      CuteQt3DAnimation_QAnimationControllerCall1 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationControllerCall1>(taken[1]);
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
      CuteQt3DAnimation_QAnimationControllerCall2 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationControllerCall2>(taken[2]);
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
      CuteQt3DAnimation_QAnimationControllerCall3 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationControllerCall3>(taken[3]);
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
      CuteQt3DAnimation_QAnimationControllerCall4 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationControllerCall4>(taken[4]);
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
      CuteQt3DAnimation_QAnimationControllerCall5 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationControllerCall5>(taken[5]);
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
      CuteQt3DAnimation_QAnimationControllerCall6 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationControllerCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DAnimation::QAnimationController::metaObject();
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
    return Qt3DAnimation::QAnimationController::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DAnimation::QAnimationController::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13Qt3DAnimation20QAnimationController10metaObjectEv(
    const Qt3DAnimation::QAnimationController *self) {
  return self->metaObject();
}

//  void *Qt3DAnimation::QAnimationController::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13Qt3DAnimation20QAnimationController11qt_metacastEPKc(
    Qt3DAnimation::QAnimationController *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DAnimation::QAnimationController::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13Qt3DAnimation20QAnimationController11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DAnimation::QAnimationController *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DAnimation::QAnimationController::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13Qt3DAnimation20QAnimationController2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DAnimation::QAnimationController::tr(s, c, n));
}

//  Qt3DAnimation::QAnimationController::QAnimationController(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationController *ritual_ZN13Qt3DAnimation20QAnimationControllerC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DAnimation_QAnimationController(parent);
}

//  QList<Qt3DAnimation::QAnimationGroup *>
//      Qt3DAnimation::QAnimationController::animationGroupList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::QAnimationGroup *> *ritual_ZN13Qt3DAnimation20QAnimationController18animationGroupListEv(
    Qt3DAnimation::QAnimationController *self) {
  return new QList<Qt3DAnimation::QAnimationGroup *>(
      self->animationGroupList());
}

//  int Qt3DAnimation::QAnimationController::activeAnimationGroup() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13Qt3DAnimation20QAnimationController20activeAnimationGroupEv(
    const Qt3DAnimation::QAnimationController *self) {
  return self->activeAnimationGroup();
}

//  float Qt3DAnimation::QAnimationController::position() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation20QAnimationController8positionEv(
    const Qt3DAnimation::QAnimationController *self) {
  return self->position();
}

//  float Qt3DAnimation::QAnimationController::positionScale() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation20QAnimationController13positionScaleEv(
    const Qt3DAnimation::QAnimationController *self) {
  return self->positionScale();
}

//  float Qt3DAnimation::QAnimationController::positionOffset() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation20QAnimationController14positionOffsetEv(
    const Qt3DAnimation::QAnimationController *self) {
  return self->positionOffset();
}

//  Qt3DCore::QEntity *Qt3DAnimation::QAnimationController::entity() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_ZNK13Qt3DAnimation20QAnimationController6entityEv(
    const Qt3DAnimation::QAnimationController *self) {
  return self->entity();
}

//  bool Qt3DAnimation::QAnimationController::recursive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13Qt3DAnimation20QAnimationController9recursiveEv(
    const Qt3DAnimation::QAnimationController *self) {
  return self->recursive();
}

//  void Qt3DAnimation::QAnimationController::setAnimationGroups(const
//      QList<Qt3DAnimation::QAnimationGroup *> &animationGroups)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController18setAnimationGroupsERK5QListIPNS_15QAnimationGroupEE(
    Qt3DAnimation::QAnimationController *self,
    const QList<Qt3DAnimation::QAnimationGroup *> *animationGroups) {
  self->setAnimationGroups(*animationGroups);
  for (Qt3DAnimation::QAnimationGroup *const group : *animationGroups)
    cuteFollowGroup(self, group);
}

//  void Qt3DAnimation::QAnimationController::addAnimationGroup(Qt3DAnimation
//      ::QAnimationGroup *animationGroups)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController17addAnimationGroupEPNS_15QAnimationGroupE(
    Qt3DAnimation::QAnimationController *self,
    Qt3DAnimation::QAnimationGroup *animationGroups) {
  self->addAnimationGroup(animationGroups);
  cuteFollowGroup(self, animationGroups);
}

//  void Qt3DAnimation::QAnimationController::removeAnimationGroup(Qt3DAnimat
//      ion::QAnimationGroup *animationGroups)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController20removeAnimationGroupEPNS_15QAnimationGroupE(
    Qt3DAnimation::QAnimationController *self,
    Qt3DAnimation::QAnimationGroup *animationGroups) {
  self->removeAnimationGroup(animationGroups);
}

//  int Qt3DAnimation::QAnimationController::getAnimationIndex(const QString
//      &name) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13Qt3DAnimation20QAnimationController17getAnimationIndexERK7QString(
    const Qt3DAnimation::QAnimationController *self,
    const QString *name) {
  return self->getAnimationIndex(*name);
}

//  Qt3DAnimation::QAnimationGroup
//      *Qt3DAnimation::QAnimationController::getGroup(int index) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationGroup *ritual_ZNK13Qt3DAnimation20QAnimationController8getGroupEi(
    const Qt3DAnimation::QAnimationController *self,
    int index) {
  return self->getGroup(index);
}

//  void Qt3DAnimation::QAnimationController::setActiveAnimationGroup(int
//      index)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController23setActiveAnimationGroupEi(
    Qt3DAnimation::QAnimationController *self,
    int index) {
  self->setActiveAnimationGroup(index);
}

//  void Qt3DAnimation::QAnimationController::setPosition(float position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController11setPositionEf(
    Qt3DAnimation::QAnimationController *self,
    float position) {
  self->setPosition(position);
}

//  void Qt3DAnimation::QAnimationController::setPositionScale(float scale)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController16setPositionScaleEf(
    Qt3DAnimation::QAnimationController *self,
    float scale) {
  self->setPositionScale(scale);
}

//  void Qt3DAnimation::QAnimationController::setPositionOffset(float offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController17setPositionOffsetEf(
    Qt3DAnimation::QAnimationController *self,
    float offset) {
  self->setPositionOffset(offset);
}

//  void Qt3DAnimation::QAnimationController::setEntity(Qt3DCore::QEntity
//      *entity)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController9setEntityEPN8Qt3DCore7QEntityE(
    Qt3DAnimation::QAnimationController *self,
    Qt3DCore::QEntity *entity) {
  self->setEntity(entity);
  const auto groups = self->animationGroupList();
  for (Qt3DAnimation::QAnimationGroup *const group : groups) {
    cuteFollowGroup(self, group);
    cuteFollowAnimations(group);
  }
  if (entity)
    QObject::connect(
        entity, &QObject::destroyed, self,
        [self, entity] {
          if (self->entity() == entity)
            self->setEntity(nullptr);
        },
        Qt::DirectConnection);
}

//  void Qt3DAnimation::QAnimationController::setRecursive(bool recursive)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController12setRecursiveEb(
    Qt3DAnimation::QAnimationController *self,
    bool recursive) {
  self->setRecursive(recursive);
}

//  void Qt3DAnimation::QAnimationController::activeAnimationGroupChanged(int
//      index)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController27activeAnimationGroupChangedEi(
    Qt3DAnimation::QAnimationController *self,
    int index) {
  self->activeAnimationGroupChanged(index);
}

//  void Qt3DAnimation::QAnimationController::positionChanged(float position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController15positionChangedEf(
    Qt3DAnimation::QAnimationController *self,
    float position) {
  self->positionChanged(position);
}

//  void Qt3DAnimation::QAnimationController::positionScaleChanged(float
//      scale)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController20positionScaleChangedEf(
    Qt3DAnimation::QAnimationController *self,
    float scale) {
  self->positionScaleChanged(scale);
}

//  void Qt3DAnimation::QAnimationController::positionOffsetChanged(float
//      offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController21positionOffsetChangedEf(
    Qt3DAnimation::QAnimationController *self,
    float offset) {
  self->positionOffsetChanged(offset);
}

//  void Qt3DAnimation::QAnimationController::entityChanged(Qt3DCore::QEntity
//      *entity)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController13entityChangedEPN8Qt3DCore7QEntityE(
    Qt3DAnimation::QAnimationController *self,
    Qt3DCore::QEntity *entity) {
  self->entityChanged(entity);
}

//  void Qt3DAnimation::QAnimationController::recursiveChanged(bool
//      recursive)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QAnimationController16recursiveChangedEb(
    Qt3DAnimation::QAnimationController *self,
    bool recursive) {
  self->recursiveChanged(recursive);
}



//  a QList<Qt3DAnimation::QAnimationGroup *> a ritual of
//      Qt3DAnimation::QAnimationController gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_QAnimationController__QList_Qt3DAnimation_QAnimationGroup(
    QList<Qt3DAnimation::QAnimationGroup *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a Python function taken by a CuteQt3DAnimation_QAnimationController, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QAnimationController(
    Qt3DAnimation::QAnimationController *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QAnimationController *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DAnimation::QAnimationController, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DAnimation_QAnimationController() {
  return &Qt3DAnimation::QAnimationController::staticMetaObject;
}
