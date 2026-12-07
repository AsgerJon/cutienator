//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktimeline_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktimeline_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktimeline_p_p.h>
#include <QtCore/QDebug>
#include <QtCore/QMutex>
#include <QtCore/QThread>
#include <QtCore/QWaitCondition>
#include <QtCore/QEvent>
#include <QtCore/QCoreApplication>
#include <QtCore/QEasingCurve>
#include <QtCore/QTime>
#include <QtCore/private/qnumeric_p.h>
#include <QtCore/QHash>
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

//  from ../qtdeclarative/src/quick/util/qquicktimeline.cpp, line 902, as _ZN22QQuickTimeLineCallbackC1Ev
inline QQuickTimeLineCallback::QQuickTimeLineCallback()
: d0(nullptr), d1(nullptr), d2(nullptr)
{
}

//  from ../qtdeclarative/src/quick/util/qquicktimeline.cpp, line 907, as _ZN22QQuickTimeLineCallbackC1EP20QQuickTimeLineObjectPFvPvES2_
inline QQuickTimeLineCallback::QQuickTimeLineCallback(QQuickTimeLineObject *b, Callback f, void *d)
: d0(f), d1(d), d2(b)
{
}

//  from ../qtdeclarative/src/quick/util/qquicktimeline.cpp, line 912, as _ZN22QQuickTimeLineCallbackC1ERKS_
inline QQuickTimeLineCallback::QQuickTimeLineCallback(const QQuickTimeLineCallback &o)
: d0(o.d0), d1(o.d1), d2(o.d2)
{
}

//  from ../qtdeclarative/src/quick/util/qquicktimeline.cpp, line 917, as _ZN22QQuickTimeLineCallbackaSERKS_
inline QQuickTimeLineCallback &QQuickTimeLineCallback::operator=(const QQuickTimeLineCallback &o)
{
    d0 = o.d0;
    d1 = o.d1;
    d2 = o.d2;
    return *this;
}

//  from ../qtdeclarative/src/quick/util/qquicktimeline.cpp, line 925, as _ZNK22QQuickTimeLineCallback14callbackObjectEv
inline QQuickTimeLineObject *QQuickTimeLineCallback::callbackObject() const
{
    return d2;
}
//  -----------------------------------------------------------------------

//  QQuickTimeLineCallback::QQuickTimeLineCallback()
extern "C" Q_DECL_EXPORT
QQuickTimeLineCallback *ritual_ZN22QQuickTimeLineCallbackC1Ev() {
  return new QQuickTimeLineCallback();
}

//  QQuickTimeLineCallback::QQuickTimeLineCallback(QQuickTimeLineObject *b,
//      Callback a1, void *a2)
extern "C" Q_DECL_EXPORT
QQuickTimeLineCallback *ritual_ZN22QQuickTimeLineCallbackC1EP20QQuickTimeLineObjectPFvPvES2_(
    QQuickTimeLineObject *b,
    void *a1,
    void *a2) {
  return new QQuickTimeLineCallback(
      b,
      reinterpret_cast<QQuickTimeLineCallback::Callback>(a1),
      a2);
}

//  QQuickTimeLineCallback::QQuickTimeLineCallback(const
//      QQuickTimeLineCallback &o)
extern "C" Q_DECL_EXPORT
QQuickTimeLineCallback *ritual_ZN22QQuickTimeLineCallbackC1ERKS_(
    const QQuickTimeLineCallback *o) {
  return new QQuickTimeLineCallback(*o);
}

//  QQuickTimeLineCallback &QQuickTimeLineCallback::operator=(const
//      QQuickTimeLineCallback &o)
extern "C" Q_DECL_EXPORT
QQuickTimeLineCallback *ritual_ZN22QQuickTimeLineCallbackaSERKS_(
    QQuickTimeLineCallback *self,
    const QQuickTimeLineCallback *o) {
  return &(self->operator=(*o));
}

//  QQuickTimeLineObject *QQuickTimeLineCallback::callbackObject() const
extern "C" Q_DECL_EXPORT
QQuickTimeLineObject *ritual_ZNK22QQuickTimeLineCallback14callbackObjectEv(
    const QQuickTimeLineCallback *self) {
  return self->callbackObject();
}

//  QQuickTimeLineCallback::~QQuickTimeLineCallback()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTimeLineCallbackD1Ev(QQuickTimeLineCallback *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Callback QQuickTimeLineCallback::d0
extern "C" Q_DECL_EXPORT
void *ritual_get_22QQuickTimeLineCallback2d0(QQuickTimeLineCallback *self) {
  return reinterpret_cast<void *>(self->d0);
}

//  writes the data member Callback QQuickTimeLineCallback::d0
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTimeLineCallback2d0(
    QQuickTimeLineCallback *self,
    void *value) {
  self->d0 = reinterpret_cast<QQuickTimeLineCallback::Callback>(value);
}

//  reads the data member void * QQuickTimeLineCallback::d1
extern "C" Q_DECL_EXPORT
void *ritual_get_22QQuickTimeLineCallback2d1(QQuickTimeLineCallback *self) {
  return self->d1;
}

//  writes the data member void * QQuickTimeLineCallback::d1
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTimeLineCallback2d1(
    QQuickTimeLineCallback *self,
    void *value) {
  self->d1 = value;
}

//  reads the data member QQuickTimeLineObject * QQuickTimeLineCallback::d2
extern "C" Q_DECL_EXPORT
QQuickTimeLineObject *ritual_get_22QQuickTimeLineCallback2d2(
    QQuickTimeLineCallback *self) {
  return self->d2;
}

//  writes the data member QQuickTimeLineObject * QQuickTimeLineCallback::d2
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTimeLineCallback2d2(
    QQuickTimeLineCallback *self,
    QQuickTimeLineObject *value) {
  self->d2 = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTimeLineCallback, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTimeLineCallback() {
  return new QMetaType(QMetaType::fromType<QQuickTimeLineCallback>());
}
