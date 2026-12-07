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

//  from ../qtdeclarative/src/quick/util/qquicktimeline.cpp, line 894, as _ZN20QQuickTimeLineObjectD1Ev
inline QQuickTimeLineObject::~QQuickTimeLineObject()
{
    if (_t) {
        _t->remove(this);
        _t = nullptr;
    }
}

//  from ../qtdeclarative/src/quick/util/qquicktimeline.cpp, line 889, as _ZN20QQuickTimeLineObjectC1Ev
inline QQuickTimeLineObject::QQuickTimeLineObject()
: _t(nullptr)
{
}
//  -----------------------------------------------------------------------

//  QQuickTimeLineObject::QQuickTimeLineObject()
extern "C" Q_DECL_EXPORT
QQuickTimeLineObject *ritual_ZN20QQuickTimeLineObjectC1Ev() {
  return new QQuickTimeLineObject();
}

//  QQuickTimeLineObject::~QQuickTimeLineObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTimeLineObjectD1Ev(QQuickTimeLineObject *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickTimeLineObject::QQuickTimeLineObject(const QQuickTimeLineObject
//      &other)
extern "C" Q_DECL_EXPORT
QQuickTimeLineObject *ritual_ZN20QQuickTimeLineObjectC1ERKS_(
    const QQuickTimeLineObject *other) {
  return new QQuickTimeLineObject(*other);
}

//  reads the data member QQuickTimeLine * QQuickTimeLineObject::_t
extern "C" Q_DECL_EXPORT
QQuickTimeLine *ritual_get_20QQuickTimeLineObject2_t(
    QQuickTimeLineObject *self) {
  return self->_t;
}

//  writes the data member QQuickTimeLine * QQuickTimeLineObject::_t
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTimeLineObject2_t(
    QQuickTimeLineObject *self,
    QQuickTimeLine *value) {
  self->_t = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTimeLineObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTimeLineObject() {
  return new QMetaType(QMetaType::fromType<QQuickTimeLineObject>());
}
