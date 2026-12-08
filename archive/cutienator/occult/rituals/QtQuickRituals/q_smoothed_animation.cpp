//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicksmoothedanimation_p_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: added are 1 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Edited by hand on 2026-11-27: the
//  copy of QSmoothedAnimationTimer's constructor taken from Qt is taken out
//  (1): under Microsoft's ABI it had this file write
//  QSmoothedAnimationTimer's whole table of virtual functions, each of which
//  only the ritual file of QSmoothedAnimationTimer carries; that file now
//  carries the constructor alone. Kept as it is when the generator runs
//  again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicksmoothedanimation_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicksmoothedanimation_p.h>
#include <QtQuick/private/qquicksmoothedanimation_p_p.h>
#include <QtQuick/private/qquickanimation_p_p.h>
#include <QtQml/private/qcontinuinganimationgroupjob_p.h>
#include <QtCore/qmath.h>
#include <QtQml/qqmlproperty.h>
#include <QtQml/private/qqmlproperty_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 20, as local:qquicksmoothedanimation.cpp:DELAY_STOP_TIMER_INTERVAL
#define DELAY_STOP_TIMER_INTERVAL 32

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 94, as _ZN18QSmoothedAnimation11updateStateEN21QAbstractAnimationJob5StateES1_
inline void QSmoothedAnimation::updateState(QAbstractAnimationJob::State newState, QAbstractAnimationJob::State /*oldState*/)
{
    if (newState == QAbstractAnimationJob::Running)
        init();
}

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 205, as _ZN18QSmoothedAnimation17updateCurrentTimeEi
inline void QSmoothedAnimation::updateCurrentTime(int t)
{
    if (skipUpdate) {
        skipUpdate = false;
        return;
    }

    if (!isRunning() && !isPaused()) // This can happen if init() stops the animation in some cases
        return;

    qreal time_seconds = qreal(t - lastTime) / 1000.;

    qreal value = easeFollow(time_seconds);
    value *= (invert? -1.0: 1.0);
    QQmlPropertyPrivate::write(target, initialValue + value,
                                       QQmlPropertyData::BypassInterceptor
                                       | QQmlPropertyData::DontRemoveBinding);
}

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 277, as _ZNK18QSmoothedAnimation14debugAnimationE6QDebug
inline void QSmoothedAnimation::debugAnimation(QDebug d) const
{
    d << "SmoothedAnimationJob(" << Qt::hex << (const void *) this << Qt::dec << ")" << "duration:" << userDuration
      << "velocity:" << velocity << "target:" << target.object() << "property:" << target.name()
      << "to:" << to << "current velocity:" << trackVelocity;
}

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 106, as _ZNK18QSmoothedAnimation8durationEv
inline int QSmoothedAnimation::duration() const
{
    return -1;
}

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 41, as _ZN18QSmoothedAnimationC1EP30QQuickSmoothedAnimationPrivate
inline QSmoothedAnimation::QSmoothedAnimation(QQuickSmoothedAnimationPrivate *priv)
    : QAbstractAnimationJob(), to(0), velocity(200), userDuration(-1), maximumEasingTime(-1),
      reversingMode(QQuickSmoothedAnimation::Eased), initialVelocity(0),
      trackVelocity(0), initialValue(0), invert(false), finalDuration(-1), lastTime(0),
      skipUpdate(false), delayedStopTimer(new QSmoothedAnimationTimer(this)), animationTemplate(priv)
{
    delayedStopTimer->setInterval(DELAY_STOP_TIMER_INTERVAL);
    delayedStopTimer->setSingleShot(true);
}

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 51, as _ZN18QSmoothedAnimationD1Ev
inline QSmoothedAnimation::~QSmoothedAnimation()
{
    delete delayedStopTimer;
    if (animationTemplate) {
        if (target.object()) {
            auto it = animationTemplate->activeAnimations.constFind(target);
            if (it != animationTemplate->activeAnimations.cend() && it.value() == this)
                animationTemplate->activeAnimations.erase(it);
        } else {
            //target is no longer valid, need to search linearly
            for (auto it = animationTemplate->activeAnimations.cbegin(); it != animationTemplate->activeAnimations.cend(); ++it) {
                if (it.value() == this) {
                    animationTemplate->activeAnimations.erase(it);
                    break;
                }
            }
        }
    }
}

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 71, as _ZN18QSmoothedAnimation7restartEv
inline void QSmoothedAnimation::restart()
{
    initialVelocity = trackVelocity;
    if (isRunning())
        init();
    else
        start();
}

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 224, as _ZN18QSmoothedAnimation4initEv
inline void QSmoothedAnimation::init()
{
    if (velocity == 0) {
        stop();
        return;
    }

    if (delayedStopTimer->isActive())
        delayedStopTimer->stop();

    initialValue = target.read().toReal();
    lastTime = this->currentTime();

    if (to == initialValue) {
        stop();
        return;
    }

    bool hasReversed = trackVelocity != 0. &&
                      ((!invert) == ((initialValue - to) > 0));

    if (hasReversed) {
        switch (reversingMode) {
            default:
            case QQuickSmoothedAnimation::Eased:
                initialVelocity = -trackVelocity;
                break;
            case QQuickSmoothedAnimation::Sync:
                QQmlPropertyPrivate::write(target, to,
                                                   QQmlPropertyData::BypassInterceptor
                                                   | QQmlPropertyData::DontRemoveBinding);
                trackVelocity = 0;
                stop();
                return;
            case QQuickSmoothedAnimation::Immediate:
                initialVelocity = 0;
                break;
        }
    }

    trackVelocity = initialVelocity;

    invert = (to < initialValue);

    if (!recalc()) {
        QQmlPropertyPrivate::write(target, to,
                                           QQmlPropertyData::BypassInterceptor
                                           | QQmlPropertyData::DontRemoveBinding);
        stop();
        return;
    }
}

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 80, as _ZN18QSmoothedAnimation17prepareForRestartEv
inline void QSmoothedAnimation::prepareForRestart()
{
    initialVelocity = trackVelocity;
    if (isRunning()) {
        //we are joining a new wrapper group while running, our times need to be restarted
        skipUpdate = true;
        init();
        lastTime = 0;
    } else {
        skipUpdate = false;
        //we'll be started when the group starts, which will force an init()
    }
}

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 181, as _ZN18QSmoothedAnimation10easeFollowEd
inline qreal QSmoothedAnimation::easeFollow(qreal time_seconds)
{
    qreal value;
    if (time_seconds < tp) {
        trackVelocity = vi + time_seconds * a;
        value = 0.5 * a * time_seconds * time_seconds + vi * time_seconds;
    } else if (time_seconds < td) {
        time_seconds -= tp;
        trackVelocity = vp;
        value = sp + time_seconds * vp;
    } else if (time_seconds < tf) {
        time_seconds -= td;
        trackVelocity = vp - time_seconds * a;
        value = sd - 0.5 * d * time_seconds * time_seconds + vp * time_seconds;
    } else {
        trackVelocity = 0;
        value = s;
        delayedStop();
    }

    // to normalize 's' between [0..1], divide 'value' by 's'
    return value;
}

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 111, as _ZN18QSmoothedAnimation6recalcEv
inline bool QSmoothedAnimation::recalc()
{
    s = to - initialValue;
    vi = initialVelocity;

    s = (invert? -1.0: 1.0) * s;

    if (userDuration >= 0 && velocity > 0) {
        tf = s / velocity;
        if (tf > (userDuration / 1000.)) tf = (userDuration / 1000.);
    } else if (userDuration >= 0) {
        tf = userDuration / 1000.;
    } else if (velocity > 0) {
        tf = s / velocity;
    } else {
        return false;
    }

    finalDuration = qCeil(tf * 1000.0);

    if (maximumEasingTime == 0) {
        a = 0;
        d = 0;
        tp = 0;
        td = tf;
        vp = velocity;
        sp = 0;
        sd = s;
    } else if (maximumEasingTime != -1 && tf > (maximumEasingTime / 1000.)) {
        qreal met = maximumEasingTime / 1000.;
        /*       tp|       |td
         * vp_      _______
         *         /       \
         * vi_    /         \
         *                   \
         *                    \   _ 0
         *       |ta|      |ta|
         */
        qreal ta = met / 2.;
        a = (s - (vi * tf - 0.5 * vi * ta)) / (tf * ta - ta * ta);

        vp = vi + a * ta;
        d = vp / ta;
        tp = ta;
        sp = vi * ta + 0.5 * a * tp * tp;
        sd = sp + vp * (tf - 2 * ta);
        td = tf - ta;
    } else {
        qreal c1 = 0.25 * tf * tf;
        qreal c2 = 0.5 * vi * tf - s;
        qreal c3 = -0.25 * vi * vi;

        qreal a1 = (-c2 + qSqrt(c2 * c2 - 4 * c1 * c3)) / (2. * c1);

        qreal tp1 = 0.5 * tf - 0.5 * vi / a1;
        qreal vp1 = a1 * tp1 + vi;

        qreal sp1 = 0.5 * a1 * tp1 * tp1 + vi * tp1;

        a = a1;
        d = a1;
        tp = tp1;
        td = tp1;
        vp = vp1;
        sp = sp1;
        sd = sp1;
    }
    return true;
}

//  from ../qtdeclarative/src/quick/util/qquicksmoothedanimation.cpp, line 100, as _ZN18QSmoothedAnimation11delayedStopEv
inline void QSmoothedAnimation::delayedStop()
{
    if (!delayedStopTimer->isActive())
        delayedStopTimer->start();
}
//  -----------------------------------------------------------------------

//  Only a class built on QSmoothedAnimation may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSmoothedAnimation : QSmoothedAnimation {
  using QSmoothedAnimation::updateCurrentTime;
  using QSmoothedAnimation::updateState;
  using QSmoothedAnimation::debugAnimation;
};

//  A QSmoothedAnimation that Python can take functions over in. Every QSmoothedAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_animation)
typedef int (*CuteQSmoothedAnimationCall0)(const void *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQSmoothedAnimationCall1)(const void *, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQSmoothedAnimationCall2)(const void *, int, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQSmoothedAnimationCall3)(const void *, const QDebug *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQSmoothedAnimationCall4)(const void *, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQSmoothedAnimationCall5)(const void *, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQSmoothedAnimationCall6)(const void *, int *);
#endif  // QT_CONFIG(qml_animation)
class CuteQSmoothedAnimation : public QSmoothedAnimation {
public:
  using QSmoothedAnimation::QSmoothedAnimation;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZNK21QAbstractAnimationJob8durationEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob17updateCurrentTimeEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob11updateStateENS_5StateES0_")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZNK21QAbstractAnimationJob14debugAnimationE6QDebug")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob15updateLoopCountEi")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob15updateDirectionENS_9DirectionE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN21QAbstractAnimationJob28topLevelAnimationLoopChangedEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
    return false;
  }

#if QT_CONFIG(qml_animation)
  //  int QSmoothedAnimation::duration() const
  int duration() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSmoothedAnimationCall0 call = reinterpret_cast<CuteQSmoothedAnimationCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QSmoothedAnimation::duration();
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QSmoothedAnimation::updateCurrentTime(int a0)
  void updateCurrentTime(int a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSmoothedAnimationCall1 call = reinterpret_cast<CuteQSmoothedAnimationCall1>(taken[1]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QSmoothedAnimation::updateCurrentTime(a0);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QSmoothedAnimation::updateState(QAbstractAnimationJob::State a0,
  //      QAbstractAnimationJob::State a1)
  void updateState(
      QAbstractAnimationJob::State a0,
      QAbstractAnimationJob::State a1) override {
    if (taken[2]) {
      int handled = 0;
      CuteQSmoothedAnimationCall2 call = reinterpret_cast<CuteQSmoothedAnimationCall2>(taken[2]);
      call(this, static_cast<int>(a0), static_cast<int>(a1), &handled);
      if (handled) return;
    }
    QSmoothedAnimation::updateState(a0, a1);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QSmoothedAnimation::debugAnimation(QDebug d) const
  void debugAnimation(QDebug d) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSmoothedAnimationCall3 call = reinterpret_cast<CuteQSmoothedAnimationCall3>(taken[3]);
      call(this, &d, &handled);
      if (handled) return;
    }
    QSmoothedAnimation::debugAnimation(d);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAbstractAnimationJob::updateLoopCount(int a0)
  void updateLoopCount(int a0) override {
    if (taken[4]) {
      int handled = 0;
      CuteQSmoothedAnimationCall4 call = reinterpret_cast<CuteQSmoothedAnimationCall4>(taken[4]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QAbstractAnimationJob::updateLoopCount(a0);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAbstractAnimationJob::updateDirection(QAbstractAnimationJob::Di
  //      rection direction)
  void updateDirection(QAbstractAnimationJob::Direction direction) override {
    if (taken[5]) {
      int handled = 0;
      CuteQSmoothedAnimationCall5 call = reinterpret_cast<CuteQSmoothedAnimationCall5>(taken[5]);
      call(this, static_cast<int>(direction), &handled);
      if (handled) return;
    }
    QAbstractAnimationJob::updateDirection(direction);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAbstractAnimationJob::topLevelAnimationLoopChanged()
  void topLevelAnimationLoopChanged() override {
    if (taken[6]) {
      int handled = 0;
      CuteQSmoothedAnimationCall6 call = reinterpret_cast<CuteQSmoothedAnimationCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QAbstractAnimationJob::topLevelAnimationLoopChanged();
  }
#endif  // QT_CONFIG(qml_animation)
};

//  QSmoothedAnimation::QSmoothedAnimation(QQuickSmoothedAnimationPrivate
//      *a0)
extern "C" Q_DECL_EXPORT
QSmoothedAnimation *ritual_ZN18QSmoothedAnimationC1EP30QQuickSmoothedAnimationPrivate(
    QQuickSmoothedAnimationPrivate *a0) {
  return new CuteQSmoothedAnimation(a0);
}

//  QSmoothedAnimation::~QSmoothedAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSmoothedAnimationD1Ev(QSmoothedAnimation *self) {
  delete self;
}

//  int QSmoothedAnimation::duration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSmoothedAnimation8durationEv(
    const QSmoothedAnimation *self) {
  return self->duration();
}

//  void QSmoothedAnimation::restart()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSmoothedAnimation7restartEv(QSmoothedAnimation *self) {
  self->restart();
}

//  void QSmoothedAnimation::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSmoothedAnimation4initEv(QSmoothedAnimation *self) {
  self->init();
}

//  void QSmoothedAnimation::prepareForRestart()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSmoothedAnimation17prepareForRestartEv(
    QSmoothedAnimation *self) {
  self->prepareForRestart();
}

//  void QSmoothedAnimation::clearTemplate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSmoothedAnimation13clearTemplateEv(
    QSmoothedAnimation *self) {
  self->clearTemplate();
}

//  void QSmoothedAnimation::updateCurrentTime(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSmoothedAnimation17updateCurrentTimeEi(
    QSmoothedAnimation *self,
    int a0) {
  self->updateCurrentTime(a0);
}

//  void QSmoothedAnimation::updateState(QAbstractAnimationJob::State a0,
//      QAbstractAnimationJob::State a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSmoothedAnimation11updateStateEN21QAbstractAnimationJob5StateES1_(
    QSmoothedAnimation *self,
    QAbstractAnimationJob::State a0,
    QAbstractAnimationJob::State a1) {
  self->updateState(a0, a1);
}

//  void QSmoothedAnimation::debugAnimation(QDebug d) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QSmoothedAnimation14debugAnimationE6QDebug(
    const QSmoothedAnimation *self,
    const QDebug *d) {
  self->debugAnimation(*d);
}

//  qreal QSmoothedAnimation::easeFollow(qreal a0)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN18QSmoothedAnimation10easeFollowEd(
    QSmoothedAnimation *self,
    qreal a0) {
  return self->easeFollow(a0);
}

//  bool QSmoothedAnimation::recalc()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QSmoothedAnimation6recalcEv(QSmoothedAnimation *self) {
  return self->recalc();
}

//  void QSmoothedAnimation::delayedStop()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSmoothedAnimation11delayedStopEv(QSmoothedAnimation *self) {
  self->delayedStop();
}

//  a Python function taken by a CuteQSmoothedAnimation, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSmoothedAnimation(
    QSmoothedAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSmoothedAnimation *>(self)->take(key, call);
}

//  int QSmoothedAnimation::duration() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK18QSmoothedAnimation8durationEv(
    const QSmoothedAnimation *self) {
  return self->QSmoothedAnimation::duration();
}

//  void QSmoothedAnimation::updateCurrentTime(int a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QSmoothedAnimation17updateCurrentTimeEi(
    QSmoothedAnimation *self,
    int a0) {
  static_cast<OwnQSmoothedAnimation *>(self)->OwnQSmoothedAnimation::updateCurrentTime(
      a0);
}

//  void QSmoothedAnimation::updateState(QAbstractAnimationJob::State a0,
//      QAbstractAnimationJob::State a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QSmoothedAnimation11updateStateEN21QAbstractAnimationJob5StateES1_(
    QSmoothedAnimation *self,
    QAbstractAnimationJob::State a0,
    QAbstractAnimationJob::State a1) {
  static_cast<OwnQSmoothedAnimation *>(self)->OwnQSmoothedAnimation::updateState(
      a0,
      a1);
}

//  void QSmoothedAnimation::debugAnimation(QDebug d) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK18QSmoothedAnimation14debugAnimationE6QDebug(
    const QSmoothedAnimation *self,
    const QDebug *d) {
  static_cast<const OwnQSmoothedAnimation *>(self)->OwnQSmoothedAnimation::debugAnimation(
      *d);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/QtQml>

//  reads the data member qreal QSmoothedAnimation::to
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation2to(QSmoothedAnimation *self) {
  return self->to;
}

//  writes the data member qreal QSmoothedAnimation::to
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation2to(
    QSmoothedAnimation *self,
    qreal value) {
  self->to = value;
}

//  reads the data member qreal QSmoothedAnimation::velocity
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation8velocity(QSmoothedAnimation *self) {
  return self->velocity;
}

//  writes the data member qreal QSmoothedAnimation::velocity
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation8velocity(
    QSmoothedAnimation *self,
    qreal value) {
  self->velocity = value;
}

//  reads the data member int QSmoothedAnimation::userDuration
extern "C" Q_DECL_EXPORT
int ritual_get_18QSmoothedAnimation12userDuration(QSmoothedAnimation *self) {
  return self->userDuration;
}

//  writes the data member int QSmoothedAnimation::userDuration
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation12userDuration(
    QSmoothedAnimation *self,
    int value) {
  self->userDuration = value;
}

//  reads the data member int QSmoothedAnimation::maximumEasingTime
extern "C" Q_DECL_EXPORT
int ritual_get_18QSmoothedAnimation17maximumEasingTime(
    QSmoothedAnimation *self) {
  return self->maximumEasingTime;
}

//  writes the data member int QSmoothedAnimation::maximumEasingTime
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation17maximumEasingTime(
    QSmoothedAnimation *self,
    int value) {
  self->maximumEasingTime = value;
}

//  reads the data member QQuickSmoothedAnimation::ReversingMode
//      QSmoothedAnimation::reversingMode
extern "C" Q_DECL_EXPORT
QQuickSmoothedAnimation::ReversingMode ritual_get_18QSmoothedAnimation13reversingMode(
    QSmoothedAnimation *self) {
  return self->reversingMode;
}

//  writes the data member QQuickSmoothedAnimation::ReversingMode
//      QSmoothedAnimation::reversingMode
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation13reversingMode(
    QSmoothedAnimation *self,
    QQuickSmoothedAnimation::ReversingMode value) {
  self->reversingMode = value;
}

//  reads the data member qreal QSmoothedAnimation::initialVelocity
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation15initialVelocity(
    QSmoothedAnimation *self) {
  return self->initialVelocity;
}

//  writes the data member qreal QSmoothedAnimation::initialVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation15initialVelocity(
    QSmoothedAnimation *self,
    qreal value) {
  self->initialVelocity = value;
}

//  reads the data member qreal QSmoothedAnimation::trackVelocity
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation13trackVelocity(
    QSmoothedAnimation *self) {
  return self->trackVelocity;
}

//  writes the data member qreal QSmoothedAnimation::trackVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation13trackVelocity(
    QSmoothedAnimation *self,
    qreal value) {
  self->trackVelocity = value;
}

//  reads the data member QQmlProperty QSmoothedAnimation::target
extern "C" Q_DECL_EXPORT
QQmlProperty *ritual_get_18QSmoothedAnimation6target(
    QSmoothedAnimation *self) {
  return &self->target;
}

//  writes the data member QQmlProperty QSmoothedAnimation::target
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation6target(
    QSmoothedAnimation *self,
    const QQmlProperty *value) {
  self->target = *value;
}

//  reads the data member qreal QSmoothedAnimation::initialValue
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation12initialValue(
    QSmoothedAnimation *self) {
  return self->initialValue;
}

//  writes the data member qreal QSmoothedAnimation::initialValue
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation12initialValue(
    QSmoothedAnimation *self,
    qreal value) {
  self->initialValue = value;
}

//  reads the data member bool QSmoothedAnimation::invert
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSmoothedAnimation6invert(QSmoothedAnimation *self) {
  return self->invert;
}

//  writes the data member bool QSmoothedAnimation::invert
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation6invert(
    QSmoothedAnimation *self,
    bool value) {
  self->invert = value;
}

//  reads the data member int QSmoothedAnimation::finalDuration
extern "C" Q_DECL_EXPORT
int ritual_get_18QSmoothedAnimation13finalDuration(
    QSmoothedAnimation *self) {
  return self->finalDuration;
}

//  writes the data member int QSmoothedAnimation::finalDuration
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation13finalDuration(
    QSmoothedAnimation *self,
    int value) {
  self->finalDuration = value;
}

//  reads the data member qreal QSmoothedAnimation::a
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation1a(QSmoothedAnimation *self) {
  return self->a;
}

//  writes the data member qreal QSmoothedAnimation::a
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation1a(
    QSmoothedAnimation *self,
    qreal value) {
  self->a = value;
}

//  reads the data member qreal QSmoothedAnimation::d
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation1d(QSmoothedAnimation *self) {
  return self->d;
}

//  writes the data member qreal QSmoothedAnimation::d
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation1d(
    QSmoothedAnimation *self,
    qreal value) {
  self->d = value;
}

//  reads the data member qreal QSmoothedAnimation::tf
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation2tf(QSmoothedAnimation *self) {
  return self->tf;
}

//  writes the data member qreal QSmoothedAnimation::tf
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation2tf(
    QSmoothedAnimation *self,
    qreal value) {
  self->tf = value;
}

//  reads the data member qreal QSmoothedAnimation::tp
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation2tp(QSmoothedAnimation *self) {
  return self->tp;
}

//  writes the data member qreal QSmoothedAnimation::tp
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation2tp(
    QSmoothedAnimation *self,
    qreal value) {
  self->tp = value;
}

//  reads the data member qreal QSmoothedAnimation::td
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation2td(QSmoothedAnimation *self) {
  return self->td;
}

//  writes the data member qreal QSmoothedAnimation::td
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation2td(
    QSmoothedAnimation *self,
    qreal value) {
  self->td = value;
}

//  reads the data member qreal QSmoothedAnimation::vp
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation2vp(QSmoothedAnimation *self) {
  return self->vp;
}

//  writes the data member qreal QSmoothedAnimation::vp
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation2vp(
    QSmoothedAnimation *self,
    qreal value) {
  self->vp = value;
}

//  reads the data member qreal QSmoothedAnimation::sp
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation2sp(QSmoothedAnimation *self) {
  return self->sp;
}

//  writes the data member qreal QSmoothedAnimation::sp
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation2sp(
    QSmoothedAnimation *self,
    qreal value) {
  self->sp = value;
}

//  reads the data member qreal QSmoothedAnimation::sd
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation2sd(QSmoothedAnimation *self) {
  return self->sd;
}

//  writes the data member qreal QSmoothedAnimation::sd
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation2sd(
    QSmoothedAnimation *self,
    qreal value) {
  self->sd = value;
}

//  reads the data member qreal QSmoothedAnimation::vi
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation2vi(QSmoothedAnimation *self) {
  return self->vi;
}

//  writes the data member qreal QSmoothedAnimation::vi
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation2vi(
    QSmoothedAnimation *self,
    qreal value) {
  self->vi = value;
}

//  reads the data member qreal QSmoothedAnimation::s
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSmoothedAnimation1s(QSmoothedAnimation *self) {
  return self->s;
}

//  writes the data member qreal QSmoothedAnimation::s
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation1s(
    QSmoothedAnimation *self,
    qreal value) {
  self->s = value;
}

//  reads the data member int QSmoothedAnimation::lastTime
extern "C" Q_DECL_EXPORT
int ritual_get_18QSmoothedAnimation8lastTime(QSmoothedAnimation *self) {
  return self->lastTime;
}

//  writes the data member int QSmoothedAnimation::lastTime
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation8lastTime(
    QSmoothedAnimation *self,
    int value) {
  self->lastTime = value;
}

//  reads the data member bool QSmoothedAnimation::skipUpdate
extern "C" Q_DECL_EXPORT
bool ritual_get_18QSmoothedAnimation10skipUpdate(QSmoothedAnimation *self) {
  return self->skipUpdate;
}

//  writes the data member bool QSmoothedAnimation::skipUpdate
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation10skipUpdate(
    QSmoothedAnimation *self,
    bool value) {
  self->skipUpdate = value;
}

//  reads the data member QSmoothedAnimationTimer *
//      QSmoothedAnimation::delayedStopTimer
extern "C" Q_DECL_EXPORT
QSmoothedAnimationTimer *ritual_get_18QSmoothedAnimation16delayedStopTimer(
    QSmoothedAnimation *self) {
  return self->delayedStopTimer;
}

//  writes the data member QSmoothedAnimationTimer *
//      QSmoothedAnimation::delayedStopTimer
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation16delayedStopTimer(
    QSmoothedAnimation *self,
    QSmoothedAnimationTimer *value) {
  self->delayedStopTimer = value;
}

//  reads the data member QQuickSmoothedAnimationPrivate *
//      QSmoothedAnimation::animationTemplate
extern "C" Q_DECL_EXPORT
QQuickSmoothedAnimationPrivate *ritual_get_18QSmoothedAnimation17animationTemplate(
    QSmoothedAnimation *self) {
  return self->animationTemplate;
}

//  writes the data member QQuickSmoothedAnimationPrivate *
//      QSmoothedAnimation::animationTemplate
extern "C" Q_DECL_EXPORT
void ritual_set_18QSmoothedAnimation17animationTemplate(
    QSmoothedAnimation *self,
    QQuickSmoothedAnimationPrivate *value) {
  self->animationTemplate = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QQmlProperty, QSmoothedAnimation *>: QHash<QQmlProperty,
//      QSmoothedAnimation *>()
extern "C" Q_DECL_EXPORT
QHash<QQmlProperty, QSmoothedAnimation *> *ritual_map_make_QHash_QQmlProperty_QSmoothedAnimation_ptr() {
  return new QHash<QQmlProperty, QSmoothedAnimation *>();
}

//  QHash<QQmlProperty, QSmoothedAnimation *>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QQmlProperty_QSmoothedAnimation_ptr(
    QHash<QQmlProperty, QSmoothedAnimation *> *self,
    const QQmlProperty *key,
    QSmoothedAnimation *value) {
  self->insert(*key, value);
}

//  QHash<QQmlProperty, QSmoothedAnimation *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QQmlProperty_QSmoothedAnimation_ptr(
    const QHash<QQmlProperty, QSmoothedAnimation *> *self) {
  return self->size();
}

//  QHash<QQmlProperty, QSmoothedAnimation *>: the key at a place
extern "C" Q_DECL_EXPORT
QQmlProperty *ritual_map_key_QHash_QQmlProperty_QSmoothedAnimation_ptr(
    const QHash<QQmlProperty, QSmoothedAnimation *> *self,
    long long index) {
  return new QQmlProperty(*std::next(self->keyBegin(), index));
}

//  QHash<QQmlProperty, QSmoothedAnimation *>: the value at a place
extern "C" Q_DECL_EXPORT
QSmoothedAnimation *ritual_map_value_QHash_QQmlProperty_QSmoothedAnimation_ptr(
    const QHash<QQmlProperty, QSmoothedAnimation *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QQmlProperty, QSmoothedAnimation *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QQmlProperty_QSmoothedAnimation_ptr(
    const QHash<QQmlProperty, QSmoothedAnimation *> *self,
    const QQmlProperty *key) {
  return self->contains(*key);
}

//  QHash<QQmlProperty, QSmoothedAnimation *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QSmoothedAnimation *ritual_map_get_QHash_QQmlProperty_QSmoothedAnimation_ptr(
    const QHash<QQmlProperty, QSmoothedAnimation *> *self,
    const QQmlProperty *key) {
  return self->value(*key);
}

//  QHash<QQmlProperty, QSmoothedAnimation *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QQmlProperty_QSmoothedAnimation_ptr(
    QHash<QQmlProperty, QSmoothedAnimation *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHash<QQmlProperty, QSmoothedAnimation *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QQmlProperty_QSmoothedAnimation_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QQmlProperty, QSmoothedAnimation *>>());
}

//  the QMetaAssociation of QHash<QQmlProperty, QSmoothedAnimation *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QQmlProperty_QSmoothedAnimation_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QQmlProperty, QSmoothedAnimation *>>());
}
