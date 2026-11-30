//  Written by hand on 2026-11-30 from Qt's src/widgets/widgets/qmenu_mac.mm,
//  Qt 6.12.0, for macOS only. Objective-C++: the code of Qt's
//  QMenuPrivate::moveWidgetToPlatformItem, which the code taken from
//  qmenu.cpp into q_menu_private.cpp calls on macOS (as
//  _q_platformMenuAboutToShow), and which Qt's library for macOS exports
//  under no name. It is the one definition in the target file. No
//  rituals: those of the class are in q_menu_private.cpp. Kept as it is
//  when the generator runs again.
#include <QtCore/qglobal.h>
#if defined(Q_OS_MACOS)
#import <Foundation/Foundation.h>
#import <AppKit/AppKit.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/qmenu.h>
#include <QtWidgets/private/qmenu_p.h>
#include <QtCore/QDebug>
#include <QtGui/QGuiApplication>
#include <QtGui/QWindow>
#include <QtGui/qpa/qplatformnativeinterface.h>
#include <QtGui/qpa/qplatformmenu_p.h>

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only

using namespace QNativeInterface::Private;

QT_BEGIN_NAMESPACE

#if QT_CONFIG(menu)
//  from src/widgets/widgets/qmenu_mac.mm, line 63, taken by hand
void QMenuPrivate::moveWidgetToPlatformItem(QWidget *widget, QPlatformMenuItem* item)
{
    // Hide the widget before we mess with it
    widget->hide();

    // Move out of QMenu, since this widget will live in the native menu item
    widget->setParent(nullptr);

    // Make sure the widget doesn't prevent quitting the application,
    // just because it's a parent-less (top level) window.
    widget->setAttribute(Qt::WA_QuitOnClose, false);

    // And that it blends nicely with the native menu background
    widget->setAttribute(Qt::WA_TranslucentBackground);

    // Trigger creation of the backing QWindow, the platform window, and its
    // underlying NSView and NSWindow. At this point the widget is still hidden,
    // so the corresponding NSWindow that is created is not shown.
    widget->setAttribute(Qt::WA_NativeWindow);
    QWindow *widgetWindow = widget->windowHandle();
    widgetWindow->create();

    // Inform the window that it's actually a sub-window. This
    // ensures that we dispose of the NSWindow when the widget is
    // finally shown. We need to do this on a QWindow level, as
    // QWidget will ignore the flag if there is no parentWidget().
    // And we need to do it after creating the platform window, as
    // QWidget will overwrite the window flags during creation.
    widgetWindow->setFlag(Qt::SubWindow);

    // Finally, we can associate the underlying NSView with the menu item,
    // and show it. This will dispose of the created NSWindow, due to
    // the Qt::SubWindow flag above. The widget will not actually be
    // visible until it's re-parented into the NSMenu hierarchy.
    item->setNativeContents(WId(widgetWindow->winId()));
    widget->show();
}
#endif  // QT_CONFIG(menu)

QT_END_NAMESPACE
//  -----------------------------------------------------------------------

#endif  // defined(Q_OS_MACOS)
