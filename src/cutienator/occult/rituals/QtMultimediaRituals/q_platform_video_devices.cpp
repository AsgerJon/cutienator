//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qplatformvideodevices_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qplatformvideodevices_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtMultimedia/qcameradevice.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QPlatformVideoDevices that Python can take functions over in. Every QPlatformVideoDevices
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QCameraDevice> * (*CuteQPlatformVideoDevicesCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlatformVideoDevicesCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlatformVideoDevicesCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformVideoDevicesCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformVideoDevicesCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformVideoDevicesCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformVideoDevicesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformVideoDevicesCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPlatformVideoDevices : public QPlatformVideoDevices {
public:
  using QPlatformVideoDevices::QPlatformVideoDevices;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK21QPlatformVideoDevices15findVideoInputsEv")) {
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

  //  QList<QCameraDevice> QPlatformVideoDevices::findVideoInputs() const
  QList<QCameraDevice> findVideoInputs() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlatformVideoDevicesCall0 cuteCall = reinterpret_cast<CuteQPlatformVideoDevicesCall0>(taken[0]);
      const QList<QCameraDevice> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QCameraDevice>();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPlatformVideoDevicesCall1 cuteCall = reinterpret_cast<CuteQPlatformVideoDevicesCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPlatformVideoDevicesCall2 cuteCall = reinterpret_cast<CuteQPlatformVideoDevicesCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPlatformVideoDevicesCall3 cuteCall = reinterpret_cast<CuteQPlatformVideoDevicesCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPlatformVideoDevicesCall4 cuteCall = reinterpret_cast<CuteQPlatformVideoDevicesCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPlatformVideoDevicesCall5 cuteCall = reinterpret_cast<CuteQPlatformVideoDevicesCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPlatformVideoDevicesCall6 cuteCall = reinterpret_cast<CuteQPlatformVideoDevicesCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPlatformVideoDevicesCall7 cuteCall = reinterpret_cast<CuteQPlatformVideoDevicesCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return cuteClassMeta ? cuteClassMeta : QPlatformVideoDevices::metaObject();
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
    return QPlatformVideoDevices::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPlatformVideoDevices::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QPlatformVideoDevices10metaObjectEv(
    const QPlatformVideoDevices *self) {
  return self->metaObject();
}

//  void *QPlatformVideoDevices::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QPlatformVideoDevices11qt_metacastEPKc(
    QPlatformVideoDevices *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPlatformVideoDevices::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QPlatformVideoDevices11qt_metacallEN11QMetaObject4CallEiPPv(
    QPlatformVideoDevices *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPlatformVideoDevices::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QPlatformVideoDevices2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlatformVideoDevices::tr(s, c, n));
}

//  QPlatformVideoDevices::~QPlatformVideoDevices()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPlatformVideoDevicesD1Ev(QPlatformVideoDevices *self) {
  delete self;
}

//  QList<QCameraDevice> QPlatformVideoDevices::videoInputs() const
extern "C" Q_DECL_EXPORT
QList<QCameraDevice> *ritual_ZNK21QPlatformVideoDevices11videoInputsEv(
    const QPlatformVideoDevices *self) {
  return new QList<QCameraDevice>(self->videoInputs());
}

//  QList<QCameraDevice> QPlatformVideoDevices::findVideoInputs() const
extern "C" Q_DECL_EXPORT
QList<QCameraDevice> *ritual_ZNK21QPlatformVideoDevices15findVideoInputsEv(
    const QPlatformVideoDevices *self) {
  return new QList<QCameraDevice>(self->findVideoInputs());
}

//  void QPlatformVideoDevices::onVideoInputsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPlatformVideoDevices20onVideoInputsChangedEv(
    QPlatformVideoDevices *self) {
  self->onVideoInputsChanged();
}

//  void QPlatformVideoDevices::updateVideoInputsCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPlatformVideoDevices22updateVideoInputsCacheEv(
    QPlatformVideoDevices *self) {
  self->updateVideoInputsCache();
}

//  void QPlatformVideoDevices::videoInputsChanged(PrivateTag a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPlatformVideoDevices18videoInputsChangedENS_10PrivateTagE(
    QPlatformVideoDevices *self,
    const QPlatformVideoDevices::PrivateTag *a0) {
  self->videoInputsChanged(*a0);
}

//  a Python function taken by a CuteQPlatformVideoDevices, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformVideoDevices(
    QPlatformVideoDevices *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformVideoDevices *>(self)->take(key, call);
}

//  the method list moc wrote for QPlatformVideoDevices, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlatformVideoDevices() {
  return &QPlatformVideoDevices::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPlatformMediaIntegration *
//      QPlatformVideoDevices::m_integration
extern "C" Q_DECL_EXPORT
QPlatformMediaIntegration *ritual_get_21QPlatformVideoDevices13m_integration(
    QPlatformVideoDevices *self) {
  return self->m_integration;
}

//  writes the data member QPlatformMediaIntegration *
//      QPlatformVideoDevices::m_integration
extern "C" Q_DECL_EXPORT
void ritual_set_21QPlatformVideoDevices13m_integration(
    QPlatformVideoDevices *self,
    QPlatformMediaIntegration *value) {
  self->m_integration = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QPlatformVideoDevices::QPlatformVideoDevices(QPlatformMediaIntegration
//      *integration)
extern "C" Q_DECL_EXPORT
QPlatformVideoDevices *ritual_ZN21QPlatformVideoDevicesC1EP25QPlatformMediaIntegration(
    QPlatformMediaIntegration *integration) {
  return new CuteQPlatformVideoDevices(integration);
}
