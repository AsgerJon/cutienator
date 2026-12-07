//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qactiongroup_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(action)
#if QT_CONFIG(action)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/qactiongroup.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qactiongroup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QActionGroupPrivate that Python can take functions over in. Every QActionGroupPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(action)
typedef void (*CuteQActionGroupPrivateCall0)(const void *, int, QAction *, int *);
#endif  // QT_CONFIG(action)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQActionGroupPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQActionGroupPrivate : public QActionGroupPrivate {
public:
  using QActionGroupPrivate::QActionGroupPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(action)
    if (!std::strcmp(key, "_ZN19QActionGroupPrivate10emitSignalENS_6SignalEP7QAction")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(action)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(action)
  //  void QActionGroupPrivate::emitSignal(Signal a0, QAction *a1)
  void emitSignal(QActionGroupPrivate::Signal a0, QAction *a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQActionGroupPrivateCall0 call = reinterpret_cast<CuteQActionGroupPrivateCall0>(taken[0]);
      call(this, static_cast<int>(a0), a1, &handled);
      if (handled) return;
    }
    QActionGroupPrivate::emitSignal(a0, a1);
  }
#endif  // QT_CONFIG(action)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQActionGroupPrivateCall1 call = reinterpret_cast<CuteQActionGroupPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QActionGroup *QActionGroupPrivate::q_func()
extern "C" Q_DECL_EXPORT
QActionGroup *ritual_ZN19QActionGroupPrivate6q_funcEv(
    QActionGroupPrivate *self) {
  return self->q_func();
}

//  const QActionGroup *QActionGroupPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QActionGroup *ritual_ZNK19QActionGroupPrivate6q_funcEv(
    const QActionGroupPrivate *self) {
  return self->q_func();
}

//  QActionGroupPrivate::QActionGroupPrivate()
extern "C" Q_DECL_EXPORT
QActionGroupPrivate *ritual_ZN19QActionGroupPrivateC1Ev() {
  return new CuteQActionGroupPrivate();
}

//  QActionGroupPrivate::~QActionGroupPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QActionGroupPrivateD1Ev(QActionGroupPrivate *self) {
  delete self;
}

//  void QActionGroupPrivate::emitSignal(Signal a0, QAction *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QActionGroupPrivate10emitSignalENS_6SignalEP7QAction(
    QActionGroupPrivate *self,
    QActionGroupPrivate::Signal a0,
    QAction *a1) {
  self->emitSignal(a0, a1);
}

//  a Python function taken by a CuteQActionGroupPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QActionGroupPrivate(
    QActionGroupPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQActionGroupPrivate *>(self)->take(key, call);
}

//  void QActionGroupPrivate::emitSignal(Signal a0, QAction *a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QActionGroupPrivate10emitSignalENS_6SignalEP7QAction(
    QActionGroupPrivate *self,
    QActionGroupPrivate::Signal a0,
    QAction *a1) {
  self->QActionGroupPrivate::emitSignal(a0, a1);
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(action)
#if QT_CONFIG(action)
#include <QtGui/qaction.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QAction *> QActionGroupPrivate::actions
extern "C" Q_DECL_EXPORT
QList<QAction *> *ritual_get_19QActionGroupPrivate7actions(
    QActionGroupPrivate *self) {
  return &self->actions;
}

//  writes the data member QList<QAction *> QActionGroupPrivate::actions
extern "C" Q_DECL_EXPORT
void ritual_set_19QActionGroupPrivate7actions(
    QActionGroupPrivate *self,
    const QList<QAction *> *value) {
  self->actions = *value;
}

//  reads the data member uint QActionGroupPrivate::enabled
extern "C" Q_DECL_EXPORT
uint ritual_get_19QActionGroupPrivate7enabled(QActionGroupPrivate *self) {
  return self->enabled;
}

//  writes the data member uint QActionGroupPrivate::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_19QActionGroupPrivate7enabled(
    QActionGroupPrivate *self,
    uint value) {
  self->enabled = value;
}

//  reads the data member uint QActionGroupPrivate::visible
extern "C" Q_DECL_EXPORT
uint ritual_get_19QActionGroupPrivate7visible(QActionGroupPrivate *self) {
  return self->visible;
}

//  writes the data member uint QActionGroupPrivate::visible
extern "C" Q_DECL_EXPORT
void ritual_set_19QActionGroupPrivate7visible(
    QActionGroupPrivate *self,
    uint value) {
  self->visible = value;
}

//  reads the data member QActionGroup::ExclusionPolicy
//      QActionGroupPrivate::exclusionPolicy
extern "C" Q_DECL_EXPORT
QActionGroup::ExclusionPolicy ritual_get_19QActionGroupPrivate15exclusionPolicy(
    QActionGroupPrivate *self) {
  return self->exclusionPolicy;
}

//  writes the data member QActionGroup::ExclusionPolicy
//      QActionGroupPrivate::exclusionPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_19QActionGroupPrivate15exclusionPolicy(
    QActionGroupPrivate *self,
    QActionGroup::ExclusionPolicy value) {
  self->exclusionPolicy = value;
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(action)
#if QT_CONFIG(action)

//  reads the data member QPointer<QAction> QActionGroupPrivate::current
extern "C" Q_DECL_EXPORT
QAction *ritual_get_19QActionGroupPrivate7current(
    QActionGroupPrivate *self) {
  return (self->current).data();
}

//  writes the data member QPointer<QAction> QActionGroupPrivate::current
extern "C" Q_DECL_EXPORT
void ritual_set_19QActionGroupPrivate7current(
    QActionGroupPrivate *self,
    QAction *value) {
  self->current = QPointer<QAction>(value);
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(action)
#if QT_CONFIG(action)

//  the QMetaType of QActionGroupPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QActionGroupPrivate() {
  return new QMetaType(QMetaType::fromType<QActionGroupPrivate>());
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)
