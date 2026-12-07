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

//  from ../qtdeclarative/src/quick/util/qquicktimeline.cpp, line 889, as _ZN20QQuickTimeLineObjectC2Ev
inline QQuickTimeLineObject::QQuickTimeLineObject()
: _t(nullptr)
{
}

//  from ../qtdeclarative/src/quick/util/qquicktimeline.cpp, line 894, as _ZN20QQuickTimeLineObjectD2Ev
inline QQuickTimeLineObject::~QQuickTimeLineObject()
{
    if (_t) {
        _t->remove(this);
        _t = nullptr;
    }
}
//  -----------------------------------------------------------------------

//  QQuickTimeLineValue::QQuickTimeLineValue(qreal v)
extern "C" Q_DECL_EXPORT
QQuickTimeLineValue *ritual_ZN19QQuickTimeLineValueC1Ed(qreal v) {
  return new QQuickTimeLineValue(v);
}

//  qreal QQuickTimeLineValue::value() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK19QQuickTimeLineValue5valueEv(
    const QQuickTimeLineValue *self) {
  return self->value();
}

//  void QQuickTimeLineValue::setValue(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickTimeLineValue8setValueEd(
    QQuickTimeLineValue *self,
    qreal v) {
  self->setValue(v);
}

//  QQuickTimeLine *QQuickTimeLineValue::timeLine() const
extern "C" Q_DECL_EXPORT
QQuickTimeLine *ritual_ZNK19QQuickTimeLineValue8timeLineEv(
    const QQuickTimeLineValue *self) {
  return self->timeLine();
}

//  qreal QQuickTimeLineValue::operator double() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK19QQuickTimeLineValuecvdEv(const QQuickTimeLineValue *self) {
  return self->operator qreal();
}

//  QQuickTimeLineValue &QQuickTimeLineValue::operator=(qreal v)
extern "C" Q_DECL_EXPORT
QQuickTimeLineValue *ritual_ZN19QQuickTimeLineValueaSEd(
    QQuickTimeLineValue *self,
    qreal v) {
  return &(self->operator=(v));
}

//  QQuickTimeLineValue::~QQuickTimeLineValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickTimeLineValueD1Ev(QQuickTimeLineValue *self) {
  delete self;
}

//  qreal QQuickTimeLineValue::value() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK19QQuickTimeLineValue5valueEv(
    const QQuickTimeLineValue *self) {
  return self->QQuickTimeLineValue::value();
}

//  void QQuickTimeLineValue::setValue(qreal v)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickTimeLineValue8setValueEd(
    QQuickTimeLineValue *self,
    qreal v) {
  self->QQuickTimeLineValue::setValue(v);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickTimeLineValue::QQuickTimeLineValue(const QQuickTimeLineValue
//      &other)
extern "C" Q_DECL_EXPORT
QQuickTimeLineValue *ritual_ZN19QQuickTimeLineValueC1ERKS_(
    const QQuickTimeLineValue *other) {
  return new QQuickTimeLineValue(*other);
}

//  reads the data member qreal QQuickTimeLineValue::_v
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QQuickTimeLineValue2_v(QQuickTimeLineValue *self) {
  return self->_v;
}

//  writes the data member qreal QQuickTimeLineValue::_v
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickTimeLineValue2_v(
    QQuickTimeLineValue *self,
    qreal value) {
  self->_v = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTimeLineValue, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTimeLineValue() {
  return new QMetaType(QMetaType::fromType<QQuickTimeLineValue>());
}
