//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyle_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: the includes stand under the '#if'
//  now, as Qt's Linux kit lacks the header, and the header is included by
//  its own path with no module header of QtQuickNativeStyle before it. Qt
//  builds the class for macOS and Windows only. Qt does not export the class
//  and defines its constructors in its library, so the Cute class, 'take'
//  and 'qt_metacast' are gone; what is left are the inline functions and the
//  virtual functions called through the object. The two 'own_' rituals stay,
//  as 'polish' and 'handleThemeChange' are inline. Qt's library offers no
//  function 'QQC2::QStyle::...' for the others, so they have no 'own_'
//  ritual. Edited by hand on 2026-11-30: for macOS, where Qt's library
//  exports nothing of the QQC2 style classes, the whole of Qt's
//  qqc2qstyle.cpp is taken, with moc's code, after the includes: the one
//  definition of each of its functions in the target file. Kept as it is
//  when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyle_p.h>
#include <QtGui/qfontmetrics.h>
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtGui/qpixmap.h>
#include <QtCore/qsize.h>
#include <QtGui/qfont.h>
#include <QtCore/qmargins.h>
#include <QtCore/qpoint.h>
#include <QtGui/qpalette.h>
#include <QtGui/qicon.h>
#include <QtGui/qpainter.h>
#include <QtCore/qmetaobject.h>

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Taken by hand on 2026-11-30: the whole of ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp,
//  as Qt wrote it, its includes of its own folder made the part's
//  private ones and moc's code (Qt 6.12.0) put where it includes it.
//  Nothing is made inline: this is the one definition of each function
//  in the target file, which the other ritual files of the part call.
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyle_p.h>
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyle_p_p.h>

#include <QtGui/qpa/qplatformtheme.h>

#include <QtGui/6.12.0/QtGui/private/qguiapplication_p.h>
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>

#include <QtGui/qpainter.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qpixmapcache.h>

#ifndef QT_NO_DEBUG
#    include <QtCore/qdebug.h>
#endif

#include <limits.h>
#include <algorithm>

QT_BEGIN_NAMESPACE

namespace QQC2 {

/*!
    \internal
    Constructs a style object.
*/
QStyle::QStyle()
    : QObject(*new QStylePrivate)
{
    Q_D(QStyle);
    d->proxyStyle = this;
}

/*!
    \internal

    Constructs a style object.
*/
QStyle::QStyle(QStylePrivate &dd)
    : QObject(dd)
{
    Q_D(QStyle);
    d->proxyStyle = this;
}

/*!
    \internal
    Destroys the style object.
*/
QStyle::~QStyle()
{
}

/*!
    \internal

    Returns the area within the given \a rectangle in which to draw
    the provided \a text according to the specified font \a metrics
    and \a alignment. The \a enabled parameter indicates whether or
    not the associated item is enabled.

    If the given \a rectangle is larger than the area needed to render
    the \a text, the rectangle that is returned will be offset within
    \a rectangle according to the specified \a alignment.  For
    example, if \a alignment is Qt::AlignCenter, the returned
    rectangle will be centered within \a rectangle. If the given \a
    rectangle is smaller than the area needed, the returned rectangle
    will be the smallest rectangle large enough to render the \a text.

    \sa Qt::Alignment
*/
QRect QStyle::itemTextRect(const QFontMetrics &metrics, const QRect &rect, int alignment, bool enabled,
                       const QString &text) const
{
    QRect result;
    int x, y, w, h;
    rect.getRect(&x, &y, &w, &h);
    if (!text.isEmpty()) {
        result = metrics.boundingRect(x, y, w, h, alignment, text);
        if (!enabled && proxy()->styleHint(SH_EtchDisabledText)) {
            result.setWidth(result.width()+1);
            result.setHeight(result.height()+1);
        }
    } else {
        result = QRect(x, y, w, h);
    }
    return result;
}

/*!
    \internal

    Returns the area within the given \a rectangle in which to draw
    the specified \a pixmap according to the defined \a alignment.
*/
QRect QStyle::itemPixmapRect(const QRect &rect, int alignment, const QPixmap &pixmap) const
{
    QRect result;
    int x, y, w, h;
    rect.getRect(&x, &y, &w, &h);

    const int pixmapWidth = pixmap.width()/pixmap.devicePixelRatio();
    const int pixmapHeight = pixmap.height()/pixmap.devicePixelRatio();

    if ((alignment & Qt::AlignVCenter) == Qt::AlignVCenter)
        y += h/2 - pixmapHeight/2;
    else if ((alignment & Qt::AlignBottom) == Qt::AlignBottom)
        y += h - pixmapHeight;
    if ((alignment & Qt::AlignRight) == Qt::AlignRight)
        x += w - pixmapWidth;
    else if ((alignment & Qt::AlignHCenter) == Qt::AlignHCenter)
        x += w/2 - pixmapWidth/2;
    else if ((alignment & Qt::AlignLeft) != Qt::AlignLeft && QGuiApplication::isRightToLeft())
        x += w - pixmapWidth;
    result = QRect(x, y, pixmapWidth, pixmapHeight);
    return result;
}

/*!
    \internal

    Draws the given \a text in the specified \a rectangle using the
    provided \a painter and \a palette.

    The text is drawn using the painter's pen, and aligned and wrapped
    according to the specified \a alignment. If an explicit \a
    textRole is specified, the text is drawn using the \a palette's
    color for the given role. The \a enabled parameter indicates
    whether or not the item is enabled; when reimplementing this
    function, the \a enabled parameter should influence how the item is
    drawn.

    \sa Qt::Alignment, drawItemPixmap()
*/
void QStyle::drawItemText(QPainter *painter, const QRect &rect, int alignment, const QPalette &pal,
                          bool enabled, const QString& text, QPalette::ColorRole textRole) const
{
    if (text.isEmpty())
        return;
    QPen savedPen;
    if (textRole != QPalette::NoRole) {
        savedPen = painter->pen();
        painter->setPen(QPen(pal.brush(textRole), savedPen.widthF()));
    }
    if (!enabled) {
        if (proxy()->styleHint(SH_DitherDisabledText)) {
            QRect br;
            painter->drawText(rect, alignment, text, &br);
            painter->fillRect(br, QBrush(painter->background().color(), Qt::Dense5Pattern));
            return;
        } else if (proxy()->styleHint(SH_EtchDisabledText)) {
            QPen pen = painter->pen();
            painter->setPen(pal.light().color());
            painter->drawText(rect.adjusted(1, 1, 1, 1), alignment, text);
            painter->setPen(pen);
        }
    }
    painter->drawText(rect, alignment, text);
    if (textRole != QPalette::NoRole)
        painter->setPen(savedPen);
}

/*!
    \internal

    Draws the given \a pixmap in the specified \a rectangle, according
    to the specified \a alignment, using the provided \a painter.

    \sa drawItemText()
*/

void QStyle::drawItemPixmap(QPainter *painter, const QRect &rect, int alignment,
                            const QPixmap &pixmap) const
{
    qreal scale = pixmap.devicePixelRatio();
    QRect aligned = alignedRect(QGuiApplication::layoutDirection(), QFlag(alignment), pixmap.size() / scale, rect);
    QRect inter = aligned.intersected(rect);

    painter->drawPixmap(inter.x(), inter.y(), pixmap, inter.x() - aligned.x(), inter.y() - aligned.y(), inter.width() * scale, inter.height() *scale);
}

/*!
    \internal

    Returns the given \a logicalRectangle converted to screen
    coordinates based on the specified \a direction. The \a
    boundingRectangle is used when performing the translation.

    This function is provided to support right-to-left desktops, and
    is typically used in implementations of the subControlRect()
    function.

    \sa QWidget::layoutDirection
*/
QRect QStyle::visualRect(Qt::LayoutDirection direction, const QRect &boundingRect, const QRect &logicalRect)
{
    if (direction == Qt::LeftToRight)
        return logicalRect;
    QRect rect = logicalRect;
    rect.translate(2 * (boundingRect.right() - logicalRect.right()) +
                   logicalRect.width() - boundingRect.width(), 0);
    return rect;
}

/*!
    \internal

    Returns the given \a logicalPosition converted to screen
    coordinates based on the specified \a direction.  The \a
    boundingRectangle is used when performing the translation.

    \sa QWidget::layoutDirection
*/
QPoint QStyle::visualPos(Qt::LayoutDirection direction, const QRect &boundingRect, const QPoint &logicalPos)
{
    if (direction == Qt::LeftToRight)
        return logicalPos;
    return QPoint(boundingRect.right() - logicalPos.x(), logicalPos.y());
}

/*!
     \internal
     Returns a new rectangle of the specified \a size that is aligned to the given \a
     rectangle according to the specified \a alignment and \a direction.
 */
QRect QStyle::alignedRect(Qt::LayoutDirection direction, Qt::Alignment alignment, const QSize &size, const QRect &rectangle)
{
    alignment = visualAlignment(direction, alignment);
    int x = rectangle.x();
    int y = rectangle.y();
    int w = size.width();
    int h = size.height();
    if ((alignment & Qt::AlignVCenter) == Qt::AlignVCenter)
        y += rectangle.size().height()/2 - h/2;
    else if ((alignment & Qt::AlignBottom) == Qt::AlignBottom)
        y += rectangle.size().height() - h;
    if ((alignment & Qt::AlignRight) == Qt::AlignRight)
        x += rectangle.size().width() - w;
    else if ((alignment & Qt::AlignHCenter) == Qt::AlignHCenter)
        x += rectangle.size().width()/2 - w/2;
    return QRect(x, y, w, h);
}

/*!
  \internal

  Transforms an \a alignment of Qt::AlignLeft or Qt::AlignRight
  without Qt::AlignAbsolute into Qt::AlignLeft or Qt::AlignRight with
  Qt::AlignAbsolute according to the layout \a direction. The other
  alignment flags are left untouched.

  If no horizontal alignment was specified, the function returns the
  default alignment for the given layout \a direction.

  QWidget::layoutDirection
*/
Qt::Alignment QStyle::visualAlignment(Qt::LayoutDirection direction, Qt::Alignment alignment)
{
    return QGuiApplicationPrivate::visualAlignment(direction, alignment);
}

/*!
    \internal

    Converts the given \a logicalValue to a pixel position. The \a min
    parameter maps to 0, \a max maps to \a span and other values are
    distributed evenly in-between.

    This function can handle the entire integer range without
    overflow, providing that \a span is less than 4096.

    By default, this function assumes that the maximum value is on the
    right for horizontal items and on the bottom for vertical items.
    Set the \a upsideDown parameter to true to reverse this behavior.

    \sa sliderValueFromPosition()
*/

int QStyle::sliderPositionFromValue(int min, int max, int logicalValue, int span, bool upsideDown)
{
    if (span <= 0 || logicalValue < min || max <= min)
        return 0;
    if (logicalValue > max)
        return upsideDown ? span : min;

    uint range = max - min;
    uint p = upsideDown ? max - logicalValue : logicalValue - min;

    if (range > (uint)INT_MAX/4096) {
        double dpos = (double(p))/(double(range)/span);
        return int(dpos);
    } else if (range > (uint)span) {
        return (2 * p * span + range) / (2*range);
    } else {
        uint div = span / range;
        uint mod = span % range;
        return p * div + (2 * p * mod + range) / (2 * range);
    }
    // equiv. to (p * span) / range + 0.5
    // no overflow because of this implicit assumption:
    // span <= 4096
}

/*!
    \internal

    Converts the given pixel \a position to a logical value. 0 maps to
    the \a min parameter, \a span maps to \a max and other values are
    distributed evenly in-between.

    This function can handle the entire integer range without
    overflow.

    By default, this function assumes that the maximum value is on the
    right for horizontal items and on the bottom for vertical
    items. Set the \a upsideDown parameter to true to reverse this
    behavior.

    \sa sliderPositionFromValue()
*/

int QStyle::sliderValueFromPosition(int min, int max, int pos, int span, bool upsideDown)
{
    if (span <= 0 || pos <= 0)
        return upsideDown ? max : min;
    if (pos >= span)
        return upsideDown ? min : max;

    uint range = max - min;

    if ((uint)span > range) {
        int tmp = (2 * pos * range + span) / (2 * span);
        return upsideDown ? max - tmp : tmp + min;
    } else {
        uint div = range / span;
        uint mod = range % span;
        int tmp = pos * div + (2 * pos * mod + span) / (2 * span);
        return upsideDown ? max - tmp : tmp + min;
    }
    // equiv. to min + (pos*range)/span + 0.5
    // no overflow because of this implicit assumption:
    // pos <= span < sqrt(INT_MAX+0.0625)+0.25 ~ sqrt(INT_MAX)
}

/*!
    \internal

    Returns the style's standard palette.

    Note that on systems that support system colors, the style's
    standard palette is not used. In particular, the Windows
    Vista and Mac styles do not use the standard palette, but make
    use of native theme engines. With these styles, you should not set
    the palette with QApplication::setPalette().

    \sa QApplication::setPalette()
 */
QPalette QStyle::standardPalette() const
{
    QColor background = QColor(0xd4, 0xd0, 0xc8); // win 2000 grey

    QColor light(background.lighter());
    QColor dark(background.darker());
    QColor mid(Qt::gray);
    QPalette palette(Qt::black, background, light, dark, mid, Qt::black, Qt::white);
    palette.setBrush(QPalette::Disabled, QPalette::WindowText, dark);
    palette.setBrush(QPalette::Disabled, QPalette::Text, dark);
    palette.setBrush(QPalette::Disabled, QPalette::ButtonText, dark);
    palette.setBrush(QPalette::Disabled, QPalette::Base, background);
    return palette;
}

//Windows and KDE allow menus to cover the taskbar, while GNOME and macOS don't
bool QStylePrivate::useFullScreenForPopup()
{
    auto theme = QGuiApplicationPrivate::platformTheme();
    return theme && theme->themeHint(QPlatformTheme::UseFullScreenForPopupMenu).toBool();
}

} // namespace QQC2

QT_END_NAMESPACE

//  moc of Qt 6.12.0, for qqc2qstyle_p.h
/****************************************************************************
** Meta object code from reading C++ file 'qqc2qstyle_p.h'
**
** Created by: The Qt Meta Object Compiler version 69 (Qt 6.12.0)
**
** WARNING! All changes made in this file will be lost!
*****************************************************************************/

#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyle_p.h>
#include <QtCore/qmetatype.h>

#include <QtCore/qtmochelpers.h>

#include <memory>


#include <QtCore/qxptype_traits.h>
#if !defined(Q_MOC_OUTPUT_REVISION)
#error "The header file 'qqc2qstyle_p.h' doesn't include <QObject>."
#elif Q_MOC_OUTPUT_REVISION != 69
#error "This file was generated using the moc from 6.12.0. It"
#error "cannot be used with the include files from this version of Qt."
#error "(The moc has changed too much.)"
#endif

#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif

QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
QT_WARNING_DISABLE_GCC("-Wuseless-cast")
namespace {
struct qt_meta_tag_ZN4QQC26QStyleE_t {};
} // unnamed namespace

template <> constexpr inline auto QQC2::QStyle::qt_create_metaobjectdata<qt_meta_tag_ZN4QQC26QStyleE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QQC2::QStyle",
        "StateFlag",
        "State_None",
        "State_Enabled",
        "State_Raised",
        "State_Sunken",
        "State_Off",
        "State_NoChange",
        "State_On",
        "State_DownArrow",
        "State_Horizontal",
        "State_HasFocus",
        "State_Top",
        "State_Bottom",
        "State_FocusAtBorder",
        "State_AutoRaise",
        "State_MouseOver",
        "State_UpArrow",
        "State_Selected",
        "State_Active",
        "State_Window",
        "State_Open",
        "State_Children",
        "State_Item",
        "State_Sibling",
        "State_Editing",
        "State_KeyboardFocusChange",
        "State_ReadOnly",
        "State_Small",
        "State_Mini",
        "PrimitiveElement",
        "PE_Frame",
        "PE_FrameDefaultButton",
        "PE_FrameDockWidget",
        "PE_FrameFocusRect",
        "PE_FrameGroupBox",
        "PE_FrameLineEdit",
        "PE_FrameMenu",
        "PE_FrameStatusBarItem",
        "PE_FrameTabWidget",
        "PE_FrameWindow",
        "PE_FrameButtonBevel",
        "PE_FrameButtonTool",
        "PE_FrameTabBarBase",
        "PE_PanelButtonCommand",
        "PE_PanelButtonBevel",
        "PE_PanelButtonTool",
        "PE_PanelMenuBar",
        "PE_PanelToolBar",
        "PE_PanelLineEdit",
        "PE_IndicatorArrowDown",
        "PE_IndicatorArrowLeft",
        "PE_IndicatorArrowRight",
        "PE_IndicatorArrowUp",
        "PE_IndicatorBranch",
        "PE_IndicatorButtonDropDown",
        "PE_IndicatorItemViewItemCheck",
        "PE_IndicatorCheckBox",
        "PE_IndicatorDockWidgetResizeHandle",
        "PE_IndicatorHeaderArrow",
        "PE_IndicatorMenuCheckMark",
        "PE_IndicatorProgressChunk",
        "PE_IndicatorRadioButton",
        "PE_IndicatorSpinDown",
        "PE_IndicatorSpinMinus",
        "PE_IndicatorSpinPlus",
        "PE_IndicatorSpinUp",
        "PE_IndicatorToolBarHandle",
        "PE_IndicatorToolBarSeparator",
        "PE_PanelTipLabel",
        "PE_IndicatorTabTear",
        "PE_IndicatorTabTearLeft",
        "PE_PanelScrollAreaCorner",
        "PE_Widget",
        "PE_IndicatorColumnViewArrow",
        "PE_IndicatorItemViewItemDrop",
        "PE_PanelItemViewItem",
        "PE_PanelItemViewRow",
        "PE_PanelStatusBar",
        "PE_IndicatorTabClose",
        "PE_PanelMenu",
        "PE_IndicatorTabTearRight",
        "PE_CustomBase",
        "ControlElement",
        "CE_PushButton",
        "CE_PushButtonBevel",
        "CE_PushButtonLabel",
        "CE_CheckBox",
        "CE_CheckBoxLabel",
        "CE_RadioButton",
        "CE_RadioButtonLabel",
        "CE_TabBarTab",
        "CE_TabBarTabShape",
        "CE_TabBarTabLabel",
        "CE_ProgressBar",
        "CE_ProgressBarGroove",
        "CE_ProgressBarContents",
        "CE_ProgressBarLabel",
        "CE_MenuItem",
        "CE_MenuScroller",
        "CE_MenuVMargin",
        "CE_MenuHMargin",
        "CE_MenuTearoff",
        "CE_MenuEmptyArea",
        "CE_MenuBarItem",
        "CE_MenuBarEmptyArea",
        "CE_ToolButtonLabel",
        "CE_Header",
        "CE_HeaderSection",
        "CE_HeaderLabel",
        "CE_ToolBoxTab",
        "CE_SizeGrip",
        "CE_Splitter",
        "CE_RubberBand",
        "CE_DockWidgetTitle",
        "CE_ScrollBarAddLine",
        "CE_ScrollBarSubLine",
        "CE_ScrollBarAddPage",
        "CE_ScrollBarSubPage",
        "CE_ScrollBarSlider",
        "CE_ScrollBarFirst",
        "CE_ScrollBarLast",
        "CE_FocusFrame",
        "CE_ComboBoxLabel",
        "CE_ToolBar",
        "CE_ToolBoxTabShape",
        "CE_ToolBoxTabLabel",
        "CE_HeaderEmptyArea",
        "CE_ColumnViewGrip",
        "CE_ItemViewItem",
        "CE_ShapedFrame",
        "CE_CustomBase",
        "SubElement",
        "SE_PushButtonContents",
        "SE_PushButtonFocusRect",
        "SE_CheckBoxIndicator",
        "SE_CheckBoxContents",
        "SE_CheckBoxFocusRect",
        "SE_CheckBoxClickRect",
        "SE_RadioButtonIndicator",
        "SE_RadioButtonContents",
        "SE_RadioButtonFocusRect",
        "SE_RadioButtonClickRect",
        "SE_ComboBoxFocusRect",
        "SE_SliderFocusRect",
        "SE_ProgressBarGroove",
        "SE_ProgressBarContents",
        "SE_ProgressBarLabel",
        "SE_ToolBoxTabContents",
        "SE_HeaderLabel",
        "SE_HeaderArrow",
        "SE_TabWidgetTabBar",
        "SE_TabWidgetTabPane",
        "SE_TabWidgetTabContents",
        "SE_TabWidgetLeftCorner",
        "SE_TabWidgetRightCorner",
        "SE_ItemViewItemCheckIndicator",
        "SE_TabBarTearIndicator",
        "SE_TabBarTearIndicatorLeft",
        "SE_TreeViewDisclosureItem",
        "SE_LineEditContents",
        "SE_FrameContents",
        "SE_DockWidgetCloseButton",
        "SE_DockWidgetFloatButton",
        "SE_DockWidgetTitleBarText",
        "SE_DockWidgetIcon",
        "SE_CheckBoxLayoutItem",
        "SE_ComboBoxLayoutItem",
        "SE_DateTimeEditLayoutItem",
        "SE_LabelLayoutItem",
        "SE_ProgressBarLayoutItem",
        "SE_PushButtonLayoutItem",
        "SE_RadioButtonLayoutItem",
        "SE_SliderLayoutItem",
        "SE_ScrollBarLayoutItem",
        "SE_SpinBoxLayoutItem",
        "SE_ToolButtonLayoutItem",
        "SE_SearchFieldLayoutItem",
        "SE_FrameLayoutItem",
        "SE_GroupBoxLayoutItem",
        "SE_TabWidgetLayoutItem",
        "SE_ItemViewItemDecoration",
        "SE_ItemViewItemText",
        "SE_ItemViewItemFocusRect",
        "SE_TabBarTabLeftButton",
        "SE_TabBarTabRightButton",
        "SE_TabBarTabText",
        "SE_ShapedFrameContents",
        "SE_ToolBarHandle",
        "SE_TabBarScrollLeftButton",
        "SE_TabBarScrollRightButton",
        "SE_TabBarTearIndicatorRight",
        "SE_CustomBase",
        "ComplexControl",
        "CC_SpinBox",
        "CC_ComboBox",
        "CC_ScrollBar",
        "CC_Slider",
        "CC_ToolButton",
        "CC_TitleBar",
        "CC_Dial",
        "CC_GroupBox",
        "CC_MdiControls",
        "CC_SearchField",
        "CC_CustomBase",
        "SubControl",
        "SC_None",
        "SC_ScrollBarAddLine",
        "SC_ScrollBarSubLine",
        "SC_ScrollBarAddPage",
        "SC_ScrollBarSubPage",
        "SC_ScrollBarFirst",
        "SC_ScrollBarLast",
        "SC_ScrollBarSlider",
        "SC_ScrollBarGroove",
        "SC_SpinBoxUp",
        "SC_SpinBoxDown",
        "SC_SpinBoxFrame",
        "SC_SpinBoxEditField",
        "SC_ComboBoxFrame",
        "SC_ComboBoxEditField",
        "SC_ComboBoxArrow",
        "SC_ComboBoxListBoxPopup",
        "SC_SearchFieldSearch",
        "SC_SearchFieldClear",
        "SC_SearchFieldFrame",
        "SC_SearchFieldEditField",
        "SC_SearchFieldPopup",
        "SC_SliderGroove",
        "SC_SliderHandle",
        "SC_SliderTickmarks",
        "SC_ToolButton",
        "SC_ToolButtonMenu",
        "SC_TitleBarSysMenu",
        "SC_TitleBarMinButton",
        "SC_TitleBarMaxButton",
        "SC_TitleBarCloseButton",
        "SC_TitleBarNormalButton",
        "SC_TitleBarShadeButton",
        "SC_TitleBarUnshadeButton",
        "SC_TitleBarContextHelpButton",
        "SC_TitleBarLabel",
        "SC_DialGroove",
        "SC_DialHandle",
        "SC_DialTickmarks",
        "SC_GroupBoxCheckBox",
        "SC_GroupBoxLabel",
        "SC_GroupBoxContents",
        "SC_GroupBoxFrame",
        "SC_MdiMinButton",
        "SC_MdiNormalButton",
        "SC_MdiCloseButton",
        "SC_CustomBase",
        "SC_All",
        "PixelMetric",
        "PM_ButtonMargin",
        "PM_ButtonDefaultIndicator",
        "PM_MenuButtonIndicator",
        "PM_ButtonShiftHorizontal",
        "PM_ButtonShiftVertical",
        "PM_DefaultFrameWidth",
        "PM_SpinBoxFrameWidth",
        "PM_ComboBoxFrameWidth",
        "PM_SearchFieldFrameWidth",
        "PM_MaximumDragDistance",
        "PM_ScrollBarExtent",
        "PM_ScrollBarSliderMin",
        "PM_SliderThickness",
        "PM_SliderControlThickness",
        "PM_SliderLength",
        "PM_SliderTickmarkOffset",
        "PM_SliderSpaceAvailable",
        "PM_DockWidgetSeparatorExtent",
        "PM_DockWidgetHandleExtent",
        "PM_DockWidgetFrameWidth",
        "PM_TabBarTabOverlap",
        "PM_TabBarTabHSpace",
        "PM_TabBarTabVSpace",
        "PM_TabBarBaseHeight",
        "PM_TabBarBaseOverlap",
        "PM_ProgressBarChunkWidth",
        "PM_SplitterWidth",
        "PM_TitleBarHeight",
        "PM_MenuScrollerHeight",
        "PM_MenuHMargin",
        "PM_MenuVMargin",
        "PM_MenuPanelWidth",
        "PM_MenuTearoffHeight",
        "PM_MenuDesktopFrameWidth",
        "PM_MenuBarPanelWidth",
        "PM_MenuBarItemSpacing",
        "PM_MenuBarVMargin",
        "PM_MenuBarHMargin",
        "PM_IndicatorWidth",
        "PM_IndicatorHeight",
        "PM_ExclusiveIndicatorWidth",
        "PM_ExclusiveIndicatorHeight",
        "PM_DialogButtonsSeparator",
        "PM_DialogButtonsButtonWidth",
        "PM_DialogButtonsButtonHeight",
        "PM_MdiSubWindowFrameWidth",
        "PM_MdiSubWindowMinimizedWidth",
        "PM_HeaderMargin",
        "PM_HeaderMarkSize",
        "PM_HeaderGripMargin",
        "PM_TabBarTabShiftHorizontal",
        "PM_TabBarTabShiftVertical",
        "PM_TabBarScrollButtonWidth",
        "PM_ToolBarFrameWidth",
        "PM_ToolBarHandleExtent",
        "PM_ToolBarItemSpacing",
        "PM_ToolBarItemMargin",
        "PM_ToolBarSeparatorExtent",
        "PM_ToolBarExtensionExtent",
        "PM_SpinBoxSliderHeight",
        "PM_DefaultTopLevelMargin",
        "PM_DefaultChildMargin",
        "PM_DefaultLayoutSpacing",
        "PM_ToolBarIconSize",
        "PM_ListViewIconSize",
        "PM_IconViewIconSize",
        "PM_SmallIconSize",
        "PM_LargeIconSize",
        "PM_FocusFrameVMargin",
        "PM_FocusFrameHMargin",
        "PM_ToolTipLabelFrameWidth",
        "PM_CheckBoxLabelSpacing",
        "PM_TabBarIconSize",
        "PM_SizeGripSize",
        "PM_DockWidgetTitleMargin",
        "PM_MessageBoxIconSize",
        "PM_ButtonIconSize",
        "PM_DockWidgetTitleBarButtonMargin",
        "PM_RadioButtonLabelSpacing",
        "PM_LayoutLeftMargin",
        "PM_LayoutTopMargin",
        "PM_LayoutRightMargin",
        "PM_LayoutBottomMargin",
        "PM_LayoutHorizontalSpacing",
        "PM_LayoutVerticalSpacing",
        "PM_TabBar_ScrollButtonOverlap",
        "PM_TextCursorWidth",
        "PM_TabCloseIndicatorWidth",
        "PM_TabCloseIndicatorHeight",
        "PM_ScrollView_ScrollBarSpacing",
        "PM_ScrollView_ScrollBarOverlap",
        "PM_SubMenuOverlap",
        "PM_TreeViewIndentation",
        "PM_HeaderDefaultSectionSizeHorizontal",
        "PM_HeaderDefaultSectionSizeVertical",
        "PM_TitleBarButtonIconSize",
        "PM_TitleBarButtonSize",
        "PM_PushButtonFocusFrameRadius",
        "PM_CheckBoxFocusFrameRadius",
        "PM_ComboBoxFocusFrameRadius",
        "PM_DialFocusFrameRadius",
        "PM_RadioButtonFocusFrameRadius",
        "PM_SearchFieldFocusFrameRadius",
        "PM_SliderFocusFrameRadius",
        "PM_SpinBoxFocusFrameRadius",
        "PM_TextAreaFocusFrameRadius",
        "PM_TextFieldFocusFrameRadius",
        "PM_CustomBase",
        "ContentsType",
        "CT_PushButton",
        "CT_CheckBox",
        "CT_RadioButton",
        "CT_ToolButton",
        "CT_ComboBox",
        "CT_Splitter",
        "CT_ProgressBar",
        "CT_MenuItem",
        "CT_MenuBarItem",
        "CT_MenuBar",
        "CT_Menu",
        "CT_TabBarTab",
        "CT_Slider",
        "CT_Dial",
        "CT_ScrollBar",
        "CT_LineEdit",
        "CT_SpinBox",
        "CT_SizeGrip",
        "CT_SearchField",
        "CT_TabWidget",
        "CT_DialogButtons",
        "CT_HeaderSection",
        "CT_GroupBox",
        "CT_MdiControls",
        "CT_ItemViewItem",
        "CT_Frame",
        "CT_CustomBase",
        "RequestSoftwareInputPanel",
        "RSIP_OnMouseClickAndAlreadyFocused",
        "RSIP_OnMouseClick",
        "StyleHint",
        "SH_EtchDisabledText",
        "SH_DitherDisabledText",
        "SH_ScrollBar_MiddleClickAbsolutePosition",
        "SH_ScrollBar_ScrollWhenPointerLeavesControl",
        "SH_TabBar_SelectMouseType",
        "SH_TabBar_Alignment",
        "SH_Header_ArrowAlignment",
        "SH_Slider_SnapToValue",
        "SH_Slider_SloppyKeyEvents",
        "SH_ProgressDialog_CenterCancelButton",
        "SH_ProgressDialog_TextLabelAlignment",
        "SH_PrintDialog_RightAlignButtons",
        "SH_MainWindow_SpaceBelowMenuBar",
        "SH_FontDialog_SelectAssociatedText",
        "SH_Menu_AllowActiveAndDisabled",
        "SH_Menu_SpaceActivatesItem",
        "SH_Menu_SubMenuPopupDelay",
        "SH_ScrollView_FrameOnlyAroundContents",
        "SH_MenuBar_AltKeyNavigation",
        "SH_ComboBox_ListMouseTracking",
        "SH_Menu_MouseTracking",
        "SH_MenuBar_MouseTracking",
        "SH_ItemView_ChangeHighlightOnFocus",
        "SH_Widget_ShareActivation",
        "SH_Workspace_FillSpaceOnMaximize",
        "SH_ComboBox_Popup",
        "SH_TitleBar_NoBorder",
        "SH_Slider_StopMouseOverSlider",
        "SH_BlinkCursorWhenTextSelected",
        "SH_RichText_FullWidthSelection",
        "SH_Menu_Scrollable",
        "SH_GroupBox_TextLabelVerticalAlignment",
        "SH_GroupBox_TextLabelColor",
        "SH_Menu_SloppySubMenus",
        "SH_Table_GridLineColor",
        "SH_LineEdit_PasswordCharacter",
        "SH_DialogButtons_DefaultButton",
        "SH_ToolBox_SelectedPageTitleBold",
        "SH_TabBar_PreferNoArrows",
        "SH_ScrollBar_LeftClickAbsolutePosition",
        "SH_ListViewExpand_SelectMouseType",
        "SH_UnderlineShortcut",
        "SH_SpinBox_AnimateButton",
        "SH_SpinBox_KeyPressAutoRepeatRate",
        "SH_SpinBox_ClickAutoRepeatRate",
        "SH_Menu_FillScreenWithScroll",
        "SH_ToolTipLabel_Opacity",
        "SH_DrawMenuBarSeparator",
        "SH_TitleBar_ModifyNotification",
        "SH_Button_FocusPolicy",
        "SH_MessageBox_UseBorderForButtonSpacing",
        "SH_TitleBar_AutoRaise",
        "SH_ToolButton_PopupDelay",
        "SH_FocusFrame_Mask",
        "SH_RubberBand_Mask",
        "SH_WindowFrame_Mask",
        "SH_SpinControls_DisableOnBounds",
        "SH_Dial_BackgroundRole",
        "SH_ComboBox_LayoutDirection",
        "SH_ItemView_EllipsisLocation",
        "SH_ItemView_ShowDecorationSelected",
        "SH_ItemView_ActivateItemOnSingleClick",
        "SH_ScrollBar_ContextMenu",
        "SH_ScrollBar_RollBetweenButtons",
        "SH_Slider_AbsoluteSetButtons",
        "SH_Slider_PageSetButtons",
        "SH_Menu_KeyboardSearch",
        "SH_TabBar_ElideMode",
        "SH_DialogButtonLayout",
        "SH_ComboBox_PopupFrameStyle",
        "SH_MessageBox_TextInteractionFlags",
        "SH_DialogButtonBox_ButtonsHaveIcons",
        "SH_SpellCheckUnderlineStyle",
        "SH_MessageBox_CenterButtons",
        "SH_Menu_SelectionWrap",
        "SH_ItemView_MovementWithoutUpdatingSelection",
        "SH_ToolTip_Mask",
        "SH_FocusFrame_AboveWidget",
        "SH_TextControl_FocusIndicatorTextCharFormat",
        "SH_WizardStyle",
        "SH_ItemView_ArrowKeysNavigateIntoChildren",
        "SH_Menu_Mask",
        "SH_Menu_FlashTriggeredItem",
        "SH_Menu_FadeOutOnHide",
        "SH_SpinBox_ClickAutoRepeatThreshold",
        "SH_ItemView_PaintAlternatingRowColorsForEmptyArea",
        "SH_FormLayoutWrapPolicy",
        "SH_TabWidget_DefaultTabPosition",
        "SH_ToolBar_Movable",
        "SH_FormLayoutFieldGrowthPolicy",
        "SH_FormLayoutFormAlignment",
        "SH_FormLayoutLabelAlignment",
        "SH_ItemView_DrawDelegateFrame",
        "SH_TabBar_CloseButtonPosition",
        "SH_DockWidget_ButtonsHaveFrame",
        "SH_ToolButtonStyle",
        "SH_RequestSoftwareInputPanel",
        "SH_ScrollBar_Transient",
        "SH_Menu_SupportsSections",
        "SH_ToolTip_WakeUpDelay",
        "SH_ToolTip_FallAsleepDelay",
        "SH_Widget_Animate",
        "SH_Splitter_OpaqueResize",
        "SH_ComboBox_UseNativePopup",
        "SH_LineEdit_PasswordMaskDelay",
        "SH_TabBar_ChangeCurrentDelay",
        "SH_Menu_SubMenuUniDirection",
        "SH_Menu_SubMenuUniDirectionFailCount",
        "SH_Menu_SubMenuSloppySelectOtherActions",
        "SH_Menu_SubMenuSloppyCloseTimeout",
        "SH_Menu_SubMenuResetWhenReenteringParent",
        "SH_Menu_SubMenuDontStartSloppyOnLeave",
        "SH_ItemView_ScrollMode",
        "SH_TitleBar_ShowToolTipsOnButtons",
        "SH_Widget_Animation_Duration",
        "SH_ComboBox_AllowWheelScrolling",
        "SH_SpinBox_ButtonsInsideFrame",
        "SH_SpinBox_StepModifier",
        "SH_CustomBase",
        "StandardPixmap",
        "SP_TitleBarMenuButton",
        "SP_TitleBarMinButton",
        "SP_TitleBarMaxButton",
        "SP_TitleBarCloseButton",
        "SP_TitleBarNormalButton",
        "SP_TitleBarShadeButton",
        "SP_TitleBarUnshadeButton",
        "SP_TitleBarContextHelpButton",
        "SP_DockWidgetCloseButton",
        "SP_MessageBoxInformation",
        "SP_MessageBoxWarning",
        "SP_MessageBoxCritical",
        "SP_MessageBoxQuestion",
        "SP_DesktopIcon",
        "SP_TrashIcon",
        "SP_ComputerIcon",
        "SP_DriveFDIcon",
        "SP_DriveHDIcon",
        "SP_DriveCDIcon",
        "SP_DriveDVDIcon",
        "SP_DriveNetIcon",
        "SP_DirOpenIcon",
        "SP_DirClosedIcon",
        "SP_DirLinkIcon",
        "SP_DirLinkOpenIcon",
        "SP_FileIcon",
        "SP_FileLinkIcon",
        "SP_ToolBarHorizontalExtensionButton",
        "SP_ToolBarVerticalExtensionButton",
        "SP_FileDialogStart",
        "SP_FileDialogEnd",
        "SP_FileDialogToParent",
        "SP_FileDialogNewFolder",
        "SP_FileDialogDetailedView",
        "SP_FileDialogInfoView",
        "SP_FileDialogContentsView",
        "SP_FileDialogListView",
        "SP_FileDialogBack",
        "SP_DirIcon",
        "SP_DialogOkButton",
        "SP_DialogCancelButton",
        "SP_DialogHelpButton",
        "SP_DialogOpenButton",
        "SP_DialogSaveButton",
        "SP_DialogCloseButton",
        "SP_DialogApplyButton",
        "SP_DialogResetButton",
        "SP_DialogDiscardButton",
        "SP_DialogYesButton",
        "SP_DialogNoButton",
        "SP_ArrowUp",
        "SP_ArrowDown",
        "SP_ArrowLeft",
        "SP_ArrowRight",
        "SP_ArrowBack",
        "SP_ArrowForward",
        "SP_DirHomeIcon",
        "SP_CommandLink",
        "SP_VistaShield",
        "SP_BrowserReload",
        "SP_BrowserStop",
        "SP_MediaPlay",
        "SP_MediaStop",
        "SP_MediaPause",
        "SP_MediaSkipForward",
        "SP_MediaSkipBackward",
        "SP_MediaSeekForward",
        "SP_MediaSeekBackward",
        "SP_MediaVolume",
        "SP_MediaVolumeMuted",
        "SP_LineEditClearButton",
        "SP_DialogYesToAllButton",
        "SP_DialogNoToAllButton",
        "SP_DialogSaveAllButton",
        "SP_DialogAbortButton",
        "SP_DialogRetryButton",
        "SP_DialogIgnoreButton",
        "SP_RestoreDefaultsButton",
        "SP_CustomBase"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
        // enum 'StateFlag'
        QtMocHelpers::EnumData<enum StateFlag>(1, 1, QMC::EnumFlags{}).add({
            {    2, StateFlag::State_None },
            {    3, StateFlag::State_Enabled },
            {    4, StateFlag::State_Raised },
            {    5, StateFlag::State_Sunken },
            {    6, StateFlag::State_Off },
            {    7, StateFlag::State_NoChange },
            {    8, StateFlag::State_On },
            {    9, StateFlag::State_DownArrow },
            {   10, StateFlag::State_Horizontal },
            {   11, StateFlag::State_HasFocus },
            {   12, StateFlag::State_Top },
            {   13, StateFlag::State_Bottom },
            {   14, StateFlag::State_FocusAtBorder },
            {   15, StateFlag::State_AutoRaise },
            {   16, StateFlag::State_MouseOver },
            {   17, StateFlag::State_UpArrow },
            {   18, StateFlag::State_Selected },
            {   19, StateFlag::State_Active },
            {   20, StateFlag::State_Window },
            {   21, StateFlag::State_Open },
            {   22, StateFlag::State_Children },
            {   23, StateFlag::State_Item },
            {   24, StateFlag::State_Sibling },
            {   25, StateFlag::State_Editing },
            {   26, StateFlag::State_KeyboardFocusChange },
            {   27, StateFlag::State_ReadOnly },
            {   28, StateFlag::State_Small },
            {   29, StateFlag::State_Mini },
        }),
        // enum 'PrimitiveElement'
        QtMocHelpers::EnumData<enum PrimitiveElement>(30, 30, QMC::EnumFlags{}).add({
            {   31, PrimitiveElement::PE_Frame },
            {   32, PrimitiveElement::PE_FrameDefaultButton },
            {   33, PrimitiveElement::PE_FrameDockWidget },
            {   34, PrimitiveElement::PE_FrameFocusRect },
            {   35, PrimitiveElement::PE_FrameGroupBox },
            {   36, PrimitiveElement::PE_FrameLineEdit },
            {   37, PrimitiveElement::PE_FrameMenu },
            {   38, PrimitiveElement::PE_FrameStatusBarItem },
            {   39, PrimitiveElement::PE_FrameTabWidget },
            {   40, PrimitiveElement::PE_FrameWindow },
            {   41, PrimitiveElement::PE_FrameButtonBevel },
            {   42, PrimitiveElement::PE_FrameButtonTool },
            {   43, PrimitiveElement::PE_FrameTabBarBase },
            {   44, PrimitiveElement::PE_PanelButtonCommand },
            {   45, PrimitiveElement::PE_PanelButtonBevel },
            {   46, PrimitiveElement::PE_PanelButtonTool },
            {   47, PrimitiveElement::PE_PanelMenuBar },
            {   48, PrimitiveElement::PE_PanelToolBar },
            {   49, PrimitiveElement::PE_PanelLineEdit },
            {   50, PrimitiveElement::PE_IndicatorArrowDown },
            {   51, PrimitiveElement::PE_IndicatorArrowLeft },
            {   52, PrimitiveElement::PE_IndicatorArrowRight },
            {   53, PrimitiveElement::PE_IndicatorArrowUp },
            {   54, PrimitiveElement::PE_IndicatorBranch },
            {   55, PrimitiveElement::PE_IndicatorButtonDropDown },
            {   56, PrimitiveElement::PE_IndicatorItemViewItemCheck },
            {   57, PrimitiveElement::PE_IndicatorCheckBox },
            {   58, PrimitiveElement::PE_IndicatorDockWidgetResizeHandle },
            {   59, PrimitiveElement::PE_IndicatorHeaderArrow },
            {   60, PrimitiveElement::PE_IndicatorMenuCheckMark },
            {   61, PrimitiveElement::PE_IndicatorProgressChunk },
            {   62, PrimitiveElement::PE_IndicatorRadioButton },
            {   63, PrimitiveElement::PE_IndicatorSpinDown },
            {   64, PrimitiveElement::PE_IndicatorSpinMinus },
            {   65, PrimitiveElement::PE_IndicatorSpinPlus },
            {   66, PrimitiveElement::PE_IndicatorSpinUp },
            {   67, PrimitiveElement::PE_IndicatorToolBarHandle },
            {   68, PrimitiveElement::PE_IndicatorToolBarSeparator },
            {   69, PrimitiveElement::PE_PanelTipLabel },
            {   70, PrimitiveElement::PE_IndicatorTabTear },
            {   71, PrimitiveElement::PE_IndicatorTabTearLeft },
            {   72, PrimitiveElement::PE_PanelScrollAreaCorner },
            {   73, PrimitiveElement::PE_Widget },
            {   74, PrimitiveElement::PE_IndicatorColumnViewArrow },
            {   75, PrimitiveElement::PE_IndicatorItemViewItemDrop },
            {   76, PrimitiveElement::PE_PanelItemViewItem },
            {   77, PrimitiveElement::PE_PanelItemViewRow },
            {   78, PrimitiveElement::PE_PanelStatusBar },
            {   79, PrimitiveElement::PE_IndicatorTabClose },
            {   80, PrimitiveElement::PE_PanelMenu },
            {   81, PrimitiveElement::PE_IndicatorTabTearRight },
            {   82, PrimitiveElement::PE_CustomBase },
        }),
        // enum 'ControlElement'
        QtMocHelpers::EnumData<enum ControlElement>(83, 83, QMC::EnumFlags{}).add({
            {   84, ControlElement::CE_PushButton },
            {   85, ControlElement::CE_PushButtonBevel },
            {   86, ControlElement::CE_PushButtonLabel },
            {   87, ControlElement::CE_CheckBox },
            {   88, ControlElement::CE_CheckBoxLabel },
            {   89, ControlElement::CE_RadioButton },
            {   90, ControlElement::CE_RadioButtonLabel },
            {   91, ControlElement::CE_TabBarTab },
            {   92, ControlElement::CE_TabBarTabShape },
            {   93, ControlElement::CE_TabBarTabLabel },
            {   94, ControlElement::CE_ProgressBar },
            {   95, ControlElement::CE_ProgressBarGroove },
            {   96, ControlElement::CE_ProgressBarContents },
            {   97, ControlElement::CE_ProgressBarLabel },
            {   98, ControlElement::CE_MenuItem },
            {   99, ControlElement::CE_MenuScroller },
            {  100, ControlElement::CE_MenuVMargin },
            {  101, ControlElement::CE_MenuHMargin },
            {  102, ControlElement::CE_MenuTearoff },
            {  103, ControlElement::CE_MenuEmptyArea },
            {  104, ControlElement::CE_MenuBarItem },
            {  105, ControlElement::CE_MenuBarEmptyArea },
            {  106, ControlElement::CE_ToolButtonLabel },
            {  107, ControlElement::CE_Header },
            {  108, ControlElement::CE_HeaderSection },
            {  109, ControlElement::CE_HeaderLabel },
            {  110, ControlElement::CE_ToolBoxTab },
            {  111, ControlElement::CE_SizeGrip },
            {  112, ControlElement::CE_Splitter },
            {  113, ControlElement::CE_RubberBand },
            {  114, ControlElement::CE_DockWidgetTitle },
            {  115, ControlElement::CE_ScrollBarAddLine },
            {  116, ControlElement::CE_ScrollBarSubLine },
            {  117, ControlElement::CE_ScrollBarAddPage },
            {  118, ControlElement::CE_ScrollBarSubPage },
            {  119, ControlElement::CE_ScrollBarSlider },
            {  120, ControlElement::CE_ScrollBarFirst },
            {  121, ControlElement::CE_ScrollBarLast },
            {  122, ControlElement::CE_FocusFrame },
            {  123, ControlElement::CE_ComboBoxLabel },
            {  124, ControlElement::CE_ToolBar },
            {  125, ControlElement::CE_ToolBoxTabShape },
            {  126, ControlElement::CE_ToolBoxTabLabel },
            {  127, ControlElement::CE_HeaderEmptyArea },
            {  128, ControlElement::CE_ColumnViewGrip },
            {  129, ControlElement::CE_ItemViewItem },
            {  130, ControlElement::CE_ShapedFrame },
            {  131, ControlElement::CE_CustomBase },
        }),
        // enum 'SubElement'
        QtMocHelpers::EnumData<enum SubElement>(132, 132, QMC::EnumFlags{}).add({
            {  133, SubElement::SE_PushButtonContents },
            {  134, SubElement::SE_PushButtonFocusRect },
            {  135, SubElement::SE_CheckBoxIndicator },
            {  136, SubElement::SE_CheckBoxContents },
            {  137, SubElement::SE_CheckBoxFocusRect },
            {  138, SubElement::SE_CheckBoxClickRect },
            {  139, SubElement::SE_RadioButtonIndicator },
            {  140, SubElement::SE_RadioButtonContents },
            {  141, SubElement::SE_RadioButtonFocusRect },
            {  142, SubElement::SE_RadioButtonClickRect },
            {  143, SubElement::SE_ComboBoxFocusRect },
            {  144, SubElement::SE_SliderFocusRect },
            {  145, SubElement::SE_ProgressBarGroove },
            {  146, SubElement::SE_ProgressBarContents },
            {  147, SubElement::SE_ProgressBarLabel },
            {  148, SubElement::SE_ToolBoxTabContents },
            {  149, SubElement::SE_HeaderLabel },
            {  150, SubElement::SE_HeaderArrow },
            {  151, SubElement::SE_TabWidgetTabBar },
            {  152, SubElement::SE_TabWidgetTabPane },
            {  153, SubElement::SE_TabWidgetTabContents },
            {  154, SubElement::SE_TabWidgetLeftCorner },
            {  155, SubElement::SE_TabWidgetRightCorner },
            {  156, SubElement::SE_ItemViewItemCheckIndicator },
            {  157, SubElement::SE_TabBarTearIndicator },
            {  158, SubElement::SE_TabBarTearIndicatorLeft },
            {  159, SubElement::SE_TreeViewDisclosureItem },
            {  160, SubElement::SE_LineEditContents },
            {  161, SubElement::SE_FrameContents },
            {  162, SubElement::SE_DockWidgetCloseButton },
            {  163, SubElement::SE_DockWidgetFloatButton },
            {  164, SubElement::SE_DockWidgetTitleBarText },
            {  165, SubElement::SE_DockWidgetIcon },
            {  166, SubElement::SE_CheckBoxLayoutItem },
            {  167, SubElement::SE_ComboBoxLayoutItem },
            {  168, SubElement::SE_DateTimeEditLayoutItem },
            {  169, SubElement::SE_LabelLayoutItem },
            {  170, SubElement::SE_ProgressBarLayoutItem },
            {  171, SubElement::SE_PushButtonLayoutItem },
            {  172, SubElement::SE_RadioButtonLayoutItem },
            {  173, SubElement::SE_SliderLayoutItem },
            {  174, SubElement::SE_ScrollBarLayoutItem },
            {  175, SubElement::SE_SpinBoxLayoutItem },
            {  176, SubElement::SE_ToolButtonLayoutItem },
            {  177, SubElement::SE_SearchFieldLayoutItem },
            {  178, SubElement::SE_FrameLayoutItem },
            {  179, SubElement::SE_GroupBoxLayoutItem },
            {  180, SubElement::SE_TabWidgetLayoutItem },
            {  181, SubElement::SE_ItemViewItemDecoration },
            {  182, SubElement::SE_ItemViewItemText },
            {  183, SubElement::SE_ItemViewItemFocusRect },
            {  184, SubElement::SE_TabBarTabLeftButton },
            {  185, SubElement::SE_TabBarTabRightButton },
            {  186, SubElement::SE_TabBarTabText },
            {  187, SubElement::SE_ShapedFrameContents },
            {  188, SubElement::SE_ToolBarHandle },
            {  189, SubElement::SE_TabBarScrollLeftButton },
            {  190, SubElement::SE_TabBarScrollRightButton },
            {  191, SubElement::SE_TabBarTearIndicatorRight },
            {  192, SubElement::SE_CustomBase },
        }),
        // enum 'ComplexControl'
        QtMocHelpers::EnumData<enum ComplexControl>(193, 193, QMC::EnumFlags{}).add({
            {  194, ComplexControl::CC_SpinBox },
            {  195, ComplexControl::CC_ComboBox },
            {  196, ComplexControl::CC_ScrollBar },
            {  197, ComplexControl::CC_Slider },
            {  198, ComplexControl::CC_ToolButton },
            {  199, ComplexControl::CC_TitleBar },
            {  200, ComplexControl::CC_Dial },
            {  201, ComplexControl::CC_GroupBox },
            {  202, ComplexControl::CC_MdiControls },
            {  203, ComplexControl::CC_SearchField },
            {  204, ComplexControl::CC_CustomBase },
        }),
        // enum 'SubControl'
        QtMocHelpers::EnumData<enum SubControl>(205, 205, QMC::EnumFlags{}).add({
            {  206, SubControl::SC_None },
            {  207, SubControl::SC_ScrollBarAddLine },
            {  208, SubControl::SC_ScrollBarSubLine },
            {  209, SubControl::SC_ScrollBarAddPage },
            {  210, SubControl::SC_ScrollBarSubPage },
            {  211, SubControl::SC_ScrollBarFirst },
            {  212, SubControl::SC_ScrollBarLast },
            {  213, SubControl::SC_ScrollBarSlider },
            {  214, SubControl::SC_ScrollBarGroove },
            {  215, SubControl::SC_SpinBoxUp },
            {  216, SubControl::SC_SpinBoxDown },
            {  217, SubControl::SC_SpinBoxFrame },
            {  218, SubControl::SC_SpinBoxEditField },
            {  219, SubControl::SC_ComboBoxFrame },
            {  220, SubControl::SC_ComboBoxEditField },
            {  221, SubControl::SC_ComboBoxArrow },
            {  222, SubControl::SC_ComboBoxListBoxPopup },
            {  223, SubControl::SC_SearchFieldSearch },
            {  224, SubControl::SC_SearchFieldClear },
            {  225, SubControl::SC_SearchFieldFrame },
            {  226, SubControl::SC_SearchFieldEditField },
            {  227, SubControl::SC_SearchFieldPopup },
            {  228, SubControl::SC_SliderGroove },
            {  229, SubControl::SC_SliderHandle },
            {  230, SubControl::SC_SliderTickmarks },
            {  231, SubControl::SC_ToolButton },
            {  232, SubControl::SC_ToolButtonMenu },
            {  233, SubControl::SC_TitleBarSysMenu },
            {  234, SubControl::SC_TitleBarMinButton },
            {  235, SubControl::SC_TitleBarMaxButton },
            {  236, SubControl::SC_TitleBarCloseButton },
            {  237, SubControl::SC_TitleBarNormalButton },
            {  238, SubControl::SC_TitleBarShadeButton },
            {  239, SubControl::SC_TitleBarUnshadeButton },
            {  240, SubControl::SC_TitleBarContextHelpButton },
            {  241, SubControl::SC_TitleBarLabel },
            {  242, SubControl::SC_DialGroove },
            {  243, SubControl::SC_DialHandle },
            {  244, SubControl::SC_DialTickmarks },
            {  245, SubControl::SC_GroupBoxCheckBox },
            {  246, SubControl::SC_GroupBoxLabel },
            {  247, SubControl::SC_GroupBoxContents },
            {  248, SubControl::SC_GroupBoxFrame },
            {  249, SubControl::SC_MdiMinButton },
            {  250, SubControl::SC_MdiNormalButton },
            {  251, SubControl::SC_MdiCloseButton },
            {  252, SubControl::SC_CustomBase },
            {  253, SubControl::SC_All },
        }),
        // enum 'PixelMetric'
        QtMocHelpers::EnumData<enum PixelMetric>(254, 254, QMC::EnumFlags{}).add({
            {  255, PixelMetric::PM_ButtonMargin },
            {  256, PixelMetric::PM_ButtonDefaultIndicator },
            {  257, PixelMetric::PM_MenuButtonIndicator },
            {  258, PixelMetric::PM_ButtonShiftHorizontal },
            {  259, PixelMetric::PM_ButtonShiftVertical },
            {  260, PixelMetric::PM_DefaultFrameWidth },
            {  261, PixelMetric::PM_SpinBoxFrameWidth },
            {  262, PixelMetric::PM_ComboBoxFrameWidth },
            {  263, PixelMetric::PM_SearchFieldFrameWidth },
            {  264, PixelMetric::PM_MaximumDragDistance },
            {  265, PixelMetric::PM_ScrollBarExtent },
            {  266, PixelMetric::PM_ScrollBarSliderMin },
            {  267, PixelMetric::PM_SliderThickness },
            {  268, PixelMetric::PM_SliderControlThickness },
            {  269, PixelMetric::PM_SliderLength },
            {  270, PixelMetric::PM_SliderTickmarkOffset },
            {  271, PixelMetric::PM_SliderSpaceAvailable },
            {  272, PixelMetric::PM_DockWidgetSeparatorExtent },
            {  273, PixelMetric::PM_DockWidgetHandleExtent },
            {  274, PixelMetric::PM_DockWidgetFrameWidth },
            {  275, PixelMetric::PM_TabBarTabOverlap },
            {  276, PixelMetric::PM_TabBarTabHSpace },
            {  277, PixelMetric::PM_TabBarTabVSpace },
            {  278, PixelMetric::PM_TabBarBaseHeight },
            {  279, PixelMetric::PM_TabBarBaseOverlap },
            {  280, PixelMetric::PM_ProgressBarChunkWidth },
            {  281, PixelMetric::PM_SplitterWidth },
            {  282, PixelMetric::PM_TitleBarHeight },
            {  283, PixelMetric::PM_MenuScrollerHeight },
            {  284, PixelMetric::PM_MenuHMargin },
            {  285, PixelMetric::PM_MenuVMargin },
            {  286, PixelMetric::PM_MenuPanelWidth },
            {  287, PixelMetric::PM_MenuTearoffHeight },
            {  288, PixelMetric::PM_MenuDesktopFrameWidth },
            {  289, PixelMetric::PM_MenuBarPanelWidth },
            {  290, PixelMetric::PM_MenuBarItemSpacing },
            {  291, PixelMetric::PM_MenuBarVMargin },
            {  292, PixelMetric::PM_MenuBarHMargin },
            {  293, PixelMetric::PM_IndicatorWidth },
            {  294, PixelMetric::PM_IndicatorHeight },
            {  295, PixelMetric::PM_ExclusiveIndicatorWidth },
            {  296, PixelMetric::PM_ExclusiveIndicatorHeight },
            {  297, PixelMetric::PM_DialogButtonsSeparator },
            {  298, PixelMetric::PM_DialogButtonsButtonWidth },
            {  299, PixelMetric::PM_DialogButtonsButtonHeight },
            {  300, PixelMetric::PM_MdiSubWindowFrameWidth },
            {  301, PixelMetric::PM_MdiSubWindowMinimizedWidth },
            {  302, PixelMetric::PM_HeaderMargin },
            {  303, PixelMetric::PM_HeaderMarkSize },
            {  304, PixelMetric::PM_HeaderGripMargin },
            {  305, PixelMetric::PM_TabBarTabShiftHorizontal },
            {  306, PixelMetric::PM_TabBarTabShiftVertical },
            {  307, PixelMetric::PM_TabBarScrollButtonWidth },
            {  308, PixelMetric::PM_ToolBarFrameWidth },
            {  309, PixelMetric::PM_ToolBarHandleExtent },
            {  310, PixelMetric::PM_ToolBarItemSpacing },
            {  311, PixelMetric::PM_ToolBarItemMargin },
            {  312, PixelMetric::PM_ToolBarSeparatorExtent },
            {  313, PixelMetric::PM_ToolBarExtensionExtent },
            {  314, PixelMetric::PM_SpinBoxSliderHeight },
            {  315, PixelMetric::PM_DefaultTopLevelMargin },
            {  316, PixelMetric::PM_DefaultChildMargin },
            {  317, PixelMetric::PM_DefaultLayoutSpacing },
            {  318, PixelMetric::PM_ToolBarIconSize },
            {  319, PixelMetric::PM_ListViewIconSize },
            {  320, PixelMetric::PM_IconViewIconSize },
            {  321, PixelMetric::PM_SmallIconSize },
            {  322, PixelMetric::PM_LargeIconSize },
            {  323, PixelMetric::PM_FocusFrameVMargin },
            {  324, PixelMetric::PM_FocusFrameHMargin },
            {  325, PixelMetric::PM_ToolTipLabelFrameWidth },
            {  326, PixelMetric::PM_CheckBoxLabelSpacing },
            {  327, PixelMetric::PM_TabBarIconSize },
            {  328, PixelMetric::PM_SizeGripSize },
            {  329, PixelMetric::PM_DockWidgetTitleMargin },
            {  330, PixelMetric::PM_MessageBoxIconSize },
            {  331, PixelMetric::PM_ButtonIconSize },
            {  332, PixelMetric::PM_DockWidgetTitleBarButtonMargin },
            {  333, PixelMetric::PM_RadioButtonLabelSpacing },
            {  334, PixelMetric::PM_LayoutLeftMargin },
            {  335, PixelMetric::PM_LayoutTopMargin },
            {  336, PixelMetric::PM_LayoutRightMargin },
            {  337, PixelMetric::PM_LayoutBottomMargin },
            {  338, PixelMetric::PM_LayoutHorizontalSpacing },
            {  339, PixelMetric::PM_LayoutVerticalSpacing },
            {  340, PixelMetric::PM_TabBar_ScrollButtonOverlap },
            {  341, PixelMetric::PM_TextCursorWidth },
            {  342, PixelMetric::PM_TabCloseIndicatorWidth },
            {  343, PixelMetric::PM_TabCloseIndicatorHeight },
            {  344, PixelMetric::PM_ScrollView_ScrollBarSpacing },
            {  345, PixelMetric::PM_ScrollView_ScrollBarOverlap },
            {  346, PixelMetric::PM_SubMenuOverlap },
            {  347, PixelMetric::PM_TreeViewIndentation },
            {  348, PixelMetric::PM_HeaderDefaultSectionSizeHorizontal },
            {  349, PixelMetric::PM_HeaderDefaultSectionSizeVertical },
            {  350, PixelMetric::PM_TitleBarButtonIconSize },
            {  351, PixelMetric::PM_TitleBarButtonSize },
            {  352, PixelMetric::PM_PushButtonFocusFrameRadius },
            {  353, PixelMetric::PM_CheckBoxFocusFrameRadius },
            {  354, PixelMetric::PM_ComboBoxFocusFrameRadius },
            {  355, PixelMetric::PM_DialFocusFrameRadius },
            {  356, PixelMetric::PM_RadioButtonFocusFrameRadius },
            {  357, PixelMetric::PM_SearchFieldFocusFrameRadius },
            {  358, PixelMetric::PM_SliderFocusFrameRadius },
            {  359, PixelMetric::PM_SpinBoxFocusFrameRadius },
            {  360, PixelMetric::PM_TextAreaFocusFrameRadius },
            {  361, PixelMetric::PM_TextFieldFocusFrameRadius },
            {  362, PixelMetric::PM_CustomBase },
        }),
        // enum 'ContentsType'
        QtMocHelpers::EnumData<enum ContentsType>(363, 363, QMC::EnumFlags{}).add({
            {  364, ContentsType::CT_PushButton },
            {  365, ContentsType::CT_CheckBox },
            {  366, ContentsType::CT_RadioButton },
            {  367, ContentsType::CT_ToolButton },
            {  368, ContentsType::CT_ComboBox },
            {  369, ContentsType::CT_Splitter },
            {  370, ContentsType::CT_ProgressBar },
            {  371, ContentsType::CT_MenuItem },
            {  372, ContentsType::CT_MenuBarItem },
            {  373, ContentsType::CT_MenuBar },
            {  374, ContentsType::CT_Menu },
            {  375, ContentsType::CT_TabBarTab },
            {  376, ContentsType::CT_Slider },
            {  377, ContentsType::CT_Dial },
            {  378, ContentsType::CT_ScrollBar },
            {  379, ContentsType::CT_LineEdit },
            {  380, ContentsType::CT_SpinBox },
            {  381, ContentsType::CT_SizeGrip },
            {  382, ContentsType::CT_SearchField },
            {  383, ContentsType::CT_TabWidget },
            {  384, ContentsType::CT_DialogButtons },
            {  385, ContentsType::CT_HeaderSection },
            {  386, ContentsType::CT_GroupBox },
            {  387, ContentsType::CT_MdiControls },
            {  388, ContentsType::CT_ItemViewItem },
            {  389, ContentsType::CT_Frame },
            {  390, ContentsType::CT_CustomBase },
        }),
        // enum 'RequestSoftwareInputPanel'
        QtMocHelpers::EnumData<enum RequestSoftwareInputPanel>(391, 391, QMC::EnumFlags{}).add({
            {  392, RequestSoftwareInputPanel::RSIP_OnMouseClickAndAlreadyFocused },
            {  393, RequestSoftwareInputPanel::RSIP_OnMouseClick },
        }),
        // enum 'StyleHint'
        QtMocHelpers::EnumData<enum StyleHint>(394, 394, QMC::EnumFlags{}).add({
            {  395, StyleHint::SH_EtchDisabledText },
            {  396, StyleHint::SH_DitherDisabledText },
            {  397, StyleHint::SH_ScrollBar_MiddleClickAbsolutePosition },
            {  398, StyleHint::SH_ScrollBar_ScrollWhenPointerLeavesControl },
            {  399, StyleHint::SH_TabBar_SelectMouseType },
            {  400, StyleHint::SH_TabBar_Alignment },
            {  401, StyleHint::SH_Header_ArrowAlignment },
            {  402, StyleHint::SH_Slider_SnapToValue },
            {  403, StyleHint::SH_Slider_SloppyKeyEvents },
            {  404, StyleHint::SH_ProgressDialog_CenterCancelButton },
            {  405, StyleHint::SH_ProgressDialog_TextLabelAlignment },
            {  406, StyleHint::SH_PrintDialog_RightAlignButtons },
            {  407, StyleHint::SH_MainWindow_SpaceBelowMenuBar },
            {  408, StyleHint::SH_FontDialog_SelectAssociatedText },
            {  409, StyleHint::SH_Menu_AllowActiveAndDisabled },
            {  410, StyleHint::SH_Menu_SpaceActivatesItem },
            {  411, StyleHint::SH_Menu_SubMenuPopupDelay },
            {  412, StyleHint::SH_ScrollView_FrameOnlyAroundContents },
            {  413, StyleHint::SH_MenuBar_AltKeyNavigation },
            {  414, StyleHint::SH_ComboBox_ListMouseTracking },
            {  415, StyleHint::SH_Menu_MouseTracking },
            {  416, StyleHint::SH_MenuBar_MouseTracking },
            {  417, StyleHint::SH_ItemView_ChangeHighlightOnFocus },
            {  418, StyleHint::SH_Widget_ShareActivation },
            {  419, StyleHint::SH_Workspace_FillSpaceOnMaximize },
            {  420, StyleHint::SH_ComboBox_Popup },
            {  421, StyleHint::SH_TitleBar_NoBorder },
            {  422, StyleHint::SH_Slider_StopMouseOverSlider },
            {  423, StyleHint::SH_BlinkCursorWhenTextSelected },
            {  424, StyleHint::SH_RichText_FullWidthSelection },
            {  425, StyleHint::SH_Menu_Scrollable },
            {  426, StyleHint::SH_GroupBox_TextLabelVerticalAlignment },
            {  427, StyleHint::SH_GroupBox_TextLabelColor },
            {  428, StyleHint::SH_Menu_SloppySubMenus },
            {  429, StyleHint::SH_Table_GridLineColor },
            {  430, StyleHint::SH_LineEdit_PasswordCharacter },
            {  431, StyleHint::SH_DialogButtons_DefaultButton },
            {  432, StyleHint::SH_ToolBox_SelectedPageTitleBold },
            {  433, StyleHint::SH_TabBar_PreferNoArrows },
            {  434, StyleHint::SH_ScrollBar_LeftClickAbsolutePosition },
            {  435, StyleHint::SH_ListViewExpand_SelectMouseType },
            {  436, StyleHint::SH_UnderlineShortcut },
            {  437, StyleHint::SH_SpinBox_AnimateButton },
            {  438, StyleHint::SH_SpinBox_KeyPressAutoRepeatRate },
            {  439, StyleHint::SH_SpinBox_ClickAutoRepeatRate },
            {  440, StyleHint::SH_Menu_FillScreenWithScroll },
            {  441, StyleHint::SH_ToolTipLabel_Opacity },
            {  442, StyleHint::SH_DrawMenuBarSeparator },
            {  443, StyleHint::SH_TitleBar_ModifyNotification },
            {  444, StyleHint::SH_Button_FocusPolicy },
            {  445, StyleHint::SH_MessageBox_UseBorderForButtonSpacing },
            {  446, StyleHint::SH_TitleBar_AutoRaise },
            {  447, StyleHint::SH_ToolButton_PopupDelay },
            {  448, StyleHint::SH_FocusFrame_Mask },
            {  449, StyleHint::SH_RubberBand_Mask },
            {  450, StyleHint::SH_WindowFrame_Mask },
            {  451, StyleHint::SH_SpinControls_DisableOnBounds },
            {  452, StyleHint::SH_Dial_BackgroundRole },
            {  453, StyleHint::SH_ComboBox_LayoutDirection },
            {  454, StyleHint::SH_ItemView_EllipsisLocation },
            {  455, StyleHint::SH_ItemView_ShowDecorationSelected },
            {  456, StyleHint::SH_ItemView_ActivateItemOnSingleClick },
            {  457, StyleHint::SH_ScrollBar_ContextMenu },
            {  458, StyleHint::SH_ScrollBar_RollBetweenButtons },
            {  459, StyleHint::SH_Slider_AbsoluteSetButtons },
            {  460, StyleHint::SH_Slider_PageSetButtons },
            {  461, StyleHint::SH_Menu_KeyboardSearch },
            {  462, StyleHint::SH_TabBar_ElideMode },
            {  463, StyleHint::SH_DialogButtonLayout },
            {  464, StyleHint::SH_ComboBox_PopupFrameStyle },
            {  465, StyleHint::SH_MessageBox_TextInteractionFlags },
            {  466, StyleHint::SH_DialogButtonBox_ButtonsHaveIcons },
            {  467, StyleHint::SH_SpellCheckUnderlineStyle },
            {  468, StyleHint::SH_MessageBox_CenterButtons },
            {  469, StyleHint::SH_Menu_SelectionWrap },
            {  470, StyleHint::SH_ItemView_MovementWithoutUpdatingSelection },
            {  471, StyleHint::SH_ToolTip_Mask },
            {  472, StyleHint::SH_FocusFrame_AboveWidget },
            {  473, StyleHint::SH_TextControl_FocusIndicatorTextCharFormat },
            {  474, StyleHint::SH_WizardStyle },
            {  475, StyleHint::SH_ItemView_ArrowKeysNavigateIntoChildren },
            {  476, StyleHint::SH_Menu_Mask },
            {  477, StyleHint::SH_Menu_FlashTriggeredItem },
            {  478, StyleHint::SH_Menu_FadeOutOnHide },
            {  479, StyleHint::SH_SpinBox_ClickAutoRepeatThreshold },
            {  480, StyleHint::SH_ItemView_PaintAlternatingRowColorsForEmptyArea },
            {  481, StyleHint::SH_FormLayoutWrapPolicy },
            {  482, StyleHint::SH_TabWidget_DefaultTabPosition },
            {  483, StyleHint::SH_ToolBar_Movable },
            {  484, StyleHint::SH_FormLayoutFieldGrowthPolicy },
            {  485, StyleHint::SH_FormLayoutFormAlignment },
            {  486, StyleHint::SH_FormLayoutLabelAlignment },
            {  487, StyleHint::SH_ItemView_DrawDelegateFrame },
            {  488, StyleHint::SH_TabBar_CloseButtonPosition },
            {  489, StyleHint::SH_DockWidget_ButtonsHaveFrame },
            {  490, StyleHint::SH_ToolButtonStyle },
            {  491, StyleHint::SH_RequestSoftwareInputPanel },
            {  492, StyleHint::SH_ScrollBar_Transient },
            {  493, StyleHint::SH_Menu_SupportsSections },
            {  494, StyleHint::SH_ToolTip_WakeUpDelay },
            {  495, StyleHint::SH_ToolTip_FallAsleepDelay },
            {  496, StyleHint::SH_Widget_Animate },
            {  497, StyleHint::SH_Splitter_OpaqueResize },
            {  498, StyleHint::SH_ComboBox_UseNativePopup },
            {  499, StyleHint::SH_LineEdit_PasswordMaskDelay },
            {  500, StyleHint::SH_TabBar_ChangeCurrentDelay },
            {  501, StyleHint::SH_Menu_SubMenuUniDirection },
            {  502, StyleHint::SH_Menu_SubMenuUniDirectionFailCount },
            {  503, StyleHint::SH_Menu_SubMenuSloppySelectOtherActions },
            {  504, StyleHint::SH_Menu_SubMenuSloppyCloseTimeout },
            {  505, StyleHint::SH_Menu_SubMenuResetWhenReenteringParent },
            {  506, StyleHint::SH_Menu_SubMenuDontStartSloppyOnLeave },
            {  507, StyleHint::SH_ItemView_ScrollMode },
            {  508, StyleHint::SH_TitleBar_ShowToolTipsOnButtons },
            {  509, StyleHint::SH_Widget_Animation_Duration },
            {  510, StyleHint::SH_ComboBox_AllowWheelScrolling },
            {  511, StyleHint::SH_SpinBox_ButtonsInsideFrame },
            {  512, StyleHint::SH_SpinBox_StepModifier },
            {  513, StyleHint::SH_CustomBase },
        }),
        // enum 'StandardPixmap'
        QtMocHelpers::EnumData<enum StandardPixmap>(514, 514, QMC::EnumFlags{}).add({
            {  515, StandardPixmap::SP_TitleBarMenuButton },
            {  516, StandardPixmap::SP_TitleBarMinButton },
            {  517, StandardPixmap::SP_TitleBarMaxButton },
            {  518, StandardPixmap::SP_TitleBarCloseButton },
            {  519, StandardPixmap::SP_TitleBarNormalButton },
            {  520, StandardPixmap::SP_TitleBarShadeButton },
            {  521, StandardPixmap::SP_TitleBarUnshadeButton },
            {  522, StandardPixmap::SP_TitleBarContextHelpButton },
            {  523, StandardPixmap::SP_DockWidgetCloseButton },
            {  524, StandardPixmap::SP_MessageBoxInformation },
            {  525, StandardPixmap::SP_MessageBoxWarning },
            {  526, StandardPixmap::SP_MessageBoxCritical },
            {  527, StandardPixmap::SP_MessageBoxQuestion },
            {  528, StandardPixmap::SP_DesktopIcon },
            {  529, StandardPixmap::SP_TrashIcon },
            {  530, StandardPixmap::SP_ComputerIcon },
            {  531, StandardPixmap::SP_DriveFDIcon },
            {  532, StandardPixmap::SP_DriveHDIcon },
            {  533, StandardPixmap::SP_DriveCDIcon },
            {  534, StandardPixmap::SP_DriveDVDIcon },
            {  535, StandardPixmap::SP_DriveNetIcon },
            {  536, StandardPixmap::SP_DirOpenIcon },
            {  537, StandardPixmap::SP_DirClosedIcon },
            {  538, StandardPixmap::SP_DirLinkIcon },
            {  539, StandardPixmap::SP_DirLinkOpenIcon },
            {  540, StandardPixmap::SP_FileIcon },
            {  541, StandardPixmap::SP_FileLinkIcon },
            {  542, StandardPixmap::SP_ToolBarHorizontalExtensionButton },
            {  543, StandardPixmap::SP_ToolBarVerticalExtensionButton },
            {  544, StandardPixmap::SP_FileDialogStart },
            {  545, StandardPixmap::SP_FileDialogEnd },
            {  546, StandardPixmap::SP_FileDialogToParent },
            {  547, StandardPixmap::SP_FileDialogNewFolder },
            {  548, StandardPixmap::SP_FileDialogDetailedView },
            {  549, StandardPixmap::SP_FileDialogInfoView },
            {  550, StandardPixmap::SP_FileDialogContentsView },
            {  551, StandardPixmap::SP_FileDialogListView },
            {  552, StandardPixmap::SP_FileDialogBack },
            {  553, StandardPixmap::SP_DirIcon },
            {  554, StandardPixmap::SP_DialogOkButton },
            {  555, StandardPixmap::SP_DialogCancelButton },
            {  556, StandardPixmap::SP_DialogHelpButton },
            {  557, StandardPixmap::SP_DialogOpenButton },
            {  558, StandardPixmap::SP_DialogSaveButton },
            {  559, StandardPixmap::SP_DialogCloseButton },
            {  560, StandardPixmap::SP_DialogApplyButton },
            {  561, StandardPixmap::SP_DialogResetButton },
            {  562, StandardPixmap::SP_DialogDiscardButton },
            {  563, StandardPixmap::SP_DialogYesButton },
            {  564, StandardPixmap::SP_DialogNoButton },
            {  565, StandardPixmap::SP_ArrowUp },
            {  566, StandardPixmap::SP_ArrowDown },
            {  567, StandardPixmap::SP_ArrowLeft },
            {  568, StandardPixmap::SP_ArrowRight },
            {  569, StandardPixmap::SP_ArrowBack },
            {  570, StandardPixmap::SP_ArrowForward },
            {  571, StandardPixmap::SP_DirHomeIcon },
            {  572, StandardPixmap::SP_CommandLink },
            {  573, StandardPixmap::SP_VistaShield },
            {  574, StandardPixmap::SP_BrowserReload },
            {  575, StandardPixmap::SP_BrowserStop },
            {  576, StandardPixmap::SP_MediaPlay },
            {  577, StandardPixmap::SP_MediaStop },
            {  578, StandardPixmap::SP_MediaPause },
            {  579, StandardPixmap::SP_MediaSkipForward },
            {  580, StandardPixmap::SP_MediaSkipBackward },
            {  581, StandardPixmap::SP_MediaSeekForward },
            {  582, StandardPixmap::SP_MediaSeekBackward },
            {  583, StandardPixmap::SP_MediaVolume },
            {  584, StandardPixmap::SP_MediaVolumeMuted },
            {  585, StandardPixmap::SP_LineEditClearButton },
            {  586, StandardPixmap::SP_DialogYesToAllButton },
            {  587, StandardPixmap::SP_DialogNoToAllButton },
            {  588, StandardPixmap::SP_DialogSaveAllButton },
            {  589, StandardPixmap::SP_DialogAbortButton },
            {  590, StandardPixmap::SP_DialogRetryButton },
            {  591, StandardPixmap::SP_DialogIgnoreButton },
            {  592, StandardPixmap::SP_RestoreDefaultsButton },
            {  593, StandardPixmap::SP_CustomBase },
        }),
    };
    return QtMocHelpers::metaObjectData<QStyle, qt_meta_tag_ZN4QQC26QStyleE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QQC2::QStyle::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN4QQC26QStyleE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN4QQC26QStyleE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN4QQC26QStyleE_t>.metaTypes,
    nullptr
} };

void QQC2::QStyle::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QStyle *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QQC2::QStyle::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QQC2::QStyle::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN4QQC26QStyleE_t>.strings))
        return static_cast<void*>(this);
    return QObject::qt_metacast(_clname);
}

int QQC2::QStyle::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP
//  -----------------------------------------------------------------------
#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  const QMetaObject *QQC2::QStyle::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK4QQC26QStyle10metaObjectEv(
    const QQC2::QStyle *self) {
  return self->metaObject();
}

//  QStylePrivate *QQC2::QStyle::d_func()
extern "C" Q_DECL_EXPORT
QQC2::QStylePrivate *ritual_ZN4QQC26QStyle6d_funcEv(QQC2::QStyle *self) {
  return self->d_func();
}

//  const QStylePrivate *QQC2::QStyle::d_func() const
extern "C" Q_DECL_EXPORT
const QQC2::QStylePrivate *ritual_ZNK4QQC26QStyle6d_funcEv(
    const QQC2::QStyle *self) {
  return self->d_func();
}

//  QQC2::QStyle::~QStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC26QStyleD1Ev(QQC2::QStyle *self) {
  delete self;
}

//  QRect QQC2::QStyle::itemTextRect(const QFontMetrics &fm, const QRect &r,
//      int flags, bool enabled, const QString &text) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK4QQC26QStyle12itemTextRectERK12QFontMetricsRK5QRectibRK7QString(
    const QQC2::QStyle *self,
    const QFontMetrics *fm,
    const QRect *r,
    int flags,
    bool enabled,
    const QString *text) {
  return new QRect(self->itemTextRect(*fm, *r, flags, enabled, *text));
}

//  QRect QQC2::QStyle::itemPixmapRect(const QRect &r, int flags, const
//      QPixmap &pixmap) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK4QQC26QStyle14itemPixmapRectERK5QRectiRK7QPixmap(
    const QQC2::QStyle *self,
    const QRect *r,
    int flags,
    const QPixmap *pixmap) {
  return new QRect(self->itemPixmapRect(*r, flags, *pixmap));
}

//  QRect QQC2::QStyle::subElementRect(SubElement subElement, const
//      QStyleOption *option) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK4QQC26QStyle14subElementRectENS0_10SubElementEPKNS_12QStyleOptionE(
    const QQC2::QStyle *self,
    QQC2::QStyle::SubElement subElement,
    const QQC2::QStyleOption *option) {
  return new QRect(self->subElementRect(subElement, option));
}

//  QRect QQC2::QStyle::subControlRect(ComplexControl cc, const
//      QStyleOptionComplex *opt, SubControl sc) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK4QQC26QStyle14subControlRectENS0_14ComplexControlEPKNS_19QStyleOptionComplexENS0_10SubControlE(
    const QQC2::QStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    QQC2::QStyle::SubControl sc) {
  return new QRect(self->subControlRect(cc, opt, sc));
}

//  QSize QQC2::QStyle::sizeFromContents(ContentsType ct, const QStyleOption
//      *opt, const QSize &contentsSize) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK4QQC26QStyle16sizeFromContentsENS0_12ContentsTypeEPKNS_12QStyleOptionERK5QSize(
    const QQC2::QStyle *self,
    QQC2::QStyle::ContentsType ct,
    const QQC2::QStyleOption *opt,
    const QSize *contentsSize) {
  return new QSize(self->sizeFromContents(ct, opt, *contentsSize));
}

//  QFont QQC2::QStyle::font(ControlElement element, const QStyle::State
//      state) const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK4QQC26QStyle4fontENS0_14ControlElementE6QFlagsINS0_9StateFlagEE(
    const QQC2::QStyle *self,
    QQC2::QStyle::ControlElement element,
    int state) {
  return new QFont(
      self->font(
          element,
          QFlags<QQC2::QStyle::StateFlag>::fromInt(state)));
}

//  QMargins QQC2::QStyle::ninePatchMargins(ControlElement ce, const
//      QStyleOption *opt, const QSize &imageSize) const
extern "C" Q_DECL_EXPORT
QMargins *ritual_ZNK4QQC26QStyle16ninePatchMarginsENS0_14ControlElementEPKNS_12QStyleOptionERK5QSize(
    const QQC2::QStyle *self,
    QQC2::QStyle::ControlElement ce,
    const QQC2::QStyleOption *opt,
    const QSize *imageSize) {
  return new QMargins(self->ninePatchMargins(ce, opt, *imageSize));
}

//  QMargins QQC2::QStyle::ninePatchMargins(ComplexControl cc, const
//      QStyleOptionComplex *opt, const QSize &imageSize) const
extern "C" Q_DECL_EXPORT
QMargins *ritual_ZNK4QQC26QStyle16ninePatchMarginsENS0_14ComplexControlEPKNS_19QStyleOptionComplexERK5QSize(
    const QQC2::QStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    const QSize *imageSize) {
  return new QMargins(self->ninePatchMargins(cc, opt, *imageSize));
}

//  SubControl QQC2::QStyle::hitTestComplexControl(ComplexControl cc, const
//      QStyleOptionComplex *opt, const QPoint &pt) const
extern "C" Q_DECL_EXPORT
QQC2::QStyle::SubControl ritual_ZNK4QQC26QStyle21hitTestComplexControlENS0_14ComplexControlEPKNS_19QStyleOptionComplexERK6QPoint(
    const QQC2::QStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    const QPoint *pt) {
  return self->hitTestComplexControl(cc, opt, *pt);
}

//  int QQC2::QStyle::pixelMetric(PixelMetric metric, const QStyleOption
//      *option) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK4QQC26QStyle11pixelMetricENS0_11PixelMetricEPKNS_12QStyleOptionE(
    const QQC2::QStyle *self,
    QQC2::QStyle::PixelMetric metric,
    const QQC2::QStyleOption *option) {
  return self->pixelMetric(metric, option);
}

//  int QQC2::QStyle::styleHint(StyleHint stylehint, const QStyleOption *opt,
//      QStyleHintReturn *returnData) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK4QQC26QStyle9styleHintENS0_9StyleHintEPKNS_12QStyleOptionEPNS_16QStyleHintReturnE(
    const QQC2::QStyle *self,
    QQC2::QStyle::StyleHint stylehint,
    const QQC2::QStyleOption *opt,
    QQC2::QStyleHintReturn *returnData) {
  return self->styleHint(stylehint, opt, returnData);
}

//  void QQC2::QStyle::drawItemText(QPainter *painter, const QRect &rect, int
//      flags, const QPalette &pal, bool enabled, const QString &text,
//      QPalette::ColorRole textRole) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC26QStyle12drawItemTextEP8QPainterRK5QRectiRK8QPalettebRK7QStringNS6_9ColorRoleE(
    const QQC2::QStyle *self,
    QPainter *painter,
    const QRect *rect,
    int flags,
    const QPalette *pal,
    bool enabled,
    const QString *text,
    QPalette::ColorRole textRole) {
  self->drawItemText(painter, *rect, flags, *pal, enabled, *text, textRole);
}

//  void QQC2::QStyle::drawItemPixmap(QPainter *painter, const QRect &rect,
//      int alignment, const QPixmap &pixmap) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC26QStyle14drawItemPixmapEP8QPainterRK5QRectiRK7QPixmap(
    const QQC2::QStyle *self,
    QPainter *painter,
    const QRect *rect,
    int alignment,
    const QPixmap *pixmap) {
  self->drawItemPixmap(painter, *rect, alignment, *pixmap);
}

//  void QQC2::QStyle::drawPrimitive(PrimitiveElement pe, const QStyleOption
//      *opt, QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC26QStyle13drawPrimitiveENS0_16PrimitiveElementEPKNS_12QStyleOptionEP8QPainter(
    const QQC2::QStyle *self,
    QQC2::QStyle::PrimitiveElement pe,
    const QQC2::QStyleOption *opt,
    QPainter *p) {
  self->drawPrimitive(pe, opt, p);
}

//  void QQC2::QStyle::drawControl(ControlElement element, const QStyleOption
//      *opt, QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC26QStyle11drawControlENS0_14ControlElementEPKNS_12QStyleOptionEP8QPainter(
    const QQC2::QStyle *self,
    QQC2::QStyle::ControlElement element,
    const QQC2::QStyleOption *opt,
    QPainter *p) {
  self->drawControl(element, opt, p);
}

//  void QQC2::QStyle::drawComplexControl(ComplexControl cc, const
//      QStyleOptionComplex *opt, QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC26QStyle18drawComplexControlENS0_14ComplexControlEPKNS_19QStyleOptionComplexEP8QPainter(
    const QQC2::QStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    QPainter *p) {
  self->drawComplexControl(cc, opt, p);
}

//  QPalette QQC2::QStyle::standardPalette() const
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZNK4QQC26QStyle15standardPaletteEv(
    const QQC2::QStyle *self) {
  return new QPalette(self->standardPalette());
}

//  QPixmap QQC2::QStyle::standardPixmap(StandardPixmap standardPixmap, const
//      QStyleOption *opt) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK4QQC26QStyle14standardPixmapENS0_14StandardPixmapEPKNS_12QStyleOptionE(
    const QQC2::QStyle *self,
    QQC2::QStyle::StandardPixmap standardPixmap,
    const QQC2::QStyleOption *opt) {
  return new QPixmap(self->standardPixmap(standardPixmap, opt));
}

//  QIcon QQC2::QStyle::standardIcon(StandardPixmap standardIcon, const
//      QStyleOption *option) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK4QQC26QStyle12standardIconENS0_14StandardPixmapEPKNS_12QStyleOptionE(
    const QQC2::QStyle *self,
    QQC2::QStyle::StandardPixmap standardIcon,
    const QQC2::QStyleOption *option) {
  return new QIcon(self->standardIcon(standardIcon, option));
}

//  QPixmap QQC2::QStyle::generatedIconPixmap(QIcon::Mode iconMode, const
//      QPixmap &pixmap, const QStyleOption *opt) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK4QQC26QStyle19generatedIconPixmapEN5QIcon4ModeERK7QPixmapPKNS_12QStyleOptionE(
    const QQC2::QStyle *self,
    QIcon::Mode iconMode,
    const QPixmap *pixmap,
    const QQC2::QStyleOption *opt) {
  return new QPixmap(self->generatedIconPixmap(iconMode, *pixmap, opt));
}

//  void QQC2::QStyle::polish()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC26QStyle6polishEv(QQC2::QStyle *self) {
  self->polish();
}

//  const QStyle *QQC2::QStyle::proxy() const
extern "C" Q_DECL_EXPORT
const QQC2::QStyle *ritual_ZNK4QQC26QStyle5proxyEv(
    const QQC2::QStyle *self) {
  return self->proxy();
}

//  void QQC2::QStyle::handleThemeChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC26QStyle17handleThemeChangeEv(QQC2::QStyle *self) {
  self->handleThemeChange();
}

//  void QQC2::QStyle::polish()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN4QQC26QStyle6polishEv(QQC2::QStyle *self) {
  self->QQC2::QStyle::polish();
}

//  void QQC2::QStyle::handleThemeChange()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN4QQC26QStyle17handleThemeChangeEv(QQC2::QStyle *self) {
  self->QQC2::QStyle::handleThemeChange();
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qqc2qstyle_p.h>
#include <QtQuickNativeStyle/private/qqc2qstyle_p_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#ifndef QT_NO_DEBUG
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 77, as _ZNK4QQC26QStyle12itemTextRectERK12QFontMetricsRK5QRectibRK7QString
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QRect QStyle::itemTextRect(const QFontMetrics &metrics, const QRect &rect, int alignment, bool enabled,
                       const QString &text) const
{
    QRect result;
    int x, y, w, h;
    rect.getRect(&x, &y, &w, &h);
    if (!text.isEmpty()) {
        result = metrics.boundingRect(x, y, w, h, alignment, text);
        if (!enabled && proxy()->styleHint(SH_EtchDisabledText)) {
            result.setWidth(result.width()+1);
            result.setHeight(result.height()+1);
        }
    } else {
        result = QRect(x, y, w, h);
    }
    return result;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 101, as _ZNK4QQC26QStyle14itemPixmapRectERK5QRectiRK7QPixmap
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QRect QStyle::itemPixmapRect(const QRect &rect, int alignment, const QPixmap &pixmap) const
{
    QRect result;
    int x, y, w, h;
    rect.getRect(&x, &y, &w, &h);

    const int pixmapWidth = pixmap.width()/pixmap.devicePixelRatio();
    const int pixmapHeight = pixmap.height()/pixmap.devicePixelRatio();

    if ((alignment & Qt::AlignVCenter) == Qt::AlignVCenter)
        y += h/2 - pixmapHeight/2;
    else if ((alignment & Qt::AlignBottom) == Qt::AlignBottom)
        y += h - pixmapHeight;
    if ((alignment & Qt::AlignRight) == Qt::AlignRight)
        x += w - pixmapWidth;
    else if ((alignment & Qt::AlignHCenter) == Qt::AlignHCenter)
        x += w/2 - pixmapWidth/2;
    else if ((alignment & Qt::AlignLeft) != Qt::AlignLeft && QGuiApplication::isRightToLeft())
        x += w - pixmapWidth;
    result = QRect(x, y, pixmapWidth, pixmapHeight);
    return result;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 140, as _ZNK4QQC26QStyle12drawItemTextEP8QPainterRK5QRectiRK8QPalettebRK7QStringNS6_9ColorRoleE
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline void QStyle::drawItemText(QPainter *painter, const QRect &rect, int alignment, const QPalette &pal,
                          bool enabled, const QString& text, QPalette::ColorRole textRole) const
{
    if (text.isEmpty())
        return;
    QPen savedPen;
    if (textRole != QPalette::NoRole) {
        savedPen = painter->pen();
        painter->setPen(QPen(pal.brush(textRole), savedPen.widthF()));
    }
    if (!enabled) {
        if (proxy()->styleHint(SH_DitherDisabledText)) {
            QRect br;
            painter->drawText(rect, alignment, text, &br);
            painter->fillRect(br, QBrush(painter->background().color(), Qt::Dense5Pattern));
            return;
        } else if (proxy()->styleHint(SH_EtchDisabledText)) {
            QPen pen = painter->pen();
            painter->setPen(pal.light().color());
            painter->drawText(rect.adjusted(1, 1, 1, 1), alignment, text);
            painter->setPen(pen);
        }
    }
    painter->drawText(rect, alignment, text);
    if (textRole != QPalette::NoRole)
        painter->setPen(savedPen);
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 177, as _ZNK4QQC26QStyle14drawItemPixmapEP8QPainterRK5QRectiRK7QPixmap
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline void QStyle::drawItemPixmap(QPainter *painter, const QRect &rect, int alignment,
                            const QPixmap &pixmap) const
{
    qreal scale = pixmap.devicePixelRatio();
    QRect aligned = alignedRect(QGuiApplication::layoutDirection(), QFlag(alignment), pixmap.size() / scale, rect);
    QRect inter = aligned.intersected(rect);

    painter->drawPixmap(inter.x(), inter.y(), pixmap, inter.x() - aligned.x(), inter.y() - aligned.y(), inter.width() * scale, inter.height() *scale);
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 363, as _ZNK4QQC26QStyle15standardPaletteEv
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QPalette QStyle::standardPalette() const
{
    QColor background = QColor(0xd4, 0xd0, 0xc8); // win 2000 grey

    QColor light(background.lighter());
    QColor dark(background.darker());
    QColor mid(Qt::gray);
    QPalette palette(Qt::black, background, light, dark, mid, Qt::black, Qt::white);
    palette.setBrush(QPalette::Disabled, QPalette::WindowText, dark);
    palette.setBrush(QPalette::Disabled, QPalette::Text, dark);
    palette.setBrush(QPalette::Disabled, QPalette::ButtonText, dark);
    palette.setBrush(QPalette::Disabled, QPalette::Base, background);
    return palette;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 200, as _ZN4QQC26QStyle10visualRectEN2Qt15LayoutDirectionERK5QRectS5_
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QRect QStyle::visualRect(Qt::LayoutDirection direction, const QRect &boundingRect, const QRect &logicalRect)
{
    if (direction == Qt::LeftToRight)
        return logicalRect;
    QRect rect = logicalRect;
    rect.translate(2 * (boundingRect.right() - logicalRect.right()) +
                   logicalRect.width() - boundingRect.width(), 0);
    return rect;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 219, as _ZN4QQC26QStyle9visualPosEN2Qt15LayoutDirectionERK5QRectRK6QPoint
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QPoint QStyle::visualPos(Qt::LayoutDirection direction, const QRect &boundingRect, const QPoint &logicalPos)
{
    if (direction == Qt::LeftToRight)
        return logicalPos;
    return QPoint(boundingRect.right() - logicalPos.x(), logicalPos.y());
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 284, as _ZN4QQC26QStyle23sliderPositionFromValueEiiiib
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline int QStyle::sliderPositionFromValue(int min, int max, int logicalValue, int span, bool upsideDown)
{
    if (span <= 0 || logicalValue < min || max <= min)
        return 0;
    if (logicalValue > max)
        return upsideDown ? span : min;

    uint range = max - min;
    uint p = upsideDown ? max - logicalValue : logicalValue - min;

    if (range > (uint)INT_MAX/4096) {
        double dpos = (double(p))/(double(range)/span);
        return int(dpos);
    } else if (range > (uint)span) {
        return (2 * p * span + range) / (2*range);
    } else {
        uint div = span / range;
        uint mod = span % range;
        return p * div + (2 * p * mod + range) / (2 * range);
    }
    // equiv. to (p * span) / range + 0.5
    // no overflow because of this implicit assumption:
    // span <= 4096
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 327, as _ZN4QQC26QStyle23sliderValueFromPositionEiiiib
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline int QStyle::sliderValueFromPosition(int min, int max, int pos, int span, bool upsideDown)
{
    if (span <= 0 || pos <= 0)
        return upsideDown ? max : min;
    if (pos >= span)
        return upsideDown ? min : max;

    uint range = max - min;

    if ((uint)span > range) {
        int tmp = (2 * pos * range + span) / (2 * span);
        return upsideDown ? max - tmp : tmp + min;
    } else {
        uint div = range / span;
        uint mod = range % span;
        int tmp = pos * div + (2 * pos * mod + span) / (2 * span);
        return upsideDown ? max - tmp : tmp + min;
    }
    // equiv. to min + (pos*range)/span + 0.5
    // no overflow because of this implicit assumption:
    // pos <= span < sqrt(INT_MAX+0.0625)+0.25 ~ sqrt(INT_MAX)
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 262, as _ZN4QQC26QStyle15visualAlignmentEN2Qt15LayoutDirectionE6QFlagsINS1_13AlignmentFlagEE
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline Qt::Alignment QStyle::visualAlignment(Qt::LayoutDirection direction, Qt::Alignment alignment)
{
    return QGuiApplicationPrivate::visualAlignment(direction, alignment);
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 231, as _ZN4QQC26QStyle11alignedRectEN2Qt15LayoutDirectionE6QFlagsINS1_13AlignmentFlagEERK5QSizeRK5QRect
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QRect QStyle::alignedRect(Qt::LayoutDirection direction, Qt::Alignment alignment, const QSize &size, const QRect &rectangle)
{
    alignment = visualAlignment(direction, alignment);
    int x = rectangle.x();
    int y = rectangle.y();
    int w = size.width();
    int h = size.height();
    if ((alignment & Qt::AlignVCenter) == Qt::AlignVCenter)
        y += rectangle.size().height()/2 - h/2;
    else if ((alignment & Qt::AlignBottom) == Qt::AlignBottom)
        y += rectangle.size().height() - h;
    if ((alignment & Qt::AlignRight) == Qt::AlignRight)
        x += rectangle.size().width() - w;
    else if ((alignment & Qt::AlignHCenter) == Qt::AlignHCenter)
        x += rectangle.size().width()/2 - w/2;
    return QRect(x, y, w, h);
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  A QQC2::QStyle that Python can take functions over in. Every QQC2::QStyle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QRect * (*CuteQQC2_QStyleCall0)(const void *, const QFontMetrics *, const QRect *, int, bool, const QString *, int *);
typedef const QRect * (*CuteQQC2_QStyleCall1)(const void *, const QRect *, int, const QPixmap *, int *);
typedef const QRect * (*CuteQQC2_QStyleCall2)(const void *, int, const QQC2::QStyleOption *, int *);
typedef const QRect * (*CuteQQC2_QStyleCall3)(const void *, int, const QQC2::QStyleOptionComplex *, int, int *);
typedef const QSize * (*CuteQQC2_QStyleCall4)(const void *, int, const QQC2::QStyleOption *, const QSize *, int *);
typedef const QFont * (*CuteQQC2_QStyleCall5)(const void *, int, int, int *);
typedef const QMargins * (*CuteQQC2_QStyleCall6)(const void *, int, const QQC2::QStyleOption *, const QSize *, int *);
typedef const QMargins * (*CuteQQC2_QStyleCall7)(const void *, int, const QQC2::QStyleOptionComplex *, const QSize *, int *);
typedef int (*CuteQQC2_QStyleCall8)(const void *, int, const QQC2::QStyleOptionComplex *, const QPoint *, int *);
typedef int (*CuteQQC2_QStyleCall9)(const void *, int, const QQC2::QStyleOption *, int *);
typedef int (*CuteQQC2_QStyleCall10)(const void *, int, const QQC2::QStyleOption *, QQC2::QStyleHintReturn *, int *);
typedef void (*CuteQQC2_QStyleCall11)(const void *, QPainter *, const QRect *, int, const QPalette *, bool, const QString *, int, int *);
typedef void (*CuteQQC2_QStyleCall12)(const void *, QPainter *, const QRect *, int, const QPixmap *, int *);
typedef void (*CuteQQC2_QStyleCall13)(const void *, int, const QQC2::QStyleOption *, QPainter *, int *);
typedef void (*CuteQQC2_QStyleCall14)(const void *, int, const QQC2::QStyleOption *, QPainter *, int *);
typedef void (*CuteQQC2_QStyleCall15)(const void *, int, const QQC2::QStyleOptionComplex *, QPainter *, int *);
typedef const QPalette * (*CuteQQC2_QStyleCall16)(const void *, int *);
typedef const QPixmap * (*CuteQQC2_QStyleCall17)(const void *, int, const QQC2::QStyleOption *, int *);
typedef const QIcon * (*CuteQQC2_QStyleCall18)(const void *, int, const QQC2::QStyleOption *, int *);
typedef const QPixmap * (*CuteQQC2_QStyleCall19)(const void *, int, const QPixmap *, const QQC2::QStyleOption *, int *);
typedef void (*CuteQQC2_QStyleCall20)(const void *, int *);
typedef void (*CuteQQC2_QStyleCall21)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQC2_QStyleCall22)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQC2_QStyleCall23)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQC2_QStyleCall24)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQC2_QStyleCall25)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQC2_QStyleCall26)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQC2_QStyleCall27)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQC2_QStyleCall28)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQC2_QStyle : public QQC2::QStyle {
public:
  using QQC2::QStyle::QStyle;
  void *taken[29] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK4QQC26QStyle12itemTextRectERK12QFontMetricsRK5QRectibRK7QString")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle14itemPixmapRectERK5QRectiRK7QPixmap")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle14subElementRectENS0_10SubElementEPKNS_12QStyleOptionE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle14subControlRectENS0_14ComplexControlEPKNS_19QStyleOptionComplexENS0_10SubControlE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle16sizeFromContentsENS0_12ContentsTypeEPKNS_12QStyleOptionERK5QSize")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle4fontENS0_14ControlElementE6QFlagsINS0_9StateFlagEE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle16ninePatchMarginsENS0_14ControlElementEPKNS_12QStyleOptionERK5QSize")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle16ninePatchMarginsENS0_14ComplexControlEPKNS_19QStyleOptionComplexERK5QSize")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle21hitTestComplexControlENS0_14ComplexControlEPKNS_19QStyleOptionComplexERK6QPoint")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle11pixelMetricENS0_11PixelMetricEPKNS_12QStyleOptionE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle9styleHintENS0_9StyleHintEPKNS_12QStyleOptionEPNS_16QStyleHintReturnE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle12drawItemTextEP8QPainterRK5QRectiRK8QPalettebRK7QStringNS6_9ColorRoleE")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle14drawItemPixmapEP8QPainterRK5QRectiRK7QPixmap")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle13drawPrimitiveENS0_16PrimitiveElementEPKNS_12QStyleOptionEP8QPainter")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle11drawControlENS0_14ControlElementEPKNS_12QStyleOptionEP8QPainter")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle18drawComplexControlENS0_14ComplexControlEPKNS_19QStyleOptionComplexEP8QPainter")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle15standardPaletteEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle14standardPixmapENS0_14StandardPixmapEPKNS_12QStyleOptionE")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle12standardIconENS0_14StandardPixmapEPKNS_12QStyleOptionE")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC26QStyle19generatedIconPixmapEN5QIcon4ModeERK7QPixmapPKNS_12QStyleOptionE")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN4QQC26QStyle6polishEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN4QQC26QStyle17handleThemeChangeEv")) {
      taken[21] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QRect QQC2::QStyle::itemTextRect(const QFontMetrics &fm, const QRect
  //      &r, int flags, bool enabled, const QString &text) const
  QRect itemTextRect(
      const QFontMetrics &fm,
      const QRect &r,
      int flags,
      bool enabled,
      const QString &text) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQC2_QStyleCall0 call = reinterpret_cast<CuteQQC2_QStyleCall0>(taken[0]);
      const QRect * given = call(this, &fm, &r, flags, enabled, &text, &handled);
      if (handled && given) return *given;
    }
    return QQC2::QStyle::itemTextRect(fm, r, flags, enabled, text);
  }

  //  QRect QQC2::QStyle::itemPixmapRect(const QRect &r, int flags, const
  //      QPixmap &pixmap) const
  QRect itemPixmapRect(
      const QRect &r,
      int flags,
      const QPixmap &pixmap) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQC2_QStyleCall1 call = reinterpret_cast<CuteQQC2_QStyleCall1>(taken[1]);
      const QRect * given = call(this, &r, flags, &pixmap, &handled);
      if (handled && given) return *given;
    }
    return QQC2::QStyle::itemPixmapRect(r, flags, pixmap);
  }

  //  QRect QQC2::QStyle::subElementRect(SubElement subElement, const
  //      QStyleOption *option) const
  QRect subElementRect(
      QQC2::QStyle::SubElement subElement,
      const QQC2::QStyleOption *option) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQC2_QStyleCall2 call = reinterpret_cast<CuteQQC2_QStyleCall2>(taken[2]);
      const QRect * given = call(this, static_cast<int>(subElement), option, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  QRect QQC2::QStyle::subControlRect(ComplexControl cc, const
  //      QStyleOptionComplex *opt, SubControl sc) const
  QRect subControlRect(
      QQC2::QStyle::ComplexControl cc,
      const QQC2::QStyleOptionComplex *opt,
      QQC2::QStyle::SubControl sc) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQQC2_QStyleCall3 call = reinterpret_cast<CuteQQC2_QStyleCall3>(taken[3]);
      const QRect * given = call(this, static_cast<int>(cc), opt, static_cast<int>(sc), &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  QSize QQC2::QStyle::sizeFromContents(ContentsType ct, const
  //      QStyleOption *opt, const QSize &contentsSize) const
  QSize sizeFromContents(
      QQC2::QStyle::ContentsType ct,
      const QQC2::QStyleOption *opt,
      const QSize &contentsSize) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQQC2_QStyleCall4 call = reinterpret_cast<CuteQQC2_QStyleCall4>(taken[4]);
      const QSize * given = call(this, static_cast<int>(ct), opt, &contentsSize, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  QFont QQC2::QStyle::font(ControlElement element, const QStyle::State
  //      state) const
  QFont font(
      QQC2::QStyle::ControlElement element,
      const QQC2::QStyle::State state) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQQC2_QStyleCall5 call = reinterpret_cast<CuteQQC2_QStyleCall5>(taken[5]);
      const QFont * given = call(this, static_cast<int>(element), static_cast<int>(state.toInt()), &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  QMargins QQC2::QStyle::ninePatchMargins(ControlElement ce, const
  //      QStyleOption *opt, const QSize &imageSize) const
  QMargins ninePatchMargins(
      QQC2::QStyle::ControlElement ce,
      const QQC2::QStyleOption *opt,
      const QSize &imageSize) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQQC2_QStyleCall6 call = reinterpret_cast<CuteQQC2_QStyleCall6>(taken[6]);
      const QMargins * given = call(this, static_cast<int>(ce), opt, &imageSize, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  QMargins QQC2::QStyle::ninePatchMargins(ComplexControl cc, const
  //      QStyleOptionComplex *opt, const QSize &imageSize) const
  QMargins ninePatchMargins(
      QQC2::QStyle::ComplexControl cc,
      const QQC2::QStyleOptionComplex *opt,
      const QSize &imageSize) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQQC2_QStyleCall7 call = reinterpret_cast<CuteQQC2_QStyleCall7>(taken[7]);
      const QMargins * given = call(this, static_cast<int>(cc), opt, &imageSize, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  SubControl QQC2::QStyle::hitTestComplexControl(ComplexControl cc,
  //      const QStyleOptionComplex *opt, const QPoint &pt) const
  QQC2::QStyle::SubControl hitTestComplexControl(
      QQC2::QStyle::ComplexControl cc,
      const QQC2::QStyleOptionComplex *opt,
      const QPoint &pt) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQQC2_QStyleCall8 call = reinterpret_cast<CuteQQC2_QStyleCall8>(taken[8]);
      int given = call(this, static_cast<int>(cc), opt, &pt, &handled);
      if (handled) return static_cast<QQC2::QStyle::SubControl>(given);
    }
    return {};
  }

  //  int QQC2::QStyle::pixelMetric(PixelMetric metric, const QStyleOption
  //      *option) const
  int pixelMetric(
      QQC2::QStyle::PixelMetric metric,
      const QQC2::QStyleOption *option) const override {
    if (taken[9]) {
      int handled = 0;
      CuteQQC2_QStyleCall9 call = reinterpret_cast<CuteQQC2_QStyleCall9>(taken[9]);
      int given = call(this, static_cast<int>(metric), option, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  int QQC2::QStyle::styleHint(StyleHint stylehint, const QStyleOption
  //      *opt, QStyleHintReturn *returnData) const
  int styleHint(
      QQC2::QStyle::StyleHint stylehint,
      const QQC2::QStyleOption *opt,
      QQC2::QStyleHintReturn *returnData) const override {
    if (taken[10]) {
      int handled = 0;
      CuteQQC2_QStyleCall10 call = reinterpret_cast<CuteQQC2_QStyleCall10>(taken[10]);
      int given = call(this, static_cast<int>(stylehint), opt, returnData, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  void QQC2::QStyle::drawItemText(QPainter *painter, const QRect &rect,
  //      int flags, const QPalette &pal, bool enabled, const QString
  //      &text, QPalette::ColorRole textRole) const
  void drawItemText(
      QPainter *painter,
      const QRect &rect,
      int flags,
      const QPalette &pal,
      bool enabled,
      const QString &text,
      QPalette::ColorRole textRole) const override {
    if (taken[11]) {
      int handled = 0;
      CuteQQC2_QStyleCall11 call = reinterpret_cast<CuteQQC2_QStyleCall11>(taken[11]);
      call(this, painter, &rect, flags, &pal, enabled, &text, static_cast<int>(textRole), &handled);
      if (handled) return;
    }
    QQC2::QStyle::drawItemText(painter, rect, flags, pal, enabled, text, textRole);
  }

  //  void QQC2::QStyle::drawItemPixmap(QPainter *painter, const QRect
  //      &rect, int alignment, const QPixmap &pixmap) const
  void drawItemPixmap(
      QPainter *painter,
      const QRect &rect,
      int alignment,
      const QPixmap &pixmap) const override {
    if (taken[12]) {
      int handled = 0;
      CuteQQC2_QStyleCall12 call = reinterpret_cast<CuteQQC2_QStyleCall12>(taken[12]);
      call(this, painter, &rect, alignment, &pixmap, &handled);
      if (handled) return;
    }
    QQC2::QStyle::drawItemPixmap(painter, rect, alignment, pixmap);
  }

  //  void QQC2::QStyle::drawPrimitive(PrimitiveElement pe, const
  //      QStyleOption *opt, QPainter *p) const
  void drawPrimitive(
      QQC2::QStyle::PrimitiveElement pe,
      const QQC2::QStyleOption *opt,
      QPainter *p) const override {
    if (taken[13]) {
      int handled = 0;
      CuteQQC2_QStyleCall13 call = reinterpret_cast<CuteQQC2_QStyleCall13>(taken[13]);
      call(this, static_cast<int>(pe), opt, p, &handled);
      if (handled) return;
    }
  }

  //  void QQC2::QStyle::drawControl(ControlElement element, const
  //      QStyleOption *opt, QPainter *p) const
  void drawControl(
      QQC2::QStyle::ControlElement element,
      const QQC2::QStyleOption *opt,
      QPainter *p) const override {
    if (taken[14]) {
      int handled = 0;
      CuteQQC2_QStyleCall14 call = reinterpret_cast<CuteQQC2_QStyleCall14>(taken[14]);
      call(this, static_cast<int>(element), opt, p, &handled);
      if (handled) return;
    }
  }

  //  void QQC2::QStyle::drawComplexControl(ComplexControl cc, const
  //      QStyleOptionComplex *opt, QPainter *p) const
  void drawComplexControl(
      QQC2::QStyle::ComplexControl cc,
      const QQC2::QStyleOptionComplex *opt,
      QPainter *p) const override {
    if (taken[15]) {
      int handled = 0;
      CuteQQC2_QStyleCall15 call = reinterpret_cast<CuteQQC2_QStyleCall15>(taken[15]);
      call(this, static_cast<int>(cc), opt, p, &handled);
      if (handled) return;
    }
  }

  //  QPalette QQC2::QStyle::standardPalette() const
  QPalette standardPalette() const override {
    if (taken[16]) {
      int handled = 0;
      CuteQQC2_QStyleCall16 call = reinterpret_cast<CuteQQC2_QStyleCall16>(taken[16]);
      const QPalette * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQC2::QStyle::standardPalette();
  }

  //  QPixmap QQC2::QStyle::standardPixmap(StandardPixmap standardPixmap,
  //      const QStyleOption *opt) const
  QPixmap standardPixmap(
      QQC2::QStyle::StandardPixmap standardPixmap,
      const QQC2::QStyleOption *opt) const override {
    if (taken[17]) {
      int handled = 0;
      CuteQQC2_QStyleCall17 call = reinterpret_cast<CuteQQC2_QStyleCall17>(taken[17]);
      const QPixmap * given = call(this, static_cast<int>(standardPixmap), opt, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  QIcon QQC2::QStyle::standardIcon(StandardPixmap standardIcon, const
  //      QStyleOption *option) const
  QIcon standardIcon(
      QQC2::QStyle::StandardPixmap standardIcon,
      const QQC2::QStyleOption *option) const override {
    if (taken[18]) {
      int handled = 0;
      CuteQQC2_QStyleCall18 call = reinterpret_cast<CuteQQC2_QStyleCall18>(taken[18]);
      const QIcon * given = call(this, static_cast<int>(standardIcon), option, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  QPixmap QQC2::QStyle::generatedIconPixmap(QIcon::Mode iconMode, const
  //      QPixmap &pixmap, const QStyleOption *opt) const
  QPixmap generatedIconPixmap(
      QIcon::Mode iconMode,
      const QPixmap &pixmap,
      const QQC2::QStyleOption *opt) const override {
    if (taken[19]) {
      int handled = 0;
      CuteQQC2_QStyleCall19 call = reinterpret_cast<CuteQQC2_QStyleCall19>(taken[19]);
      const QPixmap * given = call(this, static_cast<int>(iconMode), &pixmap, opt, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  void QQC2::QStyle::polish()
  void polish() override {
    if (taken[20]) {
      int handled = 0;
      CuteQQC2_QStyleCall20 call = reinterpret_cast<CuteQQC2_QStyleCall20>(taken[20]);
      call(this, &handled);
      if (handled) return;
    }
    QQC2::QStyle::polish();
  }

  //  void QQC2::QStyle::handleThemeChange()
  void handleThemeChange() override {
    if (taken[21]) {
      int handled = 0;
      CuteQQC2_QStyleCall21 call = reinterpret_cast<CuteQQC2_QStyleCall21>(taken[21]);
      call(this, &handled);
      if (handled) return;
    }
    QQC2::QStyle::handleThemeChange();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[22]) {
      int handled = 0;
      CuteQQC2_QStyleCall22 call = reinterpret_cast<CuteQQC2_QStyleCall22>(taken[22]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[23]) {
      int handled = 0;
      CuteQQC2_QStyleCall23 call = reinterpret_cast<CuteQQC2_QStyleCall23>(taken[23]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[24]) {
      int handled = 0;
      CuteQQC2_QStyleCall24 call = reinterpret_cast<CuteQQC2_QStyleCall24>(taken[24]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[25]) {
      int handled = 0;
      CuteQQC2_QStyleCall25 call = reinterpret_cast<CuteQQC2_QStyleCall25>(taken[25]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[26]) {
      int handled = 0;
      CuteQQC2_QStyleCall26 call = reinterpret_cast<CuteQQC2_QStyleCall26>(taken[26]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[27]) {
      int handled = 0;
      CuteQQC2_QStyleCall27 call = reinterpret_cast<CuteQQC2_QStyleCall27>(taken[27]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[28]) {
      int handled = 0;
      CuteQQC2_QStyleCall28 call = reinterpret_cast<CuteQQC2_QStyleCall28>(taken[28]);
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
    return cuteClassMeta ? cuteClassMeta : QQC2::QStyle::metaObject();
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
    return QQC2::QStyle::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QRect QQC2::QStyle::visualRect(Qt::LayoutDirection direction, const QRect
//      &boundingRect, const QRect &logicalRect)
extern "C" Q_DECL_EXPORT
QRect *ritual_ZN4QQC26QStyle10visualRectEN2Qt15LayoutDirectionERK5QRectS5_(
    Qt::LayoutDirection direction,
    const QRect *boundingRect,
    const QRect *logicalRect) {
  return new QRect(
      QQC2::QStyle::visualRect(
          direction,
          *boundingRect,
          *logicalRect));
}

//  QPoint QQC2::QStyle::visualPos(Qt::LayoutDirection direction, const QRect
//      &boundingRect, const QPoint &logicalPos)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZN4QQC26QStyle9visualPosEN2Qt15LayoutDirectionERK5QRectRK6QPoint(
    Qt::LayoutDirection direction,
    const QRect *boundingRect,
    const QPoint *logicalPos) {
  return new QPoint(
      QQC2::QStyle::visualPos(
          direction,
          *boundingRect,
          *logicalPos));
}

//  int QQC2::QStyle::sliderPositionFromValue(int min, int max, int val, int
//      space, bool upsideDown)
extern "C" Q_DECL_EXPORT
int ritual_ZN4QQC26QStyle23sliderPositionFromValueEiiiib(
    int min,
    int max,
    int val,
    int space,
    bool upsideDown) {
  return QQC2::QStyle::sliderPositionFromValue(
      min,
      max,
      val,
      space,
      upsideDown);
}

//  int QQC2::QStyle::sliderValueFromPosition(int min, int max, int pos, int
//      space, bool upsideDown)
extern "C" Q_DECL_EXPORT
int ritual_ZN4QQC26QStyle23sliderValueFromPositionEiiiib(
    int min,
    int max,
    int pos,
    int space,
    bool upsideDown) {
  return QQC2::QStyle::sliderValueFromPosition(
      min,
      max,
      pos,
      space,
      upsideDown);
}

//  Qt::Alignment QQC2::QStyle::visualAlignment(Qt::LayoutDirection
//      direction, Qt::Alignment alignment)
extern "C" Q_DECL_EXPORT
int ritual_ZN4QQC26QStyle15visualAlignmentEN2Qt15LayoutDirectionE6QFlagsINS1_13AlignmentFlagEE(
    Qt::LayoutDirection direction,
    int alignment) {
  return static_cast<int>(
      QQC2::QStyle::visualAlignment(
          direction,
          QFlags<Qt::AlignmentFlag>::fromInt(alignment)).toInt());
}

//  QRect QQC2::QStyle::alignedRect(Qt::LayoutDirection direction,
//      Qt::Alignment alignment, const QSize &size, const QRect &rectangle)
extern "C" Q_DECL_EXPORT
QRect *ritual_ZN4QQC26QStyle11alignedRectEN2Qt15LayoutDirectionE6QFlagsINS1_13AlignmentFlagEERK5QSizeRK5QRect(
    Qt::LayoutDirection direction,
    int alignment,
    const QSize *size,
    const QRect *rectangle) {
  return new QRect(
      QQC2::QStyle::alignedRect(
          direction,
          QFlags<Qt::AlignmentFlag>::fromInt(alignment),
          *size,
          *rectangle));
}

//  a Python function taken by a CuteQQC2_QStyle, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQC2_QStyle(
    QQC2::QStyle *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQC2_QStyle *>(self)->take(key, call);
}

//  the method list moc wrote for QQC2::QStyle, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQC2_QStyle() {
  return &QQC2::QStyle::staticMetaObject;
}

//  QRect QQC2::QStyle::itemTextRect(const QFontMetrics &fm, const QRect &r,
//      int flags, bool enabled, const QString &text) const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK4QQC26QStyle12itemTextRectERK12QFontMetricsRK5QRectibRK7QString(
    const QQC2::QStyle *self,
    const QFontMetrics *fm,
    const QRect *r,
    int flags,
    bool enabled,
    const QString *text) {
  return new QRect(
      self->QQC2::QStyle::itemTextRect(
          *fm,
          *r,
          flags,
          enabled,
          *text));
}

//  QRect QQC2::QStyle::itemPixmapRect(const QRect &r, int flags, const
//      QPixmap &pixmap) const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK4QQC26QStyle14itemPixmapRectERK5QRectiRK7QPixmap(
    const QQC2::QStyle *self,
    const QRect *r,
    int flags,
    const QPixmap *pixmap) {
  return new QRect(self->QQC2::QStyle::itemPixmapRect(*r, flags, *pixmap));
}

//  void QQC2::QStyle::drawItemText(QPainter *painter, const QRect &rect, int
//      flags, const QPalette &pal, bool enabled, const QString &text,
//      QPalette::ColorRole textRole) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK4QQC26QStyle12drawItemTextEP8QPainterRK5QRectiRK8QPalettebRK7QStringNS6_9ColorRoleE(
    const QQC2::QStyle *self,
    QPainter *painter,
    const QRect *rect,
    int flags,
    const QPalette *pal,
    bool enabled,
    const QString *text,
    QPalette::ColorRole textRole) {
  self->QQC2::QStyle::drawItemText(
      painter,
      *rect,
      flags,
      *pal,
      enabled,
      *text,
      textRole);
}

//  void QQC2::QStyle::drawItemPixmap(QPainter *painter, const QRect &rect,
//      int alignment, const QPixmap &pixmap) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK4QQC26QStyle14drawItemPixmapEP8QPainterRK5QRectiRK7QPixmap(
    const QQC2::QStyle *self,
    QPainter *painter,
    const QRect *rect,
    int alignment,
    const QPixmap *pixmap) {
  self->QQC2::QStyle::drawItemPixmap(painter, *rect, alignment, *pixmap);
}

//  QPalette QQC2::QStyle::standardPalette() const
extern "C" Q_DECL_EXPORT
QPalette *ritual_own_ZNK4QQC26QStyle15standardPaletteEv(
    const QQC2::QStyle *self) {
  return new QPalette(self->QQC2::QStyle::standardPalette());
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
