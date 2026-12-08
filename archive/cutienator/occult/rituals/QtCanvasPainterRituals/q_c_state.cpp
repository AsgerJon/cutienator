//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengineutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCState::~QCState()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QCStateD1Ev(QCState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qtransform.h>
#include <QtGui/qfont.h>
#include <QtCanvasPainter/private/qcpaint_p.h>
#include <QtCanvasPainter/qcanvasbrush.h>
#include <QtCore/qlist.h>

//  QCState::QCState()
extern "C" Q_DECL_EXPORT
QCState *ritual_ZN7QCStateC1Ev() {
  return new QCState();
}

//  QCState::QCState(const QCState &other)
extern "C" Q_DECL_EXPORT
QCState *ritual_ZN7QCStateC1ERKS_(const QCState *other) {
  return new QCState(*other);
}

//  reads the data member QTransform QCState::transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_7QCState9transform(QCState *self) {
  return &self->transform;
}

//  writes the data member QTransform QCState::transform
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState9transform(QCState *self, const QTransform *value) {
  self->transform = *value;
}

//  reads the data member QTransform QCState::brushTransform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_7QCState14brushTransform(QCState *self) {
  return &self->brushTransform;
}

//  writes the data member QTransform QCState::brushTransform
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState14brushTransform(
    QCState *self,
    const QTransform *value) {
  self->brushTransform = *value;
}

//  reads the data member QFont QCState::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_7QCState4font(QCState *self) {
  return &self->font;
}

//  writes the data member QFont QCState::font
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState4font(QCState *self, const QFont *value) {
  self->font = *value;
}

//  reads the data member QCClip QCState::clip
extern "C" Q_DECL_EXPORT
QCClip *ritual_get_7QCState4clip(QCState *self) {
  return &self->clip;
}

//  writes the data member QCClip QCState::clip
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState4clip(QCState *self, const QCClip *value) {
  self->clip = *value;
}

//  reads the data member QCPaint QCState::fill
extern "C" Q_DECL_EXPORT
QCPaint *ritual_get_7QCState4fill(QCState *self) {
  return &self->fill;
}

//  writes the data member QCPaint QCState::fill
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState4fill(QCState *self, const QCPaint *value) {
  self->fill = *value;
}

//  reads the data member QCPaint QCState::stroke
extern "C" Q_DECL_EXPORT
QCPaint *ritual_get_7QCState6stroke(QCState *self) {
  return &self->stroke;
}

//  writes the data member QCPaint QCState::stroke
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState6stroke(QCState *self, const QCPaint *value) {
  self->stroke = *value;
}

//  reads the data member QCanvasBrush QCState::customFill
extern "C" Q_DECL_EXPORT
QCanvasBrush *ritual_get_7QCState10customFill(QCState *self) {
  return &self->customFill;
}

//  writes the data member QCanvasBrush QCState::customFill
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState10customFill(
    QCState *self,
    const QCanvasBrush *value) {
  self->customFill = *value;
}

//  reads the data member QCanvasBrush QCState::customStroke
extern "C" Q_DECL_EXPORT
QCanvasBrush *ritual_get_7QCState12customStroke(QCState *self) {
  return &self->customStroke;
}

//  writes the data member QCanvasBrush QCState::customStroke
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState12customStroke(
    QCState *self,
    const QCanvasBrush *value) {
  self->customStroke = *value;
}

//  reads the data member float QCState::strokeWidth
extern "C" Q_DECL_EXPORT
float ritual_get_7QCState11strokeWidth(QCState *self) {
  return self->strokeWidth;
}

//  writes the data member float QCState::strokeWidth
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState11strokeWidth(QCState *self, float value) {
  self->strokeWidth = value;
}

//  reads the data member float QCState::antialias
extern "C" Q_DECL_EXPORT
float ritual_get_7QCState9antialias(QCState *self) {
  return self->antialias;
}

//  writes the data member float QCState::antialias
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState9antialias(QCState *self, float value) {
  self->antialias = value;
}

//  reads the data member float QCState::miterLimit
extern "C" Q_DECL_EXPORT
float ritual_get_7QCState10miterLimit(QCState *self) {
  return self->miterLimit;
}

//  writes the data member float QCState::miterLimit
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState10miterLimit(QCState *self, float value) {
  self->miterLimit = value;
}

//  reads the data member float QCState::alpha
extern "C" Q_DECL_EXPORT
float ritual_get_7QCState5alpha(QCState *self) {
  return self->alpha;
}

//  writes the data member float QCState::alpha
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState5alpha(QCState *self, float value) {
  self->alpha = value;
}

//  reads the data member float QCState::brightness
extern "C" Q_DECL_EXPORT
float ritual_get_7QCState10brightness(QCState *self) {
  return self->brightness;
}

//  writes the data member float QCState::brightness
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState10brightness(QCState *self, float value) {
  self->brightness = value;
}

//  reads the data member float QCState::contrast
extern "C" Q_DECL_EXPORT
float ritual_get_7QCState8contrast(QCState *self) {
  return self->contrast;
}

//  writes the data member float QCState::contrast
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState8contrast(QCState *self, float value) {
  self->contrast = value;
}

//  reads the data member float QCState::saturation
extern "C" Q_DECL_EXPORT
float ritual_get_7QCState10saturation(QCState *self) {
  return self->saturation;
}

//  writes the data member float QCState::saturation
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState10saturation(QCState *self, float value) {
  self->saturation = value;
}

//  reads the data member float QCState::textLineHeight
extern "C" Q_DECL_EXPORT
float ritual_get_7QCState14textLineHeight(QCState *self) {
  return self->textLineHeight;
}

//  writes the data member float QCState::textLineHeight
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState14textLineHeight(QCState *self, float value) {
  self->textLineHeight = value;
}

//  reads the data member float QCState::textAntialias
extern "C" Q_DECL_EXPORT
float ritual_get_7QCState13textAntialias(QCState *self) {
  return self->textAntialias;
}

//  writes the data member float QCState::textAntialias
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState13textAntialias(QCState *self, float value) {
  self->textAntialias = value;
}

//  reads the data member QCanvasPainter::CompositeOperation
//      QCState::compositeOperation
extern "C" Q_DECL_EXPORT
QCanvasPainter::CompositeOperation ritual_get_7QCState18compositeOperation(
    QCState *self) {
  return self->compositeOperation;
}

//  writes the data member QCanvasPainter::CompositeOperation
//      QCState::compositeOperation
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState18compositeOperation(
    QCState *self,
    QCanvasPainter::CompositeOperation value) {
  self->compositeOperation = value;
}

//  reads the data member QCanvasPainter::LineJoin QCState::lineJoin
extern "C" Q_DECL_EXPORT
QCanvasPainter::LineJoin ritual_get_7QCState8lineJoin(QCState *self) {
  return self->lineJoin;
}

//  writes the data member QCanvasPainter::LineJoin QCState::lineJoin
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState8lineJoin(
    QCState *self,
    QCanvasPainter::LineJoin value) {
  self->lineJoin = value;
}

//  reads the data member QCanvasPainter::LineCap QCState::lineCap
extern "C" Q_DECL_EXPORT
QCanvasPainter::LineCap ritual_get_7QCState7lineCap(QCState *self) {
  return self->lineCap;
}

//  writes the data member QCanvasPainter::LineCap QCState::lineCap
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState7lineCap(
    QCState *self,
    QCanvasPainter::LineCap value) {
  self->lineCap = value;
}

//  reads the data member QCanvasPainter::PathWinding QCState::winding
extern "C" Q_DECL_EXPORT
QCanvasPainter::PathWinding ritual_get_7QCState7winding(QCState *self) {
  return self->winding;
}

//  writes the data member QCanvasPainter::PathWinding QCState::winding
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState7winding(
    QCState *self,
    QCanvasPainter::PathWinding value) {
  self->winding = value;
}

//  reads the data member QCanvasPainter::WrapMode QCState::textWrapMode
extern "C" Q_DECL_EXPORT
QCanvasPainter::WrapMode ritual_get_7QCState12textWrapMode(QCState *self) {
  return self->textWrapMode;
}

//  writes the data member QCanvasPainter::WrapMode QCState::textWrapMode
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState12textWrapMode(
    QCState *self,
    QCanvasPainter::WrapMode value) {
  self->textWrapMode = value;
}

//  reads the data member QCanvasPainter::TextAlign QCState::textAlignment
extern "C" Q_DECL_EXPORT
QCanvasPainter::TextAlign ritual_get_7QCState13textAlignment(QCState *self) {
  return self->textAlignment;
}

//  writes the data member QCanvasPainter::TextAlign QCState::textAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState13textAlignment(
    QCState *self,
    QCanvasPainter::TextAlign value) {
  self->textAlignment = value;
}

//  reads the data member QCanvasPainter::TextBaseline QCState::textBaseline
extern "C" Q_DECL_EXPORT
QCanvasPainter::TextBaseline ritual_get_7QCState12textBaseline(
    QCState *self) {
  return self->textBaseline;
}

//  writes the data member QCanvasPainter::TextBaseline QCState::textBaseline
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState12textBaseline(
    QCState *self,
    QCanvasPainter::TextBaseline value) {
  self->textBaseline = value;
}

//  reads the data member QCanvasPainter::TextDirection
//      QCState::textDirection
extern "C" Q_DECL_EXPORT
QCanvasPainter::TextDirection ritual_get_7QCState13textDirection(
    QCState *self) {
  return self->textDirection;
}

//  writes the data member QCanvasPainter::TextDirection
//      QCState::textDirection
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState13textDirection(
    QCState *self,
    QCanvasPainter::TextDirection value) {
  self->textDirection = value;
}

//  reads the data member QCanvasPainter::FillRule QCState::fillRule
extern "C" Q_DECL_EXPORT
QCanvasPainter::FillRule ritual_get_7QCState8fillRule(QCState *self) {
  return self->fillRule;
}

//  writes the data member QCanvasPainter::FillRule QCState::fillRule
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState8fillRule(
    QCState *self,
    QCanvasPainter::FillRule value) {
  self->fillRule = value;
}

//  reads the data member bool QCState::blendEnable
extern "C" Q_DECL_EXPORT
bool ritual_get_7QCState11blendEnable(QCState *self) {
  return self->blendEnable;
}

//  writes the data member bool QCState::blendEnable
extern "C" Q_DECL_EXPORT
void ritual_set_7QCState11blendEnable(QCState *self, bool value) {
  self->blendEnable = value;
}

//  QList<QCState>::QList()
extern "C" Q_DECL_EXPORT
QList<QCState> *ritual_list_make_QCState() {
  return new QList<QCState>();
}

//  void QList<QCState>::append(const QCState &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCState(QList<QCState> *self, const QCState *element) {
  self->append(*element);
}

//  qsizetype QList<QCState>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCState(const QList<QCState> *self) {
  return self->size();
}

//  const QCState &QList<QCState>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCState *ritual_list_at_QCState(
    const QList<QCState> *self,
    long long index) {
  return new QCState(self->at(index));
}

//  QList<QCState>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCState(QList<QCState> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCState, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCState() {
  return new QMetaType(QMetaType::fromType<QCState>());
}

//  the QMetaType of QList<QCState>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCState() {
  return new QMetaType(QMetaType::fromType<QList<QCState>>());
}

//  the QMetaSequence of QList<QCState>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCState() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCState>>());
}
