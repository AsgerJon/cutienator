//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickanimation_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimation_p.h>
#include <QtQuick/private/qquickanimation_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QQuickPropertyAnimationPrivate that Python can take functions over in. Every QQuickPropertyAnimationPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPropertyAnimationPrivateCall0)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPropertyAnimationPrivateCall1)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickPropertyAnimationPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPropertyAnimationPrivateCall3)(const void *, QAbstractAnimationJob *, int, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPropertyAnimationPrivateCall4)(const void *, QAbstractAnimationJob *, int, int *);
#endif  // QT_CONFIG(qml_animation)
class CuteQQuickPropertyAnimationPrivate : public QQuickPropertyAnimationPrivate {
public:
  using QQuickPropertyAnimationPrivate::QQuickPropertyAnimationPrivate;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener27animationCurrentLoopChangedEP21QAbstractAnimationJob")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener17animationFinishedEP21QAbstractAnimationJob")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener21animationStateChangedEP21QAbstractAnimationJobNS0_5StateES2_")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener27animationCurrentTimeChangedEP21QAbstractAnimationJobi")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
    return false;
  }

#if QT_CONFIG(qml_animation)
  //  void QQuickPropertyAnimationPrivate::animationCurrentLoopChanged(QAbs
  //      tractAnimationJob *job)
  void animationCurrentLoopChanged(QAbstractAnimationJob *job) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickPropertyAnimationPrivateCall0 call = reinterpret_cast<CuteQQuickPropertyAnimationPrivateCall0>(taken[0]);
      call(this, job, &handled);
      if (handled) return;
    }
    QQuickPropertyAnimationPrivate::animationCurrentLoopChanged(job);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QQuickAbstractAnimationPrivate::animationFinished(QAbstractAnima
  //      tionJob *a0)
  void animationFinished(QAbstractAnimationJob *a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickPropertyAnimationPrivateCall1 call = reinterpret_cast<CuteQQuickPropertyAnimationPrivateCall1>(taken[1]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimationPrivate::animationFinished(a0);
  }
#endif  // QT_CONFIG(qml_animation)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickPropertyAnimationPrivateCall2 call = reinterpret_cast<CuteQQuickPropertyAnimationPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if QT_CONFIG(qml_animation)
  //  void QAnimationJobChangeListener::animationStateChanged(QAbstractAnim
  //      ationJob *a0, QAbstractAnimationJob::State a1,
  //      QAbstractAnimationJob::State a2)
  void animationStateChanged(
      QAbstractAnimationJob *a0,
      QAbstractAnimationJob::State a1,
      QAbstractAnimationJob::State a2) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickPropertyAnimationPrivateCall3 call = reinterpret_cast<CuteQQuickPropertyAnimationPrivateCall3>(taken[3]);
      call(this, a0, static_cast<int>(a1), static_cast<int>(a2), &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationStateChanged(a0, a1, a2);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAnimationJobChangeListener::animationCurrentTimeChanged(QAbstra
  //      ctAnimationJob *a0, int a1)
  void animationCurrentTimeChanged(
      QAbstractAnimationJob *a0,
      int a1) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickPropertyAnimationPrivateCall4 call = reinterpret_cast<CuteQQuickPropertyAnimationPrivateCall4>(taken[4]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationCurrentTimeChanged(a0, a1);
  }
#endif  // QT_CONFIG(qml_animation)
};

//  QQuickPropertyAnimation *QQuickPropertyAnimationPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickPropertyAnimation *ritual_ZN30QQuickPropertyAnimationPrivate6q_funcEv(
    QQuickPropertyAnimationPrivate *self) {
  return self->q_func();
}

//  const QQuickPropertyAnimation *QQuickPropertyAnimationPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickPropertyAnimation *ritual_ZNK30QQuickPropertyAnimationPrivate6q_funcEv(
    const QQuickPropertyAnimationPrivate *self) {
  return self->q_func();
}

//  QQuickPropertyAnimationPrivate::QQuickPropertyAnimationPrivate()
extern "C" Q_DECL_EXPORT
QQuickPropertyAnimationPrivate *ritual_ZN30QQuickPropertyAnimationPrivateC1Ev() {
  return new CuteQQuickPropertyAnimationPrivate();
}

//  void QQuickPropertyAnimationPrivate::animationCurrentLoopChanged(QAbstrac
//      tAnimationJob *job)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickPropertyAnimationPrivate27animationCurrentLoopChangedEP21QAbstractAnimationJob(
    QQuickPropertyAnimationPrivate *self,
    QAbstractAnimationJob *job) {
  self->animationCurrentLoopChanged(job);
}

//  void QQuickPropertyAnimationPrivate::convertVariant(QVariant &variant,
//      QMetaType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickPropertyAnimationPrivate14convertVariantER8QVariant9QMetaType(
    QVariant *variant,
    const QMetaType *type) {
  QQuickPropertyAnimationPrivate::convertVariant(*variant, *type);
}

//  a Python function taken by a CuteQQuickPropertyAnimationPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPropertyAnimationPrivate(
    QQuickPropertyAnimationPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPropertyAnimationPrivate *>(self)->take(key, call);
}

//  void QQuickPropertyAnimationPrivate::animationCurrentLoopChanged(QAbstrac
//      tAnimationJob *job)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN30QQuickPropertyAnimationPrivate27animationCurrentLoopChangedEP21QAbstractAnimationJob(
    QQuickPropertyAnimationPrivate *self,
    QAbstractAnimationJob *job) {
  self->QQuickPropertyAnimationPrivate::animationCurrentLoopChanged(job);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#include <QtCore/qobject.h>
#include <QtCore/qeasingcurve.h>
#include <QtCore/qlist.h>

//  reads the data member QVariant QQuickPropertyAnimationPrivate::from
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_30QQuickPropertyAnimationPrivate4from(
    QQuickPropertyAnimationPrivate *self) {
  return &self->from;
}

//  writes the data member QVariant QQuickPropertyAnimationPrivate::from
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate4from(
    QQuickPropertyAnimationPrivate *self,
    const QVariant *value) {
  self->from = *value;
}

//  reads the data member QVariant QQuickPropertyAnimationPrivate::to
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_30QQuickPropertyAnimationPrivate2to(
    QQuickPropertyAnimationPrivate *self) {
  return &self->to;
}

//  writes the data member QVariant QQuickPropertyAnimationPrivate::to
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate2to(
    QQuickPropertyAnimationPrivate *self,
    const QVariant *value) {
  self->to = *value;
}

//  reads the data member QObject * QQuickPropertyAnimationPrivate::target
extern "C" Q_DECL_EXPORT
QObject *ritual_get_30QQuickPropertyAnimationPrivate6target(
    QQuickPropertyAnimationPrivate *self) {
  return self->target;
}

//  writes the data member QObject * QQuickPropertyAnimationPrivate::target
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate6target(
    QQuickPropertyAnimationPrivate *self,
    QObject *value) {
  self->target = value;
}

//  reads the data member QString
//      QQuickPropertyAnimationPrivate::propertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_30QQuickPropertyAnimationPrivate12propertyName(
    QQuickPropertyAnimationPrivate *self) {
  return new QString(self->propertyName);
}

//  writes the data member QString
//      QQuickPropertyAnimationPrivate::propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate12propertyName(
    QQuickPropertyAnimationPrivate *self,
    const QString *value) {
  self->propertyName = *value;
}

//  reads the data member QString QQuickPropertyAnimationPrivate::properties
extern "C" Q_DECL_EXPORT
QString *ritual_get_30QQuickPropertyAnimationPrivate10properties(
    QQuickPropertyAnimationPrivate *self) {
  return new QString(self->properties);
}

//  writes the data member QString QQuickPropertyAnimationPrivate::properties
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate10properties(
    QQuickPropertyAnimationPrivate *self,
    const QString *value) {
  self->properties = *value;
}

//  reads the data member QList<QObject *>
//      QQuickPropertyAnimationPrivate::exclude
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_30QQuickPropertyAnimationPrivate7exclude(
    QQuickPropertyAnimationPrivate *self) {
  return &self->exclude;
}

//  writes the data member QList<QObject *>
//      QQuickPropertyAnimationPrivate::exclude
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate7exclude(
    QQuickPropertyAnimationPrivate *self,
    const QList<QObject *> *value) {
  self->exclude = *value;
}

//  reads the data member QString
//      QQuickPropertyAnimationPrivate::defaultProperties
extern "C" Q_DECL_EXPORT
QString *ritual_get_30QQuickPropertyAnimationPrivate17defaultProperties(
    QQuickPropertyAnimationPrivate *self) {
  return new QString(self->defaultProperties);
}

//  writes the data member QString
//      QQuickPropertyAnimationPrivate::defaultProperties
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate17defaultProperties(
    QQuickPropertyAnimationPrivate *self,
    const QString *value) {
  self->defaultProperties = *value;
}

//  reads the data member bool QQuickPropertyAnimationPrivate::fromIsDefined
extern "C" Q_DECL_EXPORT
bool ritual_get_30QQuickPropertyAnimationPrivate13fromIsDefined(
    QQuickPropertyAnimationPrivate *self) {
  return self->fromIsDefined;
}

//  writes the data member bool QQuickPropertyAnimationPrivate::fromIsDefined
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate13fromIsDefined(
    QQuickPropertyAnimationPrivate *self,
    bool value) {
  self->fromIsDefined = value;
}

//  reads the data member bool QQuickPropertyAnimationPrivate::toIsDefined
extern "C" Q_DECL_EXPORT
bool ritual_get_30QQuickPropertyAnimationPrivate11toIsDefined(
    QQuickPropertyAnimationPrivate *self) {
  return self->toIsDefined;
}

//  writes the data member bool QQuickPropertyAnimationPrivate::toIsDefined
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate11toIsDefined(
    QQuickPropertyAnimationPrivate *self,
    bool value) {
  self->toIsDefined = value;
}

//  reads the data member bool
//      QQuickPropertyAnimationPrivate::ourPropertiesDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_30QQuickPropertyAnimationPrivate18ourPropertiesDirty(
    QQuickPropertyAnimationPrivate *self) {
  return self->ourPropertiesDirty;
}

//  writes the data member bool
//      QQuickPropertyAnimationPrivate::ourPropertiesDirty
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate18ourPropertiesDirty(
    QQuickPropertyAnimationPrivate *self,
    bool value) {
  self->ourPropertiesDirty = value;
}

//  reads the data member bool
//      QQuickPropertyAnimationPrivate::defaultToInterpolatorType
extern "C" Q_DECL_EXPORT
bool ritual_get_30QQuickPropertyAnimationPrivate25defaultToInterpolatorType(
    QQuickPropertyAnimationPrivate *self) {
  return self->defaultToInterpolatorType;
}

//  writes the data member bool
//      QQuickPropertyAnimationPrivate::defaultToInterpolatorType
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate25defaultToInterpolatorType(
    QQuickPropertyAnimationPrivate *self,
    bool value) {
  self->defaultToInterpolatorType = value;
}

//  reads the data member int
//      QQuickPropertyAnimationPrivate::interpolatorType
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuickPropertyAnimationPrivate16interpolatorType(
    QQuickPropertyAnimationPrivate *self) {
  return self->interpolatorType;
}

//  writes the data member int
//      QQuickPropertyAnimationPrivate::interpolatorType
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate16interpolatorType(
    QQuickPropertyAnimationPrivate *self,
    int value) {
  self->interpolatorType = value;
}

//  reads the data member QVariantAnimation::Interpolator
//      QQuickPropertyAnimationPrivate::interpolator
extern "C" Q_DECL_EXPORT
void *ritual_get_30QQuickPropertyAnimationPrivate12interpolator(
    QQuickPropertyAnimationPrivate *self) {
  return reinterpret_cast<void *>(self->interpolator);
}

//  writes the data member QVariantAnimation::Interpolator
//      QQuickPropertyAnimationPrivate::interpolator
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate12interpolator(
    QQuickPropertyAnimationPrivate *self,
    void *value) {
  self->interpolator = reinterpret_cast<QVariantAnimation::Interpolator>(value);
}

//  reads the data member ExtendedInterpolator
//      QQuickPropertyAnimationPrivate::extendedInterpolator
extern "C" Q_DECL_EXPORT
void *ritual_get_30QQuickPropertyAnimationPrivate20extendedInterpolator(
    QQuickPropertyAnimationPrivate *self) {
  return reinterpret_cast<void *>(self->extendedInterpolator);
}

//  writes the data member ExtendedInterpolator
//      QQuickPropertyAnimationPrivate::extendedInterpolator
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate20extendedInterpolator(
    QQuickPropertyAnimationPrivate *self,
    void *value) {
  self->extendedInterpolator = reinterpret_cast<QQuickPropertyAnimationPrivate::ExtendedInterpolator>(value);
}

//  reads the data member int QQuickPropertyAnimationPrivate::duration
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuickPropertyAnimationPrivate8duration(
    QQuickPropertyAnimationPrivate *self) {
  return self->duration;
}

//  writes the data member int QQuickPropertyAnimationPrivate::duration
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate8duration(
    QQuickPropertyAnimationPrivate *self,
    int value) {
  self->duration = value;
}

//  reads the data member QEasingCurve QQuickPropertyAnimationPrivate::easing
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_get_30QQuickPropertyAnimationPrivate6easing(
    QQuickPropertyAnimationPrivate *self) {
  return &self->easing;
}

//  writes the data member QEasingCurve
//      QQuickPropertyAnimationPrivate::easing
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate6easing(
    QQuickPropertyAnimationPrivate *self,
    const QEasingCurve *value) {
  self->easing = *value;
}

//  reads the data member QQuickStateActions *
//      QQuickPropertyAnimationPrivate::actions
extern "C" Q_DECL_EXPORT
QQuickStateActions *ritual_get_30QQuickPropertyAnimationPrivate7actions(
    QQuickPropertyAnimationPrivate *self) {
  return self->actions;
}

//  writes the data member QQuickStateActions *
//      QQuickPropertyAnimationPrivate::actions
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickPropertyAnimationPrivate7actions(
    QQuickPropertyAnimationPrivate *self,
    QQuickStateActions *value) {
  self->actions = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQuickPropertyAnimationPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPropertyAnimationPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickPropertyAnimationPrivate>());
}
