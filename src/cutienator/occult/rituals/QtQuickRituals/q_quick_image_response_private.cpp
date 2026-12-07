//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickimageprovider_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickimageprovider.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickimageprovider_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQuickImageResponsePrivate that Python can take functions over in. Every QQuickImageResponsePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickImageResponsePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickImageResponsePrivate : public QQuickImageResponsePrivate {
public:
  using QQuickImageResponsePrivate::QQuickImageResponsePrivate;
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
      CuteQQuickImageResponsePrivateCall0 cuteCall = reinterpret_cast<CuteQQuickImageResponsePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickImageResponse *QQuickImageResponsePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickImageResponse *ritual_ZN26QQuickImageResponsePrivate6q_funcEv(
    QQuickImageResponsePrivate *self) {
  return self->q_func();
}

//  const QQuickImageResponse *QQuickImageResponsePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickImageResponse *ritual_ZNK26QQuickImageResponsePrivate6q_funcEv(
    const QQuickImageResponsePrivate *self) {
  return self->q_func();
}

//  void QQuickImageResponsePrivate::_q_finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickImageResponsePrivate11_q_finishedEv(
    QQuickImageResponsePrivate *self) {
  self->_q_finished();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickImageResponsePrivate::QQuickImageResponsePrivate()
extern "C" Q_DECL_EXPORT
QQuickImageResponsePrivate *ritual_ZN26QQuickImageResponsePrivateC1Ev() {
  return new CuteQQuickImageResponsePrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickImageResponsePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickImageResponsePrivate(
    QQuickImageResponsePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickImageResponsePrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickImageResponsePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickImageResponsePrivate() {
  return new QMetaType(QMetaType::fromType<QQuickImageResponsePrivate>());
}
