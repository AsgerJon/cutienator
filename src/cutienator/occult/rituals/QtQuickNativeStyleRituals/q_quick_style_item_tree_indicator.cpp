//  Written by hand on 2026-11-25 from
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemtreeindicator_p.h,
//  Qt 6.12.0, as the Qt of macOS and of Windows installs it (Qt
//  builds the part for those two only). Kept as it is when the
//  generator runs again.
//  Qt does not export this class: only its virtual functions are called,
//  through the object.
//  Not written: the constructor, 'tr' and the destructor (Qt declares none),
//  and 'initStyleOption', a private function that is not virtual.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
//  Edited by hand on 2026-12-01: the copies of functions whose whole
//  source file another ritual file of this part takes are fenced off
//  on macOS and Windows, as the hand fix of 2026-11-30 fenced its
//  own: that file holds the one definition there (Windows' linker
//  refused the two).
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquick-config_p.h>
#if (defined(Q_OS_MACOS) || defined(Q_OS_WIN)) \
    && QT_CONFIG(quick_treeview)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemtreeindicator_p.h>
#include <QtGui/qfont.h>
#include <QtGui/qpainter.h>
#include <QtCore/qmetaobject.h>

//  const QMetaObject *QQuickStyleItemTreeIndicator::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QQuickStyleItemTreeIndicator10metaObjectEv(
    const QQuickStyleItemTreeIndicator *self) {
  return self->metaObject();
}

//  void QQuickStyleItemTreeIndicator::connectToControl() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK28QQuickStyleItemTreeIndicator16connectToControlEv(
    const QQuickStyleItemTreeIndicator *self) {
  self->connectToControl();
}

//  void QQuickStyleItemTreeIndicator::paintEvent(QPainter *painter) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK28QQuickStyleItemTreeIndicator10paintEventEP8QPainter(
    const QQuickStyleItemTreeIndicator *self,
    QPainter *painter) {
  self->paintEvent(painter);
}

//  StyleItemGeometry QQuickStyleItemTreeIndicator::calculateGeometry()
extern "C" Q_DECL_EXPORT
StyleItemGeometry *ritual_ZN28QQuickStyleItemTreeIndicator17calculateGeometryEv(
    QQuickStyleItemTreeIndicator *self) {
  return new StyleItemGeometry(self->calculateGeometry());
}

#endif  // Qt builds it for macOS and Windows

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if (defined(Q_OS_MACOS) || defined(Q_OS_WIN))
#if QT_CONFIG(quick_treeview)
#include <QtQuickNativeStyle/QtQuickNativeStyle>
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qquickstyleitem_p.h>
#include <QtQuickNativeStyle/private/qqc2qstylehelper_p.h>
#include <QtQuickTemplates2/private/qquickbutton_p.h>
#include <QtQuickTemplates2/private/qquickcontrol_p.h>
#include <QtQuickNativeStyle/private/qquickstyleitembutton_p.h>
#include <QtQuick/private/qquickwindow_p.h>
#include <QtQuick/qquickrendercontrol.h>
#include <QtQuick/qquickwindow.h>
#include <QtQuick/qsgninepatchnode.h>
#include <QtQml/qqml.h>
#include <QtCore/qdir.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtQuickNativeStyle/private/qquickstyleitemtreeindicator_p.h>
#include <QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 174, as local:qquickstyleitem.cpp:effectiveWindow
static QWindow *effectiveWindow(QQuickWindow *window)
{
    QWindow *renderWindow = QQuickRenderControl::renderWindowFor(window);
    return renderWindow ? renderWindow : window;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 180, as _ZNK15QQuickStyleItem19initStyleOptionBaseERN4QQC212QStyleOptionE
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
inline void QQuickStyleItem::initStyleOptionBase(QStyleOption &styleOption) const
{
    Q_ASSERT(m_control);

    styleOption.control = const_cast<QQuickItem *>(control<QQuickItem>());
    styleOption.window = effectiveWindow(window());
    styleOption.palette = QQuickItemPrivate::get(m_control)->palette()->toQPalette();
    styleOption.rect = QRect(QPoint(0, 0), imageSize());

    styleOption.state = QStyle::State_None;
    styleOption.state |= controlSize(styleOption.control);

    // Note: not all controls inherit from QQuickControl (e.g QQuickTextField)
    if (const auto quickControl = dynamic_cast<QQuickControl *>(m_control.data()))
        styleOption.direction = quickControl->isMirrored() ? Qt::RightToLeft : Qt::LeftToRight;

    if (styleOption.window) {
        if (styleOption.window->isActive())
            styleOption.state |= QStyle::State_Active;
        if (m_control->isEnabled())
            styleOption.state |= QStyle::State_Enabled;
        if (m_control->hasActiveFocus())
            styleOption.state |= QStyle::State_HasFocus;
        if (m_control->isUnderMouse())
            styleOption.state |= QStyle::State_MouseOver;
        // Should this depend on the focusReason (e.g. only TabFocus) ?
        styleOption.state |= QStyle::State_KeyboardFocusChange;
    }

    if (m_overrideState != None) {
        // In Button.qml we fade between two versions of
        // the handle, depending on if it's hovered or not
        if (m_overrideState & AlwaysHovered)
            styleOption.state |= QStyle::State_MouseOver;
        else if (m_overrideState & NeverHovered)
            styleOption.state &= ~QStyle::State_MouseOver;
    }

    qqc2Info() << styleOption;
}
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitemtreeindicator.cpp, line 9, as _ZNK28QQuickStyleItemTreeIndicator16connectToControlEv
inline void QQuickStyleItemTreeIndicator::connectToControl() const
{
    QQuickStyleItem::connectToControl();
    auto delegate = control<QQuickTreeViewDelegate>();
    connect(delegate, &QQuickTreeViewDelegate::expandedChanged, this, &QQuickStyleItem::markImageDirty);
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitemtreeindicator.cpp, line 16, as _ZN28QQuickStyleItemTreeIndicator17calculateGeometryEv
inline StyleItemGeometry QQuickStyleItemTreeIndicator::calculateGeometry()
{
    QStyleOptionViewItem styleOption;
    initStyleOption(styleOption);
    StyleItemGeometry geometry;

    geometry.minimumSize = QSize(20, 20);
    geometry.implicitSize = geometry.minimumSize;
    styleOption.rect = QRect(QPoint(0, 0), geometry.implicitSize);

    return geometry;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 164, as _ZN15QQuickStyleItem11controlSizeEP10QQuickItem
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
inline QStyle::State QQuickStyleItem::controlSize(QQuickItem *item)
{
    // TODO: add proper API for small and mini
    if (item->metaObject()->indexOfProperty("qqc2_style_small") != -1)
        return QStyle::State_Small;
    if (item->metaObject()->indexOfProperty("qqc2_style_mini") != -1)
        return QStyle::State_Mini;
    return QStyle::State_None;
}
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 533, as _ZNK15QQuickStyleItem9imageSizeEv
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
inline QSize QQuickStyleItem::imageSize() const
{
    // Returns the size of the QImage (unscaled) that
    // is used to draw the control from QStyle.
    return m_useNinePatchImage ? m_styleItemGeometry.minimumSize : size().toSize();
}
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 92, as _ZN15QQuickStyleItem14markImageDirtyEv
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
inline void QQuickStyleItem::markImageDirty()
{
    m_dirty.setFlag(DirtyFlag::Image);
    if (isComponentComplete())
        polish();
}
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 81, as _ZNK15QQuickStyleItem16connectToControlEv
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
inline void QQuickStyleItem::connectToControl() const
{
    connect(m_control, &QQuickStyleItem::enabledChanged, this, &QQuickStyleItem::markImageDirty);
    connect(m_control, &QQuickItem::activeFocusChanged, this, &QQuickStyleItem::markImageDirty);

    if (QQuickWindow *win = window()) {
        connect(win, &QQuickWindow::activeChanged, this, &QQuickStyleItem::markImageDirty);
        m_connectedWindow = win;
    }
}
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 27, as _ZN4QQC212QStyleOptionD2Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption::~QStyleOption()
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 433, as _ZN4QQC220QStyleOptionViewItemC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
#if QT_CONFIG(quick_itemview)
namespace QQC2 {
inline QStyleOptionViewItem::QStyleOptionViewItem()
    : QStyleOption(Version, SO_ViewItem),
      displayAlignment(Qt::AlignLeft), decorationAlignment(Qt::AlignLeft),
      textElideMode(Qt::ElideMiddle), decorationPosition(Left),
      showDecorationSelected(false), features(None),
      checkState(Qt::Unchecked), viewItemPosition(QStyleOptionViewItem::Invalid)
{
}
}  // namespace QQC2
#endif  // QT_CONFIG(quick_itemview)
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 16, as _ZN4QQC212QStyleOptionC2Eii
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption::QStyleOption(int version, int type)
    : version(version), type(type), state(QStyle::State_None),
      direction(QGuiApplication::layoutDirection()), fontMetrics(QFont()),
      styleObject(nullptr), control(nullptr), window(nullptr)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitemtreeindicator.cpp, line 36, as _ZNK28QQuickStyleItemTreeIndicator15initStyleOptionERN4QQC220QStyleOptionViewItemE
inline void QQuickStyleItemTreeIndicator::initStyleOption(QStyleOptionViewItem &styleOption) const
{
    initStyleOptionBase(styleOption);
    auto delegate = control<QQuickTreeViewDelegate>();

    styleOption.state |= QStyle::State_Children;

    if (delegate->expanded())
        styleOption.state |= QStyle::State_Open;
}

//  -----------------------------------------------------------------------

//  Only a class built on QQuickStyleItemTreeIndicator may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickStyleItemTreeIndicator : QQuickStyleItemTreeIndicator {
  using QQuickStyleItemTreeIndicator::connectToControl;
  using QQuickStyleItemTreeIndicator::calculateGeometry;
};

//  void QQuickStyleItemTreeIndicator::initStyleOption(QStyleOptionViewItem
//      &styleOption) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK28QQuickStyleItemTreeIndicator15initStyleOptionERN4QQC220QStyleOptionViewItemE(
    const QQuickStyleItemTreeIndicator *self,
    QStyleOptionViewItem *styleOption) {
  self->initStyleOption(*styleOption);
}

//  void QQuickStyleItemTreeIndicator::connectToControl() const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK28QQuickStyleItemTreeIndicator16connectToControlEv(
    const QQuickStyleItemTreeIndicator *self) {
  static_cast<const OwnQQuickStyleItemTreeIndicator *>(self)->OwnQQuickStyleItemTreeIndicator::connectToControl();
}

//  StyleItemGeometry QQuickStyleItemTreeIndicator::calculateGeometry()
extern "C" Q_DECL_EXPORT
StyleItemGeometry *ritual_own_ZN28QQuickStyleItemTreeIndicator17calculateGeometryEv(
    QQuickStyleItemTreeIndicator *self) {
  return new StyleItemGeometry(
      static_cast<OwnQQuickStyleItemTreeIndicator *>(self)->OwnQQuickStyleItemTreeIndicator::calculateGeometry());
}

#endif  // QT_CONFIG(quick_treeview)
#endif  // (defined(Q_OS_MACOS) || defined(Q_OS_WIN))
