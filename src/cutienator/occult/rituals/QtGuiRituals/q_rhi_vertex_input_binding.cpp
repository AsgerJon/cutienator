//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiVertexInputBinding::QRhiVertexInputBinding()
extern "C" Q_DECL_EXPORT
QRhiVertexInputBinding *ritual_ZN22QRhiVertexInputBindingC1Ev() {
  return new QRhiVertexInputBinding();
}

//  QRhiVertexInputBinding::QRhiVertexInputBinding(quint32 stride,
//      Classification cls, quint32 stepRate)
extern "C" Q_DECL_EXPORT
QRhiVertexInputBinding *ritual_ZN22QRhiVertexInputBindingC1EjNS_14ClassificationEj(
    quint32 stride,
    QRhiVertexInputBinding::Classification cls,
    quint32 stepRate) {
  return new QRhiVertexInputBinding(stride, cls, stepRate);
}

//  quint32 QRhiVertexInputBinding::stride() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK22QRhiVertexInputBinding6strideEv(
    const QRhiVertexInputBinding *self) {
  return self->stride();
}

//  void QRhiVertexInputBinding::setStride(quint32 s)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRhiVertexInputBinding9setStrideEj(
    QRhiVertexInputBinding *self,
    quint32 s) {
  self->setStride(s);
}

//  Classification QRhiVertexInputBinding::classification() const
extern "C" Q_DECL_EXPORT
QRhiVertexInputBinding::Classification ritual_ZNK22QRhiVertexInputBinding14classificationEv(
    const QRhiVertexInputBinding *self) {
  return self->classification();
}

//  void QRhiVertexInputBinding::setClassification(Classification c)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRhiVertexInputBinding17setClassificationENS_14ClassificationE(
    QRhiVertexInputBinding *self,
    QRhiVertexInputBinding::Classification c) {
  self->setClassification(c);
}

//  quint32 QRhiVertexInputBinding::instanceStepRate() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK22QRhiVertexInputBinding16instanceStepRateEv(
    const QRhiVertexInputBinding *self) {
  return self->instanceStepRate();
}

//  void QRhiVertexInputBinding::setInstanceStepRate(quint32 rate)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRhiVertexInputBinding19setInstanceStepRateEj(
    QRhiVertexInputBinding *self,
    quint32 rate) {
  self->setInstanceStepRate(rate);
}

//  bool operator==(const QRhiVertexInputBinding &a, const
//      QRhiVertexInputBinding &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK22QRhiVertexInputBindingS1_(
    const QRhiVertexInputBinding *a,
    const QRhiVertexInputBinding *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QRhiVertexInputBinding &a, const
//      QRhiVertexInputBinding &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK22QRhiVertexInputBindingS1_(
    const QRhiVertexInputBinding *a,
    const QRhiVertexInputBinding *b) {
  return operator!=(*a, *b);
}

//  QRhiVertexInputBinding::~QRhiVertexInputBinding()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRhiVertexInputBindingD1Ev(QRhiVertexInputBinding *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiVertexInputBinding::QRhiVertexInputBinding(const
//      QRhiVertexInputBinding &other)
extern "C" Q_DECL_EXPORT
QRhiVertexInputBinding *ritual_ZN22QRhiVertexInputBindingC1ERKS_(
    const QRhiVertexInputBinding *other) {
  return new QRhiVertexInputBinding(*other);
}

//  reads the data member quint32 QRhiVertexInputBinding::m_stride
extern "C" Q_DECL_EXPORT
quint32 ritual_get_22QRhiVertexInputBinding8m_stride(
    QRhiVertexInputBinding *self) {
  return self->m_stride;
}

//  writes the data member quint32 QRhiVertexInputBinding::m_stride
extern "C" Q_DECL_EXPORT
void ritual_set_22QRhiVertexInputBinding8m_stride(
    QRhiVertexInputBinding *self,
    quint32 value) {
  self->m_stride = value;
}

//  reads the data member Classification
//      QRhiVertexInputBinding::m_classification
extern "C" Q_DECL_EXPORT
QRhiVertexInputBinding::Classification ritual_get_22QRhiVertexInputBinding16m_classification(
    QRhiVertexInputBinding *self) {
  return self->m_classification;
}

//  writes the data member Classification
//      QRhiVertexInputBinding::m_classification
extern "C" Q_DECL_EXPORT
void ritual_set_22QRhiVertexInputBinding16m_classification(
    QRhiVertexInputBinding *self,
    QRhiVertexInputBinding::Classification value) {
  self->m_classification = value;
}

//  reads the data member quint32 QRhiVertexInputBinding::m_instanceStepRate
extern "C" Q_DECL_EXPORT
quint32 ritual_get_22QRhiVertexInputBinding18m_instanceStepRate(
    QRhiVertexInputBinding *self) {
  return self->m_instanceStepRate;
}

//  writes the data member quint32 QRhiVertexInputBinding::m_instanceStepRate
extern "C" Q_DECL_EXPORT
void ritual_set_22QRhiVertexInputBinding18m_instanceStepRate(
    QRhiVertexInputBinding *self,
    quint32 value) {
  self->m_instanceStepRate = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiVertexInputBinding, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVertexInputBinding() {
  return new QMetaType(QMetaType::fromType<QRhiVertexInputBinding>());
}
