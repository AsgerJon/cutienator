//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlchangeset_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlchangeset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlChangeSet::ChangeData::~ChangeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet10ChangeDataD1Ev(
    QQmlChangeSet::ChangeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlChangeSet::ChangeData::ChangeData()
extern "C" Q_DECL_EXPORT
QQmlChangeSet::ChangeData *ritual_ZN13QQmlChangeSet10ChangeDataC1Ev() {
  return new QQmlChangeSet::ChangeData();
}

//  QQmlChangeSet::ChangeData::ChangeData(const QQmlChangeSet::ChangeData
//      &other)
extern "C" Q_DECL_EXPORT
QQmlChangeSet::ChangeData *ritual_ZN13QQmlChangeSet10ChangeDataC1ERKS0_(
    const QQmlChangeSet::ChangeData *other) {
  return new QQmlChangeSet::ChangeData(*other);
}

//  reads the data member int QQmlChangeSet::ChangeData::index
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlChangeSet10ChangeData5index(
    QQmlChangeSet::ChangeData *self) {
  return self->index;
}

//  writes the data member int QQmlChangeSet::ChangeData::index
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlChangeSet10ChangeData5index(
    QQmlChangeSet::ChangeData *self,
    int value) {
  self->index = value;
}

//  reads the data member int QQmlChangeSet::ChangeData::count
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlChangeSet10ChangeData5count(
    QQmlChangeSet::ChangeData *self) {
  return self->count;
}

//  writes the data member int QQmlChangeSet::ChangeData::count
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlChangeSet10ChangeData5count(
    QQmlChangeSet::ChangeData *self,
    int value) {
  self->count = value;
}

//  reads the data member int QQmlChangeSet::ChangeData::moveId
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlChangeSet10ChangeData6moveId(
    QQmlChangeSet::ChangeData *self) {
  return self->moveId;
}

//  writes the data member int QQmlChangeSet::ChangeData::moveId
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlChangeSet10ChangeData6moveId(
    QQmlChangeSet::ChangeData *self,
    int value) {
  self->moveId = value;
}

//  reads the data member int QQmlChangeSet::ChangeData::offset
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlChangeSet10ChangeData6offset(
    QQmlChangeSet::ChangeData *self) {
  return self->offset;
}

//  writes the data member int QQmlChangeSet::ChangeData::offset
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlChangeSet10ChangeData6offset(
    QQmlChangeSet::ChangeData *self,
    int value) {
  self->offset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlChangeSet::ChangeData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlChangeSet_ChangeData() {
  return new QMetaType(QMetaType::fromType<QQmlChangeSet::ChangeData>());
}
