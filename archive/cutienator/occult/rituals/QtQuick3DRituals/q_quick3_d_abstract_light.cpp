//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dabstractlight_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dabstractlight_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>
#include <QtCore/qmetaobject.h>
#include <QtQuick3D/qquick3dobject.h>
#include <cstring>

//  Only a class built on QQuick3DAbstractLight may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuick3DAbstractLight : QQuick3DAbstractLight {
  using QQuick3DAbstractLight::updateSpatialNode;
  using QQuick3DAbstractLight::markAllDirty;
};

//  A QQuick3DAbstractLight that Python can take functions over in. Every QQuick3DAbstractLight
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQQuick3DAbstractLightCall0)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQQuick3DAbstractLightCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DAbstractLightCall2)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DAbstractLightCall3)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DAbstractLightCall4)(const void *, int *);
typedef void (*CuteQQuick3DAbstractLightCall5)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQQuick3DAbstractLightCall6)(const void *, int *);
typedef void (*CuteQQuick3DAbstractLightCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DAbstractLightCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DAbstractLightCall9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DAbstractLightCall10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DAbstractLightCall11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DAbstractLightCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DAbstractLight : public QQuick3DAbstractLight {
public:
  using QQuick3DAbstractLight::QQuick3DAbstractLight;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[7] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DAbstractLight::updateSpatialNode(QSSGRenderGraphObject
  //      *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall0 call = reinterpret_cast<CuteQQuick3DAbstractLightCall0>(taken[0]);
      void * given = call(this, node, &handled);
      if (handled) return static_cast<QSSGRenderGraphObject *>(given);
    }
    return QQuick3DAbstractLight::updateSpatialNode(node);
  }

  //  void QQuick3DAbstractLight::markAllDirty()
  void markAllDirty() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall1 call = reinterpret_cast<CuteQQuick3DAbstractLightCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DAbstractLight::markAllDirty();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QQuick3DNode::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall2 call = reinterpret_cast<CuteQQuick3DAbstractLightCall2>(taken[2]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QQuick3DNode::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QQuick3DNode::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall3 call = reinterpret_cast<CuteQQuick3DAbstractLightCall3>(taken[3]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QQuick3DNode::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuick3DNode::componentComplete()
  void componentComplete() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall4 call = reinterpret_cast<CuteQQuick3DAbstractLightCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DNode::componentComplete();
  }

  //  void QQuick3DNode::itemChange(ItemChange a0, const ItemChangeData
  //      &a1)
  void itemChange(
      QQuick3DObject::ItemChange a0,
      const QQuick3DObject::ItemChangeData &a1) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall5 call = reinterpret_cast<CuteQQuick3DAbstractLightCall5>(taken[5]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuick3DNode::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall6 call = reinterpret_cast<CuteQQuick3DAbstractLightCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall7 call = reinterpret_cast<CuteQQuick3DAbstractLightCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall8 call = reinterpret_cast<CuteQQuick3DAbstractLightCall8>(taken[8]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall9 call = reinterpret_cast<CuteQQuick3DAbstractLightCall9>(taken[9]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall10 call = reinterpret_cast<CuteQQuick3DAbstractLightCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall11 call = reinterpret_cast<CuteQQuick3DAbstractLightCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuick3DAbstractLightCall12 call = reinterpret_cast<CuteQQuick3DAbstractLightCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QQuick3DAbstractLight::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QQuick3DAbstractLight::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DAbstractLight::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QQuick3DAbstractLight10metaObjectEv(
    const QQuick3DAbstractLight *self) {
  return self->metaObject();
}

//  void *QQuick3DAbstractLight::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QQuick3DAbstractLight11qt_metacastEPKc(
    QQuick3DAbstractLight *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DAbstractLight::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QQuick3DAbstractLight11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DAbstractLight *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DAbstractLight::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QQuick3DAbstractLight2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DAbstractLight::tr(s, c, n));
}

//  void QQuick3DAbstractLight::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight24qt_qmlMarker_uncreatableEv(
    QQuick3DAbstractLight *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QQuick3DAbstractLight::~QQuick3DAbstractLight()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLightD1Ev(QQuick3DAbstractLight *self) {
  delete self;
}

//  QColor QQuick3DAbstractLight::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK21QQuick3DAbstractLight5colorEv(
    const QQuick3DAbstractLight *self) {
  return new QColor(self->color());
}

//  QColor QQuick3DAbstractLight::ambientColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK21QQuick3DAbstractLight12ambientColorEv(
    const QQuick3DAbstractLight *self) {
  return new QColor(self->ambientColor());
}

//  float QQuick3DAbstractLight::brightness() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK21QQuick3DAbstractLight10brightnessEv(
    const QQuick3DAbstractLight *self) {
  return self->brightness();
}

//  QQuick3DNode *QQuick3DAbstractLight::scope() const
extern "C" Q_DECL_EXPORT
QQuick3DNode *ritual_ZNK21QQuick3DAbstractLight5scopeEv(
    const QQuick3DAbstractLight *self) {
  return self->scope();
}

//  bool QQuick3DAbstractLight::castsShadow() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuick3DAbstractLight11castsShadowEv(
    const QQuick3DAbstractLight *self) {
  return self->castsShadow();
}

//  float QQuick3DAbstractLight::shadowBias() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK21QQuick3DAbstractLight10shadowBiasEv(
    const QQuick3DAbstractLight *self) {
  return self->shadowBias();
}

//  float QQuick3DAbstractLight::shadowFactor() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK21QQuick3DAbstractLight12shadowFactorEv(
    const QQuick3DAbstractLight *self) {
  return self->shadowFactor();
}

//  QSSGShadowMapQuality QQuick3DAbstractLight::shadowMapQuality() const
extern "C" Q_DECL_EXPORT
QQuick3DAbstractLight::QSSGShadowMapQuality ritual_ZNK21QQuick3DAbstractLight16shadowMapQualityEv(
    const QQuick3DAbstractLight *self) {
  return self->shadowMapQuality();
}

//  float QQuick3DAbstractLight::shadowMapFar() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK21QQuick3DAbstractLight12shadowMapFarEv(
    const QQuick3DAbstractLight *self) {
  return self->shadowMapFar();
}

//  float QQuick3DAbstractLight::shadowFilter() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK21QQuick3DAbstractLight12shadowFilterEv(
    const QQuick3DAbstractLight *self) {
  return self->shadowFilter();
}

//  QSSGBakeMode QQuick3DAbstractLight::bakeMode() const
extern "C" Q_DECL_EXPORT
QQuick3DAbstractLight::QSSGBakeMode ritual_ZNK21QQuick3DAbstractLight8bakeModeEv(
    const QQuick3DAbstractLight *self) {
  return self->bakeMode();
}

//  QSSGSoftShadowQuality QQuick3DAbstractLight::softShadowQuality() const
extern "C" Q_DECL_EXPORT
QQuick3DAbstractLight::QSSGSoftShadowQuality ritual_ZNK21QQuick3DAbstractLight17softShadowQualityEv(
    const QQuick3DAbstractLight *self) {
  return self->softShadowQuality();
}

//  float QQuick3DAbstractLight::pcfFactor() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK21QQuick3DAbstractLight9pcfFactorEv(
    const QQuick3DAbstractLight *self) {
  return self->pcfFactor();
}

//  bool QQuick3DAbstractLight::use32BitShadowmap() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuick3DAbstractLight17use32BitShadowmapEv(
    const QQuick3DAbstractLight *self) {
  return self->use32BitShadowmap();
}

//  void QQuick3DAbstractLight::setColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight8setColorERK6QColor(
    QQuick3DAbstractLight *self,
    const QColor *color) {
  self->setColor(*color);
}

//  void QQuick3DAbstractLight::setAmbientColor(const QColor &ambientColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight15setAmbientColorERK6QColor(
    QQuick3DAbstractLight *self,
    const QColor *ambientColor) {
  self->setAmbientColor(*ambientColor);
}

//  void QQuick3DAbstractLight::setBrightness(float brightness)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight13setBrightnessEf(
    QQuick3DAbstractLight *self,
    float brightness) {
  self->setBrightness(brightness);
}

//  void QQuick3DAbstractLight::setScope(QQuick3DNode *scope)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight8setScopeEP12QQuick3DNode(
    QQuick3DAbstractLight *self,
    QQuick3DNode *scope) {
  self->setScope(scope);
}

//  void QQuick3DAbstractLight::setCastsShadow(bool castsShadow)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight14setCastsShadowEb(
    QQuick3DAbstractLight *self,
    bool castsShadow) {
  self->setCastsShadow(castsShadow);
}

//  void QQuick3DAbstractLight::setShadowBias(float shadowBias)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight13setShadowBiasEf(
    QQuick3DAbstractLight *self,
    float shadowBias) {
  self->setShadowBias(shadowBias);
}

//  void QQuick3DAbstractLight::setShadowFactor(float shadowFactor)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight15setShadowFactorEf(
    QQuick3DAbstractLight *self,
    float shadowFactor) {
  self->setShadowFactor(shadowFactor);
}

//  void QQuick3DAbstractLight::setShadowMapQuality(QQuick3DAbstractLight::QS
//      SGShadowMapQuality shadowMapQuality)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight19setShadowMapQualityENS_20QSSGShadowMapQualityE(
    QQuick3DAbstractLight *self,
    QQuick3DAbstractLight::QSSGShadowMapQuality shadowMapQuality) {
  self->setShadowMapQuality(shadowMapQuality);
}

//  void QQuick3DAbstractLight::setShadowMapFar(float shadowMapFar)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight15setShadowMapFarEf(
    QQuick3DAbstractLight *self,
    float shadowMapFar) {
  self->setShadowMapFar(shadowMapFar);
}

//  void QQuick3DAbstractLight::setShadowFilter(float shadowFilter)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight15setShadowFilterEf(
    QQuick3DAbstractLight *self,
    float shadowFilter) {
  self->setShadowFilter(shadowFilter);
}

//  void
//      QQuick3DAbstractLight::setBakeMode(QQuick3DAbstractLight::QSSGBakeMod
//      e bakeMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight11setBakeModeENS_12QSSGBakeModeE(
    QQuick3DAbstractLight *self,
    QQuick3DAbstractLight::QSSGBakeMode bakeMode) {
  self->setBakeMode(bakeMode);
}

//  void QQuick3DAbstractLight::setSoftShadowQuality(QQuick3DAbstractLight::Q
//      SSGSoftShadowQuality softShadowQuality)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight20setSoftShadowQualityENS_21QSSGSoftShadowQualityE(
    QQuick3DAbstractLight *self,
    QQuick3DAbstractLight::QSSGSoftShadowQuality softShadowQuality) {
  self->setSoftShadowQuality(softShadowQuality);
}

//  void QQuick3DAbstractLight::setPcfFactor(float pcfFactor)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight12setPcfFactorEf(
    QQuick3DAbstractLight *self,
    float pcfFactor) {
  self->setPcfFactor(pcfFactor);
}

//  void QQuick3DAbstractLight::setUse32BitShadowmap(bool use32BitShadowmap)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight20setUse32BitShadowmapEb(
    QQuick3DAbstractLight *self,
    bool use32BitShadowmap) {
  self->setUse32BitShadowmap(use32BitShadowmap);
}

//  void QQuick3DAbstractLight::colorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight12colorChangedEv(
    QQuick3DAbstractLight *self) {
  self->colorChanged();
}

//  void QQuick3DAbstractLight::ambientColorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight19ambientColorChangedEv(
    QQuick3DAbstractLight *self) {
  self->ambientColorChanged();
}

//  void QQuick3DAbstractLight::brightnessChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight17brightnessChangedEv(
    QQuick3DAbstractLight *self) {
  self->brightnessChanged();
}

//  void QQuick3DAbstractLight::scopeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight12scopeChangedEv(
    QQuick3DAbstractLight *self) {
  self->scopeChanged();
}

//  void QQuick3DAbstractLight::castsShadowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight18castsShadowChangedEv(
    QQuick3DAbstractLight *self) {
  self->castsShadowChanged();
}

//  void QQuick3DAbstractLight::shadowBiasChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight17shadowBiasChangedEv(
    QQuick3DAbstractLight *self) {
  self->shadowBiasChanged();
}

//  void QQuick3DAbstractLight::shadowFactorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight19shadowFactorChangedEv(
    QQuick3DAbstractLight *self) {
  self->shadowFactorChanged();
}

//  void QQuick3DAbstractLight::shadowMapQualityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight23shadowMapQualityChangedEv(
    QQuick3DAbstractLight *self) {
  self->shadowMapQualityChanged();
}

//  void QQuick3DAbstractLight::shadowMapFarChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight19shadowMapFarChangedEv(
    QQuick3DAbstractLight *self) {
  self->shadowMapFarChanged();
}

//  void QQuick3DAbstractLight::shadowFilterChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight19shadowFilterChangedEv(
    QQuick3DAbstractLight *self) {
  self->shadowFilterChanged();
}

//  void QQuick3DAbstractLight::bakeModeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight15bakeModeChangedEv(
    QQuick3DAbstractLight *self) {
  self->bakeModeChanged();
}

//  void QQuick3DAbstractLight::softShadowQualityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight24softShadowQualityChangedEv(
    QQuick3DAbstractLight *self) {
  self->softShadowQualityChanged();
}

//  void QQuick3DAbstractLight::pcfFactorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight16pcfFactorChangedEv(
    QQuick3DAbstractLight *self) {
  self->pcfFactorChanged();
}

//  void QQuick3DAbstractLight::use32BitShadowmapChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight24use32BitShadowmapChangedEv(
    QQuick3DAbstractLight *self) {
  self->use32BitShadowmapChanged();
}

//  QQuick3DAbstractLight::QQuick3DAbstractLight(QQuick3DNodePrivate &dd,
//      QQuick3DNode *parent)
extern "C" Q_DECL_EXPORT
QQuick3DAbstractLight *ritual_ZN21QQuick3DAbstractLightC1ER19QQuick3DNodePrivateP12QQuick3DNode(
    QQuick3DNodePrivate *dd,
    QQuick3DNode *parent) {
  return new CuteQQuick3DAbstractLight(*dd, parent);
}

//  QSSGRenderGraphObject
//      *QQuick3DAbstractLight::updateSpatialNode(QSSGRenderGraphObject
//      *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_ZN21QQuick3DAbstractLight17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DAbstractLight *self,
    QSSGRenderGraphObject *node) {
  return self->updateSpatialNode(node);
}

//  void QQuick3DAbstractLight::markAllDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DAbstractLight12markAllDirtyEv(
    QQuick3DAbstractLight *self) {
  self->markAllDirty();
}

//  quint32 QQuick3DAbstractLight::mapToShadowResolution(QSSGShadowMapQuality
//      resolution)
extern "C" Q_DECL_EXPORT
quint32 ritual_ZN21QQuick3DAbstractLight21mapToShadowResolutionENS_20QSSGShadowMapQualityE(
    QQuick3DAbstractLight *self,
    QQuick3DAbstractLight::QSSGShadowMapQuality resolution) {
  return self->mapToShadowResolution(resolution);
}

//  a Python function taken by a CuteQQuick3DAbstractLight, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DAbstractLight(
    QQuick3DAbstractLight *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DAbstractLight *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DAbstractLight, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DAbstractLight() {
  return &QQuick3DAbstractLight::staticMetaObject;
}

//  QSSGRenderGraphObject
//      *QQuick3DAbstractLight::updateSpatialNode(QSSGRenderGraphObject
//      *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_own_ZN21QQuick3DAbstractLight17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DAbstractLight *self,
    QSSGRenderGraphObject *node) {
  return static_cast<OwnQQuick3DAbstractLight *>(self)->OwnQQuick3DAbstractLight::updateSpatialNode(
      node);
}

//  void QQuick3DAbstractLight::markAllDirty()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QQuick3DAbstractLight12markAllDirtyEv(
    QQuick3DAbstractLight *self) {
  static_cast<OwnQQuick3DAbstractLight *>(self)->OwnQQuick3DAbstractLight::markAllDirty();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member DirtyFlags QQuick3DAbstractLight::m_dirtyFlags
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuick3DAbstractLight12m_dirtyFlags(
    QQuick3DAbstractLight *self) {
  return static_cast<int>(self->m_dirtyFlags.toInt());
}

//  writes the data member DirtyFlags QQuick3DAbstractLight::m_dirtyFlags
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight12m_dirtyFlags(
    QQuick3DAbstractLight *self,
    int value) {
  self->m_dirtyFlags = QFlags<QQuick3DAbstractLight::DirtyFlag>::fromInt(value);
}

//  reads the data member QColor QQuick3DAbstractLight::m_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QQuick3DAbstractLight7m_color(
    QQuick3DAbstractLight *self) {
  return &self->m_color;
}

//  writes the data member QColor QQuick3DAbstractLight::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight7m_color(
    QQuick3DAbstractLight *self,
    const QColor *value) {
  self->m_color = *value;
}

//  reads the data member QColor QQuick3DAbstractLight::m_ambientColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QQuick3DAbstractLight14m_ambientColor(
    QQuick3DAbstractLight *self) {
  return &self->m_ambientColor;
}

//  writes the data member QColor QQuick3DAbstractLight::m_ambientColor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight14m_ambientColor(
    QQuick3DAbstractLight *self,
    const QColor *value) {
  self->m_ambientColor = *value;
}

//  reads the data member float QQuick3DAbstractLight::m_brightness
extern "C" Q_DECL_EXPORT
float ritual_get_21QQuick3DAbstractLight12m_brightness(
    QQuick3DAbstractLight *self) {
  return self->m_brightness;
}

//  writes the data member float QQuick3DAbstractLight::m_brightness
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight12m_brightness(
    QQuick3DAbstractLight *self,
    float value) {
  self->m_brightness = value;
}

//  reads the data member QQuick3DNode * QQuick3DAbstractLight::m_scope
extern "C" Q_DECL_EXPORT
QQuick3DNode *ritual_get_21QQuick3DAbstractLight7m_scope(
    QQuick3DAbstractLight *self) {
  return self->m_scope;
}

//  writes the data member QQuick3DNode * QQuick3DAbstractLight::m_scope
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight7m_scope(
    QQuick3DAbstractLight *self,
    QQuick3DNode *value) {
  self->m_scope = value;
}

//  reads the data member bool QQuick3DAbstractLight::m_castsShadow
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DAbstractLight13m_castsShadow(
    QQuick3DAbstractLight *self) {
  return self->m_castsShadow;
}

//  writes the data member bool QQuick3DAbstractLight::m_castsShadow
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight13m_castsShadow(
    QQuick3DAbstractLight *self,
    bool value) {
  self->m_castsShadow = value;
}

//  reads the data member float QQuick3DAbstractLight::m_shadowBias
extern "C" Q_DECL_EXPORT
float ritual_get_21QQuick3DAbstractLight12m_shadowBias(
    QQuick3DAbstractLight *self) {
  return self->m_shadowBias;
}

//  writes the data member float QQuick3DAbstractLight::m_shadowBias
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight12m_shadowBias(
    QQuick3DAbstractLight *self,
    float value) {
  self->m_shadowBias = value;
}

//  reads the data member float QQuick3DAbstractLight::m_shadowFactor
extern "C" Q_DECL_EXPORT
float ritual_get_21QQuick3DAbstractLight14m_shadowFactor(
    QQuick3DAbstractLight *self) {
  return self->m_shadowFactor;
}

//  writes the data member float QQuick3DAbstractLight::m_shadowFactor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight14m_shadowFactor(
    QQuick3DAbstractLight *self,
    float value) {
  self->m_shadowFactor = value;
}

//  reads the data member QSSGShadowMapQuality
//      QQuick3DAbstractLight::m_shadowMapQuality
extern "C" Q_DECL_EXPORT
QQuick3DAbstractLight::QSSGShadowMapQuality ritual_get_21QQuick3DAbstractLight18m_shadowMapQuality(
    QQuick3DAbstractLight *self) {
  return self->m_shadowMapQuality;
}

//  writes the data member QSSGShadowMapQuality
//      QQuick3DAbstractLight::m_shadowMapQuality
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight18m_shadowMapQuality(
    QQuick3DAbstractLight *self,
    QQuick3DAbstractLight::QSSGShadowMapQuality value) {
  self->m_shadowMapQuality = value;
}

//  reads the data member QSSGSoftShadowQuality
//      QQuick3DAbstractLight::m_softShadowQuality
extern "C" Q_DECL_EXPORT
QQuick3DAbstractLight::QSSGSoftShadowQuality ritual_get_21QQuick3DAbstractLight19m_softShadowQuality(
    QQuick3DAbstractLight *self) {
  return self->m_softShadowQuality;
}

//  writes the data member QSSGSoftShadowQuality
//      QQuick3DAbstractLight::m_softShadowQuality
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight19m_softShadowQuality(
    QQuick3DAbstractLight *self,
    QQuick3DAbstractLight::QSSGSoftShadowQuality value) {
  self->m_softShadowQuality = value;
}

//  reads the data member float QQuick3DAbstractLight::m_shadowMapFar
extern "C" Q_DECL_EXPORT
float ritual_get_21QQuick3DAbstractLight14m_shadowMapFar(
    QQuick3DAbstractLight *self) {
  return self->m_shadowMapFar;
}

//  writes the data member float QQuick3DAbstractLight::m_shadowMapFar
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight14m_shadowMapFar(
    QQuick3DAbstractLight *self,
    float value) {
  self->m_shadowMapFar = value;
}

//  reads the data member float QQuick3DAbstractLight::m_shadowFilter
extern "C" Q_DECL_EXPORT
float ritual_get_21QQuick3DAbstractLight14m_shadowFilter(
    QQuick3DAbstractLight *self) {
  return self->m_shadowFilter;
}

//  writes the data member float QQuick3DAbstractLight::m_shadowFilter
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight14m_shadowFilter(
    QQuick3DAbstractLight *self,
    float value) {
  self->m_shadowFilter = value;
}

//  reads the data member float QQuick3DAbstractLight::m_pcfFactor
extern "C" Q_DECL_EXPORT
float ritual_get_21QQuick3DAbstractLight11m_pcfFactor(
    QQuick3DAbstractLight *self) {
  return self->m_pcfFactor;
}

//  writes the data member float QQuick3DAbstractLight::m_pcfFactor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight11m_pcfFactor(
    QQuick3DAbstractLight *self,
    float value) {
  self->m_pcfFactor = value;
}

//  reads the data member QSSGBakeMode QQuick3DAbstractLight::m_bakeMode
extern "C" Q_DECL_EXPORT
QQuick3DAbstractLight::QSSGBakeMode ritual_get_21QQuick3DAbstractLight10m_bakeMode(
    QQuick3DAbstractLight *self) {
  return self->m_bakeMode;
}

//  writes the data member QSSGBakeMode QQuick3DAbstractLight::m_bakeMode
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight10m_bakeMode(
    QQuick3DAbstractLight *self,
    QQuick3DAbstractLight::QSSGBakeMode value) {
  self->m_bakeMode = value;
}

//  reads the data member bool QQuick3DAbstractLight::m_use32BitShadowmap
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DAbstractLight19m_use32BitShadowmap(
    QQuick3DAbstractLight *self) {
  return self->m_use32BitShadowmap;
}

//  writes the data member bool QQuick3DAbstractLight::m_use32BitShadowmap
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DAbstractLight19m_use32BitShadowmap(
    QQuick3DAbstractLight *self,
    bool value) {
  self->m_use32BitShadowmap = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QQuick3DAbstractLight *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DAbstractLight *> *ritual_list_make_QQuick3DAbstractLight_ptr() {
  return new QList<QQuick3DAbstractLight *>();
}

//  void QList<QQuick3DAbstractLight *>::append(const QQuick3DAbstractLight *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DAbstractLight_ptr(
    QList<QQuick3DAbstractLight *> *self,
    QQuick3DAbstractLight *element) {
  self->append(element);
}

//  qsizetype QList<QQuick3DAbstractLight *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DAbstractLight_ptr(
    const QList<QQuick3DAbstractLight *> *self) {
  return self->size();
}

//  const QQuick3DAbstractLight * &QList<QQuick3DAbstractLight
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuick3DAbstractLight *ritual_list_at_QQuick3DAbstractLight_ptr(
    const QList<QQuick3DAbstractLight *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuick3DAbstractLight *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DAbstractLight_ptr(
    QList<QQuick3DAbstractLight *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQuick3DAbstractLight *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DAbstractLight_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DAbstractLight *>>());
}

//  the QMetaSequence of QList<QQuick3DAbstractLight *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DAbstractLight_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DAbstractLight *>>());
}
