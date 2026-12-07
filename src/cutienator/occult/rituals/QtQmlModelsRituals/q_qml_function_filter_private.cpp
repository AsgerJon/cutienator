//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlfunctionfilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlfunctionfilter_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  A QQmlFunctionFilterPrivate that Python can take functions over in. Every QQmlFunctionFilterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlFunctionFilterPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlFunctionFilterPrivate : public QQmlFunctionFilterPrivate {
public:
  using QQmlFunctionFilterPrivate::QQmlFunctionFilterPrivate;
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
      CuteQQmlFunctionFilterPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlFunctionFilterPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlFunctionFilter *QQmlFunctionFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlFunctionFilter *ritual_ZN25QQmlFunctionFilterPrivate6q_funcEv(
    QQmlFunctionFilterPrivate *self) {
  return self->q_func();
}

//  const QQmlFunctionFilter *QQmlFunctionFilterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlFunctionFilter *ritual_ZNK25QQmlFunctionFilterPrivate6q_funcEv(
    const QQmlFunctionFilterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qmetaobject.h>

//  QQmlFunctionFilterPrivate::QQmlFunctionFilterPrivate()
extern "C" Q_DECL_EXPORT
QQmlFunctionFilterPrivate *ritual_ZN25QQmlFunctionFilterPrivateC1Ev() {
  return new CuteQQmlFunctionFilterPrivate();
}

//  reads the data member QMetaMethod QQmlFunctionFilterPrivate::method
extern "C" Q_DECL_EXPORT
QMetaMethod *ritual_get_25QQmlFunctionFilterPrivate6method(
    QQmlFunctionFilterPrivate *self) {
  return &self->method;
}

//  writes the data member QMetaMethod QQmlFunctionFilterPrivate::method
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlFunctionFilterPrivate6method(
    QQmlFunctionFilterPrivate *self,
    const QMetaMethod *value) {
  self->method = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  reads the data member std::optional<ParameterCache>
//      QQmlFunctionFilterPrivate::parameterCache
extern "C" Q_DECL_EXPORT
QQmlFunctionFilterPrivate::ParameterCache *ritual_get_25QQmlFunctionFilterPrivate14parameterCache(
    QQmlFunctionFilterPrivate *self) {
  return [](std::optional<QQmlFunctionFilterPrivate::ParameterCache> given) -> QQmlFunctionFilterPrivate::ParameterCache * {
    return given ? new QQmlFunctionFilterPrivate::ParameterCache(std::move(*given)) : nullptr;
  }(self->parameterCache);
}

//  writes the data member std::optional<ParameterCache>
//      QQmlFunctionFilterPrivate::parameterCache
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlFunctionFilterPrivate14parameterCache(
    QQmlFunctionFilterPrivate *self,
    const QQmlFunctionFilterPrivate::ParameterCache *value) {
  self->parameterCache = value ? std::optional<QQmlFunctionFilterPrivate::ParameterCache>(*value) : std::optional<QQmlFunctionFilterPrivate::ParameterCache>();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  a Python function taken by a CuteQQmlFunctionFilterPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlFunctionFilterPrivate(
    QQmlFunctionFilterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlFunctionFilterPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlFunctionFilterPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlFunctionFilterPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlFunctionFilterPrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
