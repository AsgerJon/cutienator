//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qstyle_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qapplication.h>
#include <QtGui/qpainter.h>
#include <QtWidgets/qwidget.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qpixmapcache.h>
#include <QtCore/qset.h>
#include <QtWidgets/qstyleoption.h>
#include <QtWidgets/private/qstyle_p.h>
#include <QtWidgets/private/qstylehelper_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#ifndef QT_NO_DEBUG
#include <QtCore/qdebug.h>
#endif
#include <QtCore/q20utility.h>
#include <limits.h>
#include <algorithm>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/styles/qstyle.cpp, line 2475, as _ZN13QStylePrivate21useFullScreenForPopupEv
inline bool QStylePrivate::useFullScreenForPopup()
{
    auto theme = QGuiApplicationPrivate::platformTheme();
    return theme && theme->themeHint(QPlatformTheme::UseFullScreenForPopupMenu).toBool();
}
//  -----------------------------------------------------------------------

//  A QStylePrivate that Python can take functions over in. Every QStylePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQStylePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQStylePrivate : public QStylePrivate {
public:
  using QStylePrivate::QStylePrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQStylePrivateCall0 cuteCall = reinterpret_cast<CuteQStylePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QStyle *QStylePrivate::q_func()
extern "C" Q_DECL_EXPORT
QStyle *ritual_ZN13QStylePrivate6q_funcEv(QStylePrivate *self) {
  return self->q_func();
}

//  const QStyle *QStylePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QStyle *ritual_ZNK13QStylePrivate6q_funcEv(const QStylePrivate *self) {
  return self->q_func();
}

//  QStylePrivate *QStylePrivate::get(QStyle *s)
extern "C" Q_DECL_EXPORT
QStylePrivate *ritual_ZN13QStylePrivate3getEP6QStyle(QStyle *s) {
  return QStylePrivate::get(s);
}

//  const QStylePrivate *QStylePrivate::get(const QStyle *s)
extern "C" Q_DECL_EXPORT
const QStylePrivate *ritual_ZN13QStylePrivate3getEPK6QStyle(
    const QStyle *s) {
  return QStylePrivate::get(s);
}

//  bool QStylePrivate::useFullScreenForPopup()
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QStylePrivate21useFullScreenForPopupEv() {
  return QStylePrivate::useFullScreenForPopup();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QStylePrivate::QStylePrivate()
extern "C" Q_DECL_EXPORT
QStylePrivate *ritual_ZN13QStylePrivateC1Ev() {
  return new CuteQStylePrivate();
}

//  reads the data member QStyle * QStylePrivate::proxyStyle
extern "C" Q_DECL_EXPORT
QStyle *ritual_get_13QStylePrivate10proxyStyle(QStylePrivate *self) {
  return self->proxyStyle;
}

//  writes the data member QStyle * QStylePrivate::proxyStyle
extern "C" Q_DECL_EXPORT
void ritual_set_13QStylePrivate10proxyStyle(
    QStylePrivate *self,
    QStyle *value) {
  self->proxyStyle = value;
}

//  reads the data member QString QStylePrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QStylePrivate4name(QStylePrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QStylePrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_13QStylePrivate4name(
    QStylePrivate *self,
    const QString *value) {
  self->name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQStylePrivate, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QStylePrivate(
    QStylePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQStylePrivate *>(self)->take(key, call);
}

//  the QMetaType of QStylePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStylePrivate() {
  return new QMetaType(QMetaType::fromType<QStylePrivate>());
}
