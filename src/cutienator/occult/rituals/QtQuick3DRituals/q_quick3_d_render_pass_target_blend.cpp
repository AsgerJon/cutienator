//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dshaderutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QQuick3DRenderPassTargetBlend::operator==(const
//      QQuick3DRenderPassTargetBlend &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QQuick3DRenderPassTargetBlendeqERKS_(
    const QQuick3DRenderPassTargetBlend *self,
    const QQuick3DRenderPassTargetBlend *other) {
  return self->operator==(*other);
}

//  QQuick3DRenderPassTargetBlend::QQuick3DRenderPassTargetBlend()
extern "C" Q_DECL_EXPORT
QQuick3DRenderPassTargetBlend *ritual_ZN29QQuick3DRenderPassTargetBlendC1Ev() {
  return new QQuick3DRenderPassTargetBlend();
}

//  QQuick3DRenderPassTargetBlend::QQuick3DRenderPassTargetBlend(QRhiGraphics
//      Pipeline::TargetBlend targetBlend)
extern "C" Q_DECL_EXPORT
QQuick3DRenderPassTargetBlend *ritual_ZN29QQuick3DRenderPassTargetBlendC1EN20QRhiGraphicsPipeline11TargetBlendE(
    const QRhiGraphicsPipeline::TargetBlend *targetBlend) {
  return new QQuick3DRenderPassTargetBlend(*targetBlend);
}

//  QRhiGraphicsPipeline::TargetBlend
//      QQuick3DRenderPassTargetBlend::toRhiTargetBlend() const
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_ZNK29QQuick3DRenderPassTargetBlend16toRhiTargetBlendEv(
    const QQuick3DRenderPassTargetBlend *self) {
  return new QRhiGraphicsPipeline::TargetBlend(self->toRhiTargetBlend());
}

//  QQuick3DRenderPassTargetBlend::~QQuick3DRenderPassTargetBlend()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuick3DRenderPassTargetBlendD1Ev(
    QQuick3DRenderPassTargetBlend *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DRenderPassTargetBlend::QQuick3DRenderPassTargetBlend(const
//      QQuick3DRenderPassTargetBlend &other)
extern "C" Q_DECL_EXPORT
QQuick3DRenderPassTargetBlend *ritual_ZN29QQuick3DRenderPassTargetBlendC1ERKS_(
    const QQuick3DRenderPassTargetBlend *other) {
  return new QQuick3DRenderPassTargetBlend(*other);
}

//  reads the data member ColorMask QQuick3DRenderPassTargetBlend::colorWrite
extern "C" Q_DECL_EXPORT
int ritual_get_29QQuick3DRenderPassTargetBlend10colorWrite(
    QQuick3DRenderPassTargetBlend *self) {
  return static_cast<int>(self->colorWrite.toInt());
}

//  writes the data member ColorMask
//      QQuick3DRenderPassTargetBlend::colorWrite
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DRenderPassTargetBlend10colorWrite(
    QQuick3DRenderPassTargetBlend *self,
    int value) {
  self->colorWrite = QFlags<QQuick3DRenderPassTargetBlend::ColorMaskComponent>::fromInt(value);
}

//  reads the data member bool QQuick3DRenderPassTargetBlend::enable
extern "C" Q_DECL_EXPORT
bool ritual_get_29QQuick3DRenderPassTargetBlend6enable(
    QQuick3DRenderPassTargetBlend *self) {
  return self->enable;
}

//  writes the data member bool QQuick3DRenderPassTargetBlend::enable
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DRenderPassTargetBlend6enable(
    QQuick3DRenderPassTargetBlend *self,
    bool value) {
  self->enable = value;
}

//  reads the data member BlendFactor QQuick3DRenderPassTargetBlend::srcColor
extern "C" Q_DECL_EXPORT
QQuick3DRenderPassTargetBlend::BlendFactor ritual_get_29QQuick3DRenderPassTargetBlend8srcColor(
    QQuick3DRenderPassTargetBlend *self) {
  return self->srcColor;
}

//  writes the data member BlendFactor
//      QQuick3DRenderPassTargetBlend::srcColor
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DRenderPassTargetBlend8srcColor(
    QQuick3DRenderPassTargetBlend *self,
    QQuick3DRenderPassTargetBlend::BlendFactor value) {
  self->srcColor = value;
}

//  reads the data member BlendFactor QQuick3DRenderPassTargetBlend::dstColor
extern "C" Q_DECL_EXPORT
QQuick3DRenderPassTargetBlend::BlendFactor ritual_get_29QQuick3DRenderPassTargetBlend8dstColor(
    QQuick3DRenderPassTargetBlend *self) {
  return self->dstColor;
}

//  writes the data member BlendFactor
//      QQuick3DRenderPassTargetBlend::dstColor
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DRenderPassTargetBlend8dstColor(
    QQuick3DRenderPassTargetBlend *self,
    QQuick3DRenderPassTargetBlend::BlendFactor value) {
  self->dstColor = value;
}

//  reads the data member BlendOperation
//      QQuick3DRenderPassTargetBlend::opColor
extern "C" Q_DECL_EXPORT
QQuick3DRenderPassTargetBlend::BlendOperation ritual_get_29QQuick3DRenderPassTargetBlend7opColor(
    QQuick3DRenderPassTargetBlend *self) {
  return self->opColor;
}

//  writes the data member BlendOperation
//      QQuick3DRenderPassTargetBlend::opColor
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DRenderPassTargetBlend7opColor(
    QQuick3DRenderPassTargetBlend *self,
    QQuick3DRenderPassTargetBlend::BlendOperation value) {
  self->opColor = value;
}

//  reads the data member BlendFactor QQuick3DRenderPassTargetBlend::srcAlpha
extern "C" Q_DECL_EXPORT
QQuick3DRenderPassTargetBlend::BlendFactor ritual_get_29QQuick3DRenderPassTargetBlend8srcAlpha(
    QQuick3DRenderPassTargetBlend *self) {
  return self->srcAlpha;
}

//  writes the data member BlendFactor
//      QQuick3DRenderPassTargetBlend::srcAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DRenderPassTargetBlend8srcAlpha(
    QQuick3DRenderPassTargetBlend *self,
    QQuick3DRenderPassTargetBlend::BlendFactor value) {
  self->srcAlpha = value;
}

//  reads the data member BlendFactor QQuick3DRenderPassTargetBlend::dstAlpha
extern "C" Q_DECL_EXPORT
QQuick3DRenderPassTargetBlend::BlendFactor ritual_get_29QQuick3DRenderPassTargetBlend8dstAlpha(
    QQuick3DRenderPassTargetBlend *self) {
  return self->dstAlpha;
}

//  writes the data member BlendFactor
//      QQuick3DRenderPassTargetBlend::dstAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DRenderPassTargetBlend8dstAlpha(
    QQuick3DRenderPassTargetBlend *self,
    QQuick3DRenderPassTargetBlend::BlendFactor value) {
  self->dstAlpha = value;
}

//  reads the data member BlendOperation
//      QQuick3DRenderPassTargetBlend::opAlpha
extern "C" Q_DECL_EXPORT
QQuick3DRenderPassTargetBlend::BlendOperation ritual_get_29QQuick3DRenderPassTargetBlend7opAlpha(
    QQuick3DRenderPassTargetBlend *self) {
  return self->opAlpha;
}

//  writes the data member BlendOperation
//      QQuick3DRenderPassTargetBlend::opAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuick3DRenderPassTargetBlend7opAlpha(
    QQuick3DRenderPassTargetBlend *self,
    QQuick3DRenderPassTargetBlend::BlendOperation value) {
  self->opAlpha = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DRenderPassTargetBlend, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DRenderPassTargetBlend() {
  return new QMetaType(QMetaType::fromType<QQuick3DRenderPassTargetBlend>());
}

//  the meta-object moc wrote for QQuick3DRenderPassTargetBlend, which Qt
//      marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DRenderPassTargetBlend() {
  return &QQuick3DRenderPassTargetBlend::staticMetaObject;
}
