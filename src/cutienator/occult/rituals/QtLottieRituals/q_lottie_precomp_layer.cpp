//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qlottieprecomplayer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottieprecomplayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qjsonobject.h>
#include <QtCore/qstring.h>

//  QLottiePrecompLayer::QLottiePrecompLayer()
extern "C" Q_DECL_EXPORT
QLottiePrecompLayer *ritual_ZN19QLottiePrecompLayerC1Ev() {
  return new QLottiePrecompLayer();
}

//  QLottiePrecompLayer::QLottiePrecompLayer(const QLottiePrecompLayer
//      &other)
extern "C" Q_DECL_EXPORT
QLottiePrecompLayer *ritual_ZN19QLottiePrecompLayerC1ERKS_(
    const QLottiePrecompLayer *other) {
  return new QLottiePrecompLayer(*other);
}

//  QLottieBase *QLottiePrecompLayer::clone() const
extern "C" Q_DECL_EXPORT
QLottieBase *ritual_ZNK19QLottiePrecompLayer5cloneEv(
    const QLottiePrecompLayer *self) {
  return self->clone();
}

//  void QLottiePrecompLayer::updateProperties(int frame)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLottiePrecompLayer16updatePropertiesEi(
    QLottiePrecompLayer *self,
    int frame) {
  self->updateProperties(frame);
}

//  void QLottiePrecompLayer::render(QLottieRenderer &renderer) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QLottiePrecompLayer6renderER15QLottieRenderer(
    const QLottiePrecompLayer *self,
    QLottieRenderer *renderer) {
  self->render(*renderer);
}

//  int QLottiePrecompLayer::parse(const QJsonObject &definition)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QLottiePrecompLayer5parseERK11QJsonObject(
    QLottiePrecompLayer *self,
    const QJsonObject *definition) {
  return self->parse(*definition);
}

//  QString QLottiePrecompLayer::refId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QLottiePrecompLayer5refIdEv(
    const QLottiePrecompLayer *self) {
  return new QString(self->refId());
}

//  QLottieProperty<qreal> QLottiePrecompLayer::timeRemapProperty() const
extern "C" Q_DECL_EXPORT
QLottieProperty<qreal> *ritual_ZNK19QLottiePrecompLayer17timeRemapPropertyEv(
    const QLottiePrecompLayer *self) {
  return new QLottieProperty<qreal>(self->timeRemapProperty());
}

//  QLottiePrecompLayer::~QLottiePrecompLayer()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLottiePrecompLayerD1Ev(QLottiePrecompLayer *self) {
  delete self;
}

//  QLottieBase *QLottiePrecompLayer::clone() const
extern "C" Q_DECL_EXPORT
QLottieBase *ritual_own_ZNK19QLottiePrecompLayer5cloneEv(
    const QLottiePrecompLayer *self) {
  return self->QLottiePrecompLayer::clone();
}

//  void QLottiePrecompLayer::updateProperties(int frame)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QLottiePrecompLayer16updatePropertiesEi(
    QLottiePrecompLayer *self,
    int frame) {
  self->QLottiePrecompLayer::updateProperties(frame);
}

//  int QLottiePrecompLayer::parse(const QJsonObject &definition)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN19QLottiePrecompLayer5parseERK11QJsonObject(
    QLottiePrecompLayer *self,
    const QJsonObject *definition) {
  return self->QLottiePrecompLayer::parse(*definition);
}

//  a QLottieProperty<qreal> a ritual of QLottiePrecompLayer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QLottiePrecompLayer__QLottieProperty_qreal(
    QLottieProperty<qreal> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QLottiePrecompLayer::m_refId
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QLottiePrecompLayer7m_refId(
    QLottiePrecompLayer *self) {
  return new QString(self->m_refId);
}

//  writes the data member QString QLottiePrecompLayer::m_refId
extern "C" Q_DECL_EXPORT
void ritual_set_19QLottiePrecompLayer7m_refId(
    QLottiePrecompLayer *self,
    const QString *value) {
  self->m_refId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLottiePrecompLayer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLottiePrecompLayer() {
  return new QMetaType(QMetaType::fromType<QLottiePrecompLayer>());
}
