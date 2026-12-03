//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qpointlight.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/qpointlight.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DRender::QPointLight that Python can take functions over in. Every Qt3DRender::QPointLight
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QPointLightCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QPointLightCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPointLightCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPointLightCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPointLightCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPointLightCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPointLightCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QPointLight : public Qt3DRender::QPointLight {
public:
  using Qt3DRender::QPointLight::QPointLight;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QPointLightCall0 call = reinterpret_cast<CuteQt3DRender_QPointLightCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QPointLightCall1 call = reinterpret_cast<CuteQt3DRender_QPointLightCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QPointLightCall2 call = reinterpret_cast<CuteQt3DRender_QPointLightCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DRender_QPointLightCall3 call = reinterpret_cast<CuteQt3DRender_QPointLightCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQt3DRender_QPointLightCall4 call = reinterpret_cast<CuteQt3DRender_QPointLightCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQt3DRender_QPointLightCall5 call = reinterpret_cast<CuteQt3DRender_QPointLightCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQt3DRender_QPointLightCall6 call = reinterpret_cast<CuteQt3DRender_QPointLightCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QPointLight::metaObject();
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
    return Qt3DRender::QPointLight::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QPointLight::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender11QPointLight10metaObjectEv(
    const Qt3DRender::QPointLight *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QPointLight::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender11QPointLight11qt_metacastEPKc(
    Qt3DRender::QPointLight *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QPointLight::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender11QPointLight11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QPointLight *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QPointLight::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender11QPointLight2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QPointLight::tr(s, c, n));
}

//  Qt3DRender::QPointLight::QPointLight(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QPointLight *ritual_ZN10Qt3DRender11QPointLightC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QPointLight(parent);
}

//  Qt3DRender::QPointLight::~QPointLight()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QPointLightD1Ev(Qt3DRender::QPointLight *self) {
  delete self;
}

//  float Qt3DRender::QPointLight::constantAttenuation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender11QPointLight19constantAttenuationEv(
    const Qt3DRender::QPointLight *self) {
  return self->constantAttenuation();
}

//  float Qt3DRender::QPointLight::linearAttenuation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender11QPointLight17linearAttenuationEv(
    const Qt3DRender::QPointLight *self) {
  return self->linearAttenuation();
}

//  float Qt3DRender::QPointLight::quadraticAttenuation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender11QPointLight20quadraticAttenuationEv(
    const Qt3DRender::QPointLight *self) {
  return self->quadraticAttenuation();
}

//  void Qt3DRender::QPointLight::setConstantAttenuation(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QPointLight22setConstantAttenuationEf(
    Qt3DRender::QPointLight *self,
    float value) {
  self->setConstantAttenuation(value);
}

//  void Qt3DRender::QPointLight::setLinearAttenuation(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QPointLight20setLinearAttenuationEf(
    Qt3DRender::QPointLight *self,
    float value) {
  self->setLinearAttenuation(value);
}

//  void Qt3DRender::QPointLight::setQuadraticAttenuation(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QPointLight23setQuadraticAttenuationEf(
    Qt3DRender::QPointLight *self,
    float value) {
  self->setQuadraticAttenuation(value);
}

//  void Qt3DRender::QPointLight::constantAttenuationChanged(float
//      constantAttenuation)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QPointLight26constantAttenuationChangedEf(
    Qt3DRender::QPointLight *self,
    float constantAttenuation) {
  self->constantAttenuationChanged(constantAttenuation);
}

//  void Qt3DRender::QPointLight::linearAttenuationChanged(float
//      linearAttenuation)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QPointLight24linearAttenuationChangedEf(
    Qt3DRender::QPointLight *self,
    float linearAttenuation) {
  self->linearAttenuationChanged(linearAttenuation);
}

//  void Qt3DRender::QPointLight::quadraticAttenuationChanged(float
//      quadraticAttenuation)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QPointLight27quadraticAttenuationChangedEf(
    Qt3DRender::QPointLight *self,
    float quadraticAttenuation) {
  self->quadraticAttenuationChanged(quadraticAttenuation);
}

//  QPointLightPrivate *Qt3DRender::QPointLight::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPointLightPrivate *ritual_ZN10Qt3DRender11QPointLight6d_funcEv(
    Qt3DRender::QPointLight *self) {
  return self->d_func();
}

//  const QPointLightPrivate *Qt3DRender::QPointLight::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QPointLightPrivate *ritual_ZNK10Qt3DRender11QPointLight6d_funcEv(
    const Qt3DRender::QPointLight *self) {
  return self->d_func();
}

//  Qt3DRender::QPointLight::QPointLight(QPointLightPrivate &dd,
//      Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QPointLight *ritual_ZN10Qt3DRender11QPointLightC1ERNS_18QPointLightPrivateEPN8Qt3DCore5QNodeE(
    Qt3DRender::QPointLightPrivate *dd,
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QPointLight(*dd, parent);
}

//  a Python function taken by a CuteQt3DRender_QPointLight, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QPointLight(
    Qt3DRender::QPointLight *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QPointLight *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QPointLight, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QPointLight() {
  return &Qt3DRender::QPointLight::staticMetaObject;
}
