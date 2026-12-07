//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlDesignSupport/6.12.0/QtQmlDesignSupport/private/qobjectregistry_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlDesignSupport/QtQmlDesignSupport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlDesignSupport/private/qobjectregistry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QObjectRegistry::TargetGuard::TargetGuard(QObjectRegistry *owner)
extern "C" Q_DECL_EXPORT
QObjectRegistry::TargetGuard *ritual_ZN15QObjectRegistry11TargetGuardC1EPS_(
    QObjectRegistry *owner) {
  return new QObjectRegistry::TargetGuard(owner);
}

//  void QObjectRegistry::TargetGuard::objectDestroyedImpl(QQmlGuardImpl
//      *guard)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QObjectRegistry11TargetGuard19objectDestroyedImplEP13QQmlGuardImpl(
    QQmlGuardImpl *guard) {
  QObjectRegistry::TargetGuard::objectDestroyedImpl(guard);
}

//  reads the data member QObjectRegistry *
//      QObjectRegistry::TargetGuard::m_owner
extern "C" Q_DECL_EXPORT
QObjectRegistry *ritual_get_15QObjectRegistry11TargetGuard7m_owner(
    QObjectRegistry::TargetGuard *self) {
  return self->m_owner;
}

//  writes the data member QObjectRegistry *
//      QObjectRegistry::TargetGuard::m_owner
extern "C" Q_DECL_EXPORT
void ritual_set_15QObjectRegistry11TargetGuard7m_owner(
    QObjectRegistry::TargetGuard *self,
    QObjectRegistry *value) {
  self->m_owner = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QObjectRegistry::TargetGuard::~TargetGuard()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QObjectRegistry11TargetGuardD1Ev(
    QObjectRegistry::TargetGuard *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QObjectRegistry::TargetGuard, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QObjectRegistry_TargetGuard() {
  return new QMetaType(QMetaType::fromType<QObjectRegistry::TargetGuard>());
}
