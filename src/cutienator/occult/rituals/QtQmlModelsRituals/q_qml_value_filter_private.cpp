//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlvaluefilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlvaluefilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  QQmlValueFilter *QQmlValueFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlValueFilter *ritual_ZN22QQmlValueFilterPrivate6q_funcEv(
    QQmlValueFilterPrivate *self) {
  return self->q_func();
}

//  const QQmlValueFilter *QQmlValueFilterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlValueFilter *ritual_ZNK22QQmlValueFilterPrivate6q_funcEv(
    const QQmlValueFilterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qvariant.h>

//  QQmlValueFilterPrivate::QQmlValueFilterPrivate()
extern "C" Q_DECL_EXPORT
QQmlValueFilterPrivate *ritual_ZN22QQmlValueFilterPrivateC1Ev() {
  return new QQmlValueFilterPrivate();
}

//  reads the data member QVariant QQmlValueFilterPrivate::m_value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_22QQmlValueFilterPrivate7m_value(
    QQmlValueFilterPrivate *self) {
  return &self->m_value;
}

//  writes the data member QVariant QQmlValueFilterPrivate::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlValueFilterPrivate7m_value(
    QQmlValueFilterPrivate *self,
    const QVariant *value) {
  self->m_value = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
