//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickanimation_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlproperty.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuickAbstractAnimation that Python can take functions over in. Every QQuickAbstractAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickAbstractAnimationCall0)(const void *, int *);
typedef void (*CuteQQuickAbstractAnimationCall1)(const void *, int *);
typedef int (*CuteQQuickAbstractAnimationCall2)(const void *, int *);
typedef void * (*CuteQQuickAbstractAnimationCall3)(const void *, QQuickStateActions *, QQmlProperties *, int, QObject *, int *);
typedef void (*CuteQQuickAbstractAnimationCall4)(const void *, const QQmlProperty *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickAbstractAnimationCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickAbstractAnimationCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAbstractAnimationCall7)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAbstractAnimationCall8)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAbstractAnimationCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAbstractAnimationCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAbstractAnimationCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickAbstractAnimation : public QQuickAbstractAnimation {
public:
  using QQuickAbstractAnimation::QQuickAbstractAnimation;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QQuickAbstractAnimation14threadingModelEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QQuickAbstractAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyENS_19TransitionDirectionEP7QObject")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QQmlPropertyValueSource9setTargetERK12QQmlProperty")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQuickAbstractAnimation::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall0 call = reinterpret_cast<CuteQQuickAbstractAnimationCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::classBegin();
  }

  //  void QQuickAbstractAnimation::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall1 call = reinterpret_cast<CuteQQuickAbstractAnimationCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::componentComplete();
  }

  //  ThreadingModel QQuickAbstractAnimation::threadingModel() const
  QQuickAbstractAnimation::ThreadingModel threadingModel() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall2 call = reinterpret_cast<CuteQQuickAbstractAnimationCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QQuickAbstractAnimation::ThreadingModel>(given);
    }
    return QQuickAbstractAnimation::threadingModel();
  }

  //  QAbstractAnimationJob
  //      *QQuickAbstractAnimation::transition(QQuickStateActions &actions,
  //      QQmlProperties &modified, TransitionDirection direction, QObject
  //      *defaultTarget)
  QAbstractAnimationJob *transition(
      QQuickStateActions &actions,
      QQmlProperties &modified,
      QQuickAbstractAnimation::TransitionDirection direction,
      QObject *defaultTarget) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall3 call = reinterpret_cast<CuteQQuickAbstractAnimationCall3>(taken[3]);
      void * given = call(this, &actions, &modified, static_cast<int>(direction), defaultTarget, &handled);
      if (handled) return static_cast<QAbstractAnimationJob *>(given);
    }
    return QQuickAbstractAnimation::transition(actions, modified, direction, defaultTarget);
  }

  //  void QQuickAbstractAnimation::setTarget(const QQmlProperty &a0)
  void setTarget(const QQmlProperty &a0) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall4 call = reinterpret_cast<CuteQQuickAbstractAnimationCall4>(taken[4]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::setTarget(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall5 call = reinterpret_cast<CuteQQuickAbstractAnimationCall5>(taken[5]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall6 call = reinterpret_cast<CuteQQuickAbstractAnimationCall6>(taken[6]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall7 call = reinterpret_cast<CuteQQuickAbstractAnimationCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall8 call = reinterpret_cast<CuteQQuickAbstractAnimationCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall9 call = reinterpret_cast<CuteQQuickAbstractAnimationCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall10 call = reinterpret_cast<CuteQQuickAbstractAnimationCall10>(taken[10]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickAbstractAnimationCall11 call = reinterpret_cast<CuteQQuickAbstractAnimationCall11>(taken[11]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickAbstractAnimation::metaObject();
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
    return QQuickAbstractAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickAbstractAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickAbstractAnimation10metaObjectEv(
    const QQuickAbstractAnimation *self) {
  return self->metaObject();
}

//  void *QQuickAbstractAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQuickAbstractAnimation11qt_metacastEPKc(
    QQuickAbstractAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickAbstractAnimation::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickAbstractAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickAbstractAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickAbstractAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QQuickAbstractAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickAbstractAnimation::tr(s, c, n));
}

//  QQuickAbstractAnimationPrivate *QQuickAbstractAnimation::d_func()
extern "C" Q_DECL_EXPORT
QQuickAbstractAnimationPrivate *ritual_ZN23QQuickAbstractAnimation6d_funcEv(
    QQuickAbstractAnimation *self) {
  return self->d_func();
}

//  const QQuickAbstractAnimationPrivate *QQuickAbstractAnimation::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickAbstractAnimationPrivate *ritual_ZNK23QQuickAbstractAnimation6d_funcEv(
    const QQuickAbstractAnimation *self) {
  return self->d_func();
}

//  void QQuickAbstractAnimation::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation24qt_qmlMarker_uncreatableEv(
    QQuickAbstractAnimation *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QQuickAbstractAnimation::QQuickAbstractAnimation(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickAbstractAnimation *ritual_ZN23QQuickAbstractAnimationC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickAbstractAnimation(parent);
}

//  QQuickAbstractAnimation::~QQuickAbstractAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimationD1Ev(QQuickAbstractAnimation *self) {
  delete self;
}

//  bool QQuickAbstractAnimation::isRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickAbstractAnimation9isRunningEv(
    const QQuickAbstractAnimation *self) {
  return self->isRunning();
}

//  void QQuickAbstractAnimation::setRunning(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation10setRunningEb(
    QQuickAbstractAnimation *self,
    bool a0) {
  self->setRunning(a0);
}

//  bool QQuickAbstractAnimation::isPaused() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickAbstractAnimation8isPausedEv(
    const QQuickAbstractAnimation *self) {
  return self->isPaused();
}

//  void QQuickAbstractAnimation::setPaused(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation9setPausedEb(
    QQuickAbstractAnimation *self,
    bool a0) {
  self->setPaused(a0);
}

//  bool QQuickAbstractAnimation::alwaysRunToEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickAbstractAnimation14alwaysRunToEndEv(
    const QQuickAbstractAnimation *self) {
  return self->alwaysRunToEnd();
}

//  void QQuickAbstractAnimation::setAlwaysRunToEnd(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation17setAlwaysRunToEndEb(
    QQuickAbstractAnimation *self,
    bool a0) {
  self->setAlwaysRunToEnd(a0);
}

//  int QQuickAbstractAnimation::loops() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QQuickAbstractAnimation5loopsEv(
    const QQuickAbstractAnimation *self) {
  return self->loops();
}

//  void QQuickAbstractAnimation::setLoops(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation8setLoopsEi(
    QQuickAbstractAnimation *self,
    int a0) {
  self->setLoops(a0);
}

//  int QQuickAbstractAnimation::duration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QQuickAbstractAnimation8durationEv(
    const QQuickAbstractAnimation *self) {
  return self->duration();
}

//  int QQuickAbstractAnimation::currentTime()
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickAbstractAnimation11currentTimeEv(
    QQuickAbstractAnimation *self) {
  return self->currentTime();
}

//  void QQuickAbstractAnimation::setCurrentTime(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation14setCurrentTimeEi(
    QQuickAbstractAnimation *self,
    int a0) {
  self->setCurrentTime(a0);
}

//  QQuickAnimationGroup *QQuickAbstractAnimation::group() const
extern "C" Q_DECL_EXPORT
QQuickAnimationGroup *ritual_ZNK23QQuickAbstractAnimation5groupEv(
    const QQuickAbstractAnimation *self) {
  return self->group();
}

//  void QQuickAbstractAnimation::setGroup(QQuickAnimationGroup *a0, int
//      index)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation8setGroupEP20QQuickAnimationGroupi(
    QQuickAbstractAnimation *self,
    QQuickAnimationGroup *a0,
    int index) {
  self->setGroup(a0, index);
}

//  void QQuickAbstractAnimation::setDefaultTarget(const QQmlProperty &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation16setDefaultTargetERK12QQmlProperty(
    QQuickAbstractAnimation *self,
    const QQmlProperty *a0) {
  self->setDefaultTarget(*a0);
}

//  void QQuickAbstractAnimation::setDisableUserControl()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation21setDisableUserControlEv(
    QQuickAbstractAnimation *self) {
  self->setDisableUserControl();
}

//  void QQuickAbstractAnimation::setEnableUserControl()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation20setEnableUserControlEv(
    QQuickAbstractAnimation *self) {
  self->setEnableUserControl();
}

//  bool QQuickAbstractAnimation::userControlDisabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickAbstractAnimation19userControlDisabledEv(
    const QQuickAbstractAnimation *self) {
  return self->userControlDisabled();
}

//  void QQuickAbstractAnimation::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation10classBeginEv(
    QQuickAbstractAnimation *self) {
  self->classBegin();
}

//  void QQuickAbstractAnimation::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation17componentCompleteEv(
    QQuickAbstractAnimation *self) {
  self->componentComplete();
}

//  ThreadingModel QQuickAbstractAnimation::threadingModel() const
extern "C" Q_DECL_EXPORT
QQuickAbstractAnimation::ThreadingModel ritual_ZNK23QQuickAbstractAnimation14threadingModelEv(
    const QQuickAbstractAnimation *self) {
  return self->threadingModel();
}

//  void QQuickAbstractAnimation::started()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation7startedEv(
    QQuickAbstractAnimation *self) {
  self->started();
}

//  void QQuickAbstractAnimation::stopped()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation7stoppedEv(
    QQuickAbstractAnimation *self) {
  self->stopped();
}

//  void QQuickAbstractAnimation::runningChanged(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation14runningChangedEb(
    QQuickAbstractAnimation *self,
    bool a0) {
  self->runningChanged(a0);
}

//  void QQuickAbstractAnimation::pausedChanged(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation13pausedChangedEb(
    QQuickAbstractAnimation *self,
    bool a0) {
  self->pausedChanged(a0);
}

//  void QQuickAbstractAnimation::alwaysRunToEndChanged(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation21alwaysRunToEndChangedEb(
    QQuickAbstractAnimation *self,
    bool a0) {
  self->alwaysRunToEndChanged(a0);
}

//  void QQuickAbstractAnimation::loopCountChanged(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation16loopCountChangedEi(
    QQuickAbstractAnimation *self,
    int a0) {
  self->loopCountChanged(a0);
}

//  void QQuickAbstractAnimation::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation8finishedEv(
    QQuickAbstractAnimation *self) {
  self->finished();
}

//  void QQuickAbstractAnimation::restart()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation7restartEv(
    QQuickAbstractAnimation *self) {
  self->restart();
}

//  void QQuickAbstractAnimation::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation5startEv(
    QQuickAbstractAnimation *self) {
  self->start();
}

//  void QQuickAbstractAnimation::pause()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation5pauseEv(
    QQuickAbstractAnimation *self) {
  self->pause();
}

//  void QQuickAbstractAnimation::resume()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation6resumeEv(
    QQuickAbstractAnimation *self) {
  self->resume();
}

//  void QQuickAbstractAnimation::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation4stopEv(
    QQuickAbstractAnimation *self) {
  self->stop();
}

//  void QQuickAbstractAnimation::complete()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation8completeEv(
    QQuickAbstractAnimation *self) {
  self->complete();
}

//  QQuickAbstractAnimation::QQuickAbstractAnimation(QQuickAbstractAnimationP
//      rivate &dd, QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickAbstractAnimation *ritual_ZN23QQuickAbstractAnimationC1ER30QQuickAbstractAnimationPrivateP7QObject(
    QQuickAbstractAnimationPrivate *dd,
    QObject *parent) {
  return new CuteQQuickAbstractAnimation(*dd, parent);
}

//  QAbstractAnimationJob
//      *QQuickAbstractAnimation::initInstance(QAbstractAnimationJob
//      *animation)
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob *ritual_ZN23QQuickAbstractAnimation12initInstanceEP21QAbstractAnimationJob(
    QQuickAbstractAnimation *self,
    QAbstractAnimationJob *animation) {
  return self->initInstance(animation);
}

//  QAbstractAnimationJob
//      *QQuickAbstractAnimation::transition(QQuickStateActions &actions,
//      QQmlProperties &modified, TransitionDirection direction, QObject
//      *defaultTarget)
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob *ritual_ZN23QQuickAbstractAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyENS_19TransitionDirectionEP7QObject(
    QQuickAbstractAnimation *self,
    QQuickStateActions *actions,
    QQmlProperties *modified,
    QQuickAbstractAnimation::TransitionDirection direction,
    QObject *defaultTarget) {
  return self->transition(*actions, *modified, direction, defaultTarget);
}

//  QAbstractAnimationJob *QQuickAbstractAnimation::qtAnimation()
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob *ritual_ZN23QQuickAbstractAnimation11qtAnimationEv(
    QQuickAbstractAnimation *self) {
  return self->qtAnimation();
}

//  void QQuickAbstractAnimation::setTarget(const QQmlProperty &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation9setTargetERK12QQmlProperty(
    QQuickAbstractAnimation *self,
    const QQmlProperty *a0) {
  self->setTarget(*a0);
}

//  void QQuickAbstractAnimation::notifyRunningChanged(bool running)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickAbstractAnimation20notifyRunningChangedEb(
    QQuickAbstractAnimation *self,
    bool running) {
  self->notifyRunningChanged(running);
}

//  QQuickAbstractAnimation as the QQmlPropertyValueSource it is built on
extern "C" Q_DECL_EXPORT
QQmlPropertyValueSource *ritual_cast_QQuickAbstractAnimation_QQmlPropertyValueSource(
    QQuickAbstractAnimation *self) {
  return static_cast<QQmlPropertyValueSource *>(self);
}

//  QQuickAbstractAnimation as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QQuickAbstractAnimation_QQmlParserStatus(
    QQuickAbstractAnimation *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQQuickAbstractAnimation, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickAbstractAnimation(
    QQuickAbstractAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickAbstractAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickAbstractAnimation, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickAbstractAnimation() {
  return &QQuickAbstractAnimation::staticMetaObject;
}

//  void QQuickAbstractAnimation::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickAbstractAnimation10classBeginEv(
    QQuickAbstractAnimation *self) {
  self->QQuickAbstractAnimation::classBegin();
}

//  void QQuickAbstractAnimation::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickAbstractAnimation17componentCompleteEv(
    QQuickAbstractAnimation *self) {
  self->QQuickAbstractAnimation::componentComplete();
}

//  ThreadingModel QQuickAbstractAnimation::threadingModel() const
extern "C" Q_DECL_EXPORT
QQuickAbstractAnimation::ThreadingModel ritual_own_ZNK23QQuickAbstractAnimation14threadingModelEv(
    const QQuickAbstractAnimation *self) {
  return self->QQuickAbstractAnimation::threadingModel();
}

//  void QQuickAbstractAnimation::setTarget(const QQmlProperty &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickAbstractAnimation9setTargetERK12QQmlProperty(
    QQuickAbstractAnimation *self,
    const QQmlProperty *a0) {
  self->QQuickAbstractAnimation::setTarget(*a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QQuickAbstractAnimation *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickAbstractAnimation *> *ritual_list_make_QQuickAbstractAnimation_ptr() {
  return new QList<QQuickAbstractAnimation *>();
}

//  void QList<QQuickAbstractAnimation *>::append(const
//      QQuickAbstractAnimation * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickAbstractAnimation_ptr(
    QList<QQuickAbstractAnimation *> *self,
    QQuickAbstractAnimation *element) {
  self->append(element);
}

//  qsizetype QList<QQuickAbstractAnimation *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickAbstractAnimation_ptr(
    const QList<QQuickAbstractAnimation *> *self) {
  return self->size();
}

//  const QQuickAbstractAnimation * &QList<QQuickAbstractAnimation
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickAbstractAnimation *ritual_list_at_QQuickAbstractAnimation_ptr(
    const QList<QQuickAbstractAnimation *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuickAbstractAnimation *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickAbstractAnimation_ptr(
    QList<QQuickAbstractAnimation *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QAbstractAnimationJob
//      *QQuickAbstractAnimation::transition(QQuickStateActions &actions,
//      QQmlProperties &modified, TransitionDirection direction, QObject
//      *defaultTarget)
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob *ritual_own_ZN23QQuickAbstractAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyENS_19TransitionDirectionEP7QObject(
    QQuickAbstractAnimation *self,
    QQuickStateActions *actions,
    QQmlProperties *modified,
    QQuickAbstractAnimation::TransitionDirection direction,
    QObject *defaultTarget) {
  return self->QQuickAbstractAnimation::transition(
      *actions,
      *modified,
      direction,
      defaultTarget);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQuickAbstractAnimation *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickAbstractAnimation_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuickAbstractAnimation *>>());
}

//  the QMetaSequence of QList<QQuickAbstractAnimation *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickAbstractAnimation_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickAbstractAnimation *>>());
}
