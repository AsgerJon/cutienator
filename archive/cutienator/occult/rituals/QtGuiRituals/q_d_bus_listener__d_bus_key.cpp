//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdbuslistener_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdbuslistener_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QDBusListener::DBusKey::DBusKey(const QString &loc, const QString &k)
extern "C" Q_DECL_EXPORT
QDBusListener::DBusKey *ritual_ZN13QDBusListener7DBusKeyC1ERK7QStringS3_(
    const QString *loc,
    const QString *k) {
  return new QDBusListener::DBusKey(*loc, *k);
}

//  bool QDBusListener::DBusKey::operator<(const DBusKey &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QDBusListener7DBusKeyltERKS0_(
    const QDBusListener::DBusKey *self,
    const QDBusListener::DBusKey *other) {
  return self->operator<(*other);
}

//  reads the data member QString QDBusListener::DBusKey::location
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QDBusListener7DBusKey8location(
    QDBusListener::DBusKey *self) {
  return new QString(self->location);
}

//  writes the data member QString QDBusListener::DBusKey::location
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusListener7DBusKey8location(
    QDBusListener::DBusKey *self,
    const QString *value) {
  self->location = *value;
}

//  reads the data member QString QDBusListener::DBusKey::key
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QDBusListener7DBusKey3key(
    QDBusListener::DBusKey *self) {
  return new QString(self->key);
}

//  writes the data member QString QDBusListener::DBusKey::key
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusListener7DBusKey3key(
    QDBusListener::DBusKey *self,
    const QString *value) {
  self->key = *value;
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  QDBusListener::DBusKey::~DBusKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusListener7DBusKeyD1Ev(QDBusListener::DBusKey *self) {
  delete self;
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  the QMetaType of QDBusListener::DBusKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusListener_DBusKey() {
  return new QMetaType(QMetaType::fromType<QDBusListener::DBusKey>());
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
