//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextedit_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextedit_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextedit_p.h>
#include <QtQuick/private/qquicktextedit_p_p.h>
#include <QtQuick/private/qquicktextcontrol_p.h>
#include <QtQuick/private/qquicktextdocument_p.h>
#include <QtQuick/qquickwindow.h>
#include <QtQuick/private/qsginternaltextnode_p.h>
#include <QtQuick/private/qquicktextnodeengine_p.h>
#include <QtCore/qmath.h>
#include <QtCore/qvarlengtharray.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qevent.h>
#include <QtGui/qpainter.h>
#include <QtGui/qtextobject.h>
#include <QtGui/qtexttable.h>
#include <QtQml/qqmlinfo.h>
#include <QtQuick/qsgsimplerectnode.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/private/qqmlproperty_p.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtQuick/private/qsgadaptationlayer_p.h>
#include <QtQuick/private/qquickpixmapcache_p.h>
#if QT_CONFIG(accessibility)
#include <QtQuick/private/qquickaccessibleattached_p.h>
#endif
#include <QtQuick/qquicktextdocument.h>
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

using namespace Qt::StringLiterals;

//  from ../qtdeclarative/src/quick/items/qquicktextedit.cpp, line 2775, as _ZN21QQuickTextEditPrivate9ExtraDataC1Ev
inline QQuickTextEditPrivate::ExtraData::ExtraData()
    : explicitTopPadding(false)
    , explicitLeftPadding(false)
    , explicitRightPadding(false)
    , explicitBottomPadding(false)
    , implicitResize(true)
{
}
//  -----------------------------------------------------------------------

//  QQuickTextEditPrivate::ExtraData::ExtraData()
extern "C" Q_DECL_EXPORT
QQuickTextEditPrivate::ExtraData *ritual_ZN21QQuickTextEditPrivate9ExtraDataC1Ev() {
  return new QQuickTextEditPrivate::ExtraData();
}

//  QQuickTextEditPrivate::ExtraData::~ExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate9ExtraDataD1Ev(
    QQuickTextEditPrivate::ExtraData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickTextEditPrivate::ExtraData::ExtraData(const
//      QQuickTextEditPrivate::ExtraData &other)
extern "C" Q_DECL_EXPORT
QQuickTextEditPrivate::ExtraData *ritual_ZN21QQuickTextEditPrivate9ExtraDataC1ERKS0_(
    const QQuickTextEditPrivate::ExtraData *other) {
  return new QQuickTextEditPrivate::ExtraData(*other);
}

//  reads the data member qreal QQuickTextEditPrivate::ExtraData::padding
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextEditPrivate9ExtraData7padding(
    QQuickTextEditPrivate::ExtraData *self) {
  return self->padding;
}

//  writes the data member qreal QQuickTextEditPrivate::ExtraData::padding
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate9ExtraData7padding(
    QQuickTextEditPrivate::ExtraData *self,
    qreal value) {
  self->padding = value;
}

//  reads the data member qreal QQuickTextEditPrivate::ExtraData::topPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextEditPrivate9ExtraData10topPadding(
    QQuickTextEditPrivate::ExtraData *self) {
  return self->topPadding;
}

//  writes the data member qreal QQuickTextEditPrivate::ExtraData::topPadding
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate9ExtraData10topPadding(
    QQuickTextEditPrivate::ExtraData *self,
    qreal value) {
  self->topPadding = value;
}

//  reads the data member qreal QQuickTextEditPrivate::ExtraData::leftPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextEditPrivate9ExtraData11leftPadding(
    QQuickTextEditPrivate::ExtraData *self) {
  return self->leftPadding;
}

//  writes the data member qreal
//      QQuickTextEditPrivate::ExtraData::leftPadding
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate9ExtraData11leftPadding(
    QQuickTextEditPrivate::ExtraData *self,
    qreal value) {
  self->leftPadding = value;
}

//  reads the data member qreal
//      QQuickTextEditPrivate::ExtraData::rightPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextEditPrivate9ExtraData12rightPadding(
    QQuickTextEditPrivate::ExtraData *self) {
  return self->rightPadding;
}

//  writes the data member qreal
//      QQuickTextEditPrivate::ExtraData::rightPadding
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate9ExtraData12rightPadding(
    QQuickTextEditPrivate::ExtraData *self,
    qreal value) {
  self->rightPadding = value;
}

//  reads the data member qreal
//      QQuickTextEditPrivate::ExtraData::bottomPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextEditPrivate9ExtraData13bottomPadding(
    QQuickTextEditPrivate::ExtraData *self) {
  return self->bottomPadding;
}

//  writes the data member qreal
//      QQuickTextEditPrivate::ExtraData::bottomPadding
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate9ExtraData13bottomPadding(
    QQuickTextEditPrivate::ExtraData *self,
    qreal value) {
  self->bottomPadding = value;
}

//  reads the data member bool
//      QQuickTextEditPrivate::ExtraData::explicitTopPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate9ExtraData18explicitTopPadding(
    QQuickTextEditPrivate::ExtraData *self) {
  return self->explicitTopPadding;
}

//  writes the data member bool
//      QQuickTextEditPrivate::ExtraData::explicitTopPadding
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate9ExtraData18explicitTopPadding(
    QQuickTextEditPrivate::ExtraData *self,
    bool value) {
  self->explicitTopPadding = value;
}

//  reads the data member bool
//      QQuickTextEditPrivate::ExtraData::explicitLeftPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate9ExtraData19explicitLeftPadding(
    QQuickTextEditPrivate::ExtraData *self) {
  return self->explicitLeftPadding;
}

//  writes the data member bool
//      QQuickTextEditPrivate::ExtraData::explicitLeftPadding
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate9ExtraData19explicitLeftPadding(
    QQuickTextEditPrivate::ExtraData *self,
    bool value) {
  self->explicitLeftPadding = value;
}

//  reads the data member bool
//      QQuickTextEditPrivate::ExtraData::explicitRightPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate9ExtraData20explicitRightPadding(
    QQuickTextEditPrivate::ExtraData *self) {
  return self->explicitRightPadding;
}

//  writes the data member bool
//      QQuickTextEditPrivate::ExtraData::explicitRightPadding
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate9ExtraData20explicitRightPadding(
    QQuickTextEditPrivate::ExtraData *self,
    bool value) {
  self->explicitRightPadding = value;
}

//  reads the data member bool
//      QQuickTextEditPrivate::ExtraData::explicitBottomPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate9ExtraData21explicitBottomPadding(
    QQuickTextEditPrivate::ExtraData *self) {
  return self->explicitBottomPadding;
}

//  writes the data member bool
//      QQuickTextEditPrivate::ExtraData::explicitBottomPadding
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate9ExtraData21explicitBottomPadding(
    QQuickTextEditPrivate::ExtraData *self,
    bool value) {
  self->explicitBottomPadding = value;
}

//  reads the data member bool
//      QQuickTextEditPrivate::ExtraData::implicitResize
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate9ExtraData14implicitResize(
    QQuickTextEditPrivate::ExtraData *self) {
  return self->implicitResize;
}

//  writes the data member bool
//      QQuickTextEditPrivate::ExtraData::implicitResize
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate9ExtraData14implicitResize(
    QQuickTextEditPrivate::ExtraData *self,
    bool value) {
  self->implicitResize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextEditPrivate::ExtraData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextEditPrivate_ExtraData() {
  return new QMetaType(QMetaType::fromType<QQuickTextEditPrivate::ExtraData>());
}
