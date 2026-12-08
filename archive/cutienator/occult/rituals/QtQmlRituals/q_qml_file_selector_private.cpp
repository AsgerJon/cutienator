//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlfileselector_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlfileselector.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlfileselector_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQmlFileSelectorPrivate that Python can take functions over in. Every QQmlFileSelectorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlFileSelectorPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlFileSelectorPrivate : public QQmlFileSelectorPrivate {
public:
  using QQmlFileSelectorPrivate::QQmlFileSelectorPrivate;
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
      CuteQQmlFileSelectorPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlFileSelectorPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlFileSelector *QQmlFileSelectorPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlFileSelector *ritual_ZN23QQmlFileSelectorPrivate6q_funcEv(
    QQmlFileSelectorPrivate *self) {
  return self->q_func();
}

//  const QQmlFileSelector *QQmlFileSelectorPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlFileSelector *ritual_ZNK23QQmlFileSelectorPrivate6q_funcEv(
    const QQmlFileSelectorPrivate *self) {
  return self->q_func();
}

//  QQmlFileSelectorPrivate::QQmlFileSelectorPrivate()
extern "C" Q_DECL_EXPORT
QQmlFileSelectorPrivate *ritual_ZN23QQmlFileSelectorPrivateC1Ev() {
  return new CuteQQmlFileSelectorPrivate();
}

//  QQmlFileSelectorPrivate::~QQmlFileSelectorPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlFileSelectorPrivateD1Ev(QQmlFileSelectorPrivate *self) {
  delete self;
}

//  void QQmlFileSelectorPrivate::deleteSelectorIfOwned()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlFileSelectorPrivate21deleteSelectorIfOwnedEv(
    QQmlFileSelectorPrivate *self) {
  self->deleteSelectorIfOwned();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQml/qqmlengine.h>

//  reads the data member QPointer<QQmlEngine>
//      QQmlFileSelectorPrivate::engine
extern "C" Q_DECL_EXPORT
QQmlEngine *ritual_get_23QQmlFileSelectorPrivate6engine(
    QQmlFileSelectorPrivate *self) {
  return (self->engine).data();
}

//  writes the data member QPointer<QQmlEngine>
//      QQmlFileSelectorPrivate::engine
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlFileSelectorPrivate6engine(
    QQmlFileSelectorPrivate *self,
    QQmlEngine *value) {
  self->engine = QPointer<QQmlEngine>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQmlFileSelectorPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlFileSelectorPrivate(
    QQmlFileSelectorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlFileSelectorPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlFileSelectorPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlFileSelectorPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlFileSelectorPrivate>());
}
