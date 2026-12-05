//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdbusmenubar_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: added are 2 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qdbusmenubar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdbusmenubar_p.h>
#include <QtGui/private/qdbusmenuregistrarproxy_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qdesktopunixservices_p.h>
#include <QtGui/qpa/qplatformintegration.h>
#include <QtGui/private/qdbusmenutypes_p.h>
#include <QDBusConnection>
#include <QDBusMetaType>
#include <QtGui/QImage>
#include <QtGui/QIcon>
#include <QtGui/QImage>
#include <QtGui/QPixmap>
#include <QtCore/QDebug>
#include <QtCore/QtEndian>
#include <QtCore/QBuffer>
#if QT_CONFIG(shortcut)
#  include <QtGui/private/qkeysequence_p.h>
#endif
#include <QtGui/qpa/qplatformmenu.h>
#include <QtGui/private/qdbusplatformmenu_p.h>
#include <QtCore/QMetaObject>
#include <QtCore/QByteArray>
#include <QtCore/QList>
#include <QtCore/QMap>
#include <QtCore/QString>
#include <QtCore/QStringList>
#include <QtCore/QVariant>
#include <QtCore/QLocale>
#include <QtGui/private/qdbusmenuadaptor_p.h>
#include <QtGui/private/qdbusplatformmenu_p.h>
#include <QtGui/private/qdbusplatformmenu_p.h>
#include <QtCore/QDateTime>
#include <QtCore/QDebug>
#include <QtGui/QWindow>
#include <QtGui/private/qdbusmenuregistrarproxy_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 19, as local:qdbusmenubar.cpp:REGISTRAR_SERVICE
#define REGISTRAR_SERVICE "com.canonical.AppMenu.Registrar"_L1

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 20, as local:qdbusmenubar.cpp:REGISTRAR_PATH
#define REGISTRAR_PATH "/com/canonical/AppMenu/Registrar"_L1

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 70, as _ZN12QDBusMenuBar10insertMenuEP13QPlatformMenuS1_
inline void QDBusMenuBar::insertMenu(QPlatformMenu *menu, QPlatformMenu *before)
{
    QDBusPlatformMenuItem *menuItem = menuItemForMenu(menu);
    QDBusPlatformMenuItem *beforeItem = menuItemForMenu(before);
    m_menu->insertMenuItem(menuItem, beforeItem);
    m_menu->emitUpdated();
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 78, as _ZN12QDBusMenuBar10removeMenuEP13QPlatformMenu
inline void QDBusMenuBar::removeMenu(QPlatformMenu *menu)
{
    QDBusPlatformMenuItem *menuItem = menuItemForMenu(menu);
    m_menu->removeMenuItem(menuItem);
    m_menu->emitUpdated();
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 91, as _ZN12QDBusMenuBar14handleReparentEP7QWindow
inline void QDBusMenuBar::handleReparent(QWindow *newParentWindow)
{
    if (newParentWindow) {
        unregisterMenuBar();
        m_window = newParentWindow;
        registerMenuBar();
    }
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 85, as _ZN12QDBusMenuBar8syncMenuEP13QPlatformMenu
inline void QDBusMenuBar::syncMenu(QPlatformMenu *menu)
{
    QDBusPlatformMenuItem *menuItem = menuItemForMenu(menu);
    updateMenuItem(menuItem, menu);
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 36, as _ZN12QDBusMenuBarD0Ev
inline QDBusMenuBar::~QDBusMenuBar()
{
    unregisterMenuBar();
    delete m_menuAdaptor;
    delete m_menu;
    qDeleteAll(m_menuItems);
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenutypes.cpp, line 145, as _ZN13QDBusMenuItem17registerDBusTypesEv
inline void QDBusMenuItem::registerDBusTypes()
{
    qDBusRegisterMetaType<QDBusMenuItem>();
    qDBusRegisterMetaType<QDBusMenuItemList>();
    qDBusRegisterMetaType<QDBusMenuItemKeys>();
    qDBusRegisterMetaType<QDBusMenuItemKeysList>();
    qDBusRegisterMetaType<QDBusMenuLayoutItem>();
    qDBusRegisterMetaType<QDBusMenuLayoutItemList>();
    qDBusRegisterMetaType<QDBusMenuEvent>();
    qDBusRegisterMetaType<QDBusMenuEventList>();
    qDBusRegisterMetaType<QDBusMenuShortcut>();
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenuadaptor.cpp, line 29, as _ZN16QDBusMenuAdaptorC1EP17QDBusPlatformMenu
inline QDBusMenuAdaptor::QDBusMenuAdaptor(QDBusPlatformMenu *topLevelMenu)
    : QDBusAbstractAdaptor(topLevelMenu)
    , m_topLevelMenu(topLevelMenu)
{
    setAutoRelaySignals(true);
}

//  from src/gui/platform/unix/dbusmenu/qdbusplatformmenu.cpp, line 130, as _ZN17QDBusPlatformMenuC1Ev
inline QDBusPlatformMenu::QDBusPlatformMenu()
    : m_isEnabled(true)
    , m_isVisible(true)
    , m_revision(1)
    , m_containingMenuItem(nullptr)
{
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 108, as _ZNK12QDBusMenuBar10createMenuEv
inline QPlatformMenu *QDBusMenuBar::createMenu() const
{
    return new QDBusPlatformMenu;
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 100, as _ZNK12QDBusMenuBar10menuForTagEy
inline QPlatformMenu *QDBusMenuBar::menuForTag(quintptr tag) const
{
    QDBusPlatformMenuItem *menuItem = m_menuItems.value(tag);
    if (menuItem)
        return const_cast<QPlatformMenu *>(menuItem->menu());
    return nullptr;
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenuregistrarproxy.cpp, line 20, as _ZN27QDBusMenuRegistrarInterfaceC1ERK7QStringS2_RK15QDBusConnectionP7QObject
inline QDBusMenuRegistrarInterface::QDBusMenuRegistrarInterface(const QString &service, const QString &path, const QDBusConnection &connection, QObject *parent)
    : QDBusAbstractInterface(service, path, staticInterfaceName(), connection, parent)
{
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenuregistrarproxy.cpp, line 25, as _ZN27QDBusMenuRegistrarInterfaceD1Ev
inline QDBusMenuRegistrarInterface::~QDBusMenuRegistrarInterface()
{
}

//  from src/gui/platform/unix/dbusmenu/qdbusplatformmenu.cpp, line 206, as _ZN17QDBusPlatformMenu11emitUpdatedEv
inline void QDBusPlatformMenu::emitUpdated()
{
    if (m_containingMenuItem)
        emit updated(++m_revision, m_containingMenuItem->dbusID());
    else
        emit updated(++m_revision, 0);
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 141, as _ZN12QDBusMenuBar17unregisterMenuBarEv
inline void QDBusMenuBar::unregisterMenuBar()
{
    QDBusConnection connection = QDBusConnection::sessionBus();

    if (m_window) {
        if (QGuiApplication::platformName() == "xcb"_L1 && m_windowId) {
            QDBusMenuRegistrarInterface registrar(REGISTRAR_SERVICE, REGISTRAR_PATH, connection, this);
            QDBusPendingReply<> r = registrar.UnregisterWindow(m_windowId);
            r.waitForFinished();
            if (r.isError())
                qWarning("Failed to unregister window menu, reason: %s (\"%s\")",
                         qUtf8Printable(r.error().name()), qUtf8Printable(r.error().message()));
            m_windowId = 0;
        }

        const auto unixServices = dynamic_cast<QDesktopUnixServices *>(
            QGuiApplicationPrivate::platformIntegration()->services());
        unixServices->unregisterDBusMenuForWindow(m_window);
    }

    if (!m_objectPath.isEmpty()) {
        connection.unregisterObject(m_objectPath);
    }
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 60, as _ZN12QDBusMenuBar14updateMenuItemEP21QDBusPlatformMenuItemP13QPlatformMenu
inline void QDBusMenuBar::updateMenuItem(QDBusPlatformMenuItem *item, QPlatformMenu *menu)
{
    const QDBusPlatformMenu *ourMenu = qobject_cast<const QDBusPlatformMenu *>(menu);
    item->setText(ourMenu->text());
    item->setIcon(ourMenu->icon());
    item->setEnabled(ourMenu->isEnabled());
    item->setVisible(ourMenu->isVisible());
    item->setMenu(menu);
}

//  from src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp, line 113, as _ZN12QDBusMenuBar15registerMenuBarEv
inline void QDBusMenuBar::registerMenuBar()
{
    static uint menuBarId = 0;

    QDBusConnection connection = QDBusConnection::sessionBus();
    m_objectPath = QStringLiteral("/MenuBar/%1").arg(++menuBarId);
    if (!connection.registerObject(m_objectPath, m_menu))
        return;

    if (QGuiApplication::platformName() == "xcb"_L1) {
        m_windowId = m_window->winId();
        QDBusMenuRegistrarInterface registrar(REGISTRAR_SERVICE, REGISTRAR_PATH, connection, this);
        QDBusPendingReply<> r = registrar.RegisterWindow(m_windowId, QDBusObjectPath(m_objectPath));
        r.waitForFinished();
        if (r.isError()) {
            qWarning("Failed to register window menu, reason: %s (\"%s\")",
                     qUtf8Printable(r.error().name()), qUtf8Printable(r.error().message()));
            connection.unregisterObject(m_objectPath);
            m_windowId = 0;
            return;
        }
    }

    const auto unixServices = dynamic_cast<QDesktopUnixServices *>(
            QGuiApplicationPrivate::platformIntegration()->services());
    unixServices->registerDBusMenuForWindow(m_window, connection.baseService(), m_objectPath);
}
//  -----------------------------------------------------------------------

//  A QDBusMenuBar that Python can take functions over in. Every QDBusMenuBar
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQDBusMenuBarCall0)(const void *, QPlatformMenu *, QPlatformMenu *, int *);
typedef void (*CuteQDBusMenuBarCall1)(const void *, QPlatformMenu *, int *);
typedef void (*CuteQDBusMenuBarCall2)(const void *, QPlatformMenu *, int *);
typedef void (*CuteQDBusMenuBarCall3)(const void *, QWindow *, int *);
typedef void * (*CuteQDBusMenuBarCall4)(const void *, quintptr, int *);
typedef void * (*CuteQDBusMenuBarCall5)(const void *, int *);
typedef void * (*CuteQDBusMenuBarCall6)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDBusMenuBarCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDBusMenuBarCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusMenuBarCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusMenuBarCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusMenuBarCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusMenuBarCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusMenuBarCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDBusMenuBar : public QDBusMenuBar {
public:
  using QDBusMenuBar::QDBusMenuBar;
  void *taken[14] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QPlatformMenuBar10insertMenuEP13QPlatformMenuS1_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QPlatformMenuBar10removeMenuEP13QPlatformMenu")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QPlatformMenuBar8syncMenuEP13QPlatformMenu")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QPlatformMenuBar14handleReparentEP7QWindow")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QPlatformMenuBar10menuForTagEy")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QPlatformMenuBar10createMenuEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QPlatformMenuBar12parentWindowEv")) {
      taken[6] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QDBusMenuBar::insertMenu(QPlatformMenu *menu, QPlatformMenu
  //      *before)
  void insertMenu(QPlatformMenu *menu, QPlatformMenu *before) override {
    if (taken[0]) {
      int handled = 0;
      CuteQDBusMenuBarCall0 call = reinterpret_cast<CuteQDBusMenuBarCall0>(taken[0]);
      call(this, menu, before, &handled);
      if (handled) return;
    }
    QDBusMenuBar::insertMenu(menu, before);
  }

  //  void QDBusMenuBar::removeMenu(QPlatformMenu *menu)
  void removeMenu(QPlatformMenu *menu) override {
    if (taken[1]) {
      int handled = 0;
      CuteQDBusMenuBarCall1 call = reinterpret_cast<CuteQDBusMenuBarCall1>(taken[1]);
      call(this, menu, &handled);
      if (handled) return;
    }
    QDBusMenuBar::removeMenu(menu);
  }

  //  void QDBusMenuBar::syncMenu(QPlatformMenu *menu)
  void syncMenu(QPlatformMenu *menu) override {
    if (taken[2]) {
      int handled = 0;
      CuteQDBusMenuBarCall2 call = reinterpret_cast<CuteQDBusMenuBarCall2>(taken[2]);
      call(this, menu, &handled);
      if (handled) return;
    }
    QDBusMenuBar::syncMenu(menu);
  }

  //  void QDBusMenuBar::handleReparent(QWindow *newParentWindow)
  void handleReparent(QWindow *newParentWindow) override {
    if (taken[3]) {
      int handled = 0;
      CuteQDBusMenuBarCall3 call = reinterpret_cast<CuteQDBusMenuBarCall3>(taken[3]);
      call(this, newParentWindow, &handled);
      if (handled) return;
    }
    QDBusMenuBar::handleReparent(newParentWindow);
  }

  //  QPlatformMenu *QDBusMenuBar::menuForTag(quintptr tag) const
  QPlatformMenu *menuForTag(quintptr tag) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQDBusMenuBarCall4 call = reinterpret_cast<CuteQDBusMenuBarCall4>(taken[4]);
      void * given = call(this, tag, &handled);
      if (handled) return static_cast<QPlatformMenu *>(given);
    }
    return QDBusMenuBar::menuForTag(tag);
  }

  //  QPlatformMenu *QDBusMenuBar::createMenu() const
  QPlatformMenu *createMenu() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQDBusMenuBarCall5 call = reinterpret_cast<CuteQDBusMenuBarCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPlatformMenu *>(given);
    }
    return QDBusMenuBar::createMenu();
  }

  //  QWindow *QPlatformMenuBar::parentWindow() const
  QWindow *parentWindow() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQDBusMenuBarCall6 call = reinterpret_cast<CuteQDBusMenuBarCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QWindow *>(given);
    }
    return QPlatformMenuBar::parentWindow();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQDBusMenuBarCall7 call = reinterpret_cast<CuteQDBusMenuBarCall7>(taken[7]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQDBusMenuBarCall8 call = reinterpret_cast<CuteQDBusMenuBarCall8>(taken[8]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQDBusMenuBarCall9 call = reinterpret_cast<CuteQDBusMenuBarCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQDBusMenuBarCall10 call = reinterpret_cast<CuteQDBusMenuBarCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQDBusMenuBarCall11 call = reinterpret_cast<CuteQDBusMenuBarCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteQDBusMenuBarCall12 call = reinterpret_cast<CuteQDBusMenuBarCall12>(taken[12]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int handled = 0;
      CuteQDBusMenuBarCall13 call = reinterpret_cast<CuteQDBusMenuBarCall13>(taken[13]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QDBusMenuBar::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QDBusMenuBar::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDBusMenuBar::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QDBusMenuBar10metaObjectEv(
    const QDBusMenuBar *self) {
  return self->metaObject();
}

//  void *QDBusMenuBar::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QDBusMenuBar11qt_metacastEPKc(
    QDBusMenuBar *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDBusMenuBar::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QDBusMenuBar11qt_metacallEN11QMetaObject4CallEiPPv(
    QDBusMenuBar *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QDBusMenuBar::~QDBusMenuBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDBusMenuBarD1Ev(QDBusMenuBar *self) {
  delete self;
}

//  void QDBusMenuBar::insertMenu(QPlatformMenu *menu, QPlatformMenu *before)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDBusMenuBar10insertMenuEP13QPlatformMenuS1_(
    QDBusMenuBar *self,
    QPlatformMenu *menu,
    QPlatformMenu *before) {
  self->insertMenu(menu, before);
}

//  void QDBusMenuBar::removeMenu(QPlatformMenu *menu)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDBusMenuBar10removeMenuEP13QPlatformMenu(
    QDBusMenuBar *self,
    QPlatformMenu *menu) {
  self->removeMenu(menu);
}

//  void QDBusMenuBar::syncMenu(QPlatformMenu *menu)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDBusMenuBar8syncMenuEP13QPlatformMenu(
    QDBusMenuBar *self,
    QPlatformMenu *menu) {
  self->syncMenu(menu);
}

//  void QDBusMenuBar::handleReparent(QWindow *newParentWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDBusMenuBar14handleReparentEP7QWindow(
    QDBusMenuBar *self,
    QWindow *newParentWindow) {
  self->handleReparent(newParentWindow);
}

//  QPlatformMenu *QDBusMenuBar::menuForTag(quintptr tag) const
extern "C" Q_DECL_EXPORT
QPlatformMenu *ritual_ZNK12QDBusMenuBar10menuForTagEy(
    const QDBusMenuBar *self,
    quintptr tag) {
  return self->menuForTag(tag);
}

//  QPlatformMenu *QDBusMenuBar::createMenu() const
extern "C" Q_DECL_EXPORT
QPlatformMenu *ritual_ZNK12QDBusMenuBar10createMenuEv(
    const QDBusMenuBar *self) {
  return self->createMenu();
}

//  void QDBusMenuBar::registerMenuBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDBusMenuBar15registerMenuBarEv(QDBusMenuBar *self) {
  self->registerMenuBar();
}

//  a Python function taken by a CuteQDBusMenuBar, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDBusMenuBar(
    QDBusMenuBar *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDBusMenuBar *>(self)->take(key, call);
}

//  the method list moc wrote for QDBusMenuBar, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDBusMenuBar() {
  return &QDBusMenuBar::staticMetaObject;
}

//  void QDBusMenuBar::handleReparent(QWindow *newParentWindow)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QDBusMenuBar14handleReparentEP7QWindow(
    QDBusMenuBar *self,
    QWindow *newParentWindow) {
  self->QDBusMenuBar::handleReparent(newParentWindow);
}

//  QPlatformMenu *QDBusMenuBar::menuForTag(quintptr tag) const
extern "C" Q_DECL_EXPORT
QPlatformMenu *ritual_own_ZNK12QDBusMenuBar10menuForTagEy(
    const QDBusMenuBar *self,
    quintptr tag) {
  return self->QDBusMenuBar::menuForTag(tag);
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#include <QtCore/qstring.h>

//  reads the data member QDBusPlatformMenu * QDBusMenuBar::m_menu
extern "C" Q_DECL_EXPORT
QDBusPlatformMenu *ritual_get_12QDBusMenuBar6m_menu(QDBusMenuBar *self) {
  return self->m_menu;
}

//  writes the data member QDBusPlatformMenu * QDBusMenuBar::m_menu
extern "C" Q_DECL_EXPORT
void ritual_set_12QDBusMenuBar6m_menu(
    QDBusMenuBar *self,
    QDBusPlatformMenu *value) {
  self->m_menu = value;
}

//  reads the data member QDBusMenuAdaptor * QDBusMenuBar::m_menuAdaptor
extern "C" Q_DECL_EXPORT
QDBusMenuAdaptor *ritual_get_12QDBusMenuBar13m_menuAdaptor(
    QDBusMenuBar *self) {
  return self->m_menuAdaptor;
}

//  writes the data member QDBusMenuAdaptor * QDBusMenuBar::m_menuAdaptor
extern "C" Q_DECL_EXPORT
void ritual_set_12QDBusMenuBar13m_menuAdaptor(
    QDBusMenuBar *self,
    QDBusMenuAdaptor *value) {
  self->m_menuAdaptor = value;
}

//  reads the data member WId QDBusMenuBar::m_windowId
extern "C" Q_DECL_EXPORT
WId ritual_get_12QDBusMenuBar10m_windowId(QDBusMenuBar *self) {
  return self->m_windowId;
}

//  writes the data member WId QDBusMenuBar::m_windowId
extern "C" Q_DECL_EXPORT
void ritual_set_12QDBusMenuBar10m_windowId(QDBusMenuBar *self, WId value) {
  self->m_windowId = value;
}

//  reads the data member QString QDBusMenuBar::m_objectPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QDBusMenuBar12m_objectPath(QDBusMenuBar *self) {
  return new QString(self->m_objectPath);
}

//  writes the data member QString QDBusMenuBar::m_objectPath
extern "C" Q_DECL_EXPORT
void ritual_set_12QDBusMenuBar12m_objectPath(
    QDBusMenuBar *self,
    const QString *value) {
  self->m_objectPath = *value;
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  reads the data member QHash<quintptr, QDBusPlatformMenuItem *>
//      QDBusMenuBar::m_menuItems
extern "C" Q_DECL_EXPORT
QHash<unsigned long long, QDBusPlatformMenuItem *> *ritual_get_12QDBusMenuBar11m_menuItems(
    QDBusMenuBar *self) {
  return &self->m_menuItems;
}

//  writes the data member QHash<quintptr, QDBusPlatformMenuItem *>
//      QDBusMenuBar::m_menuItems
extern "C" Q_DECL_EXPORT
void ritual_set_12QDBusMenuBar11m_menuItems(
    QDBusMenuBar *self,
    const QHash<unsigned long long, QDBusPlatformMenuItem *> *value) {
  self->m_menuItems = *value;
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
