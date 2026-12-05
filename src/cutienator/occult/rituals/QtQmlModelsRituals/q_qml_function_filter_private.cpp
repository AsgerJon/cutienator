//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlfunctionfilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlfunctionfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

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
  return new QQmlFunctionFilterPrivate();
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
