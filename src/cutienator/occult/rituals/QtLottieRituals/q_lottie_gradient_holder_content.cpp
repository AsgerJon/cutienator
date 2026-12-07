//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qlottiegradientholder_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottiegradientholder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QGradient *QLottieGradientHolderContent::value() const
extern "C" Q_DECL_EXPORT
QGradient *ritual_ZNK28QLottieGradientHolderContent5valueEv(
    const QLottieGradientHolderContent *self) {
  return self->value();
}

//  QGradient::Type QLottieGradientHolderContent::gradientType() const
extern "C" Q_DECL_EXPORT
QGradient::Type ritual_ZNK28QLottieGradientHolderContent12gradientTypeEv(
    const QLottieGradientHolderContent *self) {
  return self->gradientType();
}

//  QPointF QLottieGradientHolderContent::startPoint() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK28QLottieGradientHolderContent10startPointEv(
    const QLottieGradientHolderContent *self) {
  return new QPointF(self->startPoint());
}

//  QPointF QLottieGradientHolderContent::endPoint() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK28QLottieGradientHolderContent8endPointEv(
    const QLottieGradientHolderContent *self) {
  return new QPointF(self->endPoint());
}

//  qreal QLottieGradientHolderContent::highlightLength() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK28QLottieGradientHolderContent15highlightLengthEv(
    const QLottieGradientHolderContent *self) {
  return self->highlightLength();
}

//  qreal QLottieGradientHolderContent::highlightAngle() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK28QLottieGradientHolderContent14highlightAngleEv(
    const QLottieGradientHolderContent *self) {
  return self->highlightAngle();
}

//  void QLottieGradientHolderContent::setGradient(qreal opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QLottieGradientHolderContent11setGradientEd(
    QLottieGradientHolderContent *self,
    qreal opacity) {
  self->setGradient(opacity);
}

//  void QLottieGradientHolderContent::updateGradientProperties(int frame)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QLottieGradientHolderContent24updateGradientPropertiesEi(
    QLottieGradientHolderContent *self,
    int frame) {
  self->updateGradientProperties(frame);
}

//  QLottieGradientHolderContent::~QLottieGradientHolderContent()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QLottieGradientHolderContentD1Ev(
    QLottieGradientHolderContent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtLottie/private/qlottiespatialproperty_p.h>

//  QLottieGradientHolderContent::QLottieGradientHolderContent()
extern "C" Q_DECL_EXPORT
QLottieGradientHolderContent *ritual_ZN28QLottieGradientHolderContentC1Ev() {
  return new QLottieGradientHolderContent();
}

//  QLottieGradientHolderContent::QLottieGradientHolderContent(const
//      QLottieGradientHolderContent &other)
extern "C" Q_DECL_EXPORT
QLottieGradientHolderContent *ritual_ZN28QLottieGradientHolderContentC1ERKS_(
    const QLottieGradientHolderContent *other) {
  return new QLottieGradientHolderContent(*other);
}

//  reads the data member QGradient *
//      QLottieGradientHolderContent::m_gradient
extern "C" Q_DECL_EXPORT
QGradient *ritual_get_28QLottieGradientHolderContent10m_gradient(
    QLottieGradientHolderContent *self) {
  return self->m_gradient;
}

//  writes the data member QGradient *
//      QLottieGradientHolderContent::m_gradient
extern "C" Q_DECL_EXPORT
void ritual_set_28QLottieGradientHolderContent10m_gradient(
    QLottieGradientHolderContent *self,
    QGradient *value) {
  self->m_gradient = value;
}

//  reads the data member QLottieSpatialProperty
//      QLottieGradientHolderContent::m_startPoint
extern "C" Q_DECL_EXPORT
QLottieSpatialProperty *ritual_get_28QLottieGradientHolderContent12m_startPoint(
    QLottieGradientHolderContent *self) {
  return &self->m_startPoint;
}

//  writes the data member QLottieSpatialProperty
//      QLottieGradientHolderContent::m_startPoint
extern "C" Q_DECL_EXPORT
void ritual_set_28QLottieGradientHolderContent12m_startPoint(
    QLottieGradientHolderContent *self,
    const QLottieSpatialProperty *value) {
  self->m_startPoint = *value;
}

//  reads the data member QLottieSpatialProperty
//      QLottieGradientHolderContent::m_endPoint
extern "C" Q_DECL_EXPORT
QLottieSpatialProperty *ritual_get_28QLottieGradientHolderContent10m_endPoint(
    QLottieGradientHolderContent *self) {
  return &self->m_endPoint;
}

//  writes the data member QLottieSpatialProperty
//      QLottieGradientHolderContent::m_endPoint
extern "C" Q_DECL_EXPORT
void ritual_set_28QLottieGradientHolderContent10m_endPoint(
    QLottieGradientHolderContent *self,
    const QLottieSpatialProperty *value) {
  self->m_endPoint = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLottieGradientHolderContent, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLottieGradientHolderContent() {
  return new QMetaType(QMetaType::fromType<QLottieGradientHolderContent>());
}
