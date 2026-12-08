//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickstate_p_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickstate_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickStatePrivate::OperationGuard::OperationGuard(QObject *obj,
//      QList<OperationGuard> *l)
extern "C" Q_DECL_EXPORT
QQuickStatePrivate::OperationGuard *ritual_ZN18QQuickStatePrivate14OperationGuardC1EP7QObjectP5QListIS0_E(
    QObject *obj,
    QList<QQuickStatePrivate::OperationGuard> *l) {
  return new QQuickStatePrivate::OperationGuard(obj, l);
}

//  void
//      QQuickStatePrivate::OperationGuard::objectDestroyedImpl(QQmlGuardImpl
//      *guard)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickStatePrivate14OperationGuard19objectDestroyedImplEP13QQmlGuardImpl(
    QQmlGuardImpl *guard) {
  QQuickStatePrivate::OperationGuard::objectDestroyedImpl(guard);
}

//  QQuickStatePrivate::OperationGuard::~OperationGuard()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickStatePrivate14OperationGuardD1Ev(
    QQuickStatePrivate::OperationGuard *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQuickStatePrivate::OperationGuard::OperationGuard(const
//      QQuickStatePrivate::OperationGuard &other)
extern "C" Q_DECL_EXPORT
QQuickStatePrivate::OperationGuard *ritual_ZN18QQuickStatePrivate14OperationGuardC1ERKS0_(
    const QQuickStatePrivate::OperationGuard *other) {
  return new QQuickStatePrivate::OperationGuard(*other);
}

//  reads the data member QList<OperationGuard> *
//      QQuickStatePrivate::OperationGuard::list
extern "C" Q_DECL_EXPORT
QList<QQuickStatePrivate::OperationGuard> *ritual_get_18QQuickStatePrivate14OperationGuard4list(
    QQuickStatePrivate::OperationGuard *self) {
  return self->list;
}

//  writes the data member QList<OperationGuard> *
//      QQuickStatePrivate::OperationGuard::list
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickStatePrivate14OperationGuard4list(
    QQuickStatePrivate::OperationGuard *self,
    QList<QQuickStatePrivate::OperationGuard> *value) {
  self->list = value;
}

//  QList<QQuickStatePrivate::OperationGuard>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickStatePrivate::OperationGuard> *ritual_list_make_QQuickStatePrivate__OperationGuard() {
  return new QList<QQuickStatePrivate::OperationGuard>();
}

//  void QList<QQuickStatePrivate::OperationGuard>::append(const
//      QQuickStatePrivate::OperationGuard &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickStatePrivate__OperationGuard(
    QList<QQuickStatePrivate::OperationGuard> *self,
    const QQuickStatePrivate::OperationGuard *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickStatePrivate::OperationGuard>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickStatePrivate__OperationGuard(
    const QList<QQuickStatePrivate::OperationGuard> *self) {
  return self->size();
}

//  const QQuickStatePrivate::OperationGuard
//      &QList<QQuickStatePrivate::OperationGuard>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickStatePrivate::OperationGuard *ritual_list_at_QQuickStatePrivate__OperationGuard(
    const QList<QQuickStatePrivate::OperationGuard> *self,
    long long index) {
  return new QQuickStatePrivate::OperationGuard(self->at(index));
}

//  QList<QQuickStatePrivate::OperationGuard>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickStatePrivate__OperationGuard(
    QList<QQuickStatePrivate::OperationGuard> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickStatePrivate::OperationGuard, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStatePrivate_OperationGuard() {
  return new QMetaType(QMetaType::fromType<QQuickStatePrivate::OperationGuard>());
}

//  the QMetaType of QList<QQuickStatePrivate::OperationGuard>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickStatePrivate__OperationGuard() {
  return new QMetaType(QMetaType::fromType<QList<QQuickStatePrivate::OperationGuard>>());
}

//  the QMetaSequence of QList<QQuickStatePrivate::OperationGuard>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickStatePrivate__OperationGuard() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickStatePrivate::OperationGuard>>());
}
