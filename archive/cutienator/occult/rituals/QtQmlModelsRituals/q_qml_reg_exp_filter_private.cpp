//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlregexpfilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlregexpfilter_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  A QQmlRegExpFilterPrivate that Python can take functions over in. Every QQmlRegExpFilterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlRegExpFilterPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlRegExpFilterPrivate : public QQmlRegExpFilterPrivate {
public:
  using QQmlRegExpFilterPrivate::QQmlRegExpFilterPrivate;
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
      CuteQQmlRegExpFilterPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlRegExpFilterPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlRegExpFilter *QQmlRegExpFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlRegExpFilter *ritual_ZN23QQmlRegExpFilterPrivate6q_funcEv(
    QQmlRegExpFilterPrivate *self) {
  return self->q_func();
}

//  const QQmlRegExpFilter *QQmlRegExpFilterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlRegExpFilter *ritual_ZNK23QQmlRegExpFilterPrivate6q_funcEv(
    const QQmlRegExpFilterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qregularexpression.h>

//  QQmlRegExpFilterPrivate::QQmlRegExpFilterPrivate()
extern "C" Q_DECL_EXPORT
QQmlRegExpFilterPrivate *ritual_ZN23QQmlRegExpFilterPrivateC1Ev() {
  return new CuteQQmlRegExpFilterPrivate();
}

//  reads the data member QRegularExpression QQmlRegExpFilterPrivate::regExp
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_23QQmlRegExpFilterPrivate6regExp(
    QQmlRegExpFilterPrivate *self) {
  return &self->regExp;
}

//  writes the data member QRegularExpression QQmlRegExpFilterPrivate::regExp
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlRegExpFilterPrivate6regExp(
    QQmlRegExpFilterPrivate *self,
    const QRegularExpression *value) {
  self->regExp = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  a Python function taken by a CuteQQmlRegExpFilterPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlRegExpFilterPrivate(
    QQmlRegExpFilterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlRegExpFilterPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlRegExpFilterPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlRegExpFilterPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlRegExpFilterPrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
