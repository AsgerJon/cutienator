//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/q3dcamera.h, Qt 6.12.0. Changes made here are lost.
#include <QtDataVisualization/q3dcamera.h>
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Q3DCamera that Python can take functions over in. Every Q3DCamera
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQ3DCameraCall0)(const void *, const Q3DObject *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQ3DCameraCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQ3DCameraCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DCameraCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DCameraCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DCameraCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DCameraCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DCameraCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQ3DCamera : public Q3DCamera {
public:
  using Q3DCamera::Q3DCamera;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN9Q3DObject14copyValuesFromERKS_")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void Q3DCamera::copyValuesFrom(const Q3DObject &source)
  void copyValuesFrom(const Q3DObject &source) override {
    if (taken[0]) {
      int handled = 0;
      CuteQ3DCameraCall0 call = reinterpret_cast<CuteQ3DCameraCall0>(taken[0]);
      call(this, &source, &handled);
      if (handled) return;
    }
    Q3DCamera::copyValuesFrom(source);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQ3DCameraCall1 call = reinterpret_cast<CuteQ3DCameraCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQ3DCameraCall2 call = reinterpret_cast<CuteQ3DCameraCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQ3DCameraCall3 call = reinterpret_cast<CuteQ3DCameraCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQ3DCameraCall4 call = reinterpret_cast<CuteQ3DCameraCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQ3DCameraCall5 call = reinterpret_cast<CuteQ3DCameraCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQ3DCameraCall6 call = reinterpret_cast<CuteQ3DCameraCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQ3DCameraCall7 call = reinterpret_cast<CuteQ3DCameraCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : Q3DCamera::metaObject();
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
    return Q3DCamera::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Q3DCamera::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9Q3DCamera10metaObjectEv(
    const Q3DCamera *self) {
  return self->metaObject();
}

//  void *Q3DCamera::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9Q3DCamera11qt_metacastEPKc(Q3DCamera *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int Q3DCamera::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9Q3DCamera11qt_metacallEN11QMetaObject4CallEiPPv(
    Q3DCamera *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Q3DCamera::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9Q3DCamera2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Q3DCamera::tr(s, c, n));
}

//  Q3DCamera::Q3DCamera(QObject *parent)
extern "C" Q_DECL_EXPORT
Q3DCamera *ritual_ZN9Q3DCameraC1EP7QObject(QObject *parent) {
  return new CuteQ3DCamera(parent);
}

//  Q3DCamera::~Q3DCamera()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCameraD1Ev(Q3DCamera *self) {
  delete self;
}

//  float Q3DCamera::xRotation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK9Q3DCamera9xRotationEv(const Q3DCamera *self) {
  return self->xRotation();
}

//  void Q3DCamera::setXRotation(float rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera12setXRotationEf(Q3DCamera *self, float rotation) {
  self->setXRotation(rotation);
}

//  float Q3DCamera::yRotation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK9Q3DCamera9yRotationEv(const Q3DCamera *self) {
  return self->yRotation();
}

//  void Q3DCamera::setYRotation(float rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera12setYRotationEf(Q3DCamera *self, float rotation) {
  self->setYRotation(rotation);
}

//  bool Q3DCamera::wrapXRotation() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9Q3DCamera13wrapXRotationEv(const Q3DCamera *self) {
  return self->wrapXRotation();
}

//  void Q3DCamera::setWrapXRotation(bool isEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera16setWrapXRotationEb(
    Q3DCamera *self,
    bool isEnabled) {
  self->setWrapXRotation(isEnabled);
}

//  bool Q3DCamera::wrapYRotation() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9Q3DCamera13wrapYRotationEv(const Q3DCamera *self) {
  return self->wrapYRotation();
}

//  void Q3DCamera::setWrapYRotation(bool isEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera16setWrapYRotationEb(
    Q3DCamera *self,
    bool isEnabled) {
  self->setWrapYRotation(isEnabled);
}

//  void Q3DCamera::copyValuesFrom(const Q3DObject &source)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera14copyValuesFromERK9Q3DObject(
    Q3DCamera *self,
    const Q3DObject *source) {
  self->copyValuesFrom(*source);
}

//  CameraPreset Q3DCamera::cameraPreset() const
extern "C" Q_DECL_EXPORT
Q3DCamera::CameraPreset ritual_ZNK9Q3DCamera12cameraPresetEv(
    const Q3DCamera *self) {
  return self->cameraPreset();
}

//  void Q3DCamera::setCameraPreset(CameraPreset preset)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera15setCameraPresetENS_12CameraPresetE(
    Q3DCamera *self,
    Q3DCamera::CameraPreset preset) {
  self->setCameraPreset(preset);
}

//  float Q3DCamera::zoomLevel() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK9Q3DCamera9zoomLevelEv(const Q3DCamera *self) {
  return self->zoomLevel();
}

//  void Q3DCamera::setZoomLevel(float zoomLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera12setZoomLevelEf(Q3DCamera *self, float zoomLevel) {
  self->setZoomLevel(zoomLevel);
}

//  float Q3DCamera::minZoomLevel() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK9Q3DCamera12minZoomLevelEv(const Q3DCamera *self) {
  return self->minZoomLevel();
}

//  void Q3DCamera::setMinZoomLevel(float zoomLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera15setMinZoomLevelEf(
    Q3DCamera *self,
    float zoomLevel) {
  self->setMinZoomLevel(zoomLevel);
}

//  float Q3DCamera::maxZoomLevel() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK9Q3DCamera12maxZoomLevelEv(const Q3DCamera *self) {
  return self->maxZoomLevel();
}

//  void Q3DCamera::setMaxZoomLevel(float zoomLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera15setMaxZoomLevelEf(
    Q3DCamera *self,
    float zoomLevel) {
  self->setMaxZoomLevel(zoomLevel);
}

//  void Q3DCamera::setCameraPosition(float horizontal, float vertical, float
//      zoom)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera17setCameraPositionEfff(
    Q3DCamera *self,
    float horizontal,
    float vertical,
    float zoom) {
  self->setCameraPosition(horizontal, vertical, zoom);
}

//  QVector3D Q3DCamera::target() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK9Q3DCamera6targetEv(const Q3DCamera *self) {
  return new QVector3D(self->target());
}

//  void Q3DCamera::setTarget(const QVector3D &target)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera9setTargetERK9QVector3D(
    Q3DCamera *self,
    const QVector3D *target) {
  self->setTarget(*target);
}

//  void Q3DCamera::xRotationChanged(float rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera16xRotationChangedEf(
    Q3DCamera *self,
    float rotation) {
  self->xRotationChanged(rotation);
}

//  void Q3DCamera::yRotationChanged(float rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera16yRotationChangedEf(
    Q3DCamera *self,
    float rotation) {
  self->yRotationChanged(rotation);
}

//  void Q3DCamera::zoomLevelChanged(float zoomLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera16zoomLevelChangedEf(
    Q3DCamera *self,
    float zoomLevel) {
  self->zoomLevelChanged(zoomLevel);
}

//  void Q3DCamera::cameraPresetChanged(Q3DCamera::CameraPreset preset)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera19cameraPresetChangedENS_12CameraPresetE(
    Q3DCamera *self,
    Q3DCamera::CameraPreset preset) {
  self->cameraPresetChanged(preset);
}

//  void Q3DCamera::wrapXRotationChanged(bool isEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera20wrapXRotationChangedEb(
    Q3DCamera *self,
    bool isEnabled) {
  self->wrapXRotationChanged(isEnabled);
}

//  void Q3DCamera::wrapYRotationChanged(bool isEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera20wrapYRotationChangedEb(
    Q3DCamera *self,
    bool isEnabled) {
  self->wrapYRotationChanged(isEnabled);
}

//  void Q3DCamera::targetChanged(const QVector3D &target)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera13targetChangedERK9QVector3D(
    Q3DCamera *self,
    const QVector3D *target) {
  self->targetChanged(*target);
}

//  void Q3DCamera::minZoomLevelChanged(float zoomLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera19minZoomLevelChangedEf(
    Q3DCamera *self,
    float zoomLevel) {
  self->minZoomLevelChanged(zoomLevel);
}

//  void Q3DCamera::maxZoomLevelChanged(float zoomLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DCamera19maxZoomLevelChangedEf(
    Q3DCamera *self,
    float zoomLevel) {
  self->maxZoomLevelChanged(zoomLevel);
}

//  a Python function taken by a CuteQ3DCamera, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_Q3DCamera(Q3DCamera *self, const char *key, void *call) {
  return static_cast<CuteQ3DCamera *>(self)->take(key, call);
}

//  the method list moc wrote for Q3DCamera, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Q3DCamera() {
  return &Q3DCamera::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Q3DCamera::copyValuesFrom(const Q3DObject &source)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9Q3DCamera14copyValuesFromERK9Q3DObject(
    Q3DCamera *self,
    const Q3DObject *source) {
  self->Q3DCamera::copyValuesFrom(*source);
}
