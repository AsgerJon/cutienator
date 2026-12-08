//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickstate_p_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickstate_p.h>
#include <QtQuick/private/qquickstate_p_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQuickStateOperationPrivate that Python can take functions over in. Every QQuickStateOperationPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickStateOperationPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickStateOperationPrivate : public QQuickStateOperationPrivate {
public:
  using QQuickStateOperationPrivate::QQuickStateOperationPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickStateOperationPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickStateOperationPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickStateOperation *QQuickStateOperationPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickStateOperation *ritual_ZN27QQuickStateOperationPrivate6q_funcEv(
    QQuickStateOperationPrivate *self) {
  return self->q_func();
}

//  const QQuickStateOperation *QQuickStateOperationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickStateOperation *ritual_ZNK27QQuickStateOperationPrivate6q_funcEv(
    const QQuickStateOperationPrivate *self) {
  return self->q_func();
}

//  QQuickStateOperationPrivate::QQuickStateOperationPrivate()
extern "C" Q_DECL_EXPORT
QQuickStateOperationPrivate *ritual_ZN27QQuickStateOperationPrivateC1Ev() {
  return new CuteQQuickStateOperationPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickState * QQuickStateOperationPrivate::m_state
extern "C" Q_DECL_EXPORT
QQuickState *ritual_get_27QQuickStateOperationPrivate7m_state(
    QQuickStateOperationPrivate *self) {
  return self->m_state;
}

//  writes the data member QQuickState * QQuickStateOperationPrivate::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickStateOperationPrivate7m_state(
    QQuickStateOperationPrivate *self,
    QQuickState *value) {
  self->m_state = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickStateOperationPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickStateOperationPrivate(
    QQuickStateOperationPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickStateOperationPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickStateOperationPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStateOperationPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickStateOperationPrivate>());
}
