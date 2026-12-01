//  Written by hand on 2026-11-25 from
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemradiobutton_p.h,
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
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemradiobutton_p.h>
#include <QtGui/qfont.h>

//  const QMetaObject *QQuickStyleItemRadioButton::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK26QQuickStyleItemRadioButton10metaObjectEv(
    const QQuickStyleItemRadioButton *self) {
  return self->metaObject();
}

//  QQuickStyleItemRadioButton::~QQuickStyleItemRadioButton()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickStyleItemRadioButtonD1Ev(
    QQuickStyleItemRadioButton *self) {
  delete self;
}

//  QFont QQuickStyleItemRadioButton::styleFont(QQuickItem *control) const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK26QQuickStyleItemRadioButton9styleFontEP10QQuickItem(
    const QQuickStyleItemRadioButton *self,
    QQuickItem *control) {
  return new QFont(self->styleFont(control));
}

//  void QQuickStyleItemRadioButton::connectToControl() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK26QQuickStyleItemRadioButton16connectToControlEv(
    const QQuickStyleItemRadioButton *self) {
  self->connectToControl();
}

//  void QQuickStyleItemRadioButton::paintEvent(QPainter *painter) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK26QQuickStyleItemRadioButton10paintEventEP8QPainter(
    const QQuickStyleItemRadioButton *self,
    QPainter *painter) {
  self->paintEvent(painter);
}

//  StyleItemGeometry QQuickStyleItemRadioButton::calculateGeometry()
extern "C" Q_DECL_EXPORT
StyleItemGeometry *ritual_ZN26QQuickStyleItemRadioButton17calculateGeometryEv(
    QQuickStyleItemRadioButton *self) {
  return new StyleItemGeometry(self->calculateGeometry());
}

//  void QQuickStyleItemRadioButton::initStyleOption(QQC2::QStyleOptionButton
//      &styleOption) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK26QQuickStyleItemRadioButton15initStyleOptionERN4QQC218QStyleOptionButtonE(
    const QQuickStyleItemRadioButton *self,
    QQC2::QStyleOptionButton *styleOption) {
  self->initStyleOption(*styleOption);
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qquickstyleitemradiobutton_p.h>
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitemradiobutton.cpp, line 14, as _ZNK26QQuickStyleItemRadioButton16connectToControlEv
inline void QQuickStyleItemRadioButton::connectToControl() const
{
    QQuickStyleItem::connectToControl();
    auto checkbox = control<QQuickRadioButton>();
    connect(checkbox, &QQuickRadioButton::downChanged, this, &QQuickStyleItem::markImageDirty);
    connect(checkbox, &QQuickRadioButton::checkedChanged, this, &QQuickStyleItem::markImageDirty);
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

//  -----------------------------------------------------------------------

//  Only a class built on QQuickStyleItemRadioButton may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickStyleItemRadioButton : QQuickStyleItemRadioButton {
  using QQuickStyleItemRadioButton::connectToControl;
};

//  void QQuickStyleItemRadioButton::connectToControl() const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK26QQuickStyleItemRadioButton16connectToControlEv(
    const QQuickStyleItemRadioButton *self) {
  static_cast<const OwnQQuickStyleItemRadioButton *>(self)->OwnQQuickStyleItemRadioButton::connectToControl();
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
