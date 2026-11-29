//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qabstractserviceprovider_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DCore/6.12.0/Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/6.12.0/Qt3DCore/private/qabstractserviceprovider_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  Qt3DCore::QAbstractServiceProviderPrivate::QAbstractServiceProviderPrivat
//      e(int type, const QString &description)
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractServiceProviderPrivate *ritual_ZN8Qt3DCore31QAbstractServiceProviderPrivateC1EiRK7QString(
    int type,
    const QString *description) {
  return new Qt3DCore::QAbstractServiceProviderPrivate(type, *description);
}

//  QAbstractServiceProvider
//      *Qt3DCore::QAbstractServiceProviderPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractServiceProvider *ritual_ZN8Qt3DCore31QAbstractServiceProviderPrivate6q_funcEv(
    Qt3DCore::QAbstractServiceProviderPrivate *self) {
  return self->q_func();
}

//  const QAbstractServiceProvider
//      *Qt3DCore::QAbstractServiceProviderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QAbstractServiceProvider *ritual_ZNK8Qt3DCore31QAbstractServiceProviderPrivate6q_funcEv(
    const Qt3DCore::QAbstractServiceProviderPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int
//      Qt3DCore::QAbstractServiceProviderPrivate::m_type
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore31QAbstractServiceProviderPrivate6m_type(
    Qt3DCore::QAbstractServiceProviderPrivate *self) {
  return self->m_type;
}

//  writes the data member int
//      Qt3DCore::QAbstractServiceProviderPrivate::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore31QAbstractServiceProviderPrivate6m_type(
    Qt3DCore::QAbstractServiceProviderPrivate *self,
    int value) {
  self->m_type = value;
}

//  reads the data member QString
//      Qt3DCore::QAbstractServiceProviderPrivate::m_description
extern "C" Q_DECL_EXPORT
QString *ritual_get_8Qt3DCore31QAbstractServiceProviderPrivate13m_description(
    Qt3DCore::QAbstractServiceProviderPrivate *self) {
  return new QString(self->m_description);
}

//  writes the data member QString
//      Qt3DCore::QAbstractServiceProviderPrivate::m_description
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore31QAbstractServiceProviderPrivate13m_description(
    Qt3DCore::QAbstractServiceProviderPrivate *self,
    const QString *value) {
  self->m_description = *value;
}
