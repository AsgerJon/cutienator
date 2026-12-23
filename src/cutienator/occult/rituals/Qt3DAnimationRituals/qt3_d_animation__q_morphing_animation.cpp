//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/qmorphinganimation.h, Qt 6.12.0. Changes made here are
//  lost, save the constructor of the Cute++ class with 'cuteIsReady',
//  'cuteRows' and 'cuteNames', and what the rituals of 'setMorphTargets' and
//  'addMorphTarget' note there, written by hand on 2026-12-23, and the look
//  at some properties ('cuteChecked'), written by hand on 2026-12-23, and
//  what 'setTarget' and the functions for morph targets do beside Qt's own,
//  written by hand on 2026-12-23, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <Qt3DAnimation/qmorphinganimation.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(easingcurve)
#include <QtCore/qeasingcurve.h>
#endif
#include <QtCore/QVector>
#include <Qt3DAnimation/Qt3DAnimation>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/private/qobject_p.h>
#include <Qt3DAnimation/private/qmorphinganimation_p.h>
#include <Qt3DAnimation/qmorphtarget.h>
#include <Qt3DCore/qattribute.h>
#include <Qt3DCore/qgeometry.h>
#include <Qt3DRender/qgeometryrenderer.h>

//  By hand on 2026-12-23 (the ledger's P251): Qt reads through the address of
//  a morph target that is gone, and through that of one it was asked to
//  remove, whose attributes it still means to take out of the geometry.
static void cuteLeaveMorphTarget(Qt3DAnimation::QMorphingAnimation *self,
                                 Qt3DAnimation::QMorphTarget *target) {
  auto *const own = static_cast<Qt3DAnimation::QMorphingAnimationPrivate *>(
      QObjectPrivate::get(self));
  if (own->m_currentTarget == target) {
    own->m_currentTarget = nullptr;
    if (own->m_target && own->m_target->geometry()) {
      const auto attributes = target->attributeList();
      for (Qt3DCore::QAttribute *const attribute : attributes)
        own->m_target->geometry()->removeAttribute(attribute);
    }
  }
  self->removeMorphTarget(target);
}

static void cuteFollowMorphTarget(Qt3DAnimation::QMorphingAnimation *self,
                                  Qt3DAnimation::QMorphTarget *target) {
  if (target)
    QObject::connect(
        target, &QObject::destroyed, self,
        [self, target] { cuteLeaveMorphTarget(self, target); },
        Qt::DirectConnection);
}

//  A Qt3DAnimation::QMorphingAnimation that Python can take functions over in. Every Qt3DAnimation::QMorphingAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QMorphingAnimationCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QMorphingAnimationCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QMorphingAnimationCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QMorphingAnimationCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QMorphingAnimationCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QMorphingAnimationCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QMorphingAnimationCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
//  Calls 'updateAnimation', which is private: only naming it here, where
//  C++ asks for no access, gives it.
namespace {
void cuteUpdate(Qt3DAnimation::QMorphingAnimation *animation, float position);
template <auto Update>
struct CuteUpdating {
  friend void cuteUpdate(
      Qt3DAnimation::QMorphingAnimation *animation, float position) {
    (animation->*Update)(position);
  }
};
template struct CuteUpdating<&Qt3DAnimation::QMorphingAnimation::updateAnimation>;
}  // namespace

class CuteQt3DAnimation_QMorphingAnimation : public Qt3DAnimation::QMorphingAnimation {
public:
  //  Qt reads the weights and the attributes for a position without looking
  //  whether they are there: past the end of a list where a position has
  //  fewer weights than there are morph targets, or where none was given.
  //  'updateAnimation' is asked only where they are.
  explicit CuteQt3DAnimation_QMorphingAnimation(QObject *parent)
      : Qt3DAnimation::QMorphingAnimation(parent) {
    using Base = Qt3DAnimation::QAbstractAnimation;
    disconnect(this, &Base::positionChanged, this, nullptr);
    connect(this, &Base::positionChanged, this, [this](float position) {
      if (cuteIsReady(position))
        cuteUpdate(this, position);
      else
        qWarning("QMorphingAnimation: nothing is shown at %f, as the target "
                 "positions, the weights or the attributes of a morph target "
                 "are missing for it", double(position));
    });
    connect(this, &Qt3DAnimation::QMorphingAnimation::targetPositionsChanged,
            this, [this] {
      cuteRows = qMax(cuteRows, targetPositions().size());
    });
  }

  //  How many lists of weights Qt has, which never grow fewer.
  qsizetype cuteRows = 0;
  //  How many attributes Qt moves, as the first morph target had them.
  qsizetype cuteNames = 0;

  bool cuteIsReady(float position) {
    if (!target() || !target()->geometry())
      return true;
    const QList<float> positions = targetPositions();
    if (positions.isEmpty() || cuteRows < positions.size())
      return false;
    const auto targets = morphTargetList();
    //  Whether each morph target one list of weights brings in is there.
    const auto has = [&](const QList<float> &weights) {
      for (qsizetype i = 0; i < weights.size(); ++i) {
        if (!qFuzzyIsNull(weights.at(i))
            && (i >= targets.size()
                || targets.at(i)->attributeList().size() < cuteNames))
          return false;
      }
      return true;
    };
    if (position < positions.first())
      return has(getWeights(0));
    if (position >= positions.last())
      return has(getWeights(int(cuteRows) - 1));
    for (qsizetype i = 0; i + 1 < positions.size(); ++i) {
      if (position < positions.at(i) || position >= positions.at(i + 1))
        continue;
      const QList<float> before = getWeights(int(i));
      const QList<float> after = getWeights(int(i) + 1);
      if (before.size() < targets.size() || after.size() < targets.size()
          || !has(before.first(targets.size()))
          || !has(after.first(targets.size())))
        return false;
    }
    return true;
  }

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
      CuteQt3DAnimation_QMorphingAnimationCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphingAnimationCall0>(taken[0]);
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
      CuteQt3DAnimation_QMorphingAnimationCall1 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphingAnimationCall1>(taken[1]);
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
      CuteQt3DAnimation_QMorphingAnimationCall2 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphingAnimationCall2>(taken[2]);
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
      CuteQt3DAnimation_QMorphingAnimationCall3 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphingAnimationCall3>(taken[3]);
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
      CuteQt3DAnimation_QMorphingAnimationCall4 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphingAnimationCall4>(taken[4]);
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
      CuteQt3DAnimation_QMorphingAnimationCall5 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphingAnimationCall5>(taken[5]);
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
      CuteQt3DAnimation_QMorphingAnimationCall6 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphingAnimationCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DAnimation::QMorphingAnimation::metaObject();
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
    return Qt3DAnimation::QMorphingAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DAnimation::QMorphingAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13Qt3DAnimation18QMorphingAnimation10metaObjectEv(
    const Qt3DAnimation::QMorphingAnimation *self) {
  return self->metaObject();
}

//  void *Qt3DAnimation::QMorphingAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13Qt3DAnimation18QMorphingAnimation11qt_metacastEPKc(
    Qt3DAnimation::QMorphingAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DAnimation::QMorphingAnimation::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13Qt3DAnimation18QMorphingAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DAnimation::QMorphingAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DAnimation::QMorphingAnimation::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13Qt3DAnimation18QMorphingAnimation2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DAnimation::QMorphingAnimation::tr(s, c, n));
}

//  Qt3DAnimation::QMorphingAnimation::QMorphingAnimation(QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphingAnimation *ritual_ZN13Qt3DAnimation18QMorphingAnimationC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DAnimation_QMorphingAnimation(parent);
}

//  QVector<float> Qt3DAnimation::QMorphingAnimation::targetPositions() const
extern "C" Q_DECL_EXPORT
QVector<float> *ritual_ZNK13Qt3DAnimation18QMorphingAnimation15targetPositionsEv(
    const Qt3DAnimation::QMorphingAnimation *self) {
  return new QVector<float>(self->targetPositions());
}

//  float Qt3DAnimation::QMorphingAnimation::interpolator() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation18QMorphingAnimation12interpolatorEv(
    const Qt3DAnimation::QMorphingAnimation *self) {
  return self->interpolator();
}

//  Qt3DRender::QGeometryRenderer
//      *Qt3DAnimation::QMorphingAnimation::target() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryRenderer *ritual_ZNK13Qt3DAnimation18QMorphingAnimation6targetEv(
    const Qt3DAnimation::QMorphingAnimation *self) {
  return self->target();
}

//  QString Qt3DAnimation::QMorphingAnimation::targetName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13Qt3DAnimation18QMorphingAnimation10targetNameEv(
    const Qt3DAnimation::QMorphingAnimation *self) {
  return new QString(self->targetName());
}

//  QMorphingAnimation::Method Qt3DAnimation::QMorphingAnimation::method()
//      const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphingAnimation::Method ritual_ZNK13Qt3DAnimation18QMorphingAnimation6methodEv(
    const Qt3DAnimation::QMorphingAnimation *self) {
  return self->method();
}

//  QEasingCurve Qt3DAnimation::QMorphingAnimation::easing() const
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZNK13Qt3DAnimation18QMorphingAnimation6easingEv(
    const Qt3DAnimation::QMorphingAnimation *self) {
  return new QEasingCurve(self->easing());
}

//  void Qt3DAnimation::QMorphingAnimation::setMorphTargets(const
//      QVector<Qt3DAnimation::QMorphTarget *> &targets)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation15setMorphTargetsERK5QListIPNS_12QMorphTargetEE(
    Qt3DAnimation::QMorphingAnimation *self,
    const QVector<Qt3DAnimation::QMorphTarget *> *targets) {
  const auto before = self->morphTargetList();
  for (Qt3DAnimation::QMorphTarget *const target : before)
    if (!targets->contains(target))
      cuteLeaveMorphTarget(self, target);
  self->setMorphTargets(*targets);
  for (Qt3DAnimation::QMorphTarget *const target : *targets)
    cuteFollowMorphTarget(self, target);
  if (auto *cute = dynamic_cast<CuteQt3DAnimation_QMorphingAnimation *>(self))
    cute->cuteNames = targets->first()->attributeNames().size();
}

//  void Qt3DAnimation::QMorphingAnimation::addMorphTarget(Qt3DAnimation::QMo
//      rphTarget *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation14addMorphTargetEPNS_12QMorphTargetE(
    Qt3DAnimation::QMorphingAnimation *self,
    Qt3DAnimation::QMorphTarget *target) {
  auto *cute = dynamic_cast<CuteQt3DAnimation_QMorphingAnimation *>(self);
  if (cute && !cute->cuteNames && !self->morphTargetList().contains(target))
    cute->cuteNames = target->attributeNames().size();
  self->addMorphTarget(target);
  cuteFollowMorphTarget(self, target);
}

//  void Qt3DAnimation::QMorphingAnimation::removeMorphTarget(Qt3DAnimation::
//      QMorphTarget *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation17removeMorphTargetEPNS_12QMorphTargetE(
    Qt3DAnimation::QMorphingAnimation *self,
    Qt3DAnimation::QMorphTarget *target) {
  cuteLeaveMorphTarget(self, target);
}

//  void Qt3DAnimation::QMorphingAnimation::setWeights(int positionIndex,
//      const QVector<float> &weights)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation10setWeightsEiRK5QListIfE(
    Qt3DAnimation::QMorphingAnimation *self,
    int positionIndex,
    const QVector<float> *weights) {
  self->setWeights(positionIndex, *weights);
}

//  QVector<float> Qt3DAnimation::QMorphingAnimation::getWeights(int
//      positionIndex)
extern "C" Q_DECL_EXPORT
QVector<float> *ritual_ZN13Qt3DAnimation18QMorphingAnimation10getWeightsEi(
    Qt3DAnimation::QMorphingAnimation *self,
    int positionIndex) {
  return new QVector<float>(self->getWeights(positionIndex));
}

//  QVector<Qt3DAnimation::QMorphTarget *>
//      Qt3DAnimation::QMorphingAnimation::morphTargetList()
extern "C" Q_DECL_EXPORT
QVector<Qt3DAnimation::QMorphTarget *> *ritual_ZN13Qt3DAnimation18QMorphingAnimation15morphTargetListEv(
    Qt3DAnimation::QMorphingAnimation *self) {
  return new QVector<Qt3DAnimation::QMorphTarget *>(self->morphTargetList());
}

//  void Qt3DAnimation::QMorphingAnimation::setTargetPositions(const
//      QVector<float> &targetPositions)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation18setTargetPositionsERK5QListIfE(
    Qt3DAnimation::QMorphingAnimation *self,
    const QVector<float> *targetPositions) {
  self->setTargetPositions(*targetPositions);
}

//  void Qt3DAnimation::QMorphingAnimation::setTarget(Qt3DRender::QGeometryRe
//      nderer *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation9setTargetEPN10Qt3DRender17QGeometryRendererE(
    Qt3DAnimation::QMorphingAnimation *self,
    Qt3DRender::QGeometryRenderer *target) {
  self->setTarget(target);
  //  By hand on 2026-12-23 (the ledger's P251): Qt reads through the
  //  address of a target that is gone.
  if (target)
    QObject::connect(
        target, &QObject::destroyed, self,
        [self, target] {
          if (self->target() == target)
            self->setTarget(nullptr);
        },
        Qt::DirectConnection);
}

//  void Qt3DAnimation::QMorphingAnimation::setTargetName(const QString name)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation13setTargetNameE7QString(
    Qt3DAnimation::QMorphingAnimation *self,
    const QString *name) {
  self->setTargetName(*name);
}

//  void
//      Qt3DAnimation::QMorphingAnimation::setMethod(QMorphingAnimation::Meth
//      od method)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation9setMethodENS0_6MethodE(
    Qt3DAnimation::QMorphingAnimation *self,
    Qt3DAnimation::QMorphingAnimation::Method method) {
  self->setMethod(method);
}

//  void Qt3DAnimation::QMorphingAnimation::setEasing(const QEasingCurve
//      &easing)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation9setEasingERK12QEasingCurve(
    Qt3DAnimation::QMorphingAnimation *self,
    const QEasingCurve *easing) {
  self->setEasing(*easing);
}

//  void Qt3DAnimation::QMorphingAnimation::targetPositionsChanged(const
//      QVector<float> &targetPositions)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation22targetPositionsChangedERK5QListIfE(
    Qt3DAnimation::QMorphingAnimation *self,
    const QVector<float> *targetPositions) {
  self->targetPositionsChanged(*targetPositions);
}

//  void Qt3DAnimation::QMorphingAnimation::interpolatorChanged(float
//      interpolator)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation19interpolatorChangedEf(
    Qt3DAnimation::QMorphingAnimation *self,
    float interpolator) {
  self->interpolatorChanged(interpolator);
}

//  void Qt3DAnimation::QMorphingAnimation::targetChanged(Qt3DRender::QGeomet
//      ryRenderer *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation13targetChangedEPN10Qt3DRender17QGeometryRendererE(
    Qt3DAnimation::QMorphingAnimation *self,
    Qt3DRender::QGeometryRenderer *target) {
  self->targetChanged(target);
}

//  void Qt3DAnimation::QMorphingAnimation::targetNameChanged(const QString
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation17targetNameChangedERK7QString(
    Qt3DAnimation::QMorphingAnimation *self,
    const QString *name) {
  self->targetNameChanged(*name);
}

//  void Qt3DAnimation::QMorphingAnimation::methodChanged(QMorphingAnimation:
//      :Method method)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation13methodChangedENS0_6MethodE(
    Qt3DAnimation::QMorphingAnimation *self,
    Qt3DAnimation::QMorphingAnimation::Method method) {
  self->methodChanged(method);
}

//  void Qt3DAnimation::QMorphingAnimation::easingChanged(const QEasingCurve
//      &easing)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QMorphingAnimation13easingChangedERK12QEasingCurve(
    Qt3DAnimation::QMorphingAnimation *self,
    const QEasingCurve *easing) {
  self->easingChanged(*easing);
}




//  a QVector<float> a ritual of Qt3DAnimation::QMorphingAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_QMorphingAnimation__QVector_float(
    QVector<float> *self) {
  delete self;
}

//  a QVector<Qt3DAnimation::QMorphTarget *> a ritual of
//      Qt3DAnimation::QMorphingAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_QMorphingAnimation__QVector_Qt3DAnimation_QMorphTarget(
    QVector<Qt3DAnimation::QMorphTarget *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a Python function taken by a CuteQt3DAnimation_QMorphingAnimation, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QMorphingAnimation(
    Qt3DAnimation::QMorphingAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QMorphingAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DAnimation::QMorphingAnimation, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DAnimation_QMorphingAnimation() {
  return &Qt3DAnimation::QMorphingAnimation::staticMetaObject;
}
