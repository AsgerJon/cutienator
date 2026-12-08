//  Edited by hand on 2026-11-25 from the file the generator wrote from
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickwindowsstyle_p_p.h,
//  Qt 6.12.0, as the Qt of Windows installs it. The generator's
//  include of 'qtquicknativestyleexports.h' stood outside the '#if',
//  and Qt's Linux kit lacks it: it is gone, as are the includes of
//  QtWidgets, which the class does not use. Edited by hand on
//  2026-11-30: Qt's appDevicePixelRatio, which both devicePixelRatio
//  call and Qt's library does not export, is taken from
//  qquickwindowsstyle.cpp. Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if defined(Q_OS_WIN)
#include <QtQuickNativeStyle/private/qquickwindowsstyle_p_p.h>
#include <QtGui/qwindow.h>
#include <QtGui/qguiapplication.h>

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/windows/qquickwindowsstyle.cpp, line 140, taken by hand
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
inline qreal QQC2::QWindowsStylePrivate::appDevicePixelRatio()
{
    return qApp->devicePixelRatio();
}
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/windows/qquickwindowsstyle.cpp, line 140, as _ZN4QQC220QWindowsStylePrivate19appDevicePixelRatioEv
namespace QQC2 {
inline qreal QWindowsStylePrivate::appDevicePixelRatio()
{
    return qApp->devicePixelRatio();
}
}  // namespace QQC2
//  -----------------------------------------------------------------------

//  QWindowsStyle *QQC2::QWindowsStylePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQC2::QWindowsStyle *ritual_ZN4QQC220QWindowsStylePrivate6q_funcEv(
    QQC2::QWindowsStylePrivate *self) {
  return self->q_func();
}

//  const QWindowsStyle *QQC2::QWindowsStylePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQC2::QWindowsStyle *ritual_ZNK4QQC220QWindowsStylePrivate6q_funcEv(
    const QQC2::QWindowsStylePrivate *self) {
  return self->q_func();
}

//  qreal QQC2::QWindowsStylePrivate::devicePixelRatio(const QStyleOption
//      *option)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN4QQC220QWindowsStylePrivate16devicePixelRatioEPKNS_12QStyleOptionE(
    const QQC2::QStyleOption *option) {
  return QQC2::QWindowsStylePrivate::devicePixelRatio(option);
}

//  qreal QQC2::QWindowsStylePrivate::devicePixelRatio(const QWindow *win)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN4QQC220QWindowsStylePrivate16devicePixelRatioEPK7QWindow(
    const QWindow *win) {
  return QQC2::QWindowsStylePrivate::devicePixelRatio(win);
}

#endif  // defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_WIN)
#include <QtGui/qcolor.h>

//  reads the data member int QQC2::QWindowsStylePrivate::menuBarTimer
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QWindowsStylePrivate12menuBarTimer(
    QQC2::QWindowsStylePrivate *self) {
  return self->menuBarTimer;
}

//  writes the data member int QQC2::QWindowsStylePrivate::menuBarTimer
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate12menuBarTimer(
    QQC2::QWindowsStylePrivate *self,
    int value) {
  self->menuBarTimer = value;
}

//  reads the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveCaptionText
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC220QWindowsStylePrivate19inactiveCaptionText(
    QQC2::QWindowsStylePrivate *self) {
  return &self->inactiveCaptionText;
}

//  writes the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveCaptionText
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate19inactiveCaptionText(
    QQC2::QWindowsStylePrivate *self,
    const QColor *value) {
  self->inactiveCaptionText = *value;
}

//  reads the data member QColor
//      QQC2::QWindowsStylePrivate::activeCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC220QWindowsStylePrivate18activeCaptionColor(
    QQC2::QWindowsStylePrivate *self) {
  return &self->activeCaptionColor;
}

//  writes the data member QColor
//      QQC2::QWindowsStylePrivate::activeCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate18activeCaptionColor(
    QQC2::QWindowsStylePrivate *self,
    const QColor *value) {
  self->activeCaptionColor = *value;
}

//  reads the data member QColor
//      QQC2::QWindowsStylePrivate::activeGradientCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC220QWindowsStylePrivate26activeGradientCaptionColor(
    QQC2::QWindowsStylePrivate *self) {
  return &self->activeGradientCaptionColor;
}

//  writes the data member QColor
//      QQC2::QWindowsStylePrivate::activeGradientCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate26activeGradientCaptionColor(
    QQC2::QWindowsStylePrivate *self,
    const QColor *value) {
  self->activeGradientCaptionColor = *value;
}

//  reads the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC220QWindowsStylePrivate20inactiveCaptionColor(
    QQC2::QWindowsStylePrivate *self) {
  return &self->inactiveCaptionColor;
}

//  writes the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate20inactiveCaptionColor(
    QQC2::QWindowsStylePrivate *self,
    const QColor *value) {
  self->inactiveCaptionColor = *value;
}

//  reads the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveGradientCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC220QWindowsStylePrivate28inactiveGradientCaptionColor(
    QQC2::QWindowsStylePrivate *self) {
  return &self->inactiveGradientCaptionColor;
}

//  writes the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveGradientCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate28inactiveGradientCaptionColor(
    QQC2::QWindowsStylePrivate *self,
    const QColor *value) {
  self->inactiveGradientCaptionColor = *value;
}

#endif  // defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_WIN)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qquickwindowsstyle_p.h>
#include <QtQuickNativeStyle/private/qquickwindowsstyle_p_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qhighdpiscaling_p.h>
#include <QtGui/private/qmath_p.h>
#include <QtQuickNativeStyle/private/qqc2qdrawutil_p.h>
#include <QtQuickNativeStyle/private/qqc2qstylehelper_p.h>
#include <QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#include <QtQuickNativeStyle/private/qquickstyleitem_p.h>
#include <QtQuickTemplates2/private/qquicktheme_p.h>
#include <QtGui/qpa/qplatformintegration.h>
#include <QtGui/qpa/qplatformnativeinterface.h>
#include <QtGui/qpa/qplatformscreen.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qevent.h>
#include <QtGui/qpaintengine.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qpixmapcache.h>
#include <QtGui/qscreen.h>
#include <QtGui/qstylehints.h>
#include <QtQuick/qquickwindow.h>
#include <QtCore/qchronotimer.h>
#include <QtCore/qdebug.h>
#include <QtCore/qfile.h>
#include <QtCore/qmath.h>
#include <QtCore/qpointer.h>
#include <QtCore/qtextstream.h>
#include <algorithm>
#if defined(Q_OS_WIN)
#include <QtCore/qt_windows.h>
#endif
#include <limits.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/windows/qquickwindowsstyle.cpp, line 138, as _ZN4QQC220QWindowsStylePrivateC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QWindowsStylePrivate::QWindowsStylePrivate() = default;
}  // namespace QQC2

//  GetSystemMetrics and SystemParametersInfo, which the code taken
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))
//  from Qt calls on Windows, lie in 'user32.lib', which Qt's library
//  joins for itself: this file asks the linker for it as well.
#if defined(Q_OS_WIN)
#pragma comment(lib, "user32")
#endif

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/windows/qquickwindowsstyle.cpp, line 272, as _ZN4QQC220QWindowsStylePrivate23pixelMetricFromSystemDpENS_6QStyle11PixelMetricEPKNS_12QStyleOptionE
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline int QWindowsStylePrivate::pixelMetricFromSystemDp(QStyle::PixelMetric pm, const QStyleOption *opt)
{
#if defined(Q_OS_WIN) && !defined(Q_OS_WINRT)
    switch (pm) {
    case QStyle::PM_DockWidgetFrameWidth:
        return GetSystemMetrics(SM_CXFRAME);

    case QStyle::PM_TitleBarHeight:
        Q_ASSERT(opt);
        if (const QStyleOptionTitleBar *tb = qstyleoption_cast<const QStyleOptionTitleBar *>(opt)) {
            if ((tb->titleBarFlags & Qt::WindowType_Mask) == Qt::Tool) {
                // MS always use one less than they say
                return GetSystemMetrics(SM_CYSMCAPTION) - 1;
            }
        }
        return GetSystemMetrics(SM_CYCAPTION) - 1;

    case QStyle::PM_ScrollBarExtent:
        {
            NONCLIENTMETRICS ncm;
            ncm.cbSize = FIELD_OFFSET(NONCLIENTMETRICS, lfMessageFont) + sizeof(LOGFONT);
            if (SystemParametersInfo(SPI_GETNONCLIENTMETRICS, sizeof(NONCLIENTMETRICS), &ncm, 0))
                return qMax(ncm.iScrollHeight, ncm.iScrollWidth);
        }
        break;

    case  QStyle::PM_MdiSubWindowFrameWidth:
        return GetSystemMetrics(SM_CYFRAME);

    default:
        break;
    }
#else // Q_OS_WIN && !Q_OS_WINRT
    Q_UNUSED(pm);
    Q_UNUSED(widget);
#endif
    return QWindowsStylePrivate::InvalidMetric;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/windows/qquickwindowsstyle.cpp, line 311, as _ZN4QQC220QWindowsStylePrivate16fixedPixelMetricENS_6QStyle11PixelMetricE
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline int QWindowsStylePrivate::fixedPixelMetric(QStyle::PixelMetric pm)
{
    switch (pm) {
    case QStyle::PM_ToolBarItemSpacing:
        return 0;
    case QStyle::PM_ButtonDefaultIndicator:
    case QStyle::PM_ButtonShiftHorizontal:
    case QStyle::PM_ButtonShiftVertical:
    case QStyle::PM_MenuHMargin:
    case QStyle::PM_MenuVMargin:
    case QStyle::PM_ToolBarItemMargin:
        return 1;
    case QStyle::PM_DockWidgetSeparatorExtent:
        return 4;
#if 0 && QT_CONFIG(tabbar)
    case QStyle::PM_TabBarTabShiftHorizontal:
        return 0;
    case QStyle::PM_TabBarTabShiftVertical:
        return 2;
#endif

    case QStyle::PM_SliderLength:
        return 11;

#if 0 && QT_CONFIG(menu)
    case QStyle::PM_MenuBarHMargin:
    case QStyle::PM_MenuBarVMargin:
    case QStyle::PM_MenuBarPanelWidth:
        return 0;
    case QStyle::PM_SmallIconSize:
        return 16;
    case QStyle::PM_LargeIconSize:
        return 32;
    case QStyle::PM_DockWidgetTitleMargin:
        return 2;
    case QStyle::PM_DockWidgetTitleBarButtonMargin:
    case QStyle::PM_DockWidgetFrameWidth:
        return 4;

#endif // QT_CONFIG(menu)
    case QStyle::PM_ToolBarHandleExtent:
        return 10;
    default:
        break;
    }
    return QWindowsStylePrivate::InvalidMetric;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/windows/qquickwindowsstyle.cpp, line 359, taken by hand
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
//  (nativeMetricScaleFactor below calls it)
namespace QQC2 {
static QScreen *screenOf(const QWindow *w)
{
    if (w) {
        if (auto screen = w->screen())
            return screen;
    }
    return QGuiApplication::primaryScreen();
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/windows/qquickwindowsstyle.cpp, line 371, as _ZN4QQC220QWindowsStylePrivate23nativeMetricScaleFactorEPKNS_12QStyleOptionE
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline qreal QWindowsStylePrivate::nativeMetricScaleFactor(const QStyleOption *opt)
{
    Q_ASSERT(opt);
    const QWindow *win = opt->window;
    return nativeMetricScaleFactor(win);
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/windows/qquickwindowsstyle.cpp, line 378, as _ZN4QQC220QWindowsStylePrivate23nativeMetricScaleFactorEPK7QWindow
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline qreal QWindowsStylePrivate::nativeMetricScaleFactor(const QWindow *win)
{
    qreal result = qreal(1) / QWindowsStylePrivate::devicePixelRatio(win);
    if (QGuiApplicationPrivate::screen_list.size() > 1) {
        const QScreen *primaryScreen = QGuiApplication::primaryScreen();
        const QScreen *screen = screenOf(win);
        if (screen != primaryScreen) {
            const qreal primaryLogicalDpi = primaryScreen->handle()->logicalDpi().first;
            const qreal logicalDpi = screen->handle()->logicalDpi().first;
            if (!qFuzzyCompare(primaryLogicalDpi, logicalDpi))
                result *= logicalDpi / primaryLogicalDpi;
        }
    }
    return result;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/windows/qquickwindowsstyle.cpp, line 145, as _ZN4QQC220QWindowsStylePrivate10isDarkModeEv
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline bool QWindowsStylePrivate::isDarkMode()
{
    bool result = false;
#ifdef Q_OS_WIN
    // Windows only: Return whether dark mode style support is desired and
    // dark mode is in effect.
    if (auto ni = QGuiApplication::platformNativeInterface()) {
        const QVariant darkModeStyleP = ni->property("darkModeStyle");
        result = darkModeStyleP.metaType().id() == QMetaType::Bool
                 && darkModeStyleP.value<bool>()
                 && ni->property("darkMode").value<bool>();
    }
#endif
    return result;
}
}  // namespace QQC2

//  appDevicePixelRatio() is taken by hand above, as the first
//  lines of this file say.
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QQC2::QWindowsStylePrivate::QWindowsStylePrivate()
extern "C" Q_DECL_EXPORT
QQC2::QWindowsStylePrivate *ritual_ZN4QQC220QWindowsStylePrivateC1Ev() {
  return new QQC2::QWindowsStylePrivate();
}

//  int
//      QQC2::QWindowsStylePrivate::pixelMetricFromSystemDp(QStyle::PixelMetr
//      ic pm, const QStyleOption *option)
extern "C" Q_DECL_EXPORT
int ritual_ZN4QQC220QWindowsStylePrivate23pixelMetricFromSystemDpENS_6QStyle11PixelMetricEPKNS_12QStyleOptionE(
    QQC2::QStyle::PixelMetric pm,
    const QQC2::QStyleOption *option) {
  return QQC2::QWindowsStylePrivate::pixelMetricFromSystemDp(pm, option);
}

//  int QQC2::QWindowsStylePrivate::fixedPixelMetric(QStyle::PixelMetric pm)
extern "C" Q_DECL_EXPORT
int ritual_ZN4QQC220QWindowsStylePrivate16fixedPixelMetricENS_6QStyle11PixelMetricE(
    QQC2::QStyle::PixelMetric pm) {
  return QQC2::QWindowsStylePrivate::fixedPixelMetric(pm);
}

//  qreal QQC2::QWindowsStylePrivate::nativeMetricScaleFactor(const
//      QStyleOption *option)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN4QQC220QWindowsStylePrivate23nativeMetricScaleFactorEPKNS_12QStyleOptionE(
    const QQC2::QStyleOption *option) {
  return QQC2::QWindowsStylePrivate::nativeMetricScaleFactor(option);
}

//  qreal QQC2::QWindowsStylePrivate::nativeMetricScaleFactor(const QWindow
//      *win)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN4QQC220QWindowsStylePrivate23nativeMetricScaleFactorEPK7QWindow(
    const QWindow *win) {
  return QQC2::QWindowsStylePrivate::nativeMetricScaleFactor(win);
}

//  bool QQC2::QWindowsStylePrivate::isDarkMode()
extern "C" Q_DECL_EXPORT
bool ritual_ZN4QQC220QWindowsStylePrivate10isDarkModeEv() {
  return QQC2::QWindowsStylePrivate::isDarkMode();
}

//  qreal QQC2::QWindowsStylePrivate::appDevicePixelRatio()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN4QQC220QWindowsStylePrivate19appDevicePixelRatioEv() {
  return QQC2::QWindowsStylePrivate::appDevicePixelRatio();
}

#endif  // defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_WIN)

//  the QMetaType of QQC2::QWindowsStylePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQC2_QWindowsStylePrivate() {
  return new QMetaType(QMetaType::fromType<QQC2::QWindowsStylePrivate>());
}

#endif  // defined(Q_OS_WIN)
