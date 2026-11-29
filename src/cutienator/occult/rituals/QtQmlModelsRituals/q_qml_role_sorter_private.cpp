//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlrolesorter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlrolesorter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  QQmlRoleSorter *QQmlRoleSorterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlRoleSorter *ritual_ZN21QQmlRoleSorterPrivate6q_funcEv(
    QQmlRoleSorterPrivate *self) {
  return self->q_func();
}

//  const QQmlRoleSorter *QQmlRoleSorterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlRoleSorter *ritual_ZNK21QQmlRoleSorterPrivate6q_funcEv(
    const QQmlRoleSorterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qstring.h>

//  QQmlRoleSorterPrivate::QQmlRoleSorterPrivate()
extern "C" Q_DECL_EXPORT
QQmlRoleSorterPrivate *ritual_ZN21QQmlRoleSorterPrivateC1Ev() {
  return new QQmlRoleSorterPrivate();
}

//  reads the data member QString QQmlRoleSorterPrivate::m_roleName
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QQmlRoleSorterPrivate10m_roleName(
    QQmlRoleSorterPrivate *self) {
  return new QString(self->m_roleName);
}

//  writes the data member QString QQmlRoleSorterPrivate::m_roleName
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlRoleSorterPrivate10m_roleName(
    QQmlRoleSorterPrivate *self,
    const QString *value) {
  self->m_roleName = *value;
}

//  reads the data member bool QQmlRoleSorterPrivate::m_roleNameValidated
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQmlRoleSorterPrivate19m_roleNameValidated(
    QQmlRoleSorterPrivate *self) {
  return self->m_roleNameValidated;
}

//  writes the data member bool QQmlRoleSorterPrivate::m_roleNameValidated
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlRoleSorterPrivate19m_roleNameValidated(
    QQmlRoleSorterPrivate *self,
    bool value) {
  self->m_roleNameValidated = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
