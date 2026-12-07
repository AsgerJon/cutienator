//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQueuedMetaCallEvent::ArgValueStorage::ArgValueStorage()
extern "C" Q_DECL_EXPORT
QQueuedMetaCallEvent::ArgValueStorage *ritual_ZN20QQueuedMetaCallEvent15ArgValueStorageC1Ev() {
  return new QQueuedMetaCallEvent::ArgValueStorage();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQueuedMetaCallEvent::ArgValueStorage::~ArgValueStorage()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQueuedMetaCallEvent15ArgValueStorageD1Ev(
    QQueuedMetaCallEvent::ArgValueStorage *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQueuedMetaCallEvent::ArgValueStorage, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQueuedMetaCallEvent_ArgValueStorage() {
  return new QMetaType(QMetaType::fromType<QQueuedMetaCallEvent::ArgValueStorage>());
}
