//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiGraphicsPipeline::TargetBlend::~TargetBlend()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRhiGraphicsPipeline11TargetBlendD1Ev(
    QRhiGraphicsPipeline::TargetBlend *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiGraphicsPipeline::TargetBlend::TargetBlend()
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_ZN20QRhiGraphicsPipeline11TargetBlendC1Ev() {
  return new QRhiGraphicsPipeline::TargetBlend();
}

//  QRhiGraphicsPipeline::TargetBlend::TargetBlend(const
//      QRhiGraphicsPipeline::TargetBlend &other)
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_ZN20QRhiGraphicsPipeline11TargetBlendC1ERKS0_(
    const QRhiGraphicsPipeline::TargetBlend *other) {
  return new QRhiGraphicsPipeline::TargetBlend(*other);
}

//  reads the data member ColorMask
//      QRhiGraphicsPipeline::TargetBlend::colorWrite
extern "C" Q_DECL_EXPORT
int ritual_get_20QRhiGraphicsPipeline11TargetBlend10colorWrite(
    QRhiGraphicsPipeline::TargetBlend *self) {
  return static_cast<int>(self->colorWrite.toInt());
}

//  writes the data member ColorMask
//      QRhiGraphicsPipeline::TargetBlend::colorWrite
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline11TargetBlend10colorWrite(
    QRhiGraphicsPipeline::TargetBlend *self,
    int value) {
  self->colorWrite = QFlags<QRhiGraphicsPipeline::ColorMaskComponent>::fromInt(value);
}

//  reads the data member bool QRhiGraphicsPipeline::TargetBlend::enable
extern "C" Q_DECL_EXPORT
bool ritual_get_20QRhiGraphicsPipeline11TargetBlend6enable(
    QRhiGraphicsPipeline::TargetBlend *self) {
  return self->enable;
}

//  writes the data member bool QRhiGraphicsPipeline::TargetBlend::enable
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline11TargetBlend6enable(
    QRhiGraphicsPipeline::TargetBlend *self,
    bool value) {
  self->enable = value;
}

//  reads the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::srcColor
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_20QRhiGraphicsPipeline11TargetBlend8srcColor(
    QRhiGraphicsPipeline::TargetBlend *self) {
  return self->srcColor;
}

//  writes the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::srcColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline11TargetBlend8srcColor(
    QRhiGraphicsPipeline::TargetBlend *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->srcColor = value;
}

//  reads the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::dstColor
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_20QRhiGraphicsPipeline11TargetBlend8dstColor(
    QRhiGraphicsPipeline::TargetBlend *self) {
  return self->dstColor;
}

//  writes the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::dstColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline11TargetBlend8dstColor(
    QRhiGraphicsPipeline::TargetBlend *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->dstColor = value;
}

//  reads the data member BlendOp QRhiGraphicsPipeline::TargetBlend::opColor
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendOp ritual_get_20QRhiGraphicsPipeline11TargetBlend7opColor(
    QRhiGraphicsPipeline::TargetBlend *self) {
  return self->opColor;
}

//  writes the data member BlendOp QRhiGraphicsPipeline::TargetBlend::opColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline11TargetBlend7opColor(
    QRhiGraphicsPipeline::TargetBlend *self,
    QRhiGraphicsPipeline::BlendOp value) {
  self->opColor = value;
}

//  reads the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::srcAlpha
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_20QRhiGraphicsPipeline11TargetBlend8srcAlpha(
    QRhiGraphicsPipeline::TargetBlend *self) {
  return self->srcAlpha;
}

//  writes the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::srcAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline11TargetBlend8srcAlpha(
    QRhiGraphicsPipeline::TargetBlend *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->srcAlpha = value;
}

//  reads the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::dstAlpha
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_20QRhiGraphicsPipeline11TargetBlend8dstAlpha(
    QRhiGraphicsPipeline::TargetBlend *self) {
  return self->dstAlpha;
}

//  writes the data member BlendFactor
//      QRhiGraphicsPipeline::TargetBlend::dstAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline11TargetBlend8dstAlpha(
    QRhiGraphicsPipeline::TargetBlend *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->dstAlpha = value;
}

//  reads the data member BlendOp QRhiGraphicsPipeline::TargetBlend::opAlpha
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendOp ritual_get_20QRhiGraphicsPipeline11TargetBlend7opAlpha(
    QRhiGraphicsPipeline::TargetBlend *self) {
  return self->opAlpha;
}

//  writes the data member BlendOp QRhiGraphicsPipeline::TargetBlend::opAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiGraphicsPipeline11TargetBlend7opAlpha(
    QRhiGraphicsPipeline::TargetBlend *self,
    QRhiGraphicsPipeline::BlendOp value) {
  self->opAlpha = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiGraphicsPipeline::TargetBlend, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiGraphicsPipeline_TargetBlend() {
  return new QMetaType(QMetaType::fromType<QRhiGraphicsPipeline::TargetBlend>());
}
