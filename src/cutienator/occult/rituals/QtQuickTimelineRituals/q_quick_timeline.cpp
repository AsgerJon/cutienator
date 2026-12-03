//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTimeline/6.12.0/QtQuickTimeline/private/qquicktimeline_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickTimeline/6.12.0/QtQuickTimeline/private/qtquicktimelineglobal_p.h>
#include <QtQuickTimeline/QtQuickTimeline>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTimeline/6.12.0/QtQuickTimeline/private/qquicktimeline_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTimeline/6.12.0/QtQuickTimeline/private/qquicktimelineanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtQml/QQmlListProperty>

//  Only a class built on QQuickTimeline may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickTimeline : QQuickTimeline {
  using QQuickTimeline::classBegin;
  using QQuickTimeline::componentComplete;
};

//  A QQuickTimeline that Python can take functions over in. Every QQuickTimeline
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickTimelineCall0)(const void *, int *);
typedef void (*CuteQQuickTimelineCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickTimelineCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickTimelineCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTimelineCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTimelineCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTimelineCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTimelineCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTimelineCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickTimeline : public QQuickTimeline {
public:
  using QQuickTimeline::QQuickTimeline;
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

  //  void QQuickTimeline::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickTimelineCall0 call = reinterpret_cast<CuteQQuickTimelineCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTimeline::classBegin();
  }

  //  void QQuickTimeline::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickTimelineCall1 call = reinterpret_cast<CuteQQuickTimelineCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTimeline::componentComplete();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickTimelineCall2 call = reinterpret_cast<CuteQQuickTimelineCall2>(taken[2]);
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
      CuteQQuickTimelineCall3 call = reinterpret_cast<CuteQQuickTimelineCall3>(taken[3]);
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
      CuteQQuickTimelineCall4 call = reinterpret_cast<CuteQQuickTimelineCall4>(taken[4]);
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
      CuteQQuickTimelineCall5 call = reinterpret_cast<CuteQQuickTimelineCall5>(taken[5]);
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
      CuteQQuickTimelineCall6 call = reinterpret_cast<CuteQQuickTimelineCall6>(taken[6]);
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
      CuteQQuickTimelineCall7 call = reinterpret_cast<CuteQQuickTimelineCall7>(taken[7]);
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
      CuteQQuickTimelineCall8 call = reinterpret_cast<CuteQQuickTimelineCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickTimeline::metaObject();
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
    return QQuickTimeline::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickTimeline::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QQuickTimeline10metaObjectEv(
    const QQuickTimeline *self) {
  return self->metaObject();
}

//  void *QQuickTimeline::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QQuickTimeline11qt_metacastEPKc(
    QQuickTimeline *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickTimeline::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QQuickTimeline11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickTimeline *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickTimeline::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QQuickTimeline2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickTimeline::tr(s, c, n));
}

//  QQuickTimelinePrivate *QQuickTimeline::d_func()
extern "C" Q_DECL_EXPORT
QQuickTimelinePrivate *ritual_ZN14QQuickTimeline6d_funcEv(
    QQuickTimeline *self) {
  return self->d_func();
}

//  const QQuickTimelinePrivate *QQuickTimeline::d_func() const
extern "C" Q_DECL_EXPORT
const QQuickTimelinePrivate *ritual_ZNK14QQuickTimeline6d_funcEv(
    const QQuickTimeline *self) {
  return self->d_func();
}

//  QQuickTimeline::QQuickTimeline(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickTimeline *ritual_ZN14QQuickTimelineC1EP7QObject(QObject *parent) {
  return new CuteQQuickTimeline(parent);
}

//  QQmlListProperty<QQuickKeyframeGroup> QQuickTimeline::keyframeGroups()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQuickKeyframeGroup> *ritual_ZN14QQuickTimeline14keyframeGroupsEv(
    QQuickTimeline *self) {
  return new QQmlListProperty<QQuickKeyframeGroup>(self->keyframeGroups());
}

//  QQmlListProperty<QQuickTimelineAnimation> QQuickTimeline::animations()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQuickTimelineAnimation> *ritual_ZN14QQuickTimeline10animationsEv(
    QQuickTimeline *self) {
  return new QQmlListProperty<QQuickTimelineAnimation>(self->animations());
}

//  bool QQuickTimeline::enabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQuickTimeline7enabledEv(const QQuickTimeline *self) {
  return self->enabled();
}

//  void QQuickTimeline::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline10setEnabledEb(
    QQuickTimeline *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  qreal QQuickTimeline::startFrame() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickTimeline10startFrameEv(const QQuickTimeline *self) {
  return self->startFrame();
}

//  void QQuickTimeline::setStartFrame(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline13setStartFrameEd(
    QQuickTimeline *self,
    qreal a0) {
  self->setStartFrame(a0);
}

//  qreal QQuickTimeline::endFrame() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickTimeline8endFrameEv(const QQuickTimeline *self) {
  return self->endFrame();
}

//  void QQuickTimeline::setEndFrame(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline11setEndFrameEd(
    QQuickTimeline *self,
    qreal a0) {
  self->setEndFrame(a0);
}

//  qreal QQuickTimeline::currentFrame() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickTimeline12currentFrameEv(
    const QQuickTimeline *self) {
  return self->currentFrame();
}

//  void QQuickTimeline::setCurrentFrame(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline15setCurrentFrameEd(
    QQuickTimeline *self,
    qreal a0) {
  self->setCurrentFrame(a0);
}

//  void QQuickTimeline::reevaluate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline10reevaluateEv(QQuickTimeline *self) {
  self->reevaluate();
}

//  void QQuickTimeline::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline4initEv(QQuickTimeline *self) {
  self->init();
}

//  void QQuickTimeline::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline5resetEv(QQuickTimeline *self) {
  self->reset();
}

//  QList<QQuickTimelineAnimation *> QQuickTimeline::getAnimations() const
extern "C" Q_DECL_EXPORT
QList<QQuickTimelineAnimation *> *ritual_ZNK14QQuickTimeline13getAnimationsEv(
    const QQuickTimeline *self) {
  return new QList<QQuickTimelineAnimation *>(self->getAnimations());
}

//  void QQuickTimeline::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline10classBeginEv(QQuickTimeline *self) {
  self->classBegin();
}

//  void QQuickTimeline::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline17componentCompleteEv(QQuickTimeline *self) {
  self->componentComplete();
}

//  void QQuickTimeline::enabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline14enabledChangedEv(QQuickTimeline *self) {
  self->enabledChanged();
}

//  void QQuickTimeline::startFrameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline17startFrameChangedEv(QQuickTimeline *self) {
  self->startFrameChanged();
}

//  void QQuickTimeline::endFrameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline15endFrameChangedEv(QQuickTimeline *self) {
  self->endFrameChanged();
}

//  void QQuickTimeline::currentFrameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickTimeline19currentFrameChangedEv(QQuickTimeline *self) {
  self->currentFrameChanged();
}

//  QQuickTimeline as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QQuickTimeline_QQmlParserStatus(
    QQuickTimeline *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQQuickTimeline, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTimeline(
    QQuickTimeline *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTimeline *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickTimeline, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickTimeline() {
  return &QQuickTimeline::staticMetaObject;
}

//  void QQuickTimeline::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QQuickTimeline10classBeginEv(QQuickTimeline *self) {
  static_cast<OwnQQuickTimeline *>(self)->OwnQQuickTimeline::classBegin();
}

//  void QQuickTimeline::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QQuickTimeline17componentCompleteEv(
    QQuickTimeline *self) {
  static_cast<OwnQQuickTimeline *>(self)->OwnQQuickTimeline::componentComplete();
}

//  a QQmlListProperty<QQuickKeyframeGroup> a ritual of QQuickTimeline gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickTimeline__QQmlListProperty_QQuickKeyframeGroup(
    QQmlListProperty<QQuickKeyframeGroup> *self) {
  delete self;
}

//  a QQmlListProperty<QQuickTimelineAnimation> a ritual of QQuickTimeline
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickTimeline__QQmlListProperty_QQuickTimelineAnimation(
    QQmlListProperty<QQuickTimelineAnimation> *self) {
  delete self;
}
