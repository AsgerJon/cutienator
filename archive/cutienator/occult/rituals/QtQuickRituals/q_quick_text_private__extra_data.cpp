//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktext_p_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktext_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktext_p.h>
#include <QtQuick/private/qquicktext_p_p.h>
#include <QtQml/private/qqmldebugserviceinterfaces_p.h>
#include <QtQml/private/qqmldebugconnector_p.h>
#include <QtQuick/private/qsgcontext_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQuick/private/qsgadaptationlayer_p.h>
#include <QtQuick/private/qsginternaltextnode_p.h>
#include <QtQuick/private/qquicktextutil_p.h>
#include <QtQuick/private/qsgtexture_p.h>
#include <QtQml/qqmlinfo.h>
#include <QtGui/qevent.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtGui/qpainter.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/qtextobject.h>
#include <QtGui/qtextcursor.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qinputmethod.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtQuick/private/qquickstyledtext_p.h>
#include <QtQuick/private/qquickpixmap_p.h>
#include <QtCore/qmath.h>
#include <limits.h>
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

//  from ../qtdeclarative/src/quick/items/qquicktext.cpp, line 71, as _ZN17QQuickTextPrivate9ExtraDataC1Ev
inline QQuickTextPrivate::ExtraData::ExtraData()
    : padding(0)
    , topPadding(0)
    , leftPadding(0)
    , rightPadding(0)
    , bottomPadding(0)
    , explicitTopPadding(false)
    , explicitLeftPadding(false)
    , explicitRightPadding(false)
    , explicitBottomPadding(false)
    , lineHeight(1.0)
    , doc(nullptr)
    , minimumPixelSize(12)
    , minimumPointSize(12)
    , maximumLineCount(INT_MAX)
    , renderTypeQuality(QQuickText::DefaultRenderTypeQuality)
    , lineHeightValid(false)
    , lineHeightMode(QQuickText::ProportionalHeight)
    , fontSizeMode(QQuickText::FixedSize)
{
}
//  -----------------------------------------------------------------------

//  QQuickTextPrivate::ExtraData::ExtraData()
extern "C" Q_DECL_EXPORT
QQuickTextPrivate::ExtraData *ritual_ZN17QQuickTextPrivate9ExtraDataC1Ev() {
  return new QQuickTextPrivate::ExtraData();
}

//  QQuickTextPrivate::ExtraData::~ExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate9ExtraDataD1Ev(
    QQuickTextPrivate::ExtraData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtQuick/private/qquickstyledtext_p.h>
#include <QtQuick/private/qquickpixmap_p.h>
#include <QtCore/qurl.h>
#include <QtCore/qlist.h>

//  QQuickTextPrivate::ExtraData::ExtraData(const
//      QQuickTextPrivate::ExtraData &other)
extern "C" Q_DECL_EXPORT
QQuickTextPrivate::ExtraData *ritual_ZN17QQuickTextPrivate9ExtraDataC1ERKS0_(
    const QQuickTextPrivate::ExtraData *other) {
  return new QQuickTextPrivate::ExtraData(*other);
}

//  reads the data member qreal QQuickTextPrivate::ExtraData::padding
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickTextPrivate9ExtraData7padding(
    QQuickTextPrivate::ExtraData *self) {
  return self->padding;
}

//  writes the data member qreal QQuickTextPrivate::ExtraData::padding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData7padding(
    QQuickTextPrivate::ExtraData *self,
    qreal value) {
  self->padding = value;
}

//  reads the data member qreal QQuickTextPrivate::ExtraData::topPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickTextPrivate9ExtraData10topPadding(
    QQuickTextPrivate::ExtraData *self) {
  return self->topPadding;
}

//  writes the data member qreal QQuickTextPrivate::ExtraData::topPadding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData10topPadding(
    QQuickTextPrivate::ExtraData *self,
    qreal value) {
  self->topPadding = value;
}

//  reads the data member qreal QQuickTextPrivate::ExtraData::leftPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickTextPrivate9ExtraData11leftPadding(
    QQuickTextPrivate::ExtraData *self) {
  return self->leftPadding;
}

//  writes the data member qreal QQuickTextPrivate::ExtraData::leftPadding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData11leftPadding(
    QQuickTextPrivate::ExtraData *self,
    qreal value) {
  self->leftPadding = value;
}

//  reads the data member qreal QQuickTextPrivate::ExtraData::rightPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickTextPrivate9ExtraData12rightPadding(
    QQuickTextPrivate::ExtraData *self) {
  return self->rightPadding;
}

//  writes the data member qreal QQuickTextPrivate::ExtraData::rightPadding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData12rightPadding(
    QQuickTextPrivate::ExtraData *self,
    qreal value) {
  self->rightPadding = value;
}

//  reads the data member qreal QQuickTextPrivate::ExtraData::bottomPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickTextPrivate9ExtraData13bottomPadding(
    QQuickTextPrivate::ExtraData *self) {
  return self->bottomPadding;
}

//  writes the data member qreal QQuickTextPrivate::ExtraData::bottomPadding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData13bottomPadding(
    QQuickTextPrivate::ExtraData *self,
    qreal value) {
  self->bottomPadding = value;
}

//  reads the data member bool
//      QQuickTextPrivate::ExtraData::explicitTopPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate9ExtraData18explicitTopPadding(
    QQuickTextPrivate::ExtraData *self) {
  return self->explicitTopPadding;
}

//  writes the data member bool
//      QQuickTextPrivate::ExtraData::explicitTopPadding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData18explicitTopPadding(
    QQuickTextPrivate::ExtraData *self,
    bool value) {
  self->explicitTopPadding = value;
}

//  reads the data member bool
//      QQuickTextPrivate::ExtraData::explicitLeftPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate9ExtraData19explicitLeftPadding(
    QQuickTextPrivate::ExtraData *self) {
  return self->explicitLeftPadding;
}

//  writes the data member bool
//      QQuickTextPrivate::ExtraData::explicitLeftPadding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData19explicitLeftPadding(
    QQuickTextPrivate::ExtraData *self,
    bool value) {
  self->explicitLeftPadding = value;
}

//  reads the data member bool
//      QQuickTextPrivate::ExtraData::explicitRightPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate9ExtraData20explicitRightPadding(
    QQuickTextPrivate::ExtraData *self) {
  return self->explicitRightPadding;
}

//  writes the data member bool
//      QQuickTextPrivate::ExtraData::explicitRightPadding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData20explicitRightPadding(
    QQuickTextPrivate::ExtraData *self,
    bool value) {
  self->explicitRightPadding = value;
}

//  reads the data member bool
//      QQuickTextPrivate::ExtraData::explicitBottomPadding
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate9ExtraData21explicitBottomPadding(
    QQuickTextPrivate::ExtraData *self) {
  return self->explicitBottomPadding;
}

//  writes the data member bool
//      QQuickTextPrivate::ExtraData::explicitBottomPadding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData21explicitBottomPadding(
    QQuickTextPrivate::ExtraData *self,
    bool value) {
  self->explicitBottomPadding = value;
}

//  reads the data member qreal QQuickTextPrivate::ExtraData::lineHeight
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickTextPrivate9ExtraData10lineHeight(
    QQuickTextPrivate::ExtraData *self) {
  return self->lineHeight;
}

//  writes the data member qreal QQuickTextPrivate::ExtraData::lineHeight
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData10lineHeight(
    QQuickTextPrivate::ExtraData *self,
    qreal value) {
  self->lineHeight = value;
}

//  reads the data member QTextDocument * QQuickTextPrivate::ExtraData::doc
extern "C" Q_DECL_EXPORT
QTextDocument *ritual_get_17QQuickTextPrivate9ExtraData3doc(
    QQuickTextPrivate::ExtraData *self) {
  return self->doc;
}

//  writes the data member QTextDocument * QQuickTextPrivate::ExtraData::doc
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData3doc(
    QQuickTextPrivate::ExtraData *self,
    QTextDocument *value) {
  self->doc = value;
}

//  reads the data member QQuickTextImageHandler *
//      QQuickTextPrivate::ExtraData::imageHandler
extern "C" Q_DECL_EXPORT
QQuickTextImageHandler *ritual_get_17QQuickTextPrivate9ExtraData12imageHandler(
    QQuickTextPrivate::ExtraData *self) {
  return self->imageHandler;
}

//  writes the data member QQuickTextImageHandler *
//      QQuickTextPrivate::ExtraData::imageHandler
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData12imageHandler(
    QQuickTextPrivate::ExtraData *self,
    QQuickTextImageHandler *value) {
  self->imageHandler = value;
}

//  reads the data member QString QQuickTextPrivate::ExtraData::activeLink
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQuickTextPrivate9ExtraData10activeLink(
    QQuickTextPrivate::ExtraData *self) {
  return new QString(self->activeLink);
}

//  writes the data member QString QQuickTextPrivate::ExtraData::activeLink
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData10activeLink(
    QQuickTextPrivate::ExtraData *self,
    const QString *value) {
  self->activeLink = *value;
}

//  reads the data member QString QQuickTextPrivate::ExtraData::hoveredLink
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQuickTextPrivate9ExtraData11hoveredLink(
    QQuickTextPrivate::ExtraData *self) {
  return new QString(self->hoveredLink);
}

//  writes the data member QString QQuickTextPrivate::ExtraData::hoveredLink
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData11hoveredLink(
    QQuickTextPrivate::ExtraData *self,
    const QString *value) {
  self->hoveredLink = *value;
}

//  reads the data member int QQuickTextPrivate::ExtraData::minimumPixelSize
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickTextPrivate9ExtraData16minimumPixelSize(
    QQuickTextPrivate::ExtraData *self) {
  return self->minimumPixelSize;
}

//  writes the data member int QQuickTextPrivate::ExtraData::minimumPixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData16minimumPixelSize(
    QQuickTextPrivate::ExtraData *self,
    int value) {
  self->minimumPixelSize = value;
}

//  reads the data member int QQuickTextPrivate::ExtraData::minimumPointSize
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickTextPrivate9ExtraData16minimumPointSize(
    QQuickTextPrivate::ExtraData *self) {
  return self->minimumPointSize;
}

//  writes the data member int QQuickTextPrivate::ExtraData::minimumPointSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData16minimumPointSize(
    QQuickTextPrivate::ExtraData *self,
    int value) {
  self->minimumPointSize = value;
}

//  reads the data member int QQuickTextPrivate::ExtraData::maximumLineCount
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickTextPrivate9ExtraData16maximumLineCount(
    QQuickTextPrivate::ExtraData *self) {
  return self->maximumLineCount;
}

//  writes the data member int QQuickTextPrivate::ExtraData::maximumLineCount
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData16maximumLineCount(
    QQuickTextPrivate::ExtraData *self,
    int value) {
  self->maximumLineCount = value;
}

//  reads the data member int QQuickTextPrivate::ExtraData::renderTypeQuality
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickTextPrivate9ExtraData17renderTypeQuality(
    QQuickTextPrivate::ExtraData *self) {
  return self->renderTypeQuality;
}

//  writes the data member int
//      QQuickTextPrivate::ExtraData::renderTypeQuality
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData17renderTypeQuality(
    QQuickTextPrivate::ExtraData *self,
    int value) {
  self->renderTypeQuality = value;
}

//  reads the data member bool QQuickTextPrivate::ExtraData::lineHeightValid
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate9ExtraData15lineHeightValid(
    QQuickTextPrivate::ExtraData *self) {
  return self->lineHeightValid;
}

//  writes the data member bool QQuickTextPrivate::ExtraData::lineHeightValid
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData15lineHeightValid(
    QQuickTextPrivate::ExtraData *self,
    bool value) {
  self->lineHeightValid = value;
}

//  reads the data member QQuickText::LineHeightMode
//      QQuickTextPrivate::ExtraData::lineHeightMode
extern "C" Q_DECL_EXPORT
QQuickText::LineHeightMode ritual_get_17QQuickTextPrivate9ExtraData14lineHeightMode(
    QQuickTextPrivate::ExtraData *self) {
  return self->lineHeightMode;
}

//  writes the data member QQuickText::LineHeightMode
//      QQuickTextPrivate::ExtraData::lineHeightMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData14lineHeightMode(
    QQuickTextPrivate::ExtraData *self,
    QQuickText::LineHeightMode value) {
  self->lineHeightMode = value;
}

//  reads the data member QQuickText::FontSizeMode
//      QQuickTextPrivate::ExtraData::fontSizeMode
extern "C" Q_DECL_EXPORT
QQuickText::FontSizeMode ritual_get_17QQuickTextPrivate9ExtraData12fontSizeMode(
    QQuickTextPrivate::ExtraData *self) {
  return self->fontSizeMode;
}

//  writes the data member QQuickText::FontSizeMode
//      QQuickTextPrivate::ExtraData::fontSizeMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData12fontSizeMode(
    QQuickTextPrivate::ExtraData *self,
    QQuickText::FontSizeMode value) {
  self->fontSizeMode = value;
}

//  reads the data member QList<QQuickStyledTextImgTag *>
//      QQuickTextPrivate::ExtraData::imgTags
extern "C" Q_DECL_EXPORT
QList<QQuickStyledTextImgTag *> *ritual_get_17QQuickTextPrivate9ExtraData7imgTags(
    QQuickTextPrivate::ExtraData *self) {
  return &self->imgTags;
}

//  writes the data member QList<QQuickStyledTextImgTag *>
//      QQuickTextPrivate::ExtraData::imgTags
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData7imgTags(
    QQuickTextPrivate::ExtraData *self,
    const QList<QQuickStyledTextImgTag *> *value) {
  self->imgTags = *value;
}

//  reads the data member QList<QQuickStyledTextImgTag *>
//      QQuickTextPrivate::ExtraData::visibleImgTags
extern "C" Q_DECL_EXPORT
QList<QQuickStyledTextImgTag *> *ritual_get_17QQuickTextPrivate9ExtraData14visibleImgTags(
    QQuickTextPrivate::ExtraData *self) {
  return &self->visibleImgTags;
}

//  writes the data member QList<QQuickStyledTextImgTag *>
//      QQuickTextPrivate::ExtraData::visibleImgTags
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData14visibleImgTags(
    QQuickTextPrivate::ExtraData *self,
    const QList<QQuickStyledTextImgTag *> *value) {
  self->visibleImgTags = *value;
}

//  reads the data member QList<QQuickPixmap *>
//      QQuickTextPrivate::ExtraData::pixmapsInProgress
extern "C" Q_DECL_EXPORT
QList<QQuickPixmap *> *ritual_get_17QQuickTextPrivate9ExtraData17pixmapsInProgress(
    QQuickTextPrivate::ExtraData *self) {
  return &self->pixmapsInProgress;
}

//  writes the data member QList<QQuickPixmap *>
//      QQuickTextPrivate::ExtraData::pixmapsInProgress
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData17pixmapsInProgress(
    QQuickTextPrivate::ExtraData *self,
    const QList<QQuickPixmap *> *value) {
  self->pixmapsInProgress = *value;
}

//  reads the data member QUrl QQuickTextPrivate::ExtraData::baseUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_17QQuickTextPrivate9ExtraData7baseUrl(
    QQuickTextPrivate::ExtraData *self) {
  return &self->baseUrl;
}

//  writes the data member QUrl QQuickTextPrivate::ExtraData::baseUrl
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9ExtraData7baseUrl(
    QQuickTextPrivate::ExtraData *self,
    const QUrl *value) {
  self->baseUrl = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextPrivate::ExtraData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextPrivate_ExtraData() {
  return new QMetaType(QMetaType::fromType<QQuickTextPrivate::ExtraData>());
}
