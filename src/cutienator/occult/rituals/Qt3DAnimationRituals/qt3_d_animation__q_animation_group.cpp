//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/qanimationgroup.h, Qt 6.12.0. Changes made here are lost,
//  save 'removeAnimation', and what 'setAnimations' and 'addAnimation' do
//  after Qt's own, written by hand on 2026-12-23, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <Qt3DAnimation/qanimationgroup.h>
#include <QtCore/qstring.h>
#include <QtCore/QList>
#include <Qt3DAnimation/Qt3DAnimation>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  By hand on 2026-12-23 (the ledger's P251): Qt reads through the address of
//  an animation that is gone.
static void cuteLeaveAnimation(Qt3DAnimation::QAnimationGroup *self,
                               Qt3DAnimation::QAbstractAnimation *animation) {
  auto left = self->animationList();
  if (left.removeAll(animation))
    self->setAnimations(left);
}

static void cuteFollowAnimation(Qt3DAnimation::QAnimationGroup *self,
                                Qt3DAnimation::QAbstractAnimation *animation) {
  if (animation)
    QObject::connect(
        animation, &QObject::destroyed, self,
        [self, animation] { cuteLeaveAnimation(self, animation); },
        Qt::DirectConnection);
}

//  Has a group let go of each of its animations as that goes; for the groups
//  a QAnimationController makes itself as well. A second look at the same one
//  does nothing.
void cuteFollowAnimations(Qt3DAnimation::QAnimationGroup *self) {
  const auto animations = self->animationList();
  for (Qt3DAnimation::QAbstractAnimation *const animation : animations)
    cuteFollowAnimation(self, animation);
}

//  A Qt3DAnimation::QAnimationGroup that Python can take functions over in. Every Qt3DAnimation::QAnimationGroup
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QAnimationGroupCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QAnimationGroupCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAnimationGroupCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAnimationGroupCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAnimationGroupCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAnimationGroupCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QAnimationGroupCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DAnimation_QAnimationGroup : public Qt3DAnimation::QAnimationGroup {
public:
  using Qt3DAnimation::QAnimationGroup::QAnimationGroup;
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
      CuteQt3DAnimation_QAnimationGroupCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationGroupCall0>(taken[0]);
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
      CuteQt3DAnimation_QAnimationGroupCall1 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationGroupCall1>(taken[1]);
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
      CuteQt3DAnimation_QAnimationGroupCall2 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationGroupCall2>(taken[2]);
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
      CuteQt3DAnimation_QAnimationGroupCall3 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationGroupCall3>(taken[3]);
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
      CuteQt3DAnimation_QAnimationGroupCall4 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationGroupCall4>(taken[4]);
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
      CuteQt3DAnimation_QAnimationGroupCall5 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationGroupCall5>(taken[5]);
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
      CuteQt3DAnimation_QAnimationGroupCall6 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationGroupCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DAnimation::QAnimationGroup::metaObject();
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
    return Qt3DAnimation::QAnimationGroup::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DAnimation::QAnimationGroup::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13Qt3DAnimation15QAnimationGroup10metaObjectEv(
    const Qt3DAnimation::QAnimationGroup *self) {
  return self->metaObject();
}

//  void *Qt3DAnimation::QAnimationGroup::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13Qt3DAnimation15QAnimationGroup11qt_metacastEPKc(
    Qt3DAnimation::QAnimationGroup *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DAnimation::QAnimationGroup::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13Qt3DAnimation15QAnimationGroup11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DAnimation::QAnimationGroup *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DAnimation::QAnimationGroup::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13Qt3DAnimation15QAnimationGroup2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DAnimation::QAnimationGroup::tr(s, c, n));
}

//  Qt3DAnimation::QAnimationGroup::QAnimationGroup(QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationGroup *ritual_ZN13Qt3DAnimation15QAnimationGroupC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DAnimation_QAnimationGroup(parent);
}

//  QString Qt3DAnimation::QAnimationGroup::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13Qt3DAnimation15QAnimationGroup4nameEv(
    const Qt3DAnimation::QAnimationGroup *self) {
  return new QString(self->name());
}

//  QList<Qt3DAnimation::QAbstractAnimation *>
//      Qt3DAnimation::QAnimationGroup::animationList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::QAbstractAnimation *> *ritual_ZN13Qt3DAnimation15QAnimationGroup13animationListEv(
    Qt3DAnimation::QAnimationGroup *self) {
  return new QList<Qt3DAnimation::QAbstractAnimation *>(
      self->animationList());
}

//  float Qt3DAnimation::QAnimationGroup::position() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation15QAnimationGroup8positionEv(
    const Qt3DAnimation::QAnimationGroup *self) {
  return self->position();
}

//  float Qt3DAnimation::QAnimationGroup::duration() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation15QAnimationGroup8durationEv(
    const Qt3DAnimation::QAnimationGroup *self) {
  return self->duration();
}

//  void Qt3DAnimation::QAnimationGroup::setAnimations(const
//      QList<Qt3DAnimation::QAbstractAnimation *> &animations)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation15QAnimationGroup13setAnimationsERK5QListIPNS_18QAbstractAnimationEE(
    Qt3DAnimation::QAnimationGroup *self,
    const QList<Qt3DAnimation::QAbstractAnimation *> *animations) {
  self->setAnimations(*animations);
  cuteFollowAnimations(self);
}

//  void Qt3DAnimation::QAnimationGroup::addAnimation(Qt3DAnimation::QAbstrac
//      tAnimation *animation)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation15QAnimationGroup12addAnimationEPNS_18QAbstractAnimationE(
    Qt3DAnimation::QAnimationGroup *self,
    Qt3DAnimation::QAbstractAnimation *animation) {
  self->addAnimation(animation);
  cuteFollowAnimation(self, animation);
}

//  void Qt3DAnimation::QAnimationGroup::removeAnimation(Qt3DAnimation::QAbst
//      ractAnimation *animation)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation15QAnimationGroup15removeAnimationEPNS_18QAbstractAnimationE(
    Qt3DAnimation::QAnimationGroup *self,
    Qt3DAnimation::QAbstractAnimation *animation) {
  //  Qt's own takes one out where the group does not have it, and so none.
  cuteLeaveAnimation(self, animation);
}

//  void Qt3DAnimation::QAnimationGroup::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation15QAnimationGroup7setNameERK7QString(
    Qt3DAnimation::QAnimationGroup *self,
    const QString *name) {
  self->setName(*name);
}

//  void Qt3DAnimation::QAnimationGroup::setPosition(float position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation15QAnimationGroup11setPositionEf(
    Qt3DAnimation::QAnimationGroup *self,
    float position) {
  self->setPosition(position);
}

//  void Qt3DAnimation::QAnimationGroup::nameChanged(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation15QAnimationGroup11nameChangedERK7QString(
    Qt3DAnimation::QAnimationGroup *self,
    const QString *name) {
  self->nameChanged(*name);
}

//  void Qt3DAnimation::QAnimationGroup::positionChanged(float position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation15QAnimationGroup15positionChangedEf(
    Qt3DAnimation::QAnimationGroup *self,
    float position) {
  self->positionChanged(position);
}

//  void Qt3DAnimation::QAnimationGroup::durationChanged(float duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation15QAnimationGroup15durationChangedEf(
    Qt3DAnimation::QAnimationGroup *self,
    float duration) {
  self->durationChanged(duration);
}



//  a QList<Qt3DAnimation::QAbstractAnimation *> a ritual of
//      Qt3DAnimation::QAnimationGroup gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_QAnimationGroup__QList_Qt3DAnimation_QAbstractAnimation(
    QList<Qt3DAnimation::QAbstractAnimation *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<Qt3DAnimation::QAnimationGroup *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::QAnimationGroup *> *ritual_list_make_Qt3DAnimation__QAnimationGroup_ptr() {
  return new QList<Qt3DAnimation::QAnimationGroup *>();
}

//  void QList<Qt3DAnimation::QAnimationGroup *>::append(const
//      Qt3DAnimation::QAnimationGroup * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__QAnimationGroup_ptr(
    QList<Qt3DAnimation::QAnimationGroup *> *self,
    Qt3DAnimation::QAnimationGroup *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DAnimation::QAnimationGroup *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__QAnimationGroup_ptr(
    const QList<Qt3DAnimation::QAnimationGroup *> *self) {
  return self->size();
}

//  const Qt3DAnimation::QAnimationGroup *
//      &QList<Qt3DAnimation::QAnimationGroup *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationGroup *ritual_list_at_Qt3DAnimation__QAnimationGroup_ptr(
    const QList<Qt3DAnimation::QAnimationGroup *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DAnimation::QAnimationGroup *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__QAnimationGroup_ptr(
    QList<Qt3DAnimation::QAnimationGroup *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DAnimation::QAnimationGroup *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__QAnimationGroup_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::QAnimationGroup *>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::QAnimationGroup *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__QAnimationGroup_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::QAnimationGroup *>>());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a Python function taken by a CuteQt3DAnimation_QAnimationGroup, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QAnimationGroup(
    Qt3DAnimation::QAnimationGroup *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QAnimationGroup *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DAnimation::QAnimationGroup, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DAnimation_QAnimationGroup() {
  return &Qt3DAnimation::QAnimationGroup::staticMetaObject;
}
