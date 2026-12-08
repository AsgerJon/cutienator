//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshape_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshape_p.h>
#include <QtQuickShapes/private/qquickshape_p_p.h>
#include <QtQuickShapes/private/qquickshapegenericrenderer_p.h>
#include <QtQuickShapes/private/qquickshapesoftwarerenderer_p.h>
#include <QtQuickShapes/private/qquickshapecurverenderer_p.h>
#include <private/qsgcurvestrokenode_p.h>
#include <private/qsgplaintexture_p.h>
#include <QtGui/private/qdrawhelper_p.h>
#include <QOpenGLFunctions>
#include <QtCore/QLoggingCategory>
#include <rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickshapes/qquickshape.cpp, line 84, as _ZN27QQuickShapeStrokeFillParamsC1Ev
inline QQuickShapeStrokeFillParams::QQuickShapeStrokeFillParams()
    : strokeColor(Qt::white),
      strokeWidth(1),
      fillColor(Qt::white),
      fillRule(QQuickShapePath::OddEvenFill),
      joinStyle(QQuickShapePath::BevelJoin),
      miterLimit(2),
      capStyle(QQuickShapePath::SquareCap),
      strokeStyle(QQuickShapePath::SolidLine),
      dashOffset(0),
      fillGradient(nullptr),
      strokeGradient(nullptr),
      fillItem(nullptr),
      trim(nullptr)
{
    dashPattern << 4 << 2; // 4 * strokeWidth dash followed by 2 * strokeWidth space
}
//  -----------------------------------------------------------------------

//  QQuickShapeStrokeFillParams::QQuickShapeStrokeFillParams()
extern "C" Q_DECL_EXPORT
QQuickShapeStrokeFillParams *ritual_ZN27QQuickShapeStrokeFillParamsC1Ev() {
  return new QQuickShapeStrokeFillParams();
}

//  QQuickShapeStrokeFillParams::~QQuickShapeStrokeFillParams()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeStrokeFillParamsD1Ev(
    QQuickShapeStrokeFillParams *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>
#include <QtQuick/QtQuick>
#include <QtQuick/private/qsgtransform_p.h>
#include <QtCore/qlist.h>

//  QQuickShapeStrokeFillParams::QQuickShapeStrokeFillParams(const
//      QQuickShapeStrokeFillParams &other)
extern "C" Q_DECL_EXPORT
QQuickShapeStrokeFillParams *ritual_ZN27QQuickShapeStrokeFillParamsC1ERKS_(
    const QQuickShapeStrokeFillParams *other) {
  return new QQuickShapeStrokeFillParams(*other);
}

//  reads the data member QColor QQuickShapeStrokeFillParams::strokeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_27QQuickShapeStrokeFillParams11strokeColor(
    QQuickShapeStrokeFillParams *self) {
  return &self->strokeColor;
}

//  writes the data member QColor QQuickShapeStrokeFillParams::strokeColor
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams11strokeColor(
    QQuickShapeStrokeFillParams *self,
    const QColor *value) {
  self->strokeColor = *value;
}

//  reads the data member qreal QQuickShapeStrokeFillParams::strokeWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickShapeStrokeFillParams11strokeWidth(
    QQuickShapeStrokeFillParams *self) {
  return self->strokeWidth;
}

//  writes the data member qreal QQuickShapeStrokeFillParams::strokeWidth
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams11strokeWidth(
    QQuickShapeStrokeFillParams *self,
    qreal value) {
  self->strokeWidth = value;
}

//  reads the data member QColor QQuickShapeStrokeFillParams::fillColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_27QQuickShapeStrokeFillParams9fillColor(
    QQuickShapeStrokeFillParams *self) {
  return &self->fillColor;
}

//  writes the data member QColor QQuickShapeStrokeFillParams::fillColor
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams9fillColor(
    QQuickShapeStrokeFillParams *self,
    const QColor *value) {
  self->fillColor = *value;
}

//  reads the data member QQuickShapePath::FillRule
//      QQuickShapeStrokeFillParams::fillRule
extern "C" Q_DECL_EXPORT
QQuickShapePath::FillRule ritual_get_27QQuickShapeStrokeFillParams8fillRule(
    QQuickShapeStrokeFillParams *self) {
  return self->fillRule;
}

//  writes the data member QQuickShapePath::FillRule
//      QQuickShapeStrokeFillParams::fillRule
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams8fillRule(
    QQuickShapeStrokeFillParams *self,
    QQuickShapePath::FillRule value) {
  self->fillRule = value;
}

//  reads the data member QQuickShapePath::JoinStyle
//      QQuickShapeStrokeFillParams::joinStyle
extern "C" Q_DECL_EXPORT
QQuickShapePath::JoinStyle ritual_get_27QQuickShapeStrokeFillParams9joinStyle(
    QQuickShapeStrokeFillParams *self) {
  return self->joinStyle;
}

//  writes the data member QQuickShapePath::JoinStyle
//      QQuickShapeStrokeFillParams::joinStyle
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams9joinStyle(
    QQuickShapeStrokeFillParams *self,
    QQuickShapePath::JoinStyle value) {
  self->joinStyle = value;
}

//  reads the data member int QQuickShapeStrokeFillParams::miterLimit
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickShapeStrokeFillParams10miterLimit(
    QQuickShapeStrokeFillParams *self) {
  return self->miterLimit;
}

//  writes the data member int QQuickShapeStrokeFillParams::miterLimit
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams10miterLimit(
    QQuickShapeStrokeFillParams *self,
    int value) {
  self->miterLimit = value;
}

//  reads the data member QQuickShapePath::CapStyle
//      QQuickShapeStrokeFillParams::capStyle
extern "C" Q_DECL_EXPORT
QQuickShapePath::CapStyle ritual_get_27QQuickShapeStrokeFillParams8capStyle(
    QQuickShapeStrokeFillParams *self) {
  return self->capStyle;
}

//  writes the data member QQuickShapePath::CapStyle
//      QQuickShapeStrokeFillParams::capStyle
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams8capStyle(
    QQuickShapeStrokeFillParams *self,
    QQuickShapePath::CapStyle value) {
  self->capStyle = value;
}

//  reads the data member QQuickShapePath::StrokeStyle
//      QQuickShapeStrokeFillParams::strokeStyle
extern "C" Q_DECL_EXPORT
QQuickShapePath::StrokeStyle ritual_get_27QQuickShapeStrokeFillParams11strokeStyle(
    QQuickShapeStrokeFillParams *self) {
  return self->strokeStyle;
}

//  writes the data member QQuickShapePath::StrokeStyle
//      QQuickShapeStrokeFillParams::strokeStyle
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams11strokeStyle(
    QQuickShapeStrokeFillParams *self,
    QQuickShapePath::StrokeStyle value) {
  self->strokeStyle = value;
}

//  reads the data member bool QQuickShapeStrokeFillParams::cosmeticStroke
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickShapeStrokeFillParams14cosmeticStroke(
    QQuickShapeStrokeFillParams *self) {
  return self->cosmeticStroke;
}

//  writes the data member bool QQuickShapeStrokeFillParams::cosmeticStroke
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams14cosmeticStroke(
    QQuickShapeStrokeFillParams *self,
    bool value) {
  self->cosmeticStroke = value;
}

//  reads the data member qreal QQuickShapeStrokeFillParams::dashOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickShapeStrokeFillParams10dashOffset(
    QQuickShapeStrokeFillParams *self) {
  return self->dashOffset;
}

//  writes the data member qreal QQuickShapeStrokeFillParams::dashOffset
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams10dashOffset(
    QQuickShapeStrokeFillParams *self,
    qreal value) {
  self->dashOffset = value;
}

//  reads the data member QList<qreal>
//      QQuickShapeStrokeFillParams::dashPattern
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_27QQuickShapeStrokeFillParams11dashPattern(
    QQuickShapeStrokeFillParams *self) {
  return &self->dashPattern;
}

//  writes the data member QList<qreal>
//      QQuickShapeStrokeFillParams::dashPattern
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams11dashPattern(
    QQuickShapeStrokeFillParams *self,
    const QList<double> *value) {
  self->dashPattern = *value;
}

//  reads the data member QQuickShapeGradient *
//      QQuickShapeStrokeFillParams::fillGradient
extern "C" Q_DECL_EXPORT
QQuickShapeGradient *ritual_get_27QQuickShapeStrokeFillParams12fillGradient(
    QQuickShapeStrokeFillParams *self) {
  return self->fillGradient;
}

//  writes the data member QQuickShapeGradient *
//      QQuickShapeStrokeFillParams::fillGradient
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams12fillGradient(
    QQuickShapeStrokeFillParams *self,
    QQuickShapeGradient *value) {
  self->fillGradient = value;
}

//  reads the data member QQuickShapeGradient *
//      QQuickShapeStrokeFillParams::strokeGradient
extern "C" Q_DECL_EXPORT
QQuickShapeGradient *ritual_get_27QQuickShapeStrokeFillParams14strokeGradient(
    QQuickShapeStrokeFillParams *self) {
  return self->strokeGradient;
}

//  writes the data member QQuickShapeGradient *
//      QQuickShapeStrokeFillParams::strokeGradient
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams14strokeGradient(
    QQuickShapeStrokeFillParams *self,
    QQuickShapeGradient *value) {
  self->strokeGradient = value;
}

//  reads the data member QSGTransform
//      QQuickShapeStrokeFillParams::fillTransform
extern "C" Q_DECL_EXPORT
QSGTransform *ritual_get_27QQuickShapeStrokeFillParams13fillTransform(
    QQuickShapeStrokeFillParams *self) {
  return &self->fillTransform;
}

//  writes the data member QSGTransform
//      QQuickShapeStrokeFillParams::fillTransform
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams13fillTransform(
    QQuickShapeStrokeFillParams *self,
    const QSGTransform *value) {
  self->fillTransform = *value;
}

//  reads the data member QQuickItem * QQuickShapeStrokeFillParams::fillItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_27QQuickShapeStrokeFillParams8fillItem(
    QQuickShapeStrokeFillParams *self) {
  return self->fillItem;
}

//  writes the data member QQuickItem * QQuickShapeStrokeFillParams::fillItem
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams8fillItem(
    QQuickShapeStrokeFillParams *self,
    QQuickItem *value) {
  self->fillItem = value;
}

//  reads the data member QQuickShapeTrim * QQuickShapeStrokeFillParams::trim
extern "C" Q_DECL_EXPORT
QQuickShapeTrim *ritual_get_27QQuickShapeStrokeFillParams4trim(
    QQuickShapeStrokeFillParams *self) {
  return self->trim;
}

//  writes the data member QQuickShapeTrim *
//      QQuickShapeStrokeFillParams::trim
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeStrokeFillParams4trim(
    QQuickShapeStrokeFillParams *self,
    QQuickShapeTrim *value) {
  self->trim = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickShapeStrokeFillParams, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickShapeStrokeFillParams() {
  return new QMetaType(QMetaType::fromType<QQuickShapeStrokeFillParams>());
}
