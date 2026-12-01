//  Written by hand on 2026-11-25 from
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemgroupbox_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator
//  runs again.
//  Qt does not export this class, and builds it for macOS and Windows
//  only (quickcontrols2-macos, quickcontrols2-windows). Qt's library
//  offers nothing of it by name: only its virtual functions are
//  called, through the object.
//  Not written: the constructor, 'tr', 'qt_metacast', 'qt_metacall'
//  and the private 'initStyleOption', which is no virtual function.
//  Also not written: 'groupBoxPadding', 'labelPos' and the signals.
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
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemgroupbox_p.h>
#include <QtGui/qfont.h>

//  const QMetaObject *QQuickStyleItemGroupBox::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickStyleItemGroupBox10metaObjectEv(
    const QQuickStyleItemGroupBox *self) {
  return self->metaObject();
}

//  QQuickStyleItemGroupBox::~QQuickStyleItemGroupBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickStyleItemGroupBoxD1Ev(
    QQuickStyleItemGroupBox *self) {
  delete self;
}

//  QFont QQuickStyleItemGroupBox::styleFont(QQuickItem *control) const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK23QQuickStyleItemGroupBox9styleFontEP10QQuickItem(
    const QQuickStyleItemGroupBox *self,
    QQuickItem *control) {
  return new QFont(self->styleFont(control));
}

//  void QQuickStyleItemGroupBox::paintEvent(QPainter *painter) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK23QQuickStyleItemGroupBox10paintEventEP8QPainter(
    const QQuickStyleItemGroupBox *self,
    QPainter *painter) {
  self->paintEvent(painter);
}

//  StyleItemGeometry QQuickStyleItemGroupBox::calculateGeometry()
extern "C" Q_DECL_EXPORT
StyleItemGeometry *ritual_ZN23QQuickStyleItemGroupBox17calculateGeometryEv(
    QQuickStyleItemGroupBox *self) {
  return new StyleItemGeometry(self->calculateGeometry());
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/QtQuickNativeStyle>
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h>
#include <QtCore/qpoint.h>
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
#include <QtQuickNativeStyle/private/qquickstyleitemgroupbox_p.h>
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitemgroupbox.cpp, line 62, as _ZNK23QQuickStyleItemGroupBox15groupBoxPaddingEv
inline QQuickStyleMargins QQuickStyleItemGroupBox::groupBoxPadding() const
{
    return m_groupBoxPadding;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitemgroupbox.cpp, line 67, as _ZNK23QQuickStyleItemGroupBox8labelPosEv
inline QPointF QQuickStyleItemGroupBox::labelPos() const
{
    return m_labelPos;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitemgroupbox.cpp, line 55, as _ZNK23QQuickStyleItemGroupBox15initStyleOptionERN4QQC220QStyleOptionGroupBoxE
inline void QQuickStyleItemGroupBox::initStyleOption(QStyleOptionGroupBox &styleOption) const
{
    initStyleOptionBase(styleOption);
    styleOption.subControls = QStyle::SC_GroupBoxFrame;
    styleOption.lineWidth = 1;
}

//  -----------------------------------------------------------------------

//  QQuickStyleMargins QQuickStyleItemGroupBox::groupBoxPadding() const
extern "C" Q_DECL_EXPORT
QQuickStyleMargins *ritual_ZNK23QQuickStyleItemGroupBox15groupBoxPaddingEv(
    const QQuickStyleItemGroupBox *self) {
  return new QQuickStyleMargins(self->groupBoxPadding());
}

//  QPointF QQuickStyleItemGroupBox::labelPos() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK23QQuickStyleItemGroupBox8labelPosEv(
    const QQuickStyleItemGroupBox *self) {
  return new QPointF(self->labelPos());
}

//  void QQuickStyleItemGroupBox::groupBoxPaddingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickStyleItemGroupBox22groupBoxPaddingChangedEv(
    QQuickStyleItemGroupBox *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickStyleItemGroupBox")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "groupBoxPaddingChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "groupBoxPaddingChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickStyleItemGroupBox::labelPosChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickStyleItemGroupBox15labelPosChangedEv(
    QQuickStyleItemGroupBox *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickStyleItemGroupBox")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "labelPosChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "labelPosChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickStyleItemGroupBox::initStyleOption(QStyleOptionGroupBox
//      &styleOption) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK23QQuickStyleItemGroupBox15initStyleOptionERN4QQC220QStyleOptionGroupBoxE(
    const QQuickStyleItemGroupBox *self,
    QStyleOptionGroupBox *styleOption) {
  self->initStyleOption(*styleOption);
}

//  reads the data member QQuickStyleMargins
//      QQuickStyleItemGroupBox::m_groupBoxPadding
extern "C" Q_DECL_EXPORT
QQuickStyleMargins *ritual_get_23QQuickStyleItemGroupBox17m_groupBoxPadding(
    QQuickStyleItemGroupBox *self) {
  return &self->m_groupBoxPadding;
}

//  writes the data member QQuickStyleMargins
//      QQuickStyleItemGroupBox::m_groupBoxPadding
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickStyleItemGroupBox17m_groupBoxPadding(
    QQuickStyleItemGroupBox *self,
    const QQuickStyleMargins *value) {
  self->m_groupBoxPadding = *value;
}

//  reads the data member QPointF QQuickStyleItemGroupBox::m_labelPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_23QQuickStyleItemGroupBox10m_labelPos(
    QQuickStyleItemGroupBox *self) {
  return &self->m_labelPos;
}

//  writes the data member QPointF QQuickStyleItemGroupBox::m_labelPos
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickStyleItemGroupBox10m_labelPos(
    QQuickStyleItemGroupBox *self,
    const QPointF *value) {
  self->m_labelPos = *value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
