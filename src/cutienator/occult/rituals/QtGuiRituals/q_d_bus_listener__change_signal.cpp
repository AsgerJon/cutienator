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

//  QDBusListener::ChangeSignal::ChangeSignal(Provider p, Setting s)
extern "C" Q_DECL_EXPORT
QDBusListener::ChangeSignal *ritual_ZN13QDBusListener12ChangeSignalC1ENS_8ProviderENS_7SettingE(
    QDBusListener::Provider p,
    QDBusListener::Setting s) {
  return new QDBusListener::ChangeSignal(p, s);
}

//  reads the data member Provider QDBusListener::ChangeSignal::provider
extern "C" Q_DECL_EXPORT
QDBusListener::Provider ritual_get_13QDBusListener12ChangeSignal8provider(
    QDBusListener::ChangeSignal *self) {
  return self->provider;
}

//  writes the data member Provider QDBusListener::ChangeSignal::provider
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusListener12ChangeSignal8provider(
    QDBusListener::ChangeSignal *self,
    QDBusListener::Provider value) {
  self->provider = value;
}

//  reads the data member Setting QDBusListener::ChangeSignal::setting
extern "C" Q_DECL_EXPORT
QDBusListener::Setting ritual_get_13QDBusListener12ChangeSignal7setting(
    QDBusListener::ChangeSignal *self) {
  return self->setting;
}

//  writes the data member Setting QDBusListener::ChangeSignal::setting
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusListener12ChangeSignal7setting(
    QDBusListener::ChangeSignal *self,
    QDBusListener::Setting value) {
  self->setting = value;
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  QDBusListener::ChangeSignal::~ChangeSignal()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusListener12ChangeSignalD1Ev(
    QDBusListener::ChangeSignal *self) {
  delete self;
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  the QMetaType of QDBusListener::ChangeSignal, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusListener_ChangeSignal() {
  return new QMetaType(QMetaType::fromType<QDBusListener::ChangeSignal>());
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
