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

//  void QDBusSlotCache::swap(QDBusSlotCache &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QDBusSlotCache4swapERS_(
    QDBusSlotCache *self,
    QDBusSlotCache *other) {
  self->swap(*other);
}

//  QDBusSlotCache::~QDBusSlotCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QDBusSlotCacheD1Ev(QDBusSlotCache *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  QDBusSlotCache::QDBusSlotCache()
extern "C" Q_DECL_EXPORT
QDBusSlotCache *ritual_ZN14QDBusSlotCacheC1Ev() {
  return new QDBusSlotCache();
}

//  QDBusSlotCache::QDBusSlotCache(const QDBusSlotCache &other)
extern "C" Q_DECL_EXPORT
QDBusSlotCache *ritual_ZN14QDBusSlotCacheC1ERKS_(
    const QDBusSlotCache *other) {
  return new QDBusSlotCache(*other);
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusSlotCache, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusSlotCache() {
  return new QMetaType(QMetaType::fromType<QDBusSlotCache>());
}

#endif  // !defined(QT_NO_DBUS)
