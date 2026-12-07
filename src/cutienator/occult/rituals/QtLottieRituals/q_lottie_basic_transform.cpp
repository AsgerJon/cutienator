//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qlottiebasictransform_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottiebasictransform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qjsonobject.h>
#include <QtCore/qpoint.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottiespatialproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottietrimpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <cstring>
#include <QtCore/QPointF>

//  A QLottieBasicTransform that Python can take functions over in. Every QLottieBasicTransform
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQLottieBasicTransformCall0)(const void *, int *);
typedef int (*CuteQLottieBasicTransformCall1)(const void *, const QJsonObject *, int *);
typedef void (*CuteQLottieBasicTransformCall2)(const void *, int, int *);
typedef void (*CuteQLottieBasicTransformCall3)(const void *, QLottieRenderer *, int *);
typedef const QPointF * (*CuteQLottieBasicTransformCall4)(const void *, int *);
typedef bool (*CuteQLottieBasicTransformCall5)(const void *, int *);
typedef const QPainterPath * (*CuteQLottieBasicTransformCall6)(const void *, int *);
typedef bool (*CuteQLottieBasicTransformCall7)(const void *, int *);
typedef void (*CuteQLottieBasicTransformCall8)(const void *, const QLottieTrimPath *, int *);
typedef const QPainterPath * (*CuteQLottieBasicTransformCall9)(const void *, int *);
typedef bool (*CuteQLottieBasicTransformCall10)(const void *, int, const QVariant *, int *);
typedef bool (*CuteQLottieBasicTransformCall11)(const void *, int, int *);
typedef void * (*CuteQLottieBasicTransformCall12)(const void *, const QString *, int *);
typedef const QSize * (*CuteQLottieBasicTransformCall13)(const void *, int *);
class CuteQLottieBasicTransform : public QLottieBasicTransform {
public:
  using QLottieBasicTransform::QLottieBasicTransform;
  CuteQLottieBasicTransform(const QLottieBasicTransform & other) : QLottieBasicTransform(other) {}
  void *taken[14] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK11QLottieBase5cloneEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLottieBase5parseERK11QJsonObject")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLottieBase16updatePropertiesEi")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLottieBase6renderER15QLottieRenderer")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QLottieBasicTransform8positionEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QLottieShape10isAnimatedEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QLottieShape4pathEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QLottieShape11acceptsTrimEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12QLottieShape9applyTrimERK15QLottieTrimPath")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QLottieShape12fallbackPathEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLottieBase11setPropertyEN14QLottieLiteral12PropertyTypeE8QVariant")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLottieBase6activeEi")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLottieBase9findChildERK7QString")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLottieBase9layerSizeEv")) {
      taken[13] = call;
      return true;
    }
    return false;
  }

  //  QLottieBase *QLottieBasicTransform::clone() const
  QLottieBase *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQLottieBasicTransformCall0 call = reinterpret_cast<CuteQLottieBasicTransformCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QLottieBase *>(given);
    }
    return QLottieBasicTransform::clone();
  }

  //  int QLottieBasicTransform::parse(const QJsonObject &definition)
  int parse(const QJsonObject &definition) override {
    if (taken[1]) {
      int handled = 0;
      CuteQLottieBasicTransformCall1 call = reinterpret_cast<CuteQLottieBasicTransformCall1>(taken[1]);
      int given = call(this, &definition, &handled);
      if (handled) return given;
    }
    return QLottieBasicTransform::parse(definition);
  }

  //  void QLottieBasicTransform::updateProperties(int frame)
  void updateProperties(int frame) override {
    if (taken[2]) {
      int handled = 0;
      CuteQLottieBasicTransformCall2 call = reinterpret_cast<CuteQLottieBasicTransformCall2>(taken[2]);
      call(this, frame, &handled);
      if (handled) return;
    }
    QLottieBasicTransform::updateProperties(frame);
  }

  //  void QLottieBasicTransform::render(QLottieRenderer &renderer) const
  void render(QLottieRenderer &renderer) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQLottieBasicTransformCall3 call = reinterpret_cast<CuteQLottieBasicTransformCall3>(taken[3]);
      call(this, &renderer, &handled);
      if (handled) return;
    }
    QLottieBasicTransform::render(renderer);
  }

  //  QPointF QLottieBasicTransform::position() const
  QPointF position() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQLottieBasicTransformCall4 call = reinterpret_cast<CuteQLottieBasicTransformCall4>(taken[4]);
      const QPointF * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QLottieBasicTransform::position();
  }

  //  bool QLottieShape::isAnimated() const
  bool isAnimated() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQLottieBasicTransformCall5 call = reinterpret_cast<CuteQLottieBasicTransformCall5>(taken[5]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QLottieShape::isAnimated();
  }

  //  const QPainterPath &QLottieShape::path() const
  const QPainterPath &path() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQLottieBasicTransformCall6 call = reinterpret_cast<CuteQLottieBasicTransformCall6>(taken[6]);
      const QPainterPath * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QLottieShape::path();
  }

  //  bool QLottieShape::acceptsTrim() const
  bool acceptsTrim() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQLottieBasicTransformCall7 call = reinterpret_cast<CuteQLottieBasicTransformCall7>(taken[7]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QLottieShape::acceptsTrim();
  }

  //  void QLottieShape::applyTrim(const QLottieTrimPath &trimmer)
  void applyTrim(const QLottieTrimPath &trimmer) override {
    if (taken[8]) {
      int handled = 0;
      CuteQLottieBasicTransformCall8 call = reinterpret_cast<CuteQLottieBasicTransformCall8>(taken[8]);
      call(this, &trimmer, &handled);
      if (handled) return;
    }
    QLottieShape::applyTrim(trimmer);
  }

  //  QPainterPath QLottieShape::fallbackPath() const
  QPainterPath fallbackPath() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQLottieBasicTransformCall9 call = reinterpret_cast<CuteQLottieBasicTransformCall9>(taken[9]);
      const QPainterPath * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QLottieShape::fallbackPath();
  }

  //  bool QLottieBase::setProperty(QLottieLiteral::PropertyType
  //      propertyType, QVariant value)
  bool setProperty(
      QLottieLiteral::PropertyType propertyType,
      QVariant value) override {
    if (taken[10]) {
      int handled = 0;
      CuteQLottieBasicTransformCall10 call = reinterpret_cast<CuteQLottieBasicTransformCall10>(taken[10]);
      bool given = call(this, static_cast<int>(propertyType), &value, &handled);
      if (handled) return given;
    }
    return QLottieBase::setProperty(propertyType, value);
  }

  //  bool QLottieBase::active(int frame) const
  bool active(int frame) const override {
    if (taken[11]) {
      int handled = 0;
      CuteQLottieBasicTransformCall11 call = reinterpret_cast<CuteQLottieBasicTransformCall11>(taken[11]);
      bool given = call(this, frame, &handled);
      if (handled) return given;
    }
    return QLottieBase::active(frame);
  }

  //  QLottieBase *QLottieBase::findChild(const QString &childName)
  QLottieBase *findChild(const QString &childName) override {
    if (taken[12]) {
      int handled = 0;
      CuteQLottieBasicTransformCall12 call = reinterpret_cast<CuteQLottieBasicTransformCall12>(taken[12]);
      void * given = call(this, &childName, &handled);
      if (handled) return static_cast<QLottieBase *>(given);
    }
    return QLottieBase::findChild(childName);
  }

  //  QSize QLottieBase::layerSize() const
  QSize layerSize() const override {
    if (taken[13]) {
      int handled = 0;
      CuteQLottieBasicTransformCall13 call = reinterpret_cast<CuteQLottieBasicTransformCall13>(taken[13]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QLottieBase::layerSize();
  }
};

//  QLottieBasicTransform::QLottieBasicTransform(const QLottieBasicTransform
//      &other)
extern "C" Q_DECL_EXPORT
QLottieBasicTransform *ritual_ZN21QLottieBasicTransformC1ERKS_(
    const QLottieBasicTransform *other) {
  return new CuteQLottieBasicTransform(*other);
}

//  QLottieBasicTransform::QLottieBasicTransform(QLottieBase *parent)
extern "C" Q_DECL_EXPORT
QLottieBasicTransform *ritual_ZN21QLottieBasicTransformC1EP11QLottieBase(
    QLottieBase *parent) {
  return new CuteQLottieBasicTransform(parent);
}

//  QLottieBase *QLottieBasicTransform::clone() const
extern "C" Q_DECL_EXPORT
QLottieBase *ritual_ZNK21QLottieBasicTransform5cloneEv(
    const QLottieBasicTransform *self) {
  return self->clone();
}

//  int QLottieBasicTransform::parse(const QJsonObject &definition)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QLottieBasicTransform5parseERK11QJsonObject(
    QLottieBasicTransform *self,
    const QJsonObject *definition) {
  return self->parse(*definition);
}

//  void QLottieBasicTransform::updateProperties(int frame)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QLottieBasicTransform16updatePropertiesEi(
    QLottieBasicTransform *self,
    int frame) {
  self->updateProperties(frame);
}

//  void QLottieBasicTransform::render(QLottieRenderer &renderer) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK21QLottieBasicTransform6renderER15QLottieRenderer(
    const QLottieBasicTransform *self,
    QLottieRenderer *renderer) {
  self->render(*renderer);
}

//  QPointF QLottieBasicTransform::anchorPoint() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK21QLottieBasicTransform11anchorPointEv(
    const QLottieBasicTransform *self) {
  return new QPointF(self->anchorPoint());
}

//  QPointF QLottieBasicTransform::position() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK21QLottieBasicTransform8positionEv(
    const QLottieBasicTransform *self) {
  return new QPointF(self->position());
}

//  QPointF QLottieBasicTransform::scale() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK21QLottieBasicTransform5scaleEv(
    const QLottieBasicTransform *self) {
  return new QPointF(self->scale());
}

//  qreal QLottieBasicTransform::rotation() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QLottieBasicTransform8rotationEv(
    const QLottieBasicTransform *self) {
  return self->rotation();
}

//  qreal QLottieBasicTransform::opacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QLottieBasicTransform7opacityEv(
    const QLottieBasicTransform *self) {
  return self->opacity();
}

//  bool QLottieBasicTransform::splitPosition() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QLottieBasicTransform13splitPositionEv(
    const QLottieBasicTransform *self) {
  return self->splitPosition();
}

//  QLottieProperty<qreal> QLottieBasicTransform::xPosProperty() const
extern "C" Q_DECL_EXPORT
QLottieProperty<qreal> *ritual_ZNK21QLottieBasicTransform12xPosPropertyEv(
    const QLottieBasicTransform *self) {
  return new QLottieProperty<qreal>(self->xPosProperty());
}

//  QLottieProperty<qreal> QLottieBasicTransform::yPosProperty() const
extern "C" Q_DECL_EXPORT
QLottieProperty<qreal> *ritual_ZNK21QLottieBasicTransform12yPosPropertyEv(
    const QLottieBasicTransform *self) {
  return new QLottieProperty<qreal>(self->yPosProperty());
}

//  QLottieSpatialProperty QLottieBasicTransform::anchorPointProperty() const
extern "C" Q_DECL_EXPORT
QLottieSpatialProperty *ritual_ZNK21QLottieBasicTransform19anchorPointPropertyEv(
    const QLottieBasicTransform *self) {
  return new QLottieSpatialProperty(self->anchorPointProperty());
}

//  QLottieSpatialProperty QLottieBasicTransform::positionProperty() const
extern "C" Q_DECL_EXPORT
QLottieSpatialProperty *ritual_ZNK21QLottieBasicTransform16positionPropertyEv(
    const QLottieBasicTransform *self) {
  return new QLottieSpatialProperty(self->positionProperty());
}

//  QLottieProperty2D<QPointF> QLottieBasicTransform::scaleProperty() const
extern "C" Q_DECL_EXPORT
QLottieProperty2D<QPointF> *ritual_ZNK21QLottieBasicTransform13scalePropertyEv(
    const QLottieBasicTransform *self) {
  return new QLottieProperty2D<QPointF>(self->scaleProperty());
}

//  QLottieProperty<qreal> QLottieBasicTransform::rotationProperty() const
extern "C" Q_DECL_EXPORT
QLottieProperty<qreal> *ritual_ZNK21QLottieBasicTransform16rotationPropertyEv(
    const QLottieBasicTransform *self) {
  return new QLottieProperty<qreal>(self->rotationProperty());
}

//  QLottieProperty<qreal> QLottieBasicTransform::opacityProperty() const
extern "C" Q_DECL_EXPORT
QLottieProperty<qreal> *ritual_ZNK21QLottieBasicTransform15opacityPropertyEv(
    const QLottieBasicTransform *self) {
  return new QLottieProperty<qreal>(self->opacityProperty());
}

//  bool QLottieBasicTransform::hasLinkedLayerTransform() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QLottieBasicTransform23hasLinkedLayerTransformEv(
    const QLottieBasicTransform *self) {
  return self->hasLinkedLayerTransform();
}

//  void QLottieBasicTransform::setHasLinkedLayerTransform(bool
//      hasLinkedLayerTransform)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QLottieBasicTransform26setHasLinkedLayerTransformEb(
    QLottieBasicTransform *self,
    bool hasLinkedLayerTransform) {
  self->setHasLinkedLayerTransform(hasLinkedLayerTransform);
}

//  QLottieBasicTransform::~QLottieBasicTransform()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QLottieBasicTransformD1Ev(QLottieBasicTransform *self) {
  delete self;
}

//  a Python function taken by a CuteQLottieBasicTransform, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLottieBasicTransform(
    QLottieBasicTransform *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLottieBasicTransform *>(self)->take(key, call);
}

//  QLottieBase *QLottieBasicTransform::clone() const
extern "C" Q_DECL_EXPORT
QLottieBase *ritual_own_ZNK21QLottieBasicTransform5cloneEv(
    const QLottieBasicTransform *self) {
  return self->QLottieBasicTransform::clone();
}

//  int QLottieBasicTransform::parse(const QJsonObject &definition)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN21QLottieBasicTransform5parseERK11QJsonObject(
    QLottieBasicTransform *self,
    const QJsonObject *definition) {
  return self->QLottieBasicTransform::parse(*definition);
}

//  void QLottieBasicTransform::updateProperties(int frame)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QLottieBasicTransform16updatePropertiesEi(
    QLottieBasicTransform *self,
    int frame) {
  self->QLottieBasicTransform::updateProperties(frame);
}

//  QPointF QLottieBasicTransform::position() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_own_ZNK21QLottieBasicTransform8positionEv(
    const QLottieBasicTransform *self) {
  return new QPointF(self->QLottieBasicTransform::position());
}

//  a QLottieProperty<qreal> a ritual of QLottieBasicTransform gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QLottieBasicTransform__QLottieProperty_qreal(
    QLottieProperty<qreal> *self) {
  delete self;
}

//  a QLottieProperty2D<QPointF> a ritual of QLottieBasicTransform gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QLottieBasicTransform__QLottieProperty2D_QPointF(
    QLottieProperty2D<QPointF> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QLottieSpatialProperty
//      QLottieBasicTransform::m_anchorPoint
extern "C" Q_DECL_EXPORT
QLottieSpatialProperty *ritual_get_21QLottieBasicTransform13m_anchorPoint(
    QLottieBasicTransform *self) {
  return &self->m_anchorPoint;
}

//  writes the data member QLottieSpatialProperty
//      QLottieBasicTransform::m_anchorPoint
extern "C" Q_DECL_EXPORT
void ritual_set_21QLottieBasicTransform13m_anchorPoint(
    QLottieBasicTransform *self,
    const QLottieSpatialProperty *value) {
  self->m_anchorPoint = *value;
}

//  reads the data member bool QLottieBasicTransform::m_splitPosition
extern "C" Q_DECL_EXPORT
bool ritual_get_21QLottieBasicTransform15m_splitPosition(
    QLottieBasicTransform *self) {
  return self->m_splitPosition;
}

//  writes the data member bool QLottieBasicTransform::m_splitPosition
extern "C" Q_DECL_EXPORT
void ritual_set_21QLottieBasicTransform15m_splitPosition(
    QLottieBasicTransform *self,
    bool value) {
  self->m_splitPosition = value;
}

//  reads the data member QLottieSpatialProperty
//      QLottieBasicTransform::m_position
extern "C" Q_DECL_EXPORT
QLottieSpatialProperty *ritual_get_21QLottieBasicTransform10m_position(
    QLottieBasicTransform *self) {
  return &self->m_position;
}

//  writes the data member QLottieSpatialProperty
//      QLottieBasicTransform::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_21QLottieBasicTransform10m_position(
    QLottieBasicTransform *self,
    const QLottieSpatialProperty *value) {
  self->m_position = *value;
}

//  reads the data member bool
//      QLottieBasicTransform::m_hasLinkedLayerTransform
extern "C" Q_DECL_EXPORT
bool ritual_get_21QLottieBasicTransform25m_hasLinkedLayerTransform(
    QLottieBasicTransform *self) {
  return self->m_hasLinkedLayerTransform;
}

//  writes the data member bool
//      QLottieBasicTransform::m_hasLinkedLayerTransform
extern "C" Q_DECL_EXPORT
void ritual_set_21QLottieBasicTransform25m_hasLinkedLayerTransform(
    QLottieBasicTransform *self,
    bool value) {
  self->m_hasLinkedLayerTransform = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QLottieBasicTransform::render(QLottieRenderer &renderer) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK21QLottieBasicTransform6renderER15QLottieRenderer(
    const QLottieBasicTransform *self,
    QLottieRenderer *renderer) {
  self->QLottieBasicTransform::render(*renderer);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLottieBasicTransform, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLottieBasicTransform() {
  return new QMetaType(QMetaType::fromType<QLottieBasicTransform>());
}
