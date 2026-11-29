//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlrangefilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlrangefilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  QQmlRangeFilter *QQmlRangeFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlRangeFilter *ritual_ZN22QQmlRangeFilterPrivate6q_funcEv(
    QQmlRangeFilterPrivate *self) {
  return self->q_func();
}

//  const QQmlRangeFilter *QQmlRangeFilterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlRangeFilter *ritual_ZNK22QQmlRangeFilterPrivate6q_funcEv(
    const QQmlRangeFilterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qvariant.h>

//  QQmlRangeFilterPrivate::QQmlRangeFilterPrivate()
extern "C" Q_DECL_EXPORT
QQmlRangeFilterPrivate *ritual_ZN22QQmlRangeFilterPrivateC1Ev() {
  return new QQmlRangeFilterPrivate();
}

//  reads the data member QVariant QQmlRangeFilterPrivate::m_minimum
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_22QQmlRangeFilterPrivate9m_minimum(
    QQmlRangeFilterPrivate *self) {
  return &self->m_minimum;
}

//  writes the data member QVariant QQmlRangeFilterPrivate::m_minimum
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlRangeFilterPrivate9m_minimum(
    QQmlRangeFilterPrivate *self,
    const QVariant *value) {
  self->m_minimum = *value;
}

//  reads the data member QVariant QQmlRangeFilterPrivate::m_maximum
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_22QQmlRangeFilterPrivate9m_maximum(
    QQmlRangeFilterPrivate *self) {
  return &self->m_maximum;
}

//  writes the data member QVariant QQmlRangeFilterPrivate::m_maximum
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlRangeFilterPrivate9m_maximum(
    QQmlRangeFilterPrivate *self,
    const QVariant *value) {
  self->m_maximum = *value;
}

//  reads the data member bool QQmlRangeFilterPrivate::m_minimumInclusive
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQmlRangeFilterPrivate18m_minimumInclusive(
    QQmlRangeFilterPrivate *self) {
  return self->m_minimumInclusive;
}

//  writes the data member bool QQmlRangeFilterPrivate::m_minimumInclusive
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlRangeFilterPrivate18m_minimumInclusive(
    QQmlRangeFilterPrivate *self,
    bool value) {
  self->m_minimumInclusive = value;
}

//  reads the data member bool QQmlRangeFilterPrivate::m_maximumInclusive
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQmlRangeFilterPrivate18m_maximumInclusive(
    QQmlRangeFilterPrivate *self) {
  return self->m_maximumInclusive;
}

//  writes the data member bool QQmlRangeFilterPrivate::m_maximumInclusive
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlRangeFilterPrivate18m_maximumInclusive(
    QQmlRangeFilterPrivate *self,
    bool value) {
  self->m_maximumInclusive = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
