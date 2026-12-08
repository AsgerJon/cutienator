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

//  bool operator==(const Key &lhs, const Key &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN14QDBusSlotCache3KeyES2_(
    const QDBusSlotCache::Key *lhs,
    const QDBusSlotCache::Key *rhs) {
  return operator==(*lhs, *rhs);
}

//  QDBusSlotCache::Key::~Key()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QDBusSlotCache3KeyD1Ev(QDBusSlotCache::Key *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)
#include <QtCore/qstring.h>

//  QDBusSlotCache::Key::Key()
extern "C" Q_DECL_EXPORT
QDBusSlotCache::Key *ritual_ZN14QDBusSlotCache3KeyC1Ev() {
  return new QDBusSlotCache::Key();
}

//  QDBusSlotCache::Key::Key(const QDBusSlotCache::Key &other)
extern "C" Q_DECL_EXPORT
QDBusSlotCache::Key *ritual_ZN14QDBusSlotCache3KeyC1ERKS0_(
    const QDBusSlotCache::Key *other) {
  return new QDBusSlotCache::Key(*other);
}

//  reads the data member QString QDBusSlotCache::Key::memberWithSignature
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QDBusSlotCache3Key19memberWithSignature(
    QDBusSlotCache::Key *self) {
  return new QString(self->memberWithSignature);
}

//  writes the data member QString QDBusSlotCache::Key::memberWithSignature
extern "C" Q_DECL_EXPORT
void ritual_set_14QDBusSlotCache3Key19memberWithSignature(
    QDBusSlotCache::Key *self,
    const QString *value) {
  self->memberWithSignature = *value;
}

//  reads the data member QDBusConnection::RegisterOptions
//      QDBusSlotCache::Key::flags
extern "C" Q_DECL_EXPORT
int ritual_get_14QDBusSlotCache3Key5flags(QDBusSlotCache::Key *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QDBusConnection::RegisterOptions
//      QDBusSlotCache::Key::flags
extern "C" Q_DECL_EXPORT
void ritual_set_14QDBusSlotCache3Key5flags(
    QDBusSlotCache::Key *self,
    int value) {
  self->flags = QFlags<QDBusConnection::RegisterOption>::fromInt(value);
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusSlotCache::Key, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusSlotCache_Key() {
  return new QMetaType(QMetaType::fromType<QDBusSlotCache::Key>());
}

#endif  // !defined(QT_NO_DBUS)
