//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlchangeset_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlchangeset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlChangeSet::MoveKey::MoveKey()
extern "C" Q_DECL_EXPORT
QQmlChangeSet::MoveKey *ritual_ZN13QQmlChangeSet7MoveKeyC1Ev() {
  return new QQmlChangeSet::MoveKey();
}

//  QQmlChangeSet::MoveKey::MoveKey(int moveId, int offset)
extern "C" Q_DECL_EXPORT
QQmlChangeSet::MoveKey *ritual_ZN13QQmlChangeSet7MoveKeyC1Eii(
    int moveId,
    int offset) {
  return new QQmlChangeSet::MoveKey(moveId, offset);
}

//  QQmlChangeSet::MoveKey::~MoveKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet7MoveKeyD1Ev(QQmlChangeSet::MoveKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlChangeSet::MoveKey::MoveKey(const QQmlChangeSet::MoveKey &other)
extern "C" Q_DECL_EXPORT
QQmlChangeSet::MoveKey *ritual_ZN13QQmlChangeSet7MoveKeyC1ERKS0_(
    const QQmlChangeSet::MoveKey *other) {
  return new QQmlChangeSet::MoveKey(*other);
}

//  reads the data member int QQmlChangeSet::MoveKey::moveId
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlChangeSet7MoveKey6moveId(QQmlChangeSet::MoveKey *self) {
  return self->moveId;
}

//  writes the data member int QQmlChangeSet::MoveKey::moveId
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlChangeSet7MoveKey6moveId(
    QQmlChangeSet::MoveKey *self,
    int value) {
  self->moveId = value;
}

//  reads the data member int QQmlChangeSet::MoveKey::offset
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlChangeSet7MoveKey6offset(QQmlChangeSet::MoveKey *self) {
  return self->offset;
}

//  writes the data member int QQmlChangeSet::MoveKey::offset
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlChangeSet7MoveKey6offset(
    QQmlChangeSet::MoveKey *self,
    int value) {
  self->offset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlChangeSet::MoveKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlChangeSet_MoveKey() {
  return new QMetaType(QMetaType::fromType<QQmlChangeSet::MoveKey>());
}
