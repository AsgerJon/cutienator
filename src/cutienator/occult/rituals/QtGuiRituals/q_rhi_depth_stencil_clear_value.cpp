//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue()
extern "C" Q_DECL_EXPORT
QRhiDepthStencilClearValue *ritual_ZN26QRhiDepthStencilClearValueC1Ev() {
  return new QRhiDepthStencilClearValue();
}

//  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue(float d, quint32
//      s)
extern "C" Q_DECL_EXPORT
QRhiDepthStencilClearValue *ritual_ZN26QRhiDepthStencilClearValueC1Efj(
    float d,
    quint32 s) {
  return new QRhiDepthStencilClearValue(d, s);
}

//  float QRhiDepthStencilClearValue::depthClearValue() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK26QRhiDepthStencilClearValue15depthClearValueEv(
    const QRhiDepthStencilClearValue *self) {
  return self->depthClearValue();
}

//  void QRhiDepthStencilClearValue::setDepthClearValue(float d)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiDepthStencilClearValue18setDepthClearValueEf(
    QRhiDepthStencilClearValue *self,
    float d) {
  self->setDepthClearValue(d);
}

//  quint32 QRhiDepthStencilClearValue::stencilClearValue() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK26QRhiDepthStencilClearValue17stencilClearValueEv(
    const QRhiDepthStencilClearValue *self) {
  return self->stencilClearValue();
}

//  void QRhiDepthStencilClearValue::setStencilClearValue(quint32 s)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiDepthStencilClearValue20setStencilClearValueEj(
    QRhiDepthStencilClearValue *self,
    quint32 s) {
  self->setStencilClearValue(s);
}

//  bool operator==(const QRhiDepthStencilClearValue &a, const
//      QRhiDepthStencilClearValue &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK26QRhiDepthStencilClearValueS1_(
    const QRhiDepthStencilClearValue *a,
    const QRhiDepthStencilClearValue *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QRhiDepthStencilClearValue &a, const
//      QRhiDepthStencilClearValue &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK26QRhiDepthStencilClearValueS1_(
    const QRhiDepthStencilClearValue *a,
    const QRhiDepthStencilClearValue *b) {
  return operator!=(*a, *b);
}

//  QRhiDepthStencilClearValue::~QRhiDepthStencilClearValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiDepthStencilClearValueD1Ev(
    QRhiDepthStencilClearValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue(const
//      QRhiDepthStencilClearValue &other)
extern "C" Q_DECL_EXPORT
QRhiDepthStencilClearValue *ritual_ZN26QRhiDepthStencilClearValueC1ERKS_(
    const QRhiDepthStencilClearValue *other) {
  return new QRhiDepthStencilClearValue(*other);
}

//  reads the data member float QRhiDepthStencilClearValue::m_d
extern "C" Q_DECL_EXPORT
float ritual_get_26QRhiDepthStencilClearValue3m_d(
    QRhiDepthStencilClearValue *self) {
  return self->m_d;
}

//  writes the data member float QRhiDepthStencilClearValue::m_d
extern "C" Q_DECL_EXPORT
void ritual_set_26QRhiDepthStencilClearValue3m_d(
    QRhiDepthStencilClearValue *self,
    float value) {
  self->m_d = value;
}

//  reads the data member quint32 QRhiDepthStencilClearValue::m_s
extern "C" Q_DECL_EXPORT
quint32 ritual_get_26QRhiDepthStencilClearValue3m_s(
    QRhiDepthStencilClearValue *self) {
  return self->m_s;
}

//  writes the data member quint32 QRhiDepthStencilClearValue::m_s
extern "C" Q_DECL_EXPORT
void ritual_set_26QRhiDepthStencilClearValue3m_s(
    QRhiDepthStencilClearValue *self,
    quint32 value) {
  self->m_s = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiDepthStencilClearValue, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiDepthStencilClearValue() {
  return new QMetaType(QMetaType::fromType<QRhiDepthStencilClearValue>());
}
