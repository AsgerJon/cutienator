//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdbustrayicon_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qdbustrayicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qicon.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qxdgnotificationproxy_p.h>
#include <QtGui/private/qdbustrayicon_p.h>
#ifndef QT_NO_SYSTEMTRAYICON
#include <QtCore/QString>
#include <QtCore/QDebug>
#include <QtCore/QRect>
#include <QtCore/QLoggingCategory>
#include <QtCore/QStandardPaths>
#include <QtCore/QFileInfo>
#include <QtCore/QDir>
#include <QtCore/QMetaObject>
#include <QtCore/QMetaEnum>
#include <QDBusConnectionInterface>
#include <QDBusArgument>
#include <QDBusMetaType>
#include <QDBusServiceWatcher>
#include <QtGui/qpa/qplatformmenu.h>
#include <QtGui/qpa/qplatformintegration.h>
#include <QtGui/qpa/qplatformservices.h>
#include <QtGui/private/qdbusmenuconnection_p.h>
#include <QtGui/private/qstatusnotifieritemadaptor_p.h>
#include <QtGui/private/qdbusmenuadaptor_p.h>
#include <QtGui/private/qdbusplatformmenu_p.h>
#include <QtGui/private/qxdgnotificationproxy_p.h>
#include <QtCore/private/qlockfile_p.h>
#include <QtGui/private/qguiapplication_p.h>
#endif
#include <QtGui/qtgui-config.h>
#include <QDBusMessage>
#include <QDBusInterface>
#include <QDBusServiceWatcher>
#include <QDBusConnectionInterface>
#include <QtCore/QDebug>
#include <QtCore/QCoreApplication>
#ifndef QT_NO_SYSTEMTRAYICON
#include <QtGui/private/qdbustrayicon_p.h>
#endif
#include <QtGui/private/qdbusmenuconnection_p.h>
#include <QtGui/private/qdbusmenuadaptor_p.h>
#include <QtGui/private/qdbusplatformmenu_p.h>
#include <QtGui/private/qdbusplatformmenu_p.h>
#include <QtCore/QDateTime>
#include <QtCore/QDebug>
#include <QtGui/QWindow>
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

//  from src/gui/platform/unix/dbusmenu/qdbusmenuconnection.cpp, line 25, as local:qdbusmenuconnection.cpp:StatusNotifierWatcherService
const QString StatusNotifierWatcherService = "org.kde.StatusNotifierWatcher"_L1;

//  from src/gui/platform/unix/dbusmenu/qdbusmenuconnection.cpp, line 27, as local:qdbusmenuconnection.cpp:StatusNotifierItemPath
const QString StatusNotifierItemPath = "/StatusNotifierItem"_L1;

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 42, as local:qdbustrayicon.cpp:iconTempPath
#if !defined(QT_NO_SYSTEMTRAYICON)
inline Q_LOGGING_CATEGORY(qLcTray, "qt.qpa.tray")

static QString iconTempPath()
{
    QString tempPath = QStandardPaths::writableLocation(QStandardPaths::RuntimeLocation);
    if (!tempPath.isEmpty()) {
        QString flatpakId = qEnvironmentVariable("FLATPAK_ID");
        if (!flatpakId.isEmpty() && QFileInfo::exists("/.flatpak-info"_L1))
            tempPath += "/app/"_L1 + flatpakId;
        return tempPath;
    }

    tempPath = QStandardPaths::writableLocation(QStandardPaths::GenericCacheLocation);

    if (!tempPath.isEmpty()) {
        QDir tempDir(tempPath);
        if (tempDir.exists())
            return tempPath;

        if (tempDir.mkpath(QStringLiteral("."))) {
            const QFile::Permissions permissions = QFile::ReadOwner | QFile::WriteOwner | QFile::ExeOwner;
            if (QFile(tempPath).setPermissions(permissions))
                return tempPath;
        }
    }

    return QDir::tempPath();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 71, as local:qdbustrayicon.cpp:KDEItemFormat
#if !defined(QT_NO_SYSTEMTRAYICON)
static const QString KDEItemFormat = QStringLiteral("org.kde.StatusNotifierItem-%1-%2");
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 72, as local:qdbustrayicon.cpp:KDEWatcherService
#if !defined(QT_NO_SYSTEMTRAYICON)
static const QString KDEWatcherService = QStringLiteral("org.kde.StatusNotifierWatcher");
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 73, as local:qdbustrayicon.cpp:XdgNotificationService
#if !defined(QT_NO_SYSTEMTRAYICON)
static const QString XdgNotificationService = QStringLiteral("org.freedesktop.Notifications");
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 74, as local:qdbustrayicon.cpp:XdgNotificationPath
#if !defined(QT_NO_SYSTEMTRAYICON)
static const QString XdgNotificationPath = QStringLiteral("/org/freedesktop/Notifications");
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 75, as local:qdbustrayicon.cpp:DefaultAction
#if !defined(QT_NO_SYSTEMTRAYICON)
static const QString DefaultAction = QStringLiteral("default");
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 78, as local:qdbustrayicon.cpp:tempFileTemplate
#if !defined(QT_NO_SYSTEMTRAYICON)
static inline QString tempFileTemplate()
{
    static const QString TempFileTemplate = iconTempPath() + "/qt-trayicon-XXXXXX.png"_L1;
    return TempFileTemplate;
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qxdgnotificationproxy.cpp, line 9, as _ZN25QXdgNotificationInterfaceC1ERK7QStringS2_RK15QDBusConnectionP7QObject
inline QXdgNotificationInterface::QXdgNotificationInterface(const QString &service, const QString &path, const QDBusConnection &connection, QObject *parent)
    : QDBusAbstractInterface(service, path, staticInterfaceName(), connection, parent)
{
}

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 144, as _ZN13QDBusTrayIcon4initEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QDBusTrayIcon::init()
{
    qCDebug(qLcTray) << "registering" << m_instanceId;
    m_registered = dBusConnection()->registerTrayIcon(this);
    QObject::connect(dBusConnection()->dbusWatcher(), &QDBusServiceWatcher::serviceRegistered,
                     this, &QDBusTrayIcon::watcherServiceRegistered);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 152, as _ZN13QDBusTrayIcon7cleanupEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QDBusTrayIcon::cleanup()
{
    qCDebug(qLcTray) << "unregistering" << m_instanceId;
    if (m_registered)
        dBusConnection()->unregisterTrayIcon(this);
    delete m_dbusConnection;
    m_dbusConnection = nullptr;
    delete m_notifier;
    m_notifier = nullptr;
    m_registered = false;
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 245, as _ZN13QDBusTrayIcon10updateIconERK5QIcon
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QDBusTrayIcon::updateIcon(const QIcon &icon)
{
    m_iconName = icon.name();
    m_icon = icon;
    if (m_iconName.isEmpty()) {
        if (m_tempIcon)
            delete m_tempIcon;
        m_tempIcon = tempIcon(icon);
        if (m_tempIcon)
            m_iconName = m_tempIcon->fileName();
    }
    qCDebug(qLcTray) << m_iconName << icon.availableSizes();
    emit iconChanged();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 260, as _ZN13QDBusTrayIcon13updateToolTipERK7QString
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QDBusTrayIcon::updateToolTip(const QString &tooltip)
{
    qCDebug(qLcTray) << tooltip;
    m_tooltip = tooltip;
    emit tooltipChanged();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 272, as _ZN13QDBusTrayIcon10updateMenuEP13QPlatformMenu
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QDBusTrayIcon::updateMenu(QPlatformMenu * menu)
{
    qCDebug(qLcTray) << menu;
    QDBusPlatformMenu *newMenu = qobject_cast<QDBusPlatformMenu *>(menu);
    if (m_menu != newMenu) {
        if (m_menu) {
            dBusConnection()->unregisterTrayIconMenu(this);
            delete m_menuAdaptor;
        }
        m_menu = newMenu;
        m_menuAdaptor = new QDBusMenuAdaptor(m_menu);
        // TODO connect(m_menu, , m_menuAdaptor, SIGNAL(ItemActivationRequested(int,uint)));
        connect(m_menu, SIGNAL(propertiesUpdated(QDBusMenuItemList,QDBusMenuItemKeysList)),
                m_menuAdaptor, SIGNAL(ItemsPropertiesUpdated(QDBusMenuItemList,QDBusMenuItemKeysList)));
        connect(m_menu, SIGNAL(updated(uint,int)),
                m_menuAdaptor, SIGNAL(LayoutUpdated(uint,int)));
        dBusConnection()->registerTrayIconMenu(this);
        emit menuChanged();
    }
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 267, as _ZNK13QDBusTrayIcon10createMenuEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QPlatformMenu *QDBusTrayIcon::createMenu() const
{
    return new QDBusPlatformMenu();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 370, as _ZNK13QDBusTrayIcon21isSystemTrayAvailableEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline bool QDBusTrayIcon::isSystemTrayAvailable() const
{
    QDBusMenuConnection * conn = const_cast<QDBusTrayIcon *>(this)->dBusConnection();

    // If the KDE watcher service is registered, we must be on a desktop
    // where a StatusNotifier-conforming system tray exists.
    qCDebug(qLcTray) << conn->isWatcherRegistered();
    return conn->isWatcherRegistered();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbusmenu/qdbusmenuconnection.cpp, line 104, as _ZN19QDBusMenuConnection18unregisterTrayIconEP13QDBusTrayIcon
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QDBusMenuConnection::unregisterTrayIcon(QDBusTrayIcon *item)
{
    unregisterTrayIconMenu(item);
    connection().unregisterObject(StatusNotifierItemPath);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbusmenu/qdbusplatformmenu.cpp, line 130, as _ZN17QDBusPlatformMenuC1Ev
inline QDBusPlatformMenu::QDBusPlatformMenu()
    : m_isEnabled(true)
    , m_isVisible(true)
    , m_revision(1)
    , m_containingMenuItem(nullptr)
{
}

//  from src/gui/platform/unix/dbustray/qdbustrayicon.cpp, line 192, as _ZN13QDBusTrayIcon8tempIconERK5QIcon
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QTemporaryFile *QDBusTrayIcon::tempIcon(const QIcon &icon)
{
    // Hack for indicator-application, which doesn't handle icons sent across D-Bus:
    // save the icon to a temp file and set the icon name to that filename.
    static bool necessity_checked = false;
    static bool necessary = false;
    if (!necessity_checked) {
        QDBusConnection session = QDBusConnection::sessionBus();
        uint pid = session.interface()->servicePid(KDEWatcherService).value();
        QString processName = QLockFilePrivate::processNameByPid(pid);
        necessary = processName.endsWith("indicator-application-service"_L1);
        if (!necessary) {
            necessary = session.interface()->isServiceRegistered(
                QStringLiteral("com.canonical.indicator.application"));
        }
        if (!necessary) {
            necessary = session.interface()->isServiceRegistered(
                QStringLiteral("org.ayatana.indicator.application"));
        }
        if (!necessary && QGuiApplication::desktopSettingsAware()) {
            // Accessing to process name might be not allowed if the application
            // is confined, thus we can just rely on the current desktop in use
            const QPlatformServices *services = QGuiApplicationPrivate::platformIntegration()->services();
            if (services)
                necessary = services->desktopEnvironment().split(':').contains("UNITY");
        }
        necessity_checked = true;
    }
    if (!necessary)
        return nullptr;
    QTemporaryFile *ret = new QTemporaryFile(tempFileTemplate(), this);
    if (!ret->open()) {
        delete ret;
        return nullptr;
    }
    const qreal dpr = qGuiApp->devicePixelRatio();
    icon.pixmap(QSize(22, 22), dpr).save(ret);
    ret->close();
    return ret;
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
//  -----------------------------------------------------------------------

//  A QDBusTrayIcon that Python can take functions over in. Every QDBusTrayIcon
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
typedef void (*CuteQDBusTrayIconCall0)(const void *, int *);
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
typedef void (*CuteQDBusTrayIconCall1)(const void *, int *);
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
typedef void (*CuteQDBusTrayIconCall2)(const void *, const QIcon *, int *);
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
typedef void (*CuteQDBusTrayIconCall3)(const void *, const QString *, int *);
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
typedef void (*CuteQDBusTrayIconCall4)(const void *, QPlatformMenu *, int *);
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
typedef void * (*CuteQDBusTrayIconCall5)(const void *, int *);
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
typedef void (*CuteQDBusTrayIconCall6)(const void *, const QString *, const QString *, const QIcon *, int, int, int *);
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
typedef bool (*CuteQDBusTrayIconCall7)(const void *, int *);
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
typedef bool (*CuteQDBusTrayIconCall8)(const void *, int *);
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
typedef const QRect * (*CuteQDBusTrayIconCall9)(const void *, int *);
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDBusTrayIconCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDBusTrayIconCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusTrayIconCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusTrayIconCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusTrayIconCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusTrayIconCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusTrayIconCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDBusTrayIcon : public QDBusTrayIcon {
public:
  using QDBusTrayIcon::QDBusTrayIcon;
  void *taken[17] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
    if (!std::strcmp(key, "_ZN23QPlatformSystemTrayIcon4initEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
    if (!std::strcmp(key, "_ZN23QPlatformSystemTrayIcon7cleanupEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
    if (!std::strcmp(key, "_ZN23QPlatformSystemTrayIcon10updateIconERK5QIcon")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
    if (!std::strcmp(key, "_ZN23QPlatformSystemTrayIcon13updateToolTipERK7QString")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
    if (!std::strcmp(key, "_ZN23QPlatformSystemTrayIcon10updateMenuEP13QPlatformMenu")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
    if (!std::strcmp(key, "_ZNK23QPlatformSystemTrayIcon10createMenuEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
    if (!std::strcmp(key, "_ZN23QPlatformSystemTrayIcon11showMessageERK7QStringS2_RK5QIconNS_11MessageIconEi")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
    if (!std::strcmp(key, "_ZNK23QPlatformSystemTrayIcon21isSystemTrayAvailableEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
    if (!std::strcmp(key, "_ZNK23QPlatformSystemTrayIcon16supportsMessagesEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
    if (!std::strcmp(key, "_ZNK23QPlatformSystemTrayIcon8geometryEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
  //  void QDBusTrayIcon::init()
  void init() override {
    if (taken[0]) {
      int handled = 0;
      CuteQDBusTrayIconCall0 call = reinterpret_cast<CuteQDBusTrayIconCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QDBusTrayIcon::init();
  }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
  //  void QDBusTrayIcon::cleanup()
  void cleanup() override {
    if (taken[1]) {
      int handled = 0;
      CuteQDBusTrayIconCall1 call = reinterpret_cast<CuteQDBusTrayIconCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QDBusTrayIcon::cleanup();
  }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
  //  void QDBusTrayIcon::updateIcon(const QIcon &icon)
  void updateIcon(const QIcon &icon) override {
    if (taken[2]) {
      int handled = 0;
      CuteQDBusTrayIconCall2 call = reinterpret_cast<CuteQDBusTrayIconCall2>(taken[2]);
      call(this, &icon, &handled);
      if (handled) return;
    }
    QDBusTrayIcon::updateIcon(icon);
  }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
  //  void QDBusTrayIcon::updateToolTip(const QString &tooltip)
  void updateToolTip(const QString &tooltip) override {
    if (taken[3]) {
      int handled = 0;
      CuteQDBusTrayIconCall3 call = reinterpret_cast<CuteQDBusTrayIconCall3>(taken[3]);
      call(this, &tooltip, &handled);
      if (handled) return;
    }
    QDBusTrayIcon::updateToolTip(tooltip);
  }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
  //  void QDBusTrayIcon::updateMenu(QPlatformMenu *menu)
  void updateMenu(QPlatformMenu *menu) override {
    if (taken[4]) {
      int handled = 0;
      CuteQDBusTrayIconCall4 call = reinterpret_cast<CuteQDBusTrayIconCall4>(taken[4]);
      call(this, menu, &handled);
      if (handled) return;
    }
    QDBusTrayIcon::updateMenu(menu);
  }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
  //  QPlatformMenu *QDBusTrayIcon::createMenu() const
  QPlatformMenu *createMenu() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQDBusTrayIconCall5 call = reinterpret_cast<CuteQDBusTrayIconCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPlatformMenu *>(given);
    }
    return QDBusTrayIcon::createMenu();
  }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
  //  void QDBusTrayIcon::showMessage(const QString &title, const QString
  //      &msg, const QIcon &icon, MessageIcon iconType, int msecs)
  void showMessage(
      const QString &title,
      const QString &msg,
      const QIcon &icon,
      QPlatformSystemTrayIcon::MessageIcon iconType,
      int msecs) override {
    if (taken[6]) {
      int handled = 0;
      CuteQDBusTrayIconCall6 call = reinterpret_cast<CuteQDBusTrayIconCall6>(taken[6]);
      call(this, &title, &msg, &icon, static_cast<int>(iconType), msecs, &handled);
      if (handled) return;
    }
    QDBusTrayIcon::showMessage(title, msg, icon, iconType, msecs);
  }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
  //  bool QDBusTrayIcon::isSystemTrayAvailable() const
  bool isSystemTrayAvailable() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQDBusTrayIconCall7 call = reinterpret_cast<CuteQDBusTrayIconCall7>(taken[7]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QDBusTrayIcon::isSystemTrayAvailable();
  }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
  //  bool QDBusTrayIcon::supportsMessages() const
  bool supportsMessages() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQDBusTrayIconCall8 call = reinterpret_cast<CuteQDBusTrayIconCall8>(taken[8]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QDBusTrayIcon::supportsMessages();
  }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
#if QT_CONFIG(systemtrayicon)
  //  QRect QDBusTrayIcon::geometry() const
  QRect geometry() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQDBusTrayIconCall9 call = reinterpret_cast<CuteQDBusTrayIconCall9>(taken[9]);
      const QRect * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QDBusTrayIcon::geometry();
  }
#endif  // QT_CONFIG(systemtrayicon)
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQDBusTrayIconCall10 call = reinterpret_cast<CuteQDBusTrayIconCall10>(taken[10]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQDBusTrayIconCall11 call = reinterpret_cast<CuteQDBusTrayIconCall11>(taken[11]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQDBusTrayIconCall12 call = reinterpret_cast<CuteQDBusTrayIconCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQDBusTrayIconCall13 call = reinterpret_cast<CuteQDBusTrayIconCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[14]) {
      int handled = 0;
      CuteQDBusTrayIconCall14 call = reinterpret_cast<CuteQDBusTrayIconCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int handled = 0;
      CuteQDBusTrayIconCall15 call = reinterpret_cast<CuteQDBusTrayIconCall15>(taken[15]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int handled = 0;
      CuteQDBusTrayIconCall16 call = reinterpret_cast<CuteQDBusTrayIconCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QDBusTrayIcon::metaObject();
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
    return QDBusTrayIcon::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDBusTrayIcon::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QDBusTrayIcon10metaObjectEv(
    const QDBusTrayIcon *self) {
  return self->metaObject();
}

//  void *QDBusTrayIcon::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QDBusTrayIcon11qt_metacastEPKc(
    QDBusTrayIcon *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDBusTrayIcon::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QDBusTrayIcon11qt_metacallEN11QMetaObject4CallEiPPv(
    QDBusTrayIcon *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QDBusTrayIcon::~QDBusTrayIcon()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIconD1Ev(QDBusTrayIcon *self) {
  delete self;
}

//  void QDBusTrayIcon::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon4initEv(QDBusTrayIcon *self) {
  self->init();
}

//  void QDBusTrayIcon::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon7cleanupEv(QDBusTrayIcon *self) {
  self->cleanup();
}

//  void QDBusTrayIcon::updateIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon10updateIconERK5QIcon(
    QDBusTrayIcon *self,
    const QIcon *icon) {
  self->updateIcon(*icon);
}

//  void QDBusTrayIcon::updateToolTip(const QString &tooltip)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon13updateToolTipERK7QString(
    QDBusTrayIcon *self,
    const QString *tooltip) {
  self->updateToolTip(*tooltip);
}

//  void QDBusTrayIcon::updateMenu(QPlatformMenu *menu)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon10updateMenuEP13QPlatformMenu(
    QDBusTrayIcon *self,
    QPlatformMenu *menu) {
  self->updateMenu(menu);
}

//  QPlatformMenu *QDBusTrayIcon::createMenu() const
extern "C" Q_DECL_EXPORT
QPlatformMenu *ritual_ZNK13QDBusTrayIcon10createMenuEv(
    const QDBusTrayIcon *self) {
  return self->createMenu();
}

//  void QDBusTrayIcon::showMessage(const QString &title, const QString &msg,
//      const QIcon &icon, MessageIcon iconType, int msecs)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon11showMessageERK7QStringS2_RK5QIconN23QPlatformSystemTrayIcon11MessageIconEi(
    QDBusTrayIcon *self,
    const QString *title,
    const QString *msg,
    const QIcon *icon,
    QPlatformSystemTrayIcon::MessageIcon iconType,
    int msecs) {
  self->showMessage(*title, *msg, *icon, iconType, msecs);
}

//  bool QDBusTrayIcon::isSystemTrayAvailable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QDBusTrayIcon21isSystemTrayAvailableEv(
    const QDBusTrayIcon *self) {
  return self->isSystemTrayAvailable();
}

//  bool QDBusTrayIcon::supportsMessages() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QDBusTrayIcon16supportsMessagesEv(
    const QDBusTrayIcon *self) {
  return self->supportsMessages();
}

//  QRect QDBusTrayIcon::geometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK13QDBusTrayIcon8geometryEv(const QDBusTrayIcon *self) {
  return new QRect(self->geometry());
}

//  QString QDBusTrayIcon::category() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDBusTrayIcon8categoryEv(const QDBusTrayIcon *self) {
  return new QString(self->category());
}

//  QString QDBusTrayIcon::status() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDBusTrayIcon6statusEv(const QDBusTrayIcon *self) {
  return new QString(self->status());
}

//  QString QDBusTrayIcon::tooltip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDBusTrayIcon7tooltipEv(const QDBusTrayIcon *self) {
  return new QString(self->tooltip());
}

//  QString QDBusTrayIcon::iconName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDBusTrayIcon8iconNameEv(const QDBusTrayIcon *self) {
  return new QString(self->iconName());
}

//  const QIcon &QDBusTrayIcon::icon() const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK13QDBusTrayIcon4iconEv(const QDBusTrayIcon *self) {
  return new QIcon(self->icon());
}

//  bool QDBusTrayIcon::isRequestingAttention() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QDBusTrayIcon21isRequestingAttentionEv(
    const QDBusTrayIcon *self) {
  return self->isRequestingAttention();
}

//  QString QDBusTrayIcon::attentionTitle() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDBusTrayIcon14attentionTitleEv(
    const QDBusTrayIcon *self) {
  return new QString(self->attentionTitle());
}

//  QString QDBusTrayIcon::attentionMessage() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDBusTrayIcon16attentionMessageEv(
    const QDBusTrayIcon *self) {
  return new QString(self->attentionMessage());
}

//  QString QDBusTrayIcon::attentionIconName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDBusTrayIcon17attentionIconNameEv(
    const QDBusTrayIcon *self) {
  return new QString(self->attentionIconName());
}

//  const QIcon &QDBusTrayIcon::attentionIcon() const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK13QDBusTrayIcon13attentionIconEv(
    const QDBusTrayIcon *self) {
  return new QIcon(self->attentionIcon());
}

//  QString QDBusTrayIcon::instanceId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDBusTrayIcon10instanceIdEv(const QDBusTrayIcon *self) {
  return new QString(self->instanceId());
}

//  QDBusPlatformMenu *QDBusTrayIcon::menu()
extern "C" Q_DECL_EXPORT
QDBusPlatformMenu *ritual_ZN13QDBusTrayIcon4menuEv(QDBusTrayIcon *self) {
  return self->menu();
}

//  void QDBusTrayIcon::categoryChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon15categoryChangedEv(QDBusTrayIcon *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDBusTrayIcon")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "categoryChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "categoryChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QDBusTrayIcon::statusChanged(QString arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon13statusChangedE7QString(
    QDBusTrayIcon *self,
    const QString *arg) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDBusTrayIcon")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "statusChanged(QString)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "statusChanged(QString)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(arg)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QDBusTrayIcon::tooltipChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon14tooltipChangedEv(QDBusTrayIcon *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDBusTrayIcon")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "tooltipChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "tooltipChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QDBusTrayIcon::iconChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon11iconChangedEv(QDBusTrayIcon *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDBusTrayIcon")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "iconChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "iconChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QDBusTrayIcon::attention()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon9attentionEv(QDBusTrayIcon *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDBusTrayIcon")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "attention()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "attention()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QDBusTrayIcon::menuChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon11menuChangedEv(QDBusTrayIcon *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDBusTrayIcon")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "menuChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "menuChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QDBusTrayIcon::attentionTimerExpired()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon21attentionTimerExpiredEv(QDBusTrayIcon *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDBusTrayIcon")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "attentionTimerExpired()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "attentionTimerExpired()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QDBusTrayIcon::actionInvoked(uint id, const QString &action)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon13actionInvokedEjRK7QString(
    QDBusTrayIcon *self,
    uint id,
    const QString *action) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDBusTrayIcon")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "actionInvoked(uint,const QString &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "actionInvoked(uint,const QString &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&id)),
      const_cast<void *>(static_cast<const void *>(action)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QDBusTrayIcon::notificationClosed(uint id, uint reason)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon18notificationClosedEjj(
    QDBusTrayIcon *self,
    uint id,
    uint reason) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDBusTrayIcon")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "notificationClosed(uint,uint)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "notificationClosed(uint,uint)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&id)),
      const_cast<void *>(static_cast<const void *>(&reason)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QDBusTrayIcon::watcherServiceRegistered(const QString &serviceName)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDBusTrayIcon24watcherServiceRegisteredERK7QString(
    QDBusTrayIcon *self,
    const QString *serviceName) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QDBusTrayIcon")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "watcherServiceRegistered(const QString &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "watcherServiceRegistered(const QString &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(serviceName)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QTemporaryFile *QDBusTrayIcon::tempIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
QTemporaryFile *ritual_ZN13QDBusTrayIcon8tempIconERK5QIcon(
    QDBusTrayIcon *self,
    const QIcon *icon) {
  return self->tempIcon(*icon);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  a Python function taken by a CuteQDBusTrayIcon, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDBusTrayIcon(
    QDBusTrayIcon *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDBusTrayIcon *>(self)->take(key, call);
}

//  the method list moc wrote for QDBusTrayIcon, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDBusTrayIcon() {
  return &QDBusTrayIcon::staticMetaObject;
}

//  bool QDBusTrayIcon::supportsMessages() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13QDBusTrayIcon16supportsMessagesEv(
    const QDBusTrayIcon *self) {
  return self->QDBusTrayIcon::supportsMessages();
}

//  QRect QDBusTrayIcon::geometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK13QDBusTrayIcon8geometryEv(const QDBusTrayIcon *self) {
  return new QRect(self->QDBusTrayIcon::geometry());
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)

//  reads the data member QDBusMenuConnection *
//      QDBusTrayIcon::m_dbusConnection
extern "C" Q_DECL_EXPORT
QDBusMenuConnection *ritual_get_13QDBusTrayIcon16m_dbusConnection(
    QDBusTrayIcon *self) {
  return self->m_dbusConnection;
}

//  writes the data member QDBusMenuConnection *
//      QDBusTrayIcon::m_dbusConnection
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon16m_dbusConnection(
    QDBusTrayIcon *self,
    QDBusMenuConnection *value) {
  self->m_dbusConnection = value;
}

//  reads the data member QStatusNotifierItemAdaptor *
//      QDBusTrayIcon::m_adaptor
extern "C" Q_DECL_EXPORT
QStatusNotifierItemAdaptor *ritual_get_13QDBusTrayIcon9m_adaptor(
    QDBusTrayIcon *self) {
  return self->m_adaptor;
}

//  writes the data member QStatusNotifierItemAdaptor *
//      QDBusTrayIcon::m_adaptor
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon9m_adaptor(
    QDBusTrayIcon *self,
    QStatusNotifierItemAdaptor *value) {
  self->m_adaptor = value;
}

//  reads the data member QDBusMenuAdaptor * QDBusTrayIcon::m_menuAdaptor
extern "C" Q_DECL_EXPORT
QDBusMenuAdaptor *ritual_get_13QDBusTrayIcon13m_menuAdaptor(
    QDBusTrayIcon *self) {
  return self->m_menuAdaptor;
}

//  writes the data member QDBusMenuAdaptor * QDBusTrayIcon::m_menuAdaptor
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon13m_menuAdaptor(
    QDBusTrayIcon *self,
    QDBusMenuAdaptor *value) {
  self->m_menuAdaptor = value;
}

//  reads the data member QDBusPlatformMenu * QDBusTrayIcon::m_menu
extern "C" Q_DECL_EXPORT
QDBusPlatformMenu *ritual_get_13QDBusTrayIcon6m_menu(QDBusTrayIcon *self) {
  return self->m_menu;
}

//  writes the data member QDBusPlatformMenu * QDBusTrayIcon::m_menu
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon6m_menu(
    QDBusTrayIcon *self,
    QDBusPlatformMenu *value) {
  self->m_menu = value;
}

//  reads the data member QXdgNotificationInterface *
//      QDBusTrayIcon::m_notifier
extern "C" Q_DECL_EXPORT
QXdgNotificationInterface *ritual_get_13QDBusTrayIcon10m_notifier(
    QDBusTrayIcon *self) {
  return self->m_notifier;
}

//  writes the data member QXdgNotificationInterface *
//      QDBusTrayIcon::m_notifier
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon10m_notifier(
    QDBusTrayIcon *self,
    QXdgNotificationInterface *value) {
  self->m_notifier = value;
}

//  reads the data member QString QDBusTrayIcon::m_instanceId
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QDBusTrayIcon12m_instanceId(QDBusTrayIcon *self) {
  return new QString(self->m_instanceId);
}

//  writes the data member QString QDBusTrayIcon::m_instanceId
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon12m_instanceId(
    QDBusTrayIcon *self,
    const QString *value) {
  self->m_instanceId = *value;
}

//  reads the data member QString QDBusTrayIcon::m_category
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QDBusTrayIcon10m_category(QDBusTrayIcon *self) {
  return new QString(self->m_category);
}

//  writes the data member QString QDBusTrayIcon::m_category
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon10m_category(
    QDBusTrayIcon *self,
    const QString *value) {
  self->m_category = *value;
}

//  reads the data member QString QDBusTrayIcon::m_defaultStatus
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QDBusTrayIcon15m_defaultStatus(QDBusTrayIcon *self) {
  return new QString(self->m_defaultStatus);
}

//  writes the data member QString QDBusTrayIcon::m_defaultStatus
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon15m_defaultStatus(
    QDBusTrayIcon *self,
    const QString *value) {
  self->m_defaultStatus = *value;
}

//  reads the data member QString QDBusTrayIcon::m_status
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QDBusTrayIcon8m_status(QDBusTrayIcon *self) {
  return new QString(self->m_status);
}

//  writes the data member QString QDBusTrayIcon::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon8m_status(
    QDBusTrayIcon *self,
    const QString *value) {
  self->m_status = *value;
}

//  reads the data member QString QDBusTrayIcon::m_tooltip
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QDBusTrayIcon9m_tooltip(QDBusTrayIcon *self) {
  return new QString(self->m_tooltip);
}

//  writes the data member QString QDBusTrayIcon::m_tooltip
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon9m_tooltip(
    QDBusTrayIcon *self,
    const QString *value) {
  self->m_tooltip = *value;
}

//  reads the data member QString QDBusTrayIcon::m_messageTitle
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QDBusTrayIcon14m_messageTitle(QDBusTrayIcon *self) {
  return new QString(self->m_messageTitle);
}

//  writes the data member QString QDBusTrayIcon::m_messageTitle
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon14m_messageTitle(
    QDBusTrayIcon *self,
    const QString *value) {
  self->m_messageTitle = *value;
}

//  reads the data member QString QDBusTrayIcon::m_message
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QDBusTrayIcon9m_message(QDBusTrayIcon *self) {
  return new QString(self->m_message);
}

//  writes the data member QString QDBusTrayIcon::m_message
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon9m_message(
    QDBusTrayIcon *self,
    const QString *value) {
  self->m_message = *value;
}

//  reads the data member QIcon QDBusTrayIcon::m_icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_13QDBusTrayIcon6m_icon(QDBusTrayIcon *self) {
  return &self->m_icon;
}

//  writes the data member QIcon QDBusTrayIcon::m_icon
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon6m_icon(
    QDBusTrayIcon *self,
    const QIcon *value) {
  self->m_icon = *value;
}

//  reads the data member QTemporaryFile * QDBusTrayIcon::m_tempIcon
extern "C" Q_DECL_EXPORT
QTemporaryFile *ritual_get_13QDBusTrayIcon10m_tempIcon(QDBusTrayIcon *self) {
  return self->m_tempIcon;
}

//  writes the data member QTemporaryFile * QDBusTrayIcon::m_tempIcon
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon10m_tempIcon(
    QDBusTrayIcon *self,
    QTemporaryFile *value) {
  self->m_tempIcon = value;
}

//  reads the data member QString QDBusTrayIcon::m_iconName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QDBusTrayIcon10m_iconName(QDBusTrayIcon *self) {
  return new QString(self->m_iconName);
}

//  writes the data member QString QDBusTrayIcon::m_iconName
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon10m_iconName(
    QDBusTrayIcon *self,
    const QString *value) {
  self->m_iconName = *value;
}

//  reads the data member QIcon QDBusTrayIcon::m_attentionIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_13QDBusTrayIcon15m_attentionIcon(QDBusTrayIcon *self) {
  return &self->m_attentionIcon;
}

//  writes the data member QIcon QDBusTrayIcon::m_attentionIcon
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon15m_attentionIcon(
    QDBusTrayIcon *self,
    const QIcon *value) {
  self->m_attentionIcon = *value;
}

//  reads the data member QTemporaryFile * QDBusTrayIcon::m_tempAttentionIcon
extern "C" Q_DECL_EXPORT
QTemporaryFile *ritual_get_13QDBusTrayIcon19m_tempAttentionIcon(
    QDBusTrayIcon *self) {
  return self->m_tempAttentionIcon;
}

//  writes the data member QTemporaryFile *
//      QDBusTrayIcon::m_tempAttentionIcon
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon19m_tempAttentionIcon(
    QDBusTrayIcon *self,
    QTemporaryFile *value) {
  self->m_tempAttentionIcon = value;
}

//  reads the data member QString QDBusTrayIcon::m_attentionIconName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QDBusTrayIcon19m_attentionIconName(
    QDBusTrayIcon *self) {
  return new QString(self->m_attentionIconName);
}

//  writes the data member QString QDBusTrayIcon::m_attentionIconName
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon19m_attentionIconName(
    QDBusTrayIcon *self,
    const QString *value) {
  self->m_attentionIconName = *value;
}

//  reads the data member bool QDBusTrayIcon::m_registered
extern "C" Q_DECL_EXPORT
bool ritual_get_13QDBusTrayIcon12m_registered(QDBusTrayIcon *self) {
  return self->m_registered;
}

//  writes the data member bool QDBusTrayIcon::m_registered
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon12m_registered(
    QDBusTrayIcon *self,
    bool value) {
  self->m_registered = value;
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)

//  reads the data member QSet<uint> QDBusTrayIcon::m_ownMessageIDs
extern "C" Q_DECL_EXPORT
QSet<unsigned int> *ritual_get_13QDBusTrayIcon15m_ownMessageIDs(
    QDBusTrayIcon *self) {
  return &self->m_ownMessageIDs;
}

//  writes the data member QSet<uint> QDBusTrayIcon::m_ownMessageIDs
extern "C" Q_DECL_EXPORT
void ritual_set_13QDBusTrayIcon15m_ownMessageIDs(
    QDBusTrayIcon *self,
    const QSet<unsigned int> *value) {
  self->m_ownMessageIDs = *value;
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
