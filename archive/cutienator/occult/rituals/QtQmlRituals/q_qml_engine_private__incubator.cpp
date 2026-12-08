//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlEnginePrivate::Incubator::~Incubator()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlEnginePrivate9IncubatorD1Ev(
    QQmlEnginePrivate::Incubator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qintrusivelist_p.h>

//  QQmlEnginePrivate::Incubator::Incubator()
extern "C" Q_DECL_EXPORT
QQmlEnginePrivate::Incubator *ritual_ZN17QQmlEnginePrivate9IncubatorC1Ev() {
  return new QQmlEnginePrivate::Incubator();
}

//  QQmlEnginePrivate::Incubator::Incubator(const
//      QQmlEnginePrivate::Incubator &other)
extern "C" Q_DECL_EXPORT
QQmlEnginePrivate::Incubator *ritual_ZN17QQmlEnginePrivate9IncubatorC1ERKS0_(
    const QQmlEnginePrivate::Incubator *other) {
  return new QQmlEnginePrivate::Incubator(*other);
}

//  reads the data member QIntrusiveListNode
//      QQmlEnginePrivate::Incubator::next
extern "C" Q_DECL_EXPORT
QIntrusiveListNode *ritual_get_17QQmlEnginePrivate9Incubator4next(
    QQmlEnginePrivate::Incubator *self) {
  return &self->next;
}

//  writes the data member QIntrusiveListNode
//      QQmlEnginePrivate::Incubator::next
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlEnginePrivate9Incubator4next(
    QQmlEnginePrivate::Incubator *self,
    const QIntrusiveListNode *value) {
  self->next = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlEnginePrivate::Incubator, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlEnginePrivate_Incubator() {
  return new QMetaType(QMetaType::fromType<QQmlEnginePrivate::Incubator>());
}
