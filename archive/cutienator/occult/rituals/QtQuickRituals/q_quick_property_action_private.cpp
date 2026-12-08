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
#include <cstring>

//  A QQuickPropertyActionPrivate that Python can take functions over in. Every QQuickPropertyActionPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPropertyActionPrivateCall0)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickPropertyActionPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPropertyActionPrivateCall2)(const void *, QAbstractAnimationJob *, int, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPropertyActionPrivateCall3)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickPropertyActionPrivateCall4)(const void *, QAbstractAnimationJob *, int, int *);
#endif  // QT_CONFIG(qml_animation)
class CuteQQuickPropertyActionPrivate : public QQuickPropertyActionPrivate {
public:
  using QQuickPropertyActionPrivate::QQuickPropertyActionPrivate;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener17animationFinishedEP21QAbstractAnimationJob")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener21animationStateChangedEP21QAbstractAnimationJobNS0_5StateES2_")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener27animationCurrentLoopChangedEP21QAbstractAnimationJob")) {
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
  //  void QQuickAbstractAnimationPrivate::animationFinished(QAbstractAnima
  //      tionJob *a0)
  void animationFinished(QAbstractAnimationJob *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickPropertyActionPrivateCall0 call = reinterpret_cast<CuteQQuickPropertyActionPrivateCall0>(taken[0]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimationPrivate::animationFinished(a0);
  }
#endif  // QT_CONFIG(qml_animation)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickPropertyActionPrivateCall1 call = reinterpret_cast<CuteQQuickPropertyActionPrivateCall1>(taken[1]);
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
    if (taken[2]) {
      int handled = 0;
      CuteQQuickPropertyActionPrivateCall2 call = reinterpret_cast<CuteQQuickPropertyActionPrivateCall2>(taken[2]);
      call(this, a0, static_cast<int>(a1), static_cast<int>(a2), &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationStateChanged(a0, a1, a2);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAnimationJobChangeListener::animationCurrentLoopChanged(QAbstra
  //      ctAnimationJob *a0)
  void animationCurrentLoopChanged(QAbstractAnimationJob *a0) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickPropertyActionPrivateCall3 call = reinterpret_cast<CuteQQuickPropertyActionPrivateCall3>(taken[3]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationCurrentLoopChanged(a0);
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
      CuteQQuickPropertyActionPrivateCall4 call = reinterpret_cast<CuteQQuickPropertyActionPrivateCall4>(taken[4]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationCurrentTimeChanged(a0, a1);
  }
#endif  // QT_CONFIG(qml_animation)
};

//  QQuickPropertyAction *QQuickPropertyActionPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickPropertyAction *ritual_ZN27QQuickPropertyActionPrivate6q_funcEv(
    QQuickPropertyActionPrivate *self) {
  return self->q_func();
}

//  const QQuickPropertyAction *QQuickPropertyActionPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickPropertyAction *ritual_ZNK27QQuickPropertyActionPrivate6q_funcEv(
    const QQuickPropertyActionPrivate *self) {
  return self->q_func();
}

//  QQuickPropertyActionPrivate::QQuickPropertyActionPrivate()
extern "C" Q_DECL_EXPORT
QQuickPropertyActionPrivate *ritual_ZN27QQuickPropertyActionPrivateC1Ev() {
  return new CuteQQuickPropertyActionPrivate();
}

//  a Python function taken by a CuteQQuickPropertyActionPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPropertyActionPrivate(
    QQuickPropertyActionPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPropertyActionPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qobject.h>
#include <QtCore/qlist.h>

//  reads the data member QObject * QQuickPropertyActionPrivate::target
extern "C" Q_DECL_EXPORT
QObject *ritual_get_27QQuickPropertyActionPrivate6target(
    QQuickPropertyActionPrivate *self) {
  return self->target;
}

//  writes the data member QObject * QQuickPropertyActionPrivate::target
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPropertyActionPrivate6target(
    QQuickPropertyActionPrivate *self,
    QObject *value) {
  self->target = value;
}

//  reads the data member QString QQuickPropertyActionPrivate::propertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QQuickPropertyActionPrivate12propertyName(
    QQuickPropertyActionPrivate *self) {
  return new QString(self->propertyName);
}

//  writes the data member QString QQuickPropertyActionPrivate::propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPropertyActionPrivate12propertyName(
    QQuickPropertyActionPrivate *self,
    const QString *value) {
  self->propertyName = *value;
}

//  reads the data member QString QQuickPropertyActionPrivate::properties
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QQuickPropertyActionPrivate10properties(
    QQuickPropertyActionPrivate *self) {
  return new QString(self->properties);
}

//  writes the data member QString QQuickPropertyActionPrivate::properties
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPropertyActionPrivate10properties(
    QQuickPropertyActionPrivate *self,
    const QString *value) {
  self->properties = *value;
}

//  reads the data member QList<QObject *>
//      QQuickPropertyActionPrivate::targets
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_27QQuickPropertyActionPrivate7targets(
    QQuickPropertyActionPrivate *self) {
  return &self->targets;
}

//  writes the data member QList<QObject *>
//      QQuickPropertyActionPrivate::targets
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPropertyActionPrivate7targets(
    QQuickPropertyActionPrivate *self,
    const QList<QObject *> *value) {
  self->targets = *value;
}

//  reads the data member QList<QObject *>
//      QQuickPropertyActionPrivate::exclude
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_27QQuickPropertyActionPrivate7exclude(
    QQuickPropertyActionPrivate *self) {
  return &self->exclude;
}

//  writes the data member QList<QObject *>
//      QQuickPropertyActionPrivate::exclude
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPropertyActionPrivate7exclude(
    QQuickPropertyActionPrivate *self,
    const QList<QObject *> *value) {
  self->exclude = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickPropertyActionPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPropertyActionPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickPropertyActionPrivate>());
}
