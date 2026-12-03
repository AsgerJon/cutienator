//  Written by dev_tooling.RitualGenerator from the records of
//  QtSpatialAudio/qaudioroom.h, Qt 6.12.0. Changes made here are lost.
#include <QtSpatialAudio/qaudioroom.h>
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QAudioRoom that Python can take functions over in. Every QAudioRoom
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAudioRoomCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAudioRoomCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioRoomCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioRoomCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioRoomCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioRoomCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioRoomCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAudioRoom : public QAudioRoom {
public:
  using QAudioRoom::QAudioRoom;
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
      CuteQAudioRoomCall0 call = reinterpret_cast<CuteQAudioRoomCall0>(taken[0]);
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
      CuteQAudioRoomCall1 call = reinterpret_cast<CuteQAudioRoomCall1>(taken[1]);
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
      CuteQAudioRoomCall2 call = reinterpret_cast<CuteQAudioRoomCall2>(taken[2]);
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
      CuteQAudioRoomCall3 call = reinterpret_cast<CuteQAudioRoomCall3>(taken[3]);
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
      CuteQAudioRoomCall4 call = reinterpret_cast<CuteQAudioRoomCall4>(taken[4]);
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
      CuteQAudioRoomCall5 call = reinterpret_cast<CuteQAudioRoomCall5>(taken[5]);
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
      CuteQAudioRoomCall6 call = reinterpret_cast<CuteQAudioRoomCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QAudioRoom::metaObject();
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
    return QAudioRoom::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAudioRoom::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QAudioRoom10metaObjectEv(
    const QAudioRoom *self) {
  return self->metaObject();
}

//  void *QAudioRoom::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QAudioRoom11qt_metacastEPKc(
    QAudioRoom *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAudioRoom::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QAudioRoom11qt_metacallEN11QMetaObject4CallEiPPv(
    QAudioRoom *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAudioRoom::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QAudioRoom2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAudioRoom::tr(s, c, n));
}

//  QAudioRoom::QAudioRoom(QAudioEngine *engine)
extern "C" Q_DECL_EXPORT
QAudioRoom *ritual_ZN10QAudioRoomC1EP12QAudioEngine(QAudioEngine *engine) {
  return new CuteQAudioRoom(engine);
}

//  QAudioRoom::~QAudioRoom()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoomD1Ev(QAudioRoom *self) {
  delete self;
}

//  void QAudioRoom::setPosition(QVector3D pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom11setPositionE9QVector3D(
    QAudioRoom *self,
    const QVector3D *pos) {
  self->setPosition(*pos);
}

//  QVector3D QAudioRoom::position() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10QAudioRoom8positionEv(const QAudioRoom *self) {
  return new QVector3D(self->position());
}

//  void QAudioRoom::setDimensions(QVector3D dim)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom13setDimensionsE9QVector3D(
    QAudioRoom *self,
    const QVector3D *dim) {
  self->setDimensions(*dim);
}

//  QVector3D QAudioRoom::dimensions() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10QAudioRoom10dimensionsEv(const QAudioRoom *self) {
  return new QVector3D(self->dimensions());
}

//  void QAudioRoom::setRotation(const QQuaternion &q)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom11setRotationERK11QQuaternion(
    QAudioRoom *self,
    const QQuaternion *q) {
  self->setRotation(*q);
}

//  QQuaternion QAudioRoom::rotation() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK10QAudioRoom8rotationEv(const QAudioRoom *self) {
  return new QQuaternion(self->rotation());
}

//  void QAudioRoom::setWallMaterial(Wall wall, Material material)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom15setWallMaterialENS_4WallENS_8MaterialE(
    QAudioRoom *self,
    QAudioRoom::Wall wall,
    QAudioRoom::Material material) {
  self->setWallMaterial(wall, material);
}

//  Material QAudioRoom::wallMaterial(Wall wall) const
extern "C" Q_DECL_EXPORT
QAudioRoom::Material ritual_ZNK10QAudioRoom12wallMaterialENS_4WallE(
    const QAudioRoom *self,
    QAudioRoom::Wall wall) {
  return self->wallMaterial(wall);
}

//  void QAudioRoom::setReflectionGain(float factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom17setReflectionGainEf(
    QAudioRoom *self,
    float factor) {
  self->setReflectionGain(factor);
}

//  float QAudioRoom::reflectionGain() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10QAudioRoom14reflectionGainEv(const QAudioRoom *self) {
  return self->reflectionGain();
}

//  void QAudioRoom::setReverbGain(float factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom13setReverbGainEf(QAudioRoom *self, float factor) {
  self->setReverbGain(factor);
}

//  float QAudioRoom::reverbGain() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10QAudioRoom10reverbGainEv(const QAudioRoom *self) {
  return self->reverbGain();
}

//  void QAudioRoom::setReverbTime(float factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom13setReverbTimeEf(QAudioRoom *self, float factor) {
  self->setReverbTime(factor);
}

//  float QAudioRoom::reverbTime() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10QAudioRoom10reverbTimeEv(const QAudioRoom *self) {
  return self->reverbTime();
}

//  void QAudioRoom::setReverbBrightness(float factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom19setReverbBrightnessEf(
    QAudioRoom *self,
    float factor) {
  self->setReverbBrightness(factor);
}

//  float QAudioRoom::reverbBrightness() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10QAudioRoom16reverbBrightnessEv(const QAudioRoom *self) {
  return self->reverbBrightness();
}

//  void QAudioRoom::positionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom15positionChangedEv(QAudioRoom *self) {
  self->positionChanged();
}

//  void QAudioRoom::dimensionsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom17dimensionsChangedEv(QAudioRoom *self) {
  self->dimensionsChanged();
}

//  void QAudioRoom::rotationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom15rotationChangedEv(QAudioRoom *self) {
  self->rotationChanged();
}

//  void QAudioRoom::wallsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom12wallsChangedEv(QAudioRoom *self) {
  self->wallsChanged();
}

//  void QAudioRoom::reflectionGainChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom21reflectionGainChangedEv(QAudioRoom *self) {
  self->reflectionGainChanged();
}

//  void QAudioRoom::reverbGainChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom17reverbGainChangedEv(QAudioRoom *self) {
  self->reverbGainChanged();
}

//  void QAudioRoom::reverbTimeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom17reverbTimeChangedEv(QAudioRoom *self) {
  self->reverbTimeChanged();
}

//  void QAudioRoom::reverbBrightnessChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioRoom23reverbBrightnessChangedEv(QAudioRoom *self) {
  self->reverbBrightnessChanged();
}

//  QAudioRoomPrivate *QAudioRoom::d_func()
extern "C" Q_DECL_EXPORT
QAudioRoomPrivate *ritual_ZN10QAudioRoom6d_funcEv(QAudioRoom *self) {
  return self->d_func();
}

//  const QAudioRoomPrivate *QAudioRoom::d_func() const
extern "C" Q_DECL_EXPORT
const QAudioRoomPrivate *ritual_ZNK10QAudioRoom6d_funcEv(
    const QAudioRoom *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQAudioRoom, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAudioRoom(QAudioRoom *self, const char *key, void *call) {
  return static_cast<CuteQAudioRoom *>(self)->take(key, call);
}

//  the method list moc wrote for QAudioRoom, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAudioRoom() {
  return &QAudioRoom::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member void * QAudioRoom::unused
extern "C" Q_DECL_EXPORT
void *ritual_get_10QAudioRoom6unused(QAudioRoom *self) {
  return self->unused;
}

//  writes the data member void * QAudioRoom::unused
extern "C" Q_DECL_EXPORT
void ritual_set_10QAudioRoom6unused(QAudioRoom *self, void *value) {
  self->unused = value;
}
