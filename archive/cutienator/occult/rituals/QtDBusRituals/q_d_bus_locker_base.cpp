//  Edited by hand on 2026-11-25: the header 'qdbusconnection_p.h',
//  which declares 'QDBusConnectionPrivate' in full, is included before
//  'qdbusthreaddebug_p.h': its inline functions reach into that class,
//  and the compiler had only the name of it. Kept as it is when the
//  generator runs again.
//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusthreaddebug_p.h, Qt 6.12.0.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusconnection_p.h>
#include <QtDBus/private/qdbusthreaddebug_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

#if !(QDBUS_THREAD_DEBUG)
//  void QDBusLockerBase::reportThreadAction(int a0, int a1,
//      QDBusConnectionPrivate *a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDBusLockerBase18reportThreadActionEiiP22QDBusConnectionPrivate(
    int a0,
    int a1,
    QDBusConnectionPrivate *a2) {
  QDBusLockerBase::reportThreadAction(a0, a1, a2);
}
#endif  // !(QDBUS_THREAD_DEBUG)

//  QDBusLockerBase::~QDBusLockerBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDBusLockerBaseD1Ev(QDBusLockerBase *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  QDBusLockerBase::QDBusLockerBase()
extern "C" Q_DECL_EXPORT
QDBusLockerBase *ritual_ZN15QDBusLockerBaseC1Ev() {
  return new QDBusLockerBase();
}

//  QDBusLockerBase::QDBusLockerBase(const QDBusLockerBase &other)
extern "C" Q_DECL_EXPORT
QDBusLockerBase *ritual_ZN15QDBusLockerBaseC1ERKS_(
    const QDBusLockerBase *other) {
  return new QDBusLockerBase(*other);
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusLockerBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusLockerBase() {
  return new QMetaType(QMetaType::fromType<QDBusLockerBase>());
}

#endif  // !defined(QT_NO_DBUS)
