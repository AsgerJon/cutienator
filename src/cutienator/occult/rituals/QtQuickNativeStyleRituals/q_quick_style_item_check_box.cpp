//  Written by hand on 2026-11-25 from
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemcheckbox_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator
//  runs again.
//  Qt does not export this class, and builds it for macOS and Windows
//  only (quickcontrols2-macos, quickcontrols2-windows). Qt's library
//  offers nothing of it by name: only its virtual functions are
//  called, through the object.
//  Not written: the constructor, 'tr', 'qt_metacast', 'qt_metacall'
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
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemcheckbox_p.h>
#include <QtGui/qfont.h>

//  const QMetaObject *QQuickStyleItemCheckBox::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickStyleItemCheckBox10metaObjectEv(
    const QQuickStyleItemCheckBox *self) {
  return self->metaObject();
}

//  QQuickStyleItemCheckBox::~QQuickStyleItemCheckBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickStyleItemCheckBoxD1Ev(
    QQuickStyleItemCheckBox *self) {
  delete self;
}

//  QFont QQuickStyleItemCheckBox::styleFont(QQuickItem *control) const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK23QQuickStyleItemCheckBox9styleFontEP10QQuickItem(
    const QQuickStyleItemCheckBox *self,
    QQuickItem *control) {
  return new QFont(self->styleFont(control));
}

//  void QQuickStyleItemCheckBox::connectToControl() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK23QQuickStyleItemCheckBox16connectToControlEv(
    const QQuickStyleItemCheckBox *self) {
  self->connectToControl();
}

//  void QQuickStyleItemCheckBox::paintEvent(QPainter *painter) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK23QQuickStyleItemCheckBox10paintEventEP8QPainter(
    const QQuickStyleItemCheckBox *self,
    QPainter *painter) {
  self->paintEvent(painter);
}

//  StyleItemGeometry QQuickStyleItemCheckBox::calculateGeometry()
extern "C" Q_DECL_EXPORT
StyleItemGeometry *ritual_ZN23QQuickStyleItemCheckBox17calculateGeometryEv(
    QQuickStyleItemCheckBox *self) {
  return new StyleItemGeometry(self->calculateGeometry());
}

//  void QQuickStyleItemCheckBox::initStyleOption(QQC2::QStyleOptionButton
//      &styleOption) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK23QQuickStyleItemCheckBox15initStyleOptionERN4QQC218QStyleOptionButtonE(
    const QQuickStyleItemCheckBox *self,
    QQC2::QStyleOptionButton *styleOption) {
  self->initStyleOption(*styleOption);
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qquickstyleitemcheckbox_p.h>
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
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitemcheckbox.cpp, line 14, as _ZNK23QQuickStyleItemCheckBox16connectToControlEv
inline void QQuickStyleItemCheckBox::connectToControl() const
{
    QQuickStyleItem::connectToControl();
    auto checkbox = control<QQuickCheckBox>();
    connect(checkbox, &QQuickCheckBox::downChanged, this, &QQuickStyleItem::markImageDirty);
    connect(checkbox, &QQuickCheckBox::checkStateChanged, this, &QQuickStyleItem::markImageDirty);
}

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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 174, as local:qquickstyleitem.cpp:effectiveWindow
static QWindow *effectiveWindow(QQuickWindow *window)
{
    QWindow *renderWindow = QQuickRenderControl::renderWindowFor(window);
    return renderWindow ? renderWindow : window;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitemcheckbox.cpp, line 49, as _ZNK23QQuickStyleItemCheckBox15initStyleOptionERN4QQC218QStyleOptionButtonE
inline void QQuickStyleItemCheckBox::initStyleOption(QStyleOptionButton &styleOption) const
{
    initStyleOptionBase(styleOption);
    auto checkbox = control<QQuickCheckBox>();

    styleOption.state |= checkbox->isDown() ? QStyle::State_Sunken : QStyle::State_Raised;
    if (checkbox->isTristate() && checkbox->checkState() == Qt::PartiallyChecked)
        styleOption.state |= QStyle::State_NoChange;
    else
        styleOption.state |= checkbox->isChecked() ? QStyle::State_On : QStyle::State_Off;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 164, as _ZN15QQuickStyleItem11controlSizeEP10QQuickItem
inline QStyle::State QQuickStyleItem::controlSize(QQuickItem *item)
{
    // TODO: add proper API for small and mini
    if (item->metaObject()->indexOfProperty("qqc2_style_small") != -1)
        return QStyle::State_Small;
    if (item->metaObject()->indexOfProperty("qqc2_style_mini") != -1)
        return QStyle::State_Mini;
    return QStyle::State_None;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 180, as _ZNK15QQuickStyleItem19initStyleOptionBaseERN4QQC212QStyleOptionE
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 533, as _ZNK15QQuickStyleItem9imageSizeEv
inline QSize QQuickStyleItem::imageSize() const
{
    // Returns the size of the QImage (unscaled) that
    // is used to draw the control from QStyle.
    return m_useNinePatchImage ? m_styleItemGeometry.minimumSize : size().toSize();
}
//  -----------------------------------------------------------------------

//  Only a class built on QQuickStyleItemCheckBox may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickStyleItemCheckBox : QQuickStyleItemCheckBox {
  using QQuickStyleItemCheckBox::connectToControl;
};

//  void QQuickStyleItemCheckBox::connectToControl() const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK23QQuickStyleItemCheckBox16connectToControlEv(
    const QQuickStyleItemCheckBox *self) {
  static_cast<const OwnQQuickStyleItemCheckBox *>(self)->OwnQQuickStyleItemCheckBox::connectToControl();
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
