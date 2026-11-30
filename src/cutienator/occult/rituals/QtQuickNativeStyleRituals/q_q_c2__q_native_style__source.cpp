//  Written by hand on 2026-11-30 from Qt's
//  qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qnativestyle.cpp,
//  Qt 6.12.0, for macOS only, where Qt's library exports nothing of it:
//  QQC2::style(), which the code of qquickstyleitem.cpp calls. Its
//  style is held by a static object; this copy holds a second one,
//  a QMacStyle of the target file, not the one Qt's own items use.
//  Code only, no rituals. Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Taken by hand on 2026-11-30: the whole of ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qnativestyle.cpp,
//  as Qt wrote it, its includes of its own folder made the part's
//  private ones and moc's code (Qt 6.12.0) put where it includes it.
//  Nothing is made inline: this is the one definition of each function
//  in the target file, which the other ritual files of the part call.
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qnativestyle_p.h>

#include <QtGui/qguiapplication.h>
#include <QtGui/qstylehints.h>

#include <QtCore/qapplicationstatic.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qthread.h>

#if defined(Q_OS_MACOS)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickmacstyle_mac_p.h>
#elif defined(Q_OS_WINDOWS)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickwindowsxpstyle_p.h>
#endif

#include <memory>

QT_BEGIN_NAMESPACE

Q_STATIC_LOGGING_CATEGORY(lcNativeStylePlugin, "qt.quick.plugins.nativestyle");

namespace QQC2 {

namespace {

// When we delete QStyle, it will free up its own internal resources. Especially
// on macOS, this means releasing a lot of NSViews and NSCells from the QMacStyle
// destructor. If we did this from ~QtQuickControls2NativeStylePlugin, it would
// happen when the plugin was unloaded from a Q_DESTRUCTOR_FUNCTION in QLibrary,
// which is very late in the tear-down process, and after qGuiApp has been set to
// nullptr, NSApplication has stopped running, and perhaps also other static platform
// variables (e.g in AppKit?) have been deleted. And to our best guess, this is also why
// we see a crash in AppKit from the destructor in QMacStyle. So for this reason, we
// delete QStyle from a post routine rather than from the destructor.
//
// Furthermore we need to ensure to recreate the QQuickFocusFrame when re-creating the qApplication

struct StyleSingleton
{
    StyleSingleton();
    ~StyleSingleton();
    QStyle *style() { return m_style.get(); }

private:
    std::unique_ptr<QStyle> m_style;
};

Q_APPLICATION_STATIC(StyleSingleton, styleSingleton);

StyleSingleton::StyleSingleton()
{
    qCDebug(lcNativeStylePlugin) << "Creating native style";

    // Enable commonstyle as a reference style while
    // the native styles are under development.
    if (qEnvironmentVariable("QQC2_COMMONSTYLE") == u"true")
        m_style = std::make_unique<QCommonStyle>();
    else if (const QString envStyle = qEnvironmentVariable("QQC2_STYLE"); !envStyle.isNull()) {
        if (envStyle == u"common")
            m_style = std::make_unique<QCommonStyle>();
#if defined(Q_OS_MACOS)
        else if (envStyle == u"mac")
            m_style.reset(QMacStyle::create());
#endif
#if defined(Q_OS_WINDOWS)
        else if (envStyle == u"windows")
            m_style = std::make_unique<QWindowsStyle>();
        else if (envStyle == u"windowsxp")
            m_style = std::make_unique<QWindowsXPStyle>();
#endif
    }

    if (!m_style) {
#if defined(Q_OS_MACOS)
        m_style.reset(QMacStyle::create());
#elif defined(Q_OS_WINDOWS)
        m_style = std::make_unique<QWindowsXPStyle>();
        if (QGuiApplication::styleHints()->colorScheme() == Qt::ColorScheme::Dark)
            qobject_cast<QWindowsStyle *>(m_style.get())->refreshPalette();
#endif
    }

    if (!m_style)
        m_style = std::make_unique<QCommonStyle>();

    // The native style plugin is neither the current style or fallback style
    // during QQuickStylePlugin::registerTypes, so it's not given a chance to
    // initialize or update the theme. But since it's used as an implementation
    // detail of some of the other style plugins, it might need to know about
    // theme changes.
    Q_ASSERT(m_style->thread()->isMainThread());
    QObject::connect(QGuiApplication::styleHints(), &QStyleHints::colorSchemeChanged, m_style.get(),
                     [this] {
        m_style->handleThemeChange();
    });
}

StyleSingleton::~StyleSingleton()
{
    qCDebug(lcNativeStylePlugin) << "Destroying native style";

    m_style.reset();
}

}; // namespace

QStyle *style()
{
    return styleSingleton()->style();
}

} // namespace QQC2

QT_END_NAMESPACE
//  -----------------------------------------------------------------------
#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
