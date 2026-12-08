//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlcontextdata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlcontextdata_p.h>
#include <QtQml/private/qqmlnotifier_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlContextData::ContextGuard::ContextGuard()
extern "C" Q_DECL_EXPORT
QQmlContextData::ContextGuard *ritual_ZN15QQmlContextData12ContextGuardC1Ev() {
  return new QQmlContextData::ContextGuard();
}

//  ContextGuard &QQmlContextData::ContextGuard::operator=(QObject *obj)
extern "C" Q_DECL_EXPORT
QQmlContextData::ContextGuard *ritual_ZN15QQmlContextData12ContextGuardaSEP7QObject(
    QQmlContextData::ContextGuard *self,
    QObject *obj) {
  return &(self->operator=(obj));
}

//  bool QQmlContextData::ContextGuard::wasSet() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlContextData12ContextGuard6wasSetEv(
    const QQmlContextData::ContextGuard *self) {
  return self->wasSet();
}

//  QQmlNotifier *QQmlContextData::ContextGuard::bindings()
extern "C" Q_DECL_EXPORT
QQmlNotifier *ritual_ZN15QQmlContextData12ContextGuard8bindingsEv(
    QQmlContextData::ContextGuard *self) {
  return self->bindings();
}

//  void QQmlContextData::ContextGuard::setContext(const
//      QQmlRefPointer<QQmlContextData> &context)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData12ContextGuard10setContextERK14QQmlRefPointerIS_E(
    QQmlContextData::ContextGuard *self,
    const QQmlRefPointer<QQmlContextData> *context) {
  self->setContext(*context);
}

//  void QQmlContextData::ContextGuard::objectDestroyedImpl(QQmlGuardImpl
//      *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData12ContextGuard19objectDestroyedImplEP13QQmlGuardImpl(
    QQmlGuardImpl *a0) {
  QQmlContextData::ContextGuard::objectDestroyedImpl(a0);
}

//  reads the data member QQmlNotifier
//      QQmlContextData::ContextGuard::m_bindings
extern "C" Q_DECL_EXPORT
QQmlNotifier *ritual_get_15QQmlContextData12ContextGuard10m_bindings(
    QQmlContextData::ContextGuard *self) {
  return &self->m_bindings;
}

//  writes the data member QQmlNotifier
//      QQmlContextData::ContextGuard::m_bindings
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData12ContextGuard10m_bindings(
    QQmlContextData::ContextGuard *self,
    const QQmlNotifier *value) {
  self->m_bindings = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlContextData::ContextGuard::~ContextGuard()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData12ContextGuardD1Ev(
    QQmlContextData::ContextGuard *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlContextData::ContextGuard, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlContextData_ContextGuard() {
  return new QMetaType(QMetaType::fromType<QQmlContextData::ContextGuard>());
}
