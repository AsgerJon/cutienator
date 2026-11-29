//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlstringsorter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlstringsorter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  QQmlStringSorter *QQmlStringSorterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlStringSorter *ritual_ZN23QQmlStringSorterPrivate6q_funcEv(
    QQmlStringSorterPrivate *self) {
  return self->q_func();
}

//  const QQmlStringSorter *QQmlStringSorterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlStringSorter *ritual_ZNK23QQmlStringSorterPrivate6q_funcEv(
    const QQmlStringSorterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qcollator.h>

//  QQmlStringSorterPrivate::QQmlStringSorterPrivate()
extern "C" Q_DECL_EXPORT
QQmlStringSorterPrivate *ritual_ZN23QQmlStringSorterPrivateC1Ev() {
  return new QQmlStringSorterPrivate();
}

//  reads the data member QCollator QQmlStringSorterPrivate::m_collator
extern "C" Q_DECL_EXPORT
QCollator *ritual_get_23QQmlStringSorterPrivate10m_collator(
    QQmlStringSorterPrivate *self) {
  return &self->m_collator;
}

//  writes the data member QCollator QQmlStringSorterPrivate::m_collator
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlStringSorterPrivate10m_collator(
    QQmlStringSorterPrivate *self,
    const QCollator *value) {
  self->m_collator = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
