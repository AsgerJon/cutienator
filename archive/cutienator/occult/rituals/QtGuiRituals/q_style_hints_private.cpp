//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qstylehints_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/qstylehints.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qstylehints_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qaccessibilityhints.h>
#include <QtGui/private/qaccessibilityhints_p.h>
#include <QtGui/private/qaccessibilityhints_p.h>
#include <QtGui/qstylehints.h>
#include <QtGui/private/qstylehints_p.h>
#include <QtGui/qpa/qplatformintegration.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/kernel/qaccessibilityhints.cpp, line 20, as _ZN26QAccessibilityHintsPrivate22updateMotionPreferenceEN2Qt16MotionPreferenceE
inline void QAccessibilityHintsPrivate::updateMotionPreference(Qt::MotionPreference motionPreference)
{
    if (m_motionPreference == motionPreference)
        return;
    m_motionPreference = motionPreference;

    Q_Q(QAccessibilityHints);
    emit q->motionPreferenceChanged(motionPreference);
}

//  from src/gui/kernel/qaccessibilityhints.cpp, line 10, as _ZN26QAccessibilityHintsPrivate24updateContrastPreferenceEN2Qt18ContrastPreferenceE
inline void QAccessibilityHintsPrivate::updateContrastPreference(Qt::ContrastPreference contrastPreference)
{
    if (m_contrastPreference == contrastPreference)
        return;
    m_contrastPreference = contrastPreference;

    Q_Q(QAccessibilityHints);
    emit q->contrastPreferenceChanged(contrastPreference);
}

//  from src/gui/kernel/qaccessibilityhints.cpp, line 30, as _ZN26QAccessibilityHintsPrivate3getEP19QAccessibilityHints
inline QAccessibilityHintsPrivate *QAccessibilityHintsPrivate::get(QAccessibilityHints *q)
{
    Q_ASSERT(q);
    return q->d_func();
}

//  from src/gui/kernel/qstylehints.cpp, line 757, as _ZN18QStyleHintsPrivate17updateColorSchemeEN2Qt11ColorSchemeE
inline void QStyleHintsPrivate::updateColorScheme(Qt::ColorScheme colorScheme)
{
    if (m_colorScheme == colorScheme)
        return;
    m_colorScheme = colorScheme;
    Q_Q(QStyleHints);
    emit q->colorSchemeChanged(colorScheme);
}

//  from src/gui/kernel/qstylehints.cpp, line 771, as _ZN18QStyleHintsPrivate6updateEPK14QPlatformTheme
inline void QStyleHintsPrivate::update(const QPlatformTheme *theme)
{
    Q_ASSERT(theme);
    updateColorScheme(theme->colorScheme());
    auto *accessibilityHintsPrivate = QAccessibilityHintsPrivate::get(accessibilityHints());
    accessibilityHintsPrivate->updateContrastPreference(theme->contrastPreference());
    accessibilityHintsPrivate->updateMotionPreference(theme->motionPreference());
}

//  from src/gui/kernel/qstylehints.cpp, line 780, as _ZNK18QStyleHintsPrivate18accessibilityHintsEv
inline QAccessibilityHints *QStyleHintsPrivate::accessibilityHints() const
{
    Q_Q(const QStyleHints);
    if (!m_accessibilityHints)
        const_cast<QStyleHintsPrivate *>(this)->m_accessibilityHints = new QAccessibilityHints(const_cast<QStyleHints*>(q));
    return m_accessibilityHints;
}

//  from src/gui/kernel/qstylehints.cpp, line 788, as _ZN18QStyleHintsPrivate3getEP11QStyleHints
inline QStyleHintsPrivate *QStyleHintsPrivate::get(QStyleHints *q)
{
    Q_ASSERT(q);
    return q->d_func();
}
//  -----------------------------------------------------------------------

//  QStyleHints *QStyleHintsPrivate::q_func()
extern "C" Q_DECL_EXPORT
QStyleHints *ritual_ZN18QStyleHintsPrivate6q_funcEv(
    QStyleHintsPrivate *self) {
  return self->q_func();
}

//  const QStyleHints *QStyleHintsPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QStyleHints *ritual_ZNK18QStyleHintsPrivate6q_funcEv(
    const QStyleHintsPrivate *self) {
  return self->q_func();
}

//  Qt::ColorScheme QStyleHintsPrivate::colorScheme() const
extern "C" Q_DECL_EXPORT
Qt::ColorScheme ritual_ZNK18QStyleHintsPrivate11colorSchemeEv(
    const QStyleHintsPrivate *self) {
  return self->colorScheme();
}

//  void QStyleHintsPrivate::updateColorScheme(Qt::ColorScheme colorScheme)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStyleHintsPrivate17updateColorSchemeEN2Qt11ColorSchemeE(
    QStyleHintsPrivate *self,
    Qt::ColorScheme colorScheme) {
  self->updateColorScheme(colorScheme);
}

//  void QStyleHintsPrivate::update(const QPlatformTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStyleHintsPrivate6updateEPK14QPlatformTheme(
    QStyleHintsPrivate *self,
    const QPlatformTheme *theme) {
  self->update(theme);
}

//  QAccessibilityHints *QStyleHintsPrivate::accessibilityHints() const
extern "C" Q_DECL_EXPORT
QAccessibilityHints *ritual_ZNK18QStyleHintsPrivate18accessibilityHintsEv(
    const QStyleHintsPrivate *self) {
  return self->accessibilityHints();
}

//  QStyleHintsPrivate *QStyleHintsPrivate::get(QStyleHints *q)
extern "C" Q_DECL_EXPORT
QStyleHintsPrivate *ritual_ZN18QStyleHintsPrivate3getEP11QStyleHints(
    QStyleHints *q) {
  return QStyleHintsPrivate::get(q);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStyleHintsPrivate::QStyleHintsPrivate()
extern "C" Q_DECL_EXPORT
QStyleHintsPrivate *ritual_ZN18QStyleHintsPrivateC1Ev() {
  return new QStyleHintsPrivate();
}

//  reads the data member int QStyleHintsPrivate::m_mouseDoubleClickInterval
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate26m_mouseDoubleClickInterval(
    QStyleHintsPrivate *self) {
  return self->m_mouseDoubleClickInterval;
}

//  writes the data member int QStyleHintsPrivate::m_mouseDoubleClickInterval
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate26m_mouseDoubleClickInterval(
    QStyleHintsPrivate *self,
    int value) {
  self->m_mouseDoubleClickInterval = value;
}

//  reads the data member int QStyleHintsPrivate::m_mousePressAndHoldInterval
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate27m_mousePressAndHoldInterval(
    QStyleHintsPrivate *self) {
  return self->m_mousePressAndHoldInterval;
}

//  writes the data member int
//      QStyleHintsPrivate::m_mousePressAndHoldInterval
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate27m_mousePressAndHoldInterval(
    QStyleHintsPrivate *self,
    int value) {
  self->m_mousePressAndHoldInterval = value;
}

//  reads the data member int QStyleHintsPrivate::m_startDragDistance
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate19m_startDragDistance(
    QStyleHintsPrivate *self) {
  return self->m_startDragDistance;
}

//  writes the data member int QStyleHintsPrivate::m_startDragDistance
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate19m_startDragDistance(
    QStyleHintsPrivate *self,
    int value) {
  self->m_startDragDistance = value;
}

//  reads the data member int QStyleHintsPrivate::m_startDragTime
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate15m_startDragTime(
    QStyleHintsPrivate *self) {
  return self->m_startDragTime;
}

//  writes the data member int QStyleHintsPrivate::m_startDragTime
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate15m_startDragTime(
    QStyleHintsPrivate *self,
    int value) {
  self->m_startDragTime = value;
}

//  reads the data member int QStyleHintsPrivate::m_keyboardInputInterval
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate23m_keyboardInputInterval(
    QStyleHintsPrivate *self) {
  return self->m_keyboardInputInterval;
}

//  writes the data member int QStyleHintsPrivate::m_keyboardInputInterval
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate23m_keyboardInputInterval(
    QStyleHintsPrivate *self,
    int value) {
  self->m_keyboardInputInterval = value;
}

//  reads the data member int QStyleHintsPrivate::m_cursorFlashTime
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate17m_cursorFlashTime(
    QStyleHintsPrivate *self) {
  return self->m_cursorFlashTime;
}

//  writes the data member int QStyleHintsPrivate::m_cursorFlashTime
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate17m_cursorFlashTime(
    QStyleHintsPrivate *self,
    int value) {
  self->m_cursorFlashTime = value;
}

//  reads the data member int QStyleHintsPrivate::m_tabFocusBehavior
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate18m_tabFocusBehavior(
    QStyleHintsPrivate *self) {
  return self->m_tabFocusBehavior;
}

//  writes the data member int QStyleHintsPrivate::m_tabFocusBehavior
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate18m_tabFocusBehavior(
    QStyleHintsPrivate *self,
    int value) {
  self->m_tabFocusBehavior = value;
}

//  reads the data member int QStyleHintsPrivate::m_uiEffects
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate11m_uiEffects(QStyleHintsPrivate *self) {
  return self->m_uiEffects;
}

//  writes the data member int QStyleHintsPrivate::m_uiEffects
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate11m_uiEffects(
    QStyleHintsPrivate *self,
    int value) {
  self->m_uiEffects = value;
}

//  reads the data member int
//      QStyleHintsPrivate::m_showShortcutsInContextMenus
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate29m_showShortcutsInContextMenus(
    QStyleHintsPrivate *self) {
  return self->m_showShortcutsInContextMenus;
}

//  writes the data member int
//      QStyleHintsPrivate::m_showShortcutsInContextMenus
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate29m_showShortcutsInContextMenus(
    QStyleHintsPrivate *self,
    int value) {
  self->m_showShortcutsInContextMenus = value;
}

//  reads the data member int QStyleHintsPrivate::m_contextMenuTrigger
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate20m_contextMenuTrigger(
    QStyleHintsPrivate *self) {
  return self->m_contextMenuTrigger;
}

//  writes the data member int QStyleHintsPrivate::m_contextMenuTrigger
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate20m_contextMenuTrigger(
    QStyleHintsPrivate *self,
    int value) {
  self->m_contextMenuTrigger = value;
}

//  reads the data member int QStyleHintsPrivate::m_wheelScrollLines
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate18m_wheelScrollLines(
    QStyleHintsPrivate *self) {
  return self->m_wheelScrollLines;
}

//  writes the data member int QStyleHintsPrivate::m_wheelScrollLines
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate18m_wheelScrollLines(
    QStyleHintsPrivate *self,
    int value) {
  self->m_wheelScrollLines = value;
}

//  reads the data member int
//      QStyleHintsPrivate::m_mouseQuickSelectionThreshold
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate30m_mouseQuickSelectionThreshold(
    QStyleHintsPrivate *self) {
  return self->m_mouseQuickSelectionThreshold;
}

//  writes the data member int
//      QStyleHintsPrivate::m_mouseQuickSelectionThreshold
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate30m_mouseQuickSelectionThreshold(
    QStyleHintsPrivate *self,
    int value) {
  self->m_mouseQuickSelectionThreshold = value;
}

//  reads the data member int QStyleHintsPrivate::m_mouseDoubleClickDistance
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate26m_mouseDoubleClickDistance(
    QStyleHintsPrivate *self) {
  return self->m_mouseDoubleClickDistance;
}

//  writes the data member int QStyleHintsPrivate::m_mouseDoubleClickDistance
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate26m_mouseDoubleClickDistance(
    QStyleHintsPrivate *self,
    int value) {
  self->m_mouseDoubleClickDistance = value;
}

//  reads the data member int QStyleHintsPrivate::m_touchDoubleTapDistance
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleHintsPrivate24m_touchDoubleTapDistance(
    QStyleHintsPrivate *self) {
  return self->m_touchDoubleTapDistance;
}

//  writes the data member int QStyleHintsPrivate::m_touchDoubleTapDistance
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate24m_touchDoubleTapDistance(
    QStyleHintsPrivate *self,
    int value) {
  self->m_touchDoubleTapDistance = value;
}

//  reads the data member std::chrono::milliseconds
//      QStyleHintsPrivate::m_toolTipWakeUpDelay
extern "C" Q_DECL_EXPORT
long long ritual_get_18QStyleHintsPrivate20m_toolTipWakeUpDelay(
    QStyleHintsPrivate *self) {
  return static_cast<long long>(self->m_toolTipWakeUpDelay.count());
}

//  writes the data member std::chrono::milliseconds
//      QStyleHintsPrivate::m_toolTipWakeUpDelay
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate20m_toolTipWakeUpDelay(
    QStyleHintsPrivate *self,
    long long value) {
  self->m_toolTipWakeUpDelay = std::chrono::milliseconds(value);
}

//  reads the data member Qt::ColorScheme QStyleHintsPrivate::m_colorScheme
extern "C" Q_DECL_EXPORT
Qt::ColorScheme ritual_get_18QStyleHintsPrivate13m_colorScheme(
    QStyleHintsPrivate *self) {
  return self->m_colorScheme;
}

//  writes the data member Qt::ColorScheme QStyleHintsPrivate::m_colorScheme
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate13m_colorScheme(
    QStyleHintsPrivate *self,
    Qt::ColorScheme value) {
  self->m_colorScheme = value;
}

//  reads the data member QAccessibilityHints *
//      QStyleHintsPrivate::m_accessibilityHints
extern "C" Q_DECL_EXPORT
QAccessibilityHints *ritual_get_18QStyleHintsPrivate20m_accessibilityHints(
    QStyleHintsPrivate *self) {
  return self->m_accessibilityHints;
}

//  writes the data member QAccessibilityHints *
//      QStyleHintsPrivate::m_accessibilityHints
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleHintsPrivate20m_accessibilityHints(
    QStyleHintsPrivate *self,
    QAccessibilityHints *value) {
  self->m_accessibilityHints = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleHintsPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleHintsPrivate() {
  return new QMetaType(QMetaType::fromType<QStyleHintsPrivate>());
}
