//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiDepthStencilClearValue, the two numbers a pass clears its
//  depth and stencil buffer to. Qt declares it in 'rhi/qrhi.h' and takes
//  its objects in 'QRhiCommandBuffer::beginPass'. The dev tooling writes
//  no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue()
extern "C" Q_DECL_EXPORT
QRhiDepthStencilClearValue *ritual_cute_rhi_clear_value_new() {
  return new QRhiDepthStencilClearValue();
}

//  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue(float d,
//      quint32 s)
extern "C" Q_DECL_EXPORT
QRhiDepthStencilClearValue *ritual_cute_rhi_clear_value_new_of(
    double d,
    quint32 s) {
  return new QRhiDepthStencilClearValue(static_cast<float>(d), s);
}

//  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue(const
//      QRhiDepthStencilClearValue &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiDepthStencilClearValue *ritual_cute_rhi_clear_value_copy(
    const QRhiDepthStencilClearValue *other) {
  return new QRhiDepthStencilClearValue(*other);
}

//  QRhiDepthStencilClearValue::~QRhiDepthStencilClearValue(), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_clear_value_drop(QRhiDepthStencilClearValue *self) {
  delete self;
}

//  float QRhiDepthStencilClearValue::depthClearValue() const
extern "C" Q_DECL_EXPORT
double ritual_cute_rhi_clear_value_depth(
    const QRhiDepthStencilClearValue *self) {
  return static_cast<double>(self->depthClearValue());
}

//  void QRhiDepthStencilClearValue::setDepthClearValue(float d)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_clear_value_set_depth(
    QRhiDepthStencilClearValue *self,
    double d) {
  self->setDepthClearValue(static_cast<float>(d));
}

//  quint32 QRhiDepthStencilClearValue::stencilClearValue() const
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_clear_value_stencil(
    const QRhiDepthStencilClearValue *self) {
  return self->stencilClearValue();
}

//  void QRhiDepthStencilClearValue::setStencilClearValue(quint32 s)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_clear_value_set_stencil(
    QRhiDepthStencilClearValue *self,
    quint32 s) {
  self->setStencilClearValue(s);
}

//  bool operator==(const QRhiDepthStencilClearValue &a, const
//      QRhiDepthStencilClearValue &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_clear_value_equal(
    const QRhiDepthStencilClearValue *a,
    const QRhiDepthStencilClearValue *b) {
  return *a == *b;
}

//  the QMetaType of QRhiDepthStencilClearValue,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiDepthStencilClearValue() {
  return new QMetaType(QMetaType::fromType<QRhiDepthStencilClearValue>());
}

