//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qpickingsettings.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/qpickingsettings.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DRender::QPickingSettings that Python can take functions over in. Every Qt3DRender::QPickingSettings
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QPickingSettingsCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QPickingSettingsCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPickingSettingsCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPickingSettingsCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPickingSettingsCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPickingSettingsCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPickingSettingsCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QPickingSettings : public Qt3DRender::QPickingSettings {
public:
  using Qt3DRender::QPickingSettings::QPickingSettings;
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
      CuteQt3DRender_QPickingSettingsCall0 call = reinterpret_cast<CuteQt3DRender_QPickingSettingsCall0>(taken[0]);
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
      CuteQt3DRender_QPickingSettingsCall1 call = reinterpret_cast<CuteQt3DRender_QPickingSettingsCall1>(taken[1]);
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
      CuteQt3DRender_QPickingSettingsCall2 call = reinterpret_cast<CuteQt3DRender_QPickingSettingsCall2>(taken[2]);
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
      CuteQt3DRender_QPickingSettingsCall3 call = reinterpret_cast<CuteQt3DRender_QPickingSettingsCall3>(taken[3]);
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
      CuteQt3DRender_QPickingSettingsCall4 call = reinterpret_cast<CuteQt3DRender_QPickingSettingsCall4>(taken[4]);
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
      CuteQt3DRender_QPickingSettingsCall5 call = reinterpret_cast<CuteQt3DRender_QPickingSettingsCall5>(taken[5]);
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
      CuteQt3DRender_QPickingSettingsCall6 call = reinterpret_cast<CuteQt3DRender_QPickingSettingsCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QPickingSettings::metaObject();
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
    return Qt3DRender::QPickingSettings::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QPickingSettings::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender16QPickingSettings10metaObjectEv(
    const Qt3DRender::QPickingSettings *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QPickingSettings::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender16QPickingSettings11qt_metacastEPKc(
    Qt3DRender::QPickingSettings *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QPickingSettings::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender16QPickingSettings11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QPickingSettings *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QPickingSettings::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender16QPickingSettings2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QPickingSettings::tr(s, c, n));
}

//  Qt3DRender::QPickingSettings::QPickingSettings(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings *ritual_ZN10Qt3DRender16QPickingSettingsC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QPickingSettings(parent);
}

//  Qt3DRender::QPickingSettings::~QPickingSettings()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QPickingSettingsD1Ev(
    Qt3DRender::QPickingSettings *self) {
  delete self;
}

//  PickMethod Qt3DRender::QPickingSettings::pickMethod() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::PickMethod ritual_ZNK10Qt3DRender16QPickingSettings10pickMethodEv(
    const Qt3DRender::QPickingSettings *self) {
  return self->pickMethod();
}

//  PickResultMode Qt3DRender::QPickingSettings::pickResultMode() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::PickResultMode ritual_ZNK10Qt3DRender16QPickingSettings14pickResultModeEv(
    const Qt3DRender::QPickingSettings *self) {
  return self->pickResultMode();
}

//  FaceOrientationPickingMode
//      Qt3DRender::QPickingSettings::faceOrientationPickingMode() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings::FaceOrientationPickingMode ritual_ZNK10Qt3DRender16QPickingSettings26faceOrientationPickingModeEv(
    const Qt3DRender::QPickingSettings *self) {
  return self->faceOrientationPickingMode();
}

//  float Qt3DRender::QPickingSettings::worldSpaceTolerance() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender16QPickingSettings19worldSpaceToleranceEv(
    const Qt3DRender::QPickingSettings *self) {
  return self->worldSpaceTolerance();
}

//  void Qt3DRender::QPickingSettings::setPickMethod(PickMethod pickMethod)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QPickingSettings13setPickMethodENS0_10PickMethodE(
    Qt3DRender::QPickingSettings *self,
    Qt3DRender::QPickingSettings::PickMethod pickMethod) {
  self->setPickMethod(pickMethod);
}

//  void Qt3DRender::QPickingSettings::setPickResultMode(PickResultMode
//      pickResultMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QPickingSettings17setPickResultModeENS0_14PickResultModeE(
    Qt3DRender::QPickingSettings *self,
    Qt3DRender::QPickingSettings::PickResultMode pickResultMode) {
  self->setPickResultMode(pickResultMode);
}

//  void Qt3DRender::QPickingSettings::setFaceOrientationPickingMode(FaceOrie
//      ntationPickingMode faceOrientationPickingMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QPickingSettings29setFaceOrientationPickingModeENS0_26FaceOrientationPickingModeE(
    Qt3DRender::QPickingSettings *self,
    Qt3DRender::QPickingSettings::FaceOrientationPickingMode faceOrientationPickingMode) {
  self->setFaceOrientationPickingMode(faceOrientationPickingMode);
}

//  void Qt3DRender::QPickingSettings::setWorldSpaceTolerance(float
//      worldSpaceTolerance)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QPickingSettings22setWorldSpaceToleranceEf(
    Qt3DRender::QPickingSettings *self,
    float worldSpaceTolerance) {
  self->setWorldSpaceTolerance(worldSpaceTolerance);
}

//  void Qt3DRender::QPickingSettings::pickMethodChanged(QPickingSettings::Pi
//      ckMethod pickMethod)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QPickingSettings17pickMethodChangedENS0_10PickMethodE(
    Qt3DRender::QPickingSettings *self,
    Qt3DRender::QPickingSettings::PickMethod pickMethod) {
  self->pickMethodChanged(pickMethod);
}

//  void Qt3DRender::QPickingSettings::pickResultModeChanged(QPickingSettings
//      ::PickResultMode pickResult)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QPickingSettings21pickResultModeChangedENS0_14PickResultModeE(
    Qt3DRender::QPickingSettings *self,
    Qt3DRender::QPickingSettings::PickResultMode pickResult) {
  self->pickResultModeChanged(pickResult);
}

//  void Qt3DRender::QPickingSettings::faceOrientationPickingModeChanged(QPic
//      kingSettings::FaceOrientationPickingMode faceOrientationPickingMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QPickingSettings33faceOrientationPickingModeChangedENS0_26FaceOrientationPickingModeE(
    Qt3DRender::QPickingSettings *self,
    Qt3DRender::QPickingSettings::FaceOrientationPickingMode faceOrientationPickingMode) {
  self->faceOrientationPickingModeChanged(faceOrientationPickingMode);
}

//  void Qt3DRender::QPickingSettings::worldSpaceToleranceChanged(float
//      worldSpaceTolerance)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QPickingSettings26worldSpaceToleranceChangedEf(
    Qt3DRender::QPickingSettings *self,
    float worldSpaceTolerance) {
  self->worldSpaceToleranceChanged(worldSpaceTolerance);
}

//  QPickingSettingsPrivate *Qt3DRender::QPickingSettings::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettingsPrivate *ritual_ZN10Qt3DRender16QPickingSettings6d_funcEv(
    Qt3DRender::QPickingSettings *self) {
  return self->d_func();
}

//  const QPickingSettingsPrivate *Qt3DRender::QPickingSettings::d_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QPickingSettingsPrivate *ritual_ZNK10Qt3DRender16QPickingSettings6d_funcEv(
    const Qt3DRender::QPickingSettings *self) {
  return self->d_func();
}

//  Qt3DRender::QPickingSettings::QPickingSettings(QPickingSettingsPrivate
//      &dd, Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickingSettings *ritual_ZN10Qt3DRender16QPickingSettingsC1ERNS_23QPickingSettingsPrivateEPN8Qt3DCore5QNodeE(
    Qt3DRender::QPickingSettingsPrivate *dd,
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QPickingSettings(*dd, parent);
}

//  a Python function taken by a CuteQt3DRender_QPickingSettings, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QPickingSettings(
    Qt3DRender::QPickingSettings *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QPickingSettings *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QPickingSettings, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QPickingSettings() {
  return &Qt3DRender::QPickingSettings::staticMetaObject;
}
