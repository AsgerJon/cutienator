//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpositioners_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_positioners)
#if QT_CONFIG(quick_positioners)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpositioners_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpositioners_p.h>
#include <QtQuick/private/qquickpositioners_p_p.h>
#include <QtQml/qqml.h>
#include <QtQml/qqmlinfo.h>
#include <QtCore/qcoreapplication.h>
#include <QtQuick/private/qquicktransition_p.h>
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

//  from ../qtdeclarative/src/quick/items/qquickpositioners.cpp, line 633, as _ZN27QQuickBasePositionerPrivate9ExtraDataC1Ev
inline QQuickBasePositionerPrivate::ExtraData::ExtraData()
    : padding(0)
    , topPadding(0)
    , leftPadding(0)
    , rightPadding(0)
    , bottomPadding(0)
    , explicitTopPadding(false)
    , explicitLeftPadding(false)
    , explicitRightPadding(false)
    , explicitBottomPadding(false)
{
}
//  -----------------------------------------------------------------------

//  QQuickBasePositionerPrivate::ExtraData::ExtraData()
extern "C" Q_DECL_EXPORT
QQuickBasePositionerPrivate::ExtraData *ritual_ZN27QQuickBasePositionerPrivate9ExtraDataC1Ev() {
  return new QQuickBasePositionerPrivate::ExtraData();
}

//  QQuickBasePositionerPrivate::ExtraData::~ExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickBasePositionerPrivate9ExtraDataD1Ev(
    QQuickBasePositionerPrivate::ExtraData *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_positioners)
#endif  // QT_CONFIG(quick_positioners)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_positioners)
#if QT_CONFIG(quick_positioners)

//  QQuickBasePositionerPrivate::ExtraData::ExtraData(const
//      QQuickBasePositionerPrivate::ExtraData &other)
extern "C" Q_DECL_EXPORT
QQuickBasePositionerPrivate::ExtraData *ritual_ZN27QQuickBasePositionerPrivate9ExtraDataC1ERKS0_(
    const QQuickBasePositionerPrivate::ExtraData *other) {
  return new QQuickBasePositionerPrivate::ExtraData(*other);
}

//  reads the data member qreal
//      QQuickBasePositionerPrivate::ExtraData::padding
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickBasePositionerPrivate9ExtraData7padding(
    QQuickBasePositionerPrivate::ExtraData *self) {
  return self->padding;
}

//  writes the data member qreal
//      QQuickBasePositionerPrivate::ExtraData::padding
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickBasePositionerPrivate9ExtraData7padding(
    QQuickBasePositionerPrivate::ExtraData *self,
    qreal value) {
  self->padding = value;
}

//  reads the data member qreal
//      QQuickBasePositionerPrivate::ExtraData::topPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickBasePositionerPrivate9ExtraData10topPadding(
    QQuickBasePositionerPrivate::ExtraData *self) {
  return self->topPadding;
}

//  writes the data member qreal
//      QQuickBasePositionerPrivate::ExtraData::topPadding
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickBasePositionerPrivate9ExtraData10topPadding(
    QQuickBasePositionerPrivate::ExtraData *self,
    qreal value) {
  self->topPadding = value;
}

//  reads the data member qreal
//      QQuickBasePositionerPrivate::ExtraData::leftPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickBasePositionerPrivate9ExtraData11leftPadding(
    QQuickBasePositionerPrivate::ExtraData *self) {
  return self->leftPadding;
}

//  writes the data member qreal
//      QQuickBasePositionerPrivate::ExtraData::leftPadding
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickBasePositionerPrivate9ExtraData11leftPadding(
    QQuickBasePositionerPrivate::ExtraData *self,
    qreal value) {
  self->leftPadding = value;
}

//  reads the data member qreal
//      QQuickBasePositionerPrivate::ExtraData::rightPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickBasePositionerPrivate9ExtraData12rightPadding(
    QQuickBasePositionerPrivate::ExtraData *self) {
  return self->rightPadding;
}

//  writes the data member qreal
//      QQuickBasePositionerPrivate::ExtraData::rightPadding
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickBasePositionerPrivate9ExtraData12rightPadding(
    QQuickBasePositionerPrivate::ExtraData *self,
    qreal value) {
  self->rightPadding = value;
}

//  reads the data member qreal
//      QQuickBasePositionerPrivate::ExtraData::bottomPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickBasePositionerPrivate9ExtraData13bottomPadding(
    QQuickBasePositionerPrivate::ExtraData *self) {
  return self->bottomPadding;
}

//  writes the data member qreal
//      QQuickBasePositionerPrivate::ExtraData::bottomPadding
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickBasePositionerPrivate9ExtraData13bottomPadding(
    QQuickBasePositionerPrivate::ExtraData *self,
    qreal value) {
  self->bottomPadding = value;
}

//  reads the data member bool
//      QQuickBasePositionerPrivate::ExtraData::explicitTopPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickBasePositionerPrivate9ExtraData18explicitTopPadding(
    QQuickBasePositionerPrivate::ExtraData *self) {
  return self->explicitTopPadding;
}

//  writes the data member bool
//      QQuickBasePositionerPrivate::ExtraData::explicitTopPadding
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickBasePositionerPrivate9ExtraData18explicitTopPadding(
    QQuickBasePositionerPrivate::ExtraData *self,
    bool value) {
  self->explicitTopPadding = value;
}

//  reads the data member bool
//      QQuickBasePositionerPrivate::ExtraData::explicitLeftPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickBasePositionerPrivate9ExtraData19explicitLeftPadding(
    QQuickBasePositionerPrivate::ExtraData *self) {
  return self->explicitLeftPadding;
}

//  writes the data member bool
//      QQuickBasePositionerPrivate::ExtraData::explicitLeftPadding
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickBasePositionerPrivate9ExtraData19explicitLeftPadding(
    QQuickBasePositionerPrivate::ExtraData *self,
    bool value) {
  self->explicitLeftPadding = value;
}

//  reads the data member bool
//      QQuickBasePositionerPrivate::ExtraData::explicitRightPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickBasePositionerPrivate9ExtraData20explicitRightPadding(
    QQuickBasePositionerPrivate::ExtraData *self) {
  return self->explicitRightPadding;
}

//  writes the data member bool
//      QQuickBasePositionerPrivate::ExtraData::explicitRightPadding
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickBasePositionerPrivate9ExtraData20explicitRightPadding(
    QQuickBasePositionerPrivate::ExtraData *self,
    bool value) {
  self->explicitRightPadding = value;
}

//  reads the data member bool
//      QQuickBasePositionerPrivate::ExtraData::explicitBottomPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickBasePositionerPrivate9ExtraData21explicitBottomPadding(
    QQuickBasePositionerPrivate::ExtraData *self) {
  return self->explicitBottomPadding;
}

//  writes the data member bool
//      QQuickBasePositionerPrivate::ExtraData::explicitBottomPadding
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickBasePositionerPrivate9ExtraData21explicitBottomPadding(
    QQuickBasePositionerPrivate::ExtraData *self,
    bool value) {
  self->explicitBottomPadding = value;
}

#endif  // QT_CONFIG(quick_positioners)
#endif  // QT_CONFIG(quick_positioners)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_positioners)
#if QT_CONFIG(quick_positioners)

//  the QMetaType of QQuickBasePositionerPrivate::ExtraData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickBasePositionerPrivate_ExtraData() {
  return new QMetaType(QMetaType::fromType<QQuickBasePositionerPrivate::ExtraData>());
}

#endif  // QT_CONFIG(quick_positioners)
#endif  // QT_CONFIG(quick_positioners)
