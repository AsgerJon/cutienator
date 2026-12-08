//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qlottieshapelayer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottieshapelayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qjsonobject.h>

//  QLottieShapeLayer::QLottieShapeLayer()
extern "C" Q_DECL_EXPORT
QLottieShapeLayer *ritual_ZN17QLottieShapeLayerC1Ev() {
  return new QLottieShapeLayer();
}

//  QLottieShapeLayer::QLottieShapeLayer(const QLottieShapeLayer &other)
extern "C" Q_DECL_EXPORT
QLottieShapeLayer *ritual_ZN17QLottieShapeLayerC1ERKS_(
    const QLottieShapeLayer *other) {
  return new QLottieShapeLayer(*other);
}

//  QLottieBase *QLottieShapeLayer::clone() const
extern "C" Q_DECL_EXPORT
QLottieBase *ritual_ZNK17QLottieShapeLayer5cloneEv(
    const QLottieShapeLayer *self) {
  return self->clone();
}

//  void QLottieShapeLayer::updateProperties(int frame)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QLottieShapeLayer16updatePropertiesEi(
    QLottieShapeLayer *self,
    int frame) {
  self->updateProperties(frame);
}

//  void QLottieShapeLayer::render(QLottieRenderer &render) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QLottieShapeLayer6renderER15QLottieRenderer(
    const QLottieShapeLayer *self,
    QLottieRenderer *render) {
  self->render(*render);
}

//  int QLottieShapeLayer::parse(const QJsonObject &definition)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QLottieShapeLayer5parseERK11QJsonObject(
    QLottieShapeLayer *self,
    const QJsonObject *definition) {
  return self->parse(*definition);
}

//  QLottieShapeLayer::~QLottieShapeLayer()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QLottieShapeLayerD1Ev(QLottieShapeLayer *self) {
  delete self;
}

//  QLottieBase *QLottieShapeLayer::clone() const
extern "C" Q_DECL_EXPORT
QLottieBase *ritual_own_ZNK17QLottieShapeLayer5cloneEv(
    const QLottieShapeLayer *self) {
  return self->QLottieShapeLayer::clone();
}

//  void QLottieShapeLayer::updateProperties(int frame)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QLottieShapeLayer16updatePropertiesEi(
    QLottieShapeLayer *self,
    int frame) {
  self->QLottieShapeLayer::updateProperties(frame);
}

//  int QLottieShapeLayer::parse(const QJsonObject &definition)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN17QLottieShapeLayer5parseERK11QJsonObject(
    QLottieShapeLayer *self,
    const QJsonObject *definition) {
  return self->QLottieShapeLayer::parse(*definition);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QLottieTrimPath * QLottieShapeLayer::m_appliedTrim
extern "C" Q_DECL_EXPORT
QLottieTrimPath *ritual_get_17QLottieShapeLayer13m_appliedTrim(
    QLottieShapeLayer *self) {
  return self->m_appliedTrim;
}

//  writes the data member QLottieTrimPath * QLottieShapeLayer::m_appliedTrim
extern "C" Q_DECL_EXPORT
void ritual_set_17QLottieShapeLayer13m_appliedTrim(
    QLottieShapeLayer *self,
    QLottieTrimPath *value) {
  self->m_appliedTrim = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLottieShapeLayer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLottieShapeLayer() {
  return new QMetaType(QMetaType::fromType<QLottieShapeLayer>());
}
