//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickcontext2d_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_canvas)
#if QT_CONFIG(quick_canvas)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickcontext2d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickContext2D::State::State()
extern "C" Q_DECL_EXPORT
QQuickContext2D::State *ritual_ZN15QQuickContext2D5StateC1Ev() {
  return new QQuickContext2D::State();
}

//  QQuickContext2D::State::~State()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickContext2D5StateD1Ev(QQuickContext2D::State *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_canvas)
#endif  // QT_CONFIG(quick_canvas)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_canvas)
#if QT_CONFIG(quick_canvas)
#include <QtGui/qtransform.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qbrush.h>
#include <QtGui/qcolor.h>
#include <QtGui/qfont.h>
#include <QtCore/qlist.h>

//  QQuickContext2D::State::State(const QQuickContext2D::State &other)
extern "C" Q_DECL_EXPORT
QQuickContext2D::State *ritual_ZN15QQuickContext2D5StateC1ERKS0_(
    const QQuickContext2D::State *other) {
  return new QQuickContext2D::State(*other);
}

//  reads the data member QTransform QQuickContext2D::State::matrix
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_15QQuickContext2D5State6matrix(
    QQuickContext2D::State *self) {
  return &self->matrix;
}

//  writes the data member QTransform QQuickContext2D::State::matrix
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State6matrix(
    QQuickContext2D::State *self,
    const QTransform *value) {
  self->matrix = *value;
}

//  reads the data member QPainterPath QQuickContext2D::State::clipPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_15QQuickContext2D5State8clipPath(
    QQuickContext2D::State *self) {
  return &self->clipPath;
}

//  writes the data member QPainterPath QQuickContext2D::State::clipPath
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State8clipPath(
    QQuickContext2D::State *self,
    const QPainterPath *value) {
  self->clipPath = *value;
}

//  reads the data member QBrush QQuickContext2D::State::strokeStyle
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_15QQuickContext2D5State11strokeStyle(
    QQuickContext2D::State *self) {
  return &self->strokeStyle;
}

//  writes the data member QBrush QQuickContext2D::State::strokeStyle
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State11strokeStyle(
    QQuickContext2D::State *self,
    const QBrush *value) {
  self->strokeStyle = *value;
}

//  reads the data member QBrush QQuickContext2D::State::fillStyle
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_15QQuickContext2D5State9fillStyle(
    QQuickContext2D::State *self) {
  return &self->fillStyle;
}

//  writes the data member QBrush QQuickContext2D::State::fillStyle
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State9fillStyle(
    QQuickContext2D::State *self,
    const QBrush *value) {
  self->fillStyle = *value;
}

//  reads the data member bool QQuickContext2D::State::fillPatternRepeatX
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQuickContext2D5State18fillPatternRepeatX(
    QQuickContext2D::State *self) {
  return self->fillPatternRepeatX;
}

//  writes the data member bool QQuickContext2D::State::fillPatternRepeatX
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State18fillPatternRepeatX(
    QQuickContext2D::State *self,
    bool value) {
  self->fillPatternRepeatX = value;
}

//  reads the data member bool QQuickContext2D::State::fillPatternRepeatY
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQuickContext2D5State18fillPatternRepeatY(
    QQuickContext2D::State *self) {
  return self->fillPatternRepeatY;
}

//  writes the data member bool QQuickContext2D::State::fillPatternRepeatY
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State18fillPatternRepeatY(
    QQuickContext2D::State *self,
    bool value) {
  self->fillPatternRepeatY = value;
}

//  reads the data member bool QQuickContext2D::State::strokePatternRepeatX
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQuickContext2D5State20strokePatternRepeatX(
    QQuickContext2D::State *self) {
  return self->strokePatternRepeatX;
}

//  writes the data member bool QQuickContext2D::State::strokePatternRepeatX
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State20strokePatternRepeatX(
    QQuickContext2D::State *self,
    bool value) {
  self->strokePatternRepeatX = value;
}

//  reads the data member bool QQuickContext2D::State::strokePatternRepeatY
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQuickContext2D5State20strokePatternRepeatY(
    QQuickContext2D::State *self) {
  return self->strokePatternRepeatY;
}

//  writes the data member bool QQuickContext2D::State::strokePatternRepeatY
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State20strokePatternRepeatY(
    QQuickContext2D::State *self,
    bool value) {
  self->strokePatternRepeatY = value;
}

//  reads the data member bool QQuickContext2D::State::invertibleCTM
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQuickContext2D5State13invertibleCTM(
    QQuickContext2D::State *self) {
  return self->invertibleCTM;
}

//  writes the data member bool QQuickContext2D::State::invertibleCTM
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State13invertibleCTM(
    QQuickContext2D::State *self,
    bool value) {
  self->invertibleCTM = value;
}

//  reads the data member bool QQuickContext2D::State::clip
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQuickContext2D5State4clip(QQuickContext2D::State *self) {
  return self->clip;
}

//  writes the data member bool QQuickContext2D::State::clip
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State4clip(
    QQuickContext2D::State *self,
    bool value) {
  self->clip = value;
}

//  reads the data member Qt::FillRule QQuickContext2D::State::fillRule
extern "C" Q_DECL_EXPORT
Qt::FillRule ritual_get_15QQuickContext2D5State8fillRule(
    QQuickContext2D::State *self) {
  return self->fillRule;
}

//  writes the data member Qt::FillRule QQuickContext2D::State::fillRule
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State8fillRule(
    QQuickContext2D::State *self,
    Qt::FillRule value) {
  self->fillRule = value;
}

//  reads the data member qreal QQuickContext2D::State::globalAlpha
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QQuickContext2D5State11globalAlpha(
    QQuickContext2D::State *self) {
  return self->globalAlpha;
}

//  writes the data member qreal QQuickContext2D::State::globalAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State11globalAlpha(
    QQuickContext2D::State *self,
    qreal value) {
  self->globalAlpha = value;
}

//  reads the data member qreal QQuickContext2D::State::lineWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QQuickContext2D5State9lineWidth(
    QQuickContext2D::State *self) {
  return self->lineWidth;
}

//  writes the data member qreal QQuickContext2D::State::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State9lineWidth(
    QQuickContext2D::State *self,
    qreal value) {
  self->lineWidth = value;
}

//  reads the data member Qt::PenCapStyle QQuickContext2D::State::lineCap
extern "C" Q_DECL_EXPORT
Qt::PenCapStyle ritual_get_15QQuickContext2D5State7lineCap(
    QQuickContext2D::State *self) {
  return self->lineCap;
}

//  writes the data member Qt::PenCapStyle QQuickContext2D::State::lineCap
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State7lineCap(
    QQuickContext2D::State *self,
    Qt::PenCapStyle value) {
  self->lineCap = value;
}

//  reads the data member Qt::PenJoinStyle QQuickContext2D::State::lineJoin
extern "C" Q_DECL_EXPORT
Qt::PenJoinStyle ritual_get_15QQuickContext2D5State8lineJoin(
    QQuickContext2D::State *self) {
  return self->lineJoin;
}

//  writes the data member Qt::PenJoinStyle QQuickContext2D::State::lineJoin
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State8lineJoin(
    QQuickContext2D::State *self,
    Qt::PenJoinStyle value) {
  self->lineJoin = value;
}

//  reads the data member QList<qreal> QQuickContext2D::State::lineDash
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_15QQuickContext2D5State8lineDash(
    QQuickContext2D::State *self) {
  return &self->lineDash;
}

//  writes the data member QList<qreal> QQuickContext2D::State::lineDash
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State8lineDash(
    QQuickContext2D::State *self,
    const QList<double> *value) {
  self->lineDash = *value;
}

//  reads the data member qreal QQuickContext2D::State::lineDashOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QQuickContext2D5State14lineDashOffset(
    QQuickContext2D::State *self) {
  return self->lineDashOffset;
}

//  writes the data member qreal QQuickContext2D::State::lineDashOffset
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State14lineDashOffset(
    QQuickContext2D::State *self,
    qreal value) {
  self->lineDashOffset = value;
}

//  reads the data member qreal QQuickContext2D::State::miterLimit
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QQuickContext2D5State10miterLimit(
    QQuickContext2D::State *self) {
  return self->miterLimit;
}

//  writes the data member qreal QQuickContext2D::State::miterLimit
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State10miterLimit(
    QQuickContext2D::State *self,
    qreal value) {
  self->miterLimit = value;
}

//  reads the data member qreal QQuickContext2D::State::shadowOffsetX
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QQuickContext2D5State13shadowOffsetX(
    QQuickContext2D::State *self) {
  return self->shadowOffsetX;
}

//  writes the data member qreal QQuickContext2D::State::shadowOffsetX
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State13shadowOffsetX(
    QQuickContext2D::State *self,
    qreal value) {
  self->shadowOffsetX = value;
}

//  reads the data member qreal QQuickContext2D::State::shadowOffsetY
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QQuickContext2D5State13shadowOffsetY(
    QQuickContext2D::State *self) {
  return self->shadowOffsetY;
}

//  writes the data member qreal QQuickContext2D::State::shadowOffsetY
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State13shadowOffsetY(
    QQuickContext2D::State *self,
    qreal value) {
  self->shadowOffsetY = value;
}

//  reads the data member qreal QQuickContext2D::State::shadowBlur
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QQuickContext2D5State10shadowBlur(
    QQuickContext2D::State *self) {
  return self->shadowBlur;
}

//  writes the data member qreal QQuickContext2D::State::shadowBlur
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State10shadowBlur(
    QQuickContext2D::State *self,
    qreal value) {
  self->shadowBlur = value;
}

//  reads the data member QColor QQuickContext2D::State::shadowColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_15QQuickContext2D5State11shadowColor(
    QQuickContext2D::State *self) {
  return &self->shadowColor;
}

//  writes the data member QColor QQuickContext2D::State::shadowColor
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State11shadowColor(
    QQuickContext2D::State *self,
    const QColor *value) {
  self->shadowColor = *value;
}

//  reads the data member QPainter::CompositionMode
//      QQuickContext2D::State::globalCompositeOperation
extern "C" Q_DECL_EXPORT
QPainter::CompositionMode ritual_get_15QQuickContext2D5State24globalCompositeOperation(
    QQuickContext2D::State *self) {
  return self->globalCompositeOperation;
}

//  writes the data member QPainter::CompositionMode
//      QQuickContext2D::State::globalCompositeOperation
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State24globalCompositeOperation(
    QQuickContext2D::State *self,
    QPainter::CompositionMode value) {
  self->globalCompositeOperation = value;
}

//  reads the data member QFont QQuickContext2D::State::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_15QQuickContext2D5State4font(
    QQuickContext2D::State *self) {
  return &self->font;
}

//  writes the data member QFont QQuickContext2D::State::font
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State4font(
    QQuickContext2D::State *self,
    const QFont *value) {
  self->font = *value;
}

//  reads the data member QQuickContext2D::TextAlignType
//      QQuickContext2D::State::textAlign
extern "C" Q_DECL_EXPORT
QQuickContext2D::TextAlignType ritual_get_15QQuickContext2D5State9textAlign(
    QQuickContext2D::State *self) {
  return self->textAlign;
}

//  writes the data member QQuickContext2D::TextAlignType
//      QQuickContext2D::State::textAlign
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State9textAlign(
    QQuickContext2D::State *self,
    QQuickContext2D::TextAlignType value) {
  self->textAlign = value;
}

//  reads the data member QQuickContext2D::TextBaseLineType
//      QQuickContext2D::State::textBaseline
extern "C" Q_DECL_EXPORT
QQuickContext2D::TextBaseLineType ritual_get_15QQuickContext2D5State12textBaseline(
    QQuickContext2D::State *self) {
  return self->textBaseline;
}

//  writes the data member QQuickContext2D::TextBaseLineType
//      QQuickContext2D::State::textBaseline
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickContext2D5State12textBaseline(
    QQuickContext2D::State *self,
    QQuickContext2D::TextBaseLineType value) {
  self->textBaseline = value;
}

#endif  // QT_CONFIG(quick_canvas)
#endif  // QT_CONFIG(quick_canvas)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_canvas)
#if QT_CONFIG(quick_canvas)

//  the QMetaType of QQuickContext2D::State, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickContext2D_State() {
  return new QMetaType(QMetaType::fromType<QQuickContext2D::State>());
}

#endif  // QT_CONFIG(quick_canvas)
#endif  // QT_CONFIG(quick_canvas)
