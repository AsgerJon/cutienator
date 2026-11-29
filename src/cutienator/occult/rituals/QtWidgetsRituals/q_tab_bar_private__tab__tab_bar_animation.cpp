//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtabbar_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(tabbar)
#if QT_CONFIG(tabbar)
#if QT_CONFIG(animation)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qtabbar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qlayoutengine_p.h>
#if QT_CONFIG(itemviews)
#include <QtWidgets/qabstractitemdelegate.h>
#endif
#include <QtWidgets/qapplication.h>
#include <QtGui/qevent.h>
#include <QtGui/qpainter.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <QtWidgets/qstylepainter.h>
#if QT_CONFIG(tabwidget)
#include <QtWidgets/qtabwidget.h>
#endif
#if QT_CONFIG(tooltip)
#include <QtWidgets/qtooltip.h>
#endif
#if QT_CONFIG(whatsthis)
#include <QtWidgets/qwhatsthis.h>
#endif
#include <QtGui/private/qtextengine_p.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#endif
#ifdef Q_OS_MACOS
#include <QtGui/qpa/qplatformnativeinterface.h>
#endif
#include <QtWidgets/qmainwindow.h>
#include <QtWidgets/private/qmainwindowlayout_p.h>
#include <QtCore/qdebug.h>
#include <QtWidgets/private/qapplication_p.h>
#include <QtWidgets/private/qtabbar_p.h>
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

//  from src/widgets/widgets/qtabbar.cpp, line 2979, as _ZN14QTabBarPrivate3Tab15TabBarAnimation18updateCurrentValueERK8QVariant
#if QT_CONFIG(animation)
inline void QTabBarPrivate::Tab::TabBarAnimation::updateCurrentValue(const QVariant &current)
{
    priv->moveTab(priv->tabList.indexOf(tab), current.toInt());
}
#endif  // QT_CONFIG(animation)

//  from src/widgets/widgets/qtabbar.cpp, line 2984, as _ZN14QTabBarPrivate3Tab15TabBarAnimation11updateStateEN18QAbstractAnimation5StateES3_
#if QT_CONFIG(animation)
inline void QTabBarPrivate::Tab::TabBarAnimation::updateState(QAbstractAnimation::State newState, QAbstractAnimation::State)
{
    if (newState == Stopped) priv->moveTabFinished(priv->tabList.indexOf(tab));
}
#endif  // QT_CONFIG(animation)
//  -----------------------------------------------------------------------

#if QT_CONFIG(animation)
//  QTabBarPrivate::Tab::TabBarAnimation::TabBarAnimation(Tab *t,
//      QTabBarPrivate *_priv)
extern "C" Q_DECL_EXPORT
QTabBarPrivate::Tab::TabBarAnimation *ritual_ZN14QTabBarPrivate3Tab15TabBarAnimationC1EPS0_PS_(
    QTabBarPrivate::Tab *t,
    QTabBarPrivate *_priv) {
  return new QTabBarPrivate::Tab::TabBarAnimation(t, _priv);
}
#endif  // QT_CONFIG(animation)

//  void QTabBarPrivate::Tab::TabBarAnimation::updateCurrentValue(const
//      QVariant &current)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTabBarPrivate3Tab15TabBarAnimation18updateCurrentValueERK8QVariant(
    QTabBarPrivate::Tab::TabBarAnimation *self,
    const QVariant *current) {
  self->updateCurrentValue(*current);
}

//  void QTabBarPrivate::Tab::TabBarAnimation::updateState(State newState,
//      State a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTabBarPrivate3Tab15TabBarAnimation11updateStateEN18QAbstractAnimation5StateES3_(
    QTabBarPrivate::Tab::TabBarAnimation *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State a1) {
  self->updateState(newState, a1);
}

#if QT_CONFIG(animation)
//  void QTabBarPrivate::Tab::TabBarAnimation::updateCurrentValue(const
//      QVariant &current)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QTabBarPrivate3Tab15TabBarAnimation18updateCurrentValueERK8QVariant(
    QTabBarPrivate::Tab::TabBarAnimation *self,
    const QVariant *current) {
  self->QTabBarPrivate::Tab::TabBarAnimation::updateCurrentValue(*current);
}
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
//  void QTabBarPrivate::Tab::TabBarAnimation::updateState(State newState,
//      State a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QTabBarPrivate3Tab15TabBarAnimation11updateStateEN18QAbstractAnimation5StateES3_(
    QTabBarPrivate::Tab::TabBarAnimation *self,
    QAbstractAnimation::State newState,
    QAbstractAnimation::State a1) {
  self->QTabBarPrivate::Tab::TabBarAnimation::updateState(newState, a1);
}
#endif  // QT_CONFIG(animation)

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(tabbar)
#endif  // QT_CONFIG(tabbar)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(tabbar)
#if QT_CONFIG(tabbar)
#if QT_CONFIG(animation)

//  reads the data member Tab * QTabBarPrivate::Tab::TabBarAnimation::tab
extern "C" Q_DECL_EXPORT
QTabBarPrivate::Tab *ritual_get_14QTabBarPrivate3Tab15TabBarAnimation3tab(
    QTabBarPrivate::Tab::TabBarAnimation *self) {
  return self->tab;
}

//  writes the data member Tab * QTabBarPrivate::Tab::TabBarAnimation::tab
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab15TabBarAnimation3tab(
    QTabBarPrivate::Tab::TabBarAnimation *self,
    QTabBarPrivate::Tab *value) {
  self->tab = value;
}

//  reads the data member QTabBarPrivate *
//      QTabBarPrivate::Tab::TabBarAnimation::priv
extern "C" Q_DECL_EXPORT
QTabBarPrivate *ritual_get_14QTabBarPrivate3Tab15TabBarAnimation4priv(
    QTabBarPrivate::Tab::TabBarAnimation *self) {
  return self->priv;
}

//  writes the data member QTabBarPrivate *
//      QTabBarPrivate::Tab::TabBarAnimation::priv
extern "C" Q_DECL_EXPORT
void ritual_set_14QTabBarPrivate3Tab15TabBarAnimation4priv(
    QTabBarPrivate::Tab::TabBarAnimation *self,
    QTabBarPrivate *value) {
  self->priv = value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(tabbar)
#endif  // QT_CONFIG(tabbar)
