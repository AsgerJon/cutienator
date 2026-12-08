//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktransitionmanager_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktransitionmanager_p_p.h>
#include <QtQuick/private/qquickstate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QQuickTransitionManager may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickTransitionManager : QQuickTransitionManager {
  using QQuickTransitionManager::finished;
};

//  A QQuickTransitionManager that Python can take functions over in. Every QQuickTransitionManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickTransitionManagerCall0)(const void *, int *);
class CuteQQuickTransitionManager : public QQuickTransitionManager {
public:
  using QQuickTransitionManager::QQuickTransitionManager;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN23QQuickTransitionManager8finishedEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QQuickTransitionManager::finished()
  void finished() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickTransitionManagerCall0 call = reinterpret_cast<CuteQQuickTransitionManagerCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTransitionManager::finished();
  }
};

//  QQuickTransitionManager::QQuickTransitionManager()
extern "C" Q_DECL_EXPORT
QQuickTransitionManager *ritual_ZN23QQuickTransitionManagerC1Ev() {
  return new CuteQQuickTransitionManager();
}

//  QQuickTransitionManager::~QQuickTransitionManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickTransitionManagerD1Ev(QQuickTransitionManager *self) {
  delete self;
}

//  bool QQuickTransitionManager::isRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickTransitionManager9isRunningEv(
    const QQuickTransitionManager *self) {
  return self->isRunning();
}

//  void QQuickTransitionManager::transition(const QList<QQuickStateAction>
//      &a0, QQuickTransition *transition, QObject *defaultTarget)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickTransitionManager10transitionERK5QListI17QQuickStateActionEP16QQuickTransitionP7QObject(
    QQuickTransitionManager *self,
    const QList<QQuickStateAction> *a0,
    QQuickTransition *transition,
    QObject *defaultTarget) {
  self->transition(*a0, transition, defaultTarget);
}

//  void QQuickTransitionManager::cancel()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickTransitionManager6cancelEv(
    QQuickTransitionManager *self) {
  self->cancel();
}

//  void QQuickTransitionManager::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickTransitionManager8finishedEv(
    QQuickTransitionManager *self) {
  self->finished();
}

//  void QQuickTransitionManager::complete()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickTransitionManager8completeEv(
    QQuickTransitionManager *self) {
  self->complete();
}

//  void QQuickTransitionManager::setState(QQuickState *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickTransitionManager8setStateEP11QQuickState(
    QQuickTransitionManager *self,
    QQuickState *a0) {
  self->setState(a0);
}

//  a Python function taken by a CuteQQuickTransitionManager, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTransitionManager(
    QQuickTransitionManager *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTransitionManager *>(self)->take(key, call);
}

//  void QQuickTransitionManager::finished()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickTransitionManager8finishedEv(
    QQuickTransitionManager *self) {
  static_cast<OwnQQuickTransitionManager *>(self)->OwnQQuickTransitionManager::finished();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/QtQml>
#include <QtQml/private/qanimationjobutil_p.h>

//  reads the data member SelfDeletable
//      QQuickTransitionManager::m_selfDeletable
extern "C" Q_DECL_EXPORT
SelfDeletable *ritual_get_23QQuickTransitionManager15m_selfDeletable(
    QQuickTransitionManager *self) {
  return &self->m_selfDeletable;
}

//  writes the data member SelfDeletable
//      QQuickTransitionManager::m_selfDeletable
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickTransitionManager15m_selfDeletable(
    QQuickTransitionManager *self,
    const SelfDeletable *value) {
  self->m_selfDeletable = *value;
}

//  reads the data member QQuickTransitionManagerPrivate *
//      QQuickTransitionManager::d
extern "C" Q_DECL_EXPORT
QQuickTransitionManagerPrivate *ritual_get_23QQuickTransitionManager1d(
    QQuickTransitionManager *self) {
  return self->d;
}

//  writes the data member QQuickTransitionManagerPrivate *
//      QQuickTransitionManager::d
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickTransitionManager1d(
    QQuickTransitionManager *self,
    QQuickTransitionManagerPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTransitionManager, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTransitionManager() {
  return new QMetaType(QMetaType::fromType<QQuickTransitionManager>());
}
