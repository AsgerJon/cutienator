//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusintegrator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusintegrator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QDBusSlotCache::Data::swap(Data &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QDBusSlotCache4Data4swapERS0_(
    QDBusSlotCache::Data *self,
    QDBusSlotCache::Data *other) {
  self->swap(*other);
}

//  QDBusSlotCache::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QDBusSlotCache4DataD1Ev(QDBusSlotCache::Data *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#include <QtCore/qmetatype.h>
#include <QtCore/qlist.h>

//  QDBusSlotCache::Data::Data()
extern "C" Q_DECL_EXPORT
QDBusSlotCache::Data *ritual_ZN14QDBusSlotCache4DataC1Ev() {
  return new QDBusSlotCache::Data();
}

//  QDBusSlotCache::Data::Data(const QDBusSlotCache::Data &other)
extern "C" Q_DECL_EXPORT
QDBusSlotCache::Data *ritual_ZN14QDBusSlotCache4DataC1ERKS0_(
    const QDBusSlotCache::Data *other) {
  return new QDBusSlotCache::Data(*other);
}

//  reads the data member int QDBusSlotCache::Data::slotIdx
extern "C" Q_DECL_EXPORT
int ritual_get_14QDBusSlotCache4Data7slotIdx(QDBusSlotCache::Data *self) {
  return self->slotIdx;
}

//  writes the data member int QDBusSlotCache::Data::slotIdx
extern "C" Q_DECL_EXPORT
void ritual_set_14QDBusSlotCache4Data7slotIdx(
    QDBusSlotCache::Data *self,
    int value) {
  self->slotIdx = value;
}

//  reads the data member QList<QMetaType> QDBusSlotCache::Data::metaTypes
extern "C" Q_DECL_EXPORT
QList<QMetaType> *ritual_get_14QDBusSlotCache4Data9metaTypes(
    QDBusSlotCache::Data *self) {
  return &self->metaTypes;
}

//  writes the data member QList<QMetaType> QDBusSlotCache::Data::metaTypes
extern "C" Q_DECL_EXPORT
void ritual_set_14QDBusSlotCache4Data9metaTypes(
    QDBusSlotCache::Data *self,
    const QList<QMetaType> *value) {
  self->metaTypes = *value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusSlotCache::Data, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusSlotCache_Data() {
  return new QMetaType(QMetaType::fromType<QDBusSlotCache::Data>());
}

#endif  // !defined(QT_NO_DBUS)
