//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextinput_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextinput_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextinput_p.h>
#include <QtQuick/private/qquicktextinput_p_p.h>
#include <QtQuick/qquickwindow.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/private/qv4scopedvalue_p.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qmimedata.h>
#include <QtQml/qqmlinfo.h>
#include <QtGui/qevent.h>
#include <QtCore/QTextBoundaryFinder>
#include <QtQuick/private/qsginternaltextnode_p.h>
#include <QtQuick/qsgsimplerectnode.h>
#include <QtGui/qstylehints.h>
#include <QtGui/qinputmethod.h>
#include <QtCore/qmath.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <QtQuick/private/qquickaccessibleattached_p.h>
#endif
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/private/qinputcontrol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/qquicktextinput.cpp, line 2865, as _ZN22QQuickTextInputPrivate9ExtraDataC1Ev
inline QQuickTextInputPrivate::ExtraData::ExtraData()
    : padding(0)
    , topPadding(0)
    , leftPadding(0)
    , rightPadding(0)
    , bottomPadding(0)
    , explicitTopPadding(false)
    , explicitLeftPadding(false)
    , explicitRightPadding(false)
    , explicitBottomPadding(false)
    , implicitResize(true)
{
}
//  -----------------------------------------------------------------------

//  QQuickTextInputPrivate::ExtraData::ExtraData()
extern "C" Q_DECL_EXPORT
QQuickTextInputPrivate::ExtraData *ritual_ZN22QQuickTextInputPrivate9ExtraDataC1Ev() {
  return new QQuickTextInputPrivate::ExtraData();
}

//  QQuickTextInputPrivate::ExtraData::~ExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTextInputPrivate9ExtraDataD1Ev(
    QQuickTextInputPrivate::ExtraData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickTextInputPrivate::ExtraData::ExtraData(const
//      QQuickTextInputPrivate::ExtraData &other)
extern "C" Q_DECL_EXPORT
QQuickTextInputPrivate::ExtraData *ritual_ZN22QQuickTextInputPrivate9ExtraDataC1ERKS0_(
    const QQuickTextInputPrivate::ExtraData *other) {
  return new QQuickTextInputPrivate::ExtraData(*other);
}

//  reads the data member qreal QQuickTextInputPrivate::ExtraData::padding
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTextInputPrivate9ExtraData7padding(
    QQuickTextInputPrivate::ExtraData *self) {
  return self->padding;
}

//  writes the data member qreal QQuickTextInputPrivate::ExtraData::padding
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate9ExtraData7padding(
    QQuickTextInputPrivate::ExtraData *self,
    qreal value) {
  self->padding = value;
}

//  reads the data member qreal QQuickTextInputPrivate::ExtraData::topPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTextInputPrivate9ExtraData10topPadding(
    QQuickTextInputPrivate::ExtraData *self) {
  return self->topPadding;
}

//  writes the data member qreal
//      QQuickTextInputPrivate::ExtraData::topPadding
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate9ExtraData10topPadding(
    QQuickTextInputPrivate::ExtraData *self,
    qreal value) {
  self->topPadding = value;
}

//  reads the data member qreal
//      QQuickTextInputPrivate::ExtraData::leftPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTextInputPrivate9ExtraData11leftPadding(
    QQuickTextInputPrivate::ExtraData *self) {
  return self->leftPadding;
}

//  writes the data member qreal
//      QQuickTextInputPrivate::ExtraData::leftPadding
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate9ExtraData11leftPadding(
    QQuickTextInputPrivate::ExtraData *self,
    qreal value) {
  self->leftPadding = value;
}

//  reads the data member qreal
//      QQuickTextInputPrivate::ExtraData::rightPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTextInputPrivate9ExtraData12rightPadding(
    QQuickTextInputPrivate::ExtraData *self) {
  return self->rightPadding;
}

//  writes the data member qreal
//      QQuickTextInputPrivate::ExtraData::rightPadding
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate9ExtraData12rightPadding(
    QQuickTextInputPrivate::ExtraData *self,
    qreal value) {
  self->rightPadding = value;
}

//  reads the data member qreal
//      QQuickTextInputPrivate::ExtraData::bottomPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTextInputPrivate9ExtraData13bottomPadding(
    QQuickTextInputPrivate::ExtraData *self) {
  return self->bottomPadding;
}

//  writes the data member qreal
//      QQuickTextInputPrivate::ExtraData::bottomPadding
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate9ExtraData13bottomPadding(
    QQuickTextInputPrivate::ExtraData *self,
    qreal value) {
  self->bottomPadding = value;
}

//  reads the data member bool
//      QQuickTextInputPrivate::ExtraData::explicitTopPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextInputPrivate9ExtraData18explicitTopPadding(
    QQuickTextInputPrivate::ExtraData *self) {
  return self->explicitTopPadding;
}

//  writes the data member bool
//      QQuickTextInputPrivate::ExtraData::explicitTopPadding
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate9ExtraData18explicitTopPadding(
    QQuickTextInputPrivate::ExtraData *self,
    bool value) {
  self->explicitTopPadding = value;
}

//  reads the data member bool
//      QQuickTextInputPrivate::ExtraData::explicitLeftPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextInputPrivate9ExtraData19explicitLeftPadding(
    QQuickTextInputPrivate::ExtraData *self) {
  return self->explicitLeftPadding;
}

//  writes the data member bool
//      QQuickTextInputPrivate::ExtraData::explicitLeftPadding
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate9ExtraData19explicitLeftPadding(
    QQuickTextInputPrivate::ExtraData *self,
    bool value) {
  self->explicitLeftPadding = value;
}

//  reads the data member bool
//      QQuickTextInputPrivate::ExtraData::explicitRightPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextInputPrivate9ExtraData20explicitRightPadding(
    QQuickTextInputPrivate::ExtraData *self) {
  return self->explicitRightPadding;
}

//  writes the data member bool
//      QQuickTextInputPrivate::ExtraData::explicitRightPadding
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate9ExtraData20explicitRightPadding(
    QQuickTextInputPrivate::ExtraData *self,
    bool value) {
  self->explicitRightPadding = value;
}

//  reads the data member bool
//      QQuickTextInputPrivate::ExtraData::explicitBottomPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextInputPrivate9ExtraData21explicitBottomPadding(
    QQuickTextInputPrivate::ExtraData *self) {
  return self->explicitBottomPadding;
}

//  writes the data member bool
//      QQuickTextInputPrivate::ExtraData::explicitBottomPadding
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate9ExtraData21explicitBottomPadding(
    QQuickTextInputPrivate::ExtraData *self,
    bool value) {
  self->explicitBottomPadding = value;
}

//  reads the data member bool
//      QQuickTextInputPrivate::ExtraData::implicitResize
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextInputPrivate9ExtraData14implicitResize(
    QQuickTextInputPrivate::ExtraData *self) {
  return self->implicitResize;
}

//  writes the data member bool
//      QQuickTextInputPrivate::ExtraData::implicitResize
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate9ExtraData14implicitResize(
    QQuickTextInputPrivate::ExtraData *self,
    bool value) {
  self->implicitResize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextInputPrivate::ExtraData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextInputPrivate_ExtraData() {
  return new QMetaType(QMetaType::fromType<QQuickTextInputPrivate::ExtraData>());
}
