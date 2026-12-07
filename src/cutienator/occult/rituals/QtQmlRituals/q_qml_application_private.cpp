//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlglobal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlglobal_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQmlApplicationPrivate that Python can take functions over in. Every QQmlApplicationPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlApplicationPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlApplicationPrivate : public QQmlApplicationPrivate {
public:
  using QQmlApplicationPrivate::QQmlApplicationPrivate;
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
      CuteQQmlApplicationPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlApplicationPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlApplication *QQmlApplicationPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlApplication *ritual_ZN22QQmlApplicationPrivate6q_funcEv(
    QQmlApplicationPrivate *self) {
  return self->q_func();
}

//  const QQmlApplication *QQmlApplicationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlApplication *ritual_ZNK22QQmlApplicationPrivate6q_funcEv(
    const QQmlApplicationPrivate *self) {
  return self->q_func();
}

//  QQmlApplicationPrivate::QQmlApplicationPrivate()
extern "C" Q_DECL_EXPORT
QQmlApplicationPrivate *ritual_ZN22QQmlApplicationPrivateC1Ev() {
  return new CuteQQmlApplicationPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member bool QQmlApplicationPrivate::argsInit
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQmlApplicationPrivate8argsInit(
    QQmlApplicationPrivate *self) {
  return self->argsInit;
}

//  writes the data member bool QQmlApplicationPrivate::argsInit
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlApplicationPrivate8argsInit(
    QQmlApplicationPrivate *self,
    bool value) {
  self->argsInit = value;
}

//  reads the data member QStringList QQmlApplicationPrivate::args
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_22QQmlApplicationPrivate4args(
    QQmlApplicationPrivate *self) {
  return &self->args;
}

//  writes the data member QStringList QQmlApplicationPrivate::args
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlApplicationPrivate4args(
    QQmlApplicationPrivate *self,
    const QList<QString> *value) {
  self->args = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQmlApplicationPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlApplicationPrivate(
    QQmlApplicationPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlApplicationPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlApplicationPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlApplicationPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlApplicationPrivate>());
}
