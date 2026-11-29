//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlrolefilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlrolefilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  QQmlRoleFilter *QQmlRoleFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlRoleFilter *ritual_ZN21QQmlRoleFilterPrivate6q_funcEv(
    QQmlRoleFilterPrivate *self) {
  return self->q_func();
}

//  const QQmlRoleFilter *QQmlRoleFilterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlRoleFilter *ritual_ZNK21QQmlRoleFilterPrivate6q_funcEv(
    const QQmlRoleFilterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qstring.h>

//  QQmlRoleFilterPrivate::QQmlRoleFilterPrivate()
extern "C" Q_DECL_EXPORT
QQmlRoleFilterPrivate *ritual_ZN21QQmlRoleFilterPrivateC1Ev() {
  return new QQmlRoleFilterPrivate();
}

//  reads the data member QString QQmlRoleFilterPrivate::m_roleName
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QQmlRoleFilterPrivate10m_roleName(
    QQmlRoleFilterPrivate *self) {
  return new QString(self->m_roleName);
}

//  writes the data member QString QQmlRoleFilterPrivate::m_roleName
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlRoleFilterPrivate10m_roleName(
    QQmlRoleFilterPrivate *self,
    const QString *value) {
  self->m_roleName = *value;
}

//  reads the data member bool QQmlRoleFilterPrivate::m_roleNameValidated
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQmlRoleFilterPrivate19m_roleNameValidated(
    QQmlRoleFilterPrivate *self) {
  return self->m_roleNameValidated;
}

//  writes the data member bool QQmlRoleFilterPrivate::m_roleNameValidated
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlRoleFilterPrivate19m_roleNameValidated(
    QQmlRoleFilterPrivate *self,
    bool value) {
  self->m_roleNameValidated = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
