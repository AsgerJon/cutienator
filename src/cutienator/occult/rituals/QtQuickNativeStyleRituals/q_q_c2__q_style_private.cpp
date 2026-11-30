//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyle_p_p.h,
//  Qt 6.12.0. Edited by hand on 2026-11-25:
//  the whole file stands under macOS and Windows, the systems Qt
//  builds QuickNativeStyle for, and the header is included by its
//  own path, with no module header of QtQuickNativeStyle before it.
//  The include of <QtWidgets/qstyle.h> is gone: it declares the
//  'QStyle' of QtWidgets, which is not the 'QQC2::QStyle' this class
//  holds, and only the one in 'QQC2' is meant here.
//  Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyle_p_p.h>

//  QStyle *QQC2::QStylePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQC2::QStyle *ritual_ZN4QQC213QStylePrivate6q_funcEv(
    QQC2::QStylePrivate *self) {
  return self->q_func();
}

//  const QStyle *QQC2::QStylePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQC2::QStyle *ritual_ZNK4QQC213QStylePrivate6q_funcEv(
    const QQC2::QStylePrivate *self) {
  return self->q_func();
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
//  QQC2::QStylePrivate::QStylePrivate()
extern "C" Q_DECL_EXPORT
QQC2::QStylePrivate *ritual_ZN4QQC213QStylePrivateC1Ev() {
  return new QQC2::QStylePrivate();
}

//  reads the data member int QQC2::QStylePrivate::layoutSpacingIndex
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC213QStylePrivate18layoutSpacingIndex(
    QQC2::QStylePrivate *self) {
  return self->layoutSpacingIndex;
}

//  writes the data member int QQC2::QStylePrivate::layoutSpacingIndex
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC213QStylePrivate18layoutSpacingIndex(
    QQC2::QStylePrivate *self,
    int value) {
  self->layoutSpacingIndex = value;
}

//  reads the data member QStyle * QQC2::QStylePrivate::proxyStyle
extern "C" Q_DECL_EXPORT
QQC2::QStyle *ritual_get_4QQC213QStylePrivate10proxyStyle(
    QQC2::QStylePrivate *self) {
  return self->proxyStyle;
}

//  writes the data member QStyle * QQC2::QStylePrivate::proxyStyle
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC213QStylePrivate10proxyStyle(
    QQC2::QStylePrivate *self,
    QQC2::QStyle *value) {
  self->proxyStyle = value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qqc2qstyle_p.h>
#include <QtQuickNativeStyle/private/qqc2qstyle_p_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#include <QtGui/qpainter.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qpixmapcache.h>
#ifndef QT_NO_DEBUG
#    include <QtCore/qdebug.h>
#endif
#include <limits.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 379, as _ZN4QQC213QStylePrivate21useFullScreenForPopupEv
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline bool QStylePrivate::useFullScreenForPopup()
{
    auto theme = QGuiApplicationPrivate::platformTheme();
    return theme && theme->themeHint(QPlatformTheme::UseFullScreenForPopupMenu).toBool();
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  bool QQC2::QStylePrivate::useFullScreenForPopup()
extern "C" Q_DECL_EXPORT
bool ritual_ZN4QQC213QStylePrivate21useFullScreenForPopupEv() {
  return QQC2::QStylePrivate::useFullScreenForPopup();
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
