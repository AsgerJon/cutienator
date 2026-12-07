//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlguard_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlguard_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlGuardImpl::QQmlGuardImpl()
extern "C" Q_DECL_EXPORT
QQmlGuardImpl *ritual_ZN13QQmlGuardImplC1Ev() {
  return new QQmlGuardImpl();
}

//  QQmlGuardImpl::QQmlGuardImpl(QObject *a0)
extern "C" Q_DECL_EXPORT
QQmlGuardImpl *ritual_ZN13QQmlGuardImplC1EP7QObject(QObject *a0) {
  return new QQmlGuardImpl(a0);
}

//  QQmlGuardImpl::QQmlGuardImpl(const QQmlGuardImpl &a0)
extern "C" Q_DECL_EXPORT
QQmlGuardImpl *ritual_ZN13QQmlGuardImplC1ERKS_(const QQmlGuardImpl *a0) {
  return new QQmlGuardImpl(*a0);
}

//  QQmlGuardImpl::~QQmlGuardImpl()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlGuardImplD1Ev(QQmlGuardImpl *self) {
  delete self;
}

//  void QQmlGuardImpl::addGuard()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlGuardImpl8addGuardEv(QQmlGuardImpl *self) {
  self->addGuard();
}

//  void QQmlGuardImpl::remGuard()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlGuardImpl8remGuardEv(QQmlGuardImpl *self) {
  self->remGuard();
}

//  void QQmlGuardImpl::setObject(QObject *g)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlGuardImpl9setObjectEP7QObject(
    QQmlGuardImpl *self,
    QObject *g) {
  self->setObject(g);
}

//  bool QQmlGuardImpl::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlGuardImpl6isNullEv(const QQmlGuardImpl *self) {
  return self->isNull();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QObject * QQmlGuardImpl::o
extern "C" Q_DECL_EXPORT
QObject *ritual_get_13QQmlGuardImpl1o(QQmlGuardImpl *self) {
  return self->o;
}

//  writes the data member QObject * QQmlGuardImpl::o
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlGuardImpl1o(QQmlGuardImpl *self, QObject *value) {
  self->o = value;
}

//  reads the data member QQmlGuardImpl * QQmlGuardImpl::next
extern "C" Q_DECL_EXPORT
QQmlGuardImpl *ritual_get_13QQmlGuardImpl4next(QQmlGuardImpl *self) {
  return self->next;
}

//  writes the data member QQmlGuardImpl * QQmlGuardImpl::next
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlGuardImpl4next(
    QQmlGuardImpl *self,
    QQmlGuardImpl *value) {
  self->next = value;
}

//  reads the data member QQmlGuardImpl ** QQmlGuardImpl::prev
extern "C" Q_DECL_EXPORT
QQmlGuardImpl **ritual_get_13QQmlGuardImpl4prev(QQmlGuardImpl *self) {
  return self->prev;
}

//  writes the data member QQmlGuardImpl ** QQmlGuardImpl::prev
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlGuardImpl4prev(
    QQmlGuardImpl *self,
    QQmlGuardImpl **value) {
  self->prev = value;
}

//  reads the data member ObjectDestroyedFn QQmlGuardImpl::objectDestroyed
extern "C" Q_DECL_EXPORT
void *ritual_get_13QQmlGuardImpl15objectDestroyed(QQmlGuardImpl *self) {
  return reinterpret_cast<void *>(self->objectDestroyed);
}

//  writes the data member ObjectDestroyedFn QQmlGuardImpl::objectDestroyed
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlGuardImpl15objectDestroyed(
    QQmlGuardImpl *self,
    void *value) {
  self->objectDestroyed = reinterpret_cast<QQmlGuardImpl::ObjectDestroyedFn>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlGuardImpl, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlGuardImpl() {
  return new QMetaType(QMetaType::fromType<QQmlGuardImpl>());
}
