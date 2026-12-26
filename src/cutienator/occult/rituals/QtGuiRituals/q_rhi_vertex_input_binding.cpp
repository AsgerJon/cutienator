//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiVertexInputBinding, how one buffer of corners is stepped
//  through. Qt declares it in 'rhi/qrhi.h' and takes its objects in
//  'QRhiVertexInputLayout::setBindings'. The dev tooling writes no ritual
//  file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QRhiVertexInputBinding::QRhiVertexInputBinding()
extern "C" Q_DECL_EXPORT
QRhiVertexInputBinding *ritual_cute_rhi_vertex_binding_new() {
  return new QRhiVertexInputBinding();
}

//  QRhiVertexInputBinding::QRhiVertexInputBinding(quint32 stride,
//      Classification cls, quint32 stepRate)
extern "C" Q_DECL_EXPORT
QRhiVertexInputBinding *ritual_cute_rhi_vertex_binding_new_of(
    quint32 stride,
    int cls,
    quint32 stepRate) {
  return new QRhiVertexInputBinding(
      stride, static_cast<QRhiVertexInputBinding::Classification>(cls),
      stepRate);
}

//  QRhiVertexInputBinding::QRhiVertexInputBinding(const
//      QRhiVertexInputBinding &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiVertexInputBinding *ritual_cute_rhi_vertex_binding_copy(
    const QRhiVertexInputBinding *other) {
  return new QRhiVertexInputBinding(*other);
}

//  QRhiVertexInputBinding::~QRhiVertexInputBinding(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_binding_drop(QRhiVertexInputBinding *self) {
  delete self;
}

//  quint32 QRhiVertexInputBinding::stride() const
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_vertex_binding_stride(
    const QRhiVertexInputBinding *self) {
  return self->stride();
}

//  void QRhiVertexInputBinding::setStride(quint32 s)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_binding_set_stride(
    QRhiVertexInputBinding *self,
    quint32 s) {
  self->setStride(s);
}

//  Classification QRhiVertexInputBinding::classification() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_vertex_binding_classification(
    const QRhiVertexInputBinding *self) {
  return static_cast<int>(self->classification());
}

//  void QRhiVertexInputBinding::setClassification(Classification c)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_binding_set_classification(
    QRhiVertexInputBinding *self,
    int c) {
  self->setClassification(
      static_cast<QRhiVertexInputBinding::Classification>(c));
}

//  quint32 QRhiVertexInputBinding::instanceStepRate() const
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_vertex_binding_instance_step_rate(
    const QRhiVertexInputBinding *self) {
  return self->instanceStepRate();
}

//  void QRhiVertexInputBinding::setInstanceStepRate(quint32 rate)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_binding_set_instance_step_rate(
    QRhiVertexInputBinding *self,
    quint32 rate) {
  self->setInstanceStepRate(rate);
}

//  bool operator==(const QRhiVertexInputBinding &a, const
//      QRhiVertexInputBinding &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_vertex_binding_equal(
    const QRhiVertexInputBinding *a,
    const QRhiVertexInputBinding *b) {
  return *a == *b;
}

//  the QMetaType of QRhiVertexInputBinding,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVertexInputBinding() {
  return new QMetaType(QMetaType::fromType<QRhiVertexInputBinding>());
}

