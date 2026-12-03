//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qandroidaudiodevices_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#if defined(Q_OS_ANDROID)
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qandroidaudiodevices_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qaudiodevice.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qandroidaudiodevices_p.h>
#include <QtMultimedia/private/qandroidaudiodevice_p.h>
#include <QtMultimedia/private/qandroidaudiojnitypes_p.h>
#include <QtMultimedia/private/qandroidaudiosink_p.h>
#include <QtMultimedia/private/qandroidaudiosource_p.h>
#include <QtMultimedia/private/qplatformmediaintegration_p.h>
#include <QtCore/qjniobject.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/multimedia/android/qandroidaudiodevices.cpp, line 80, as _ZN20QAndroidAudioDevicesC1Ev
inline QAndroidAudioDevices::QAndroidAudioDevices() : QPlatformAudioDevices()
{
    QtAudioDeviceManager::callStaticMethod<void>(
        "qAndroidAudioDevicesConstructed",
        static_cast<jlong>(reinterpret_cast<size_t>(this)));
}

//  from ../qtmultimedia/src/multimedia/android/qandroidaudiodevices.cpp, line 87, as _ZN20QAndroidAudioDevicesD1Ev
inline QAndroidAudioDevices::~QAndroidAudioDevices()
{
    // Performs a blocking call to unregister QAndroidAudioDevices from receiving
    // any more callbacks, and flushes remaining callbacks.
    QtAudioDeviceManager::callStaticMethod<void>("qAndroidAudioDevicesDestroyed");
}

//  from ../qtmultimedia/src/multimedia/android/qandroidaudiodevices.cpp, line 107, as _ZN20QAndroidAudioDevices17createAudioSourceERK12QAudioDeviceRK12QAudioFormatP7QObject
inline QPlatformAudioSource *QAndroidAudioDevices::createAudioSource(const QAudioDevice &deviceInfo,
                                                              const QAudioFormat &fmt,
                                                              QObject *parent)
{
    return new QtAAudio::QAndroidAudioSource(deviceInfo, fmt, parent);
}

//  from ../qtmultimedia/src/multimedia/android/qandroidaudiodevices.cpp, line 115, as _ZN20QAndroidAudioDevices15createAudioSinkERK12QAudioDeviceRK12QAudioFormatP7QObject
inline QPlatformAudioSink *QAndroidAudioDevices::createAudioSink(const QAudioDevice &deviceInfo,
                                                          const QAudioFormat &fmt, QObject *parent)
{
    return new QtAAudio::QAndroidAudioSink(deviceInfo, fmt, parent);
}

//  from ../qtmultimedia/src/multimedia/android/qandroidaudiodevices.cpp, line 145, as _ZN20QAndroidAudioDevices21registerNativeMethodsEv
inline bool QAndroidAudioDevices::registerNativeMethods()
{
    static const bool registered = []{
        const auto context = QNativeInterface::QAndroidApplication::context();
        QtAudioDeviceManager::callStaticMethod<void>("setContext", context);

        return QtJniTypes::QtAudioDeviceManager::registerNativeMethods({
            Q_JNI_NATIVE_METHOD(onAudioInputDevicesUpdated),
            Q_JNI_NATIVE_METHOD(onAudioOutputDevicesUpdated),
        });
    }();
    return registered;
}

//  from ../qtmultimedia/src/multimedia/android/qandroidaudiodevices.cpp, line 95, as _ZNK20QAndroidAudioDevices15findAudioInputsEv
inline QList<QAudioDevice> QAndroidAudioDevices::findAudioInputs() const
{
    return availableDevices(QAudioDevice::Input);
}

//  from ../qtmultimedia/src/multimedia/android/qandroidaudiodevices.cpp, line 101, as _ZNK20QAndroidAudioDevices16findAudioOutputsEv
inline QList<QAudioDevice> QAndroidAudioDevices::findAudioOutputs() const
{
    return availableDevices(QAudioDevice::Output);
}
//  -----------------------------------------------------------------------

//  Only a class built on QAndroidAudioDevices may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQAndroidAudioDevices : QAndroidAudioDevices {
  using QAndroidAudioDevices::findAudioInputs;
  using QAndroidAudioDevices::findAudioOutputs;
};

//  A QAndroidAudioDevices that Python can take functions over in. Every QAndroidAudioDevices
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQAndroidAudioDevicesCall0)(const void *, const QAudioDevice *, const QAudioFormat *, QObject *, int *);
typedef void * (*CuteQAndroidAudioDevicesCall1)(const void *, const QAudioDevice *, const QAudioFormat *, QObject *, int *);
typedef const QLatin1String * (*CuteQAndroidAudioDevicesCall2)(const void *, int *);
typedef bool (*CuteQAndroidAudioDevicesCall3)(const void *, int *);
typedef const QList<QAudioDevice> * (*CuteQAndroidAudioDevicesCall4)(const void *, int *);
typedef const QList<QAudioDevice> * (*CuteQAndroidAudioDevicesCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAndroidAudioDevicesCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAndroidAudioDevicesCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAndroidAudioDevicesCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAndroidAudioDevicesCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAndroidAudioDevicesCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAndroidAudioDevicesCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAndroidAudioDevicesCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAndroidAudioDevices : public QAndroidAudioDevices {
public:
  using QAndroidAudioDevices::QAndroidAudioDevices;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN21QPlatformAudioDevices17createAudioSourceERK12QAudioDeviceRK12QAudioFormatP7QObject")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformAudioDevices15createAudioSinkERK12QAudioDeviceRK12QAudioFormatP7QObject")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformAudioDevices11backendNameEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformAudioDevices14hasCallbackApiEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformAudioDevices15findAudioInputsEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformAudioDevices16findAudioOutputsEv")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QPlatformAudioSource *QAndroidAudioDevices::createAudioSource(const
  //      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
  QPlatformAudioSource *createAudioSource(
      const QAudioDevice &a0,
      const QAudioFormat &a1,
      QObject *parent) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall0 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &a0, &a1, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformAudioSource *>(cuteGiven);
    }
    return QAndroidAudioDevices::createAudioSource(a0, a1, parent);
  }

  //  QPlatformAudioSink *QAndroidAudioDevices::createAudioSink(const
  //      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
  QPlatformAudioSink *createAudioSink(
      const QAudioDevice &a0,
      const QAudioFormat &a1,
      QObject *parent) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall1 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &a0, &a1, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformAudioSink *>(cuteGiven);
    }
    return QAndroidAudioDevices::createAudioSink(a0, a1, parent);
  }

  //  QLatin1String QAndroidAudioDevices::backendName() const
  QLatin1String backendName() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall2 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall2>(taken[2]);
      const QLatin1String * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAndroidAudioDevices::backendName();
  }

  //  bool QAndroidAudioDevices::hasCallbackApi() const
  bool hasCallbackApi() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall3 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAndroidAudioDevices::hasCallbackApi();
  }

  //  QList<QAudioDevice> QAndroidAudioDevices::findAudioInputs() const
  QList<QAudioDevice> findAudioInputs() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall4 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall4>(taken[4]);
      const QList<QAudioDevice> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAndroidAudioDevices::findAudioInputs();
  }

  //  QList<QAudioDevice> QAndroidAudioDevices::findAudioOutputs() const
  QList<QAudioDevice> findAudioOutputs() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall5 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall5>(taken[5]);
      const QList<QAudioDevice> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAndroidAudioDevices::findAudioOutputs();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall6 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall7 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall8 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall9 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall10 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall11 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall11>(taken[11]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAndroidAudioDevicesCall12 cuteCall = reinterpret_cast<CuteQAndroidAudioDevicesCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QAndroidAudioDevices::metaObject();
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
    return QAndroidAudioDevices::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QAndroidAudioDevices::QAndroidAudioDevices()
extern "C" Q_DECL_EXPORT
QAndroidAudioDevices *ritual_ZN20QAndroidAudioDevicesC1Ev() {
  return new CuteQAndroidAudioDevices();
}

//  QAndroidAudioDevices::~QAndroidAudioDevices()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAndroidAudioDevicesD1Ev(QAndroidAudioDevices *self) {
  delete self;
}

//  QPlatformAudioSource *QAndroidAudioDevices::createAudioSource(const
//      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformAudioSource *ritual_ZN20QAndroidAudioDevices17createAudioSourceERK12QAudioDeviceRK12QAudioFormatP7QObject(
    QAndroidAudioDevices *self,
    const QAudioDevice *a0,
    const QAudioFormat *a1,
    QObject *parent) {
  return self->createAudioSource(*a0, *a1, parent);
}

//  QPlatformAudioSink *QAndroidAudioDevices::createAudioSink(const
//      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformAudioSink *ritual_ZN20QAndroidAudioDevices15createAudioSinkERK12QAudioDeviceRK12QAudioFormatP7QObject(
    QAndroidAudioDevices *self,
    const QAudioDevice *a0,
    const QAudioFormat *a1,
    QObject *parent) {
  return self->createAudioSink(*a0, *a1, parent);
}

//  QLatin1String QAndroidAudioDevices::backendName() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_ZNK20QAndroidAudioDevices11backendNameEv(
    const QAndroidAudioDevices *self) {
  return new QLatin1String(self->backendName());
}

//  bool QAndroidAudioDevices::hasCallbackApi() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QAndroidAudioDevices14hasCallbackApiEv(
    const QAndroidAudioDevices *self) {
  return self->hasCallbackApi();
}

//  bool QAndroidAudioDevices::registerNativeMethods()
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QAndroidAudioDevices21registerNativeMethodsEv() {
  return QAndroidAudioDevices::registerNativeMethods();
}

//  QList<QAudioDevice> QAndroidAudioDevices::findAudioInputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_ZNK20QAndroidAudioDevices15findAudioInputsEv(
    const QAndroidAudioDevices *self) {
  return new QList<QAudioDevice>(self->findAudioInputs());
}

//  QList<QAudioDevice> QAndroidAudioDevices::findAudioOutputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_ZNK20QAndroidAudioDevices16findAudioOutputsEv(
    const QAndroidAudioDevices *self) {
  return new QList<QAudioDevice>(self->findAudioOutputs());
}

//  a Python function taken by a CuteQAndroidAudioDevices, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAndroidAudioDevices(
    QAndroidAudioDevices *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAndroidAudioDevices *>(self)->take(key, call);
}

//  the method list moc wrote for QAndroidAudioDevices, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAndroidAudioDevices() {
  return &QAndroidAudioDevices::staticMetaObject;
}

//  QPlatformAudioSource *QAndroidAudioDevices::createAudioSource(const
//      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformAudioSource *ritual_own_ZN20QAndroidAudioDevices17createAudioSourceERK12QAudioDeviceRK12QAudioFormatP7QObject(
    QAndroidAudioDevices *self,
    const QAudioDevice *a0,
    const QAudioFormat *a1,
    QObject *parent) {
  return self->QAndroidAudioDevices::createAudioSource(*a0, *a1, parent);
}

//  QPlatformAudioSink *QAndroidAudioDevices::createAudioSink(const
//      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformAudioSink *ritual_own_ZN20QAndroidAudioDevices15createAudioSinkERK12QAudioDeviceRK12QAudioFormatP7QObject(
    QAndroidAudioDevices *self,
    const QAudioDevice *a0,
    const QAudioFormat *a1,
    QObject *parent) {
  return self->QAndroidAudioDevices::createAudioSink(*a0, *a1, parent);
}

//  QLatin1String QAndroidAudioDevices::backendName() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_own_ZNK20QAndroidAudioDevices11backendNameEv(
    const QAndroidAudioDevices *self) {
  return new QLatin1String(self->QAndroidAudioDevices::backendName());
}

//  bool QAndroidAudioDevices::hasCallbackApi() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK20QAndroidAudioDevices14hasCallbackApiEv(
    const QAndroidAudioDevices *self) {
  return self->QAndroidAudioDevices::hasCallbackApi();
}

#endif  // defined(Q_OS_ANDROID)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(Q_OS_ANDROID)

//  QList<QAudioDevice> QAndroidAudioDevices::findAudioInputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_own_ZNK20QAndroidAudioDevices15findAudioInputsEv(
    const QAndroidAudioDevices *self) {
  return new QList<QAudioDevice>(
      static_cast<const OwnQAndroidAudioDevices *>(self)->OwnQAndroidAudioDevices::findAudioInputs());
}

//  QList<QAudioDevice> QAndroidAudioDevices::findAudioOutputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_own_ZNK20QAndroidAudioDevices16findAudioOutputsEv(
    const QAndroidAudioDevices *self) {
  return new QList<QAudioDevice>(
      static_cast<const OwnQAndroidAudioDevices *>(self)->OwnQAndroidAudioDevices::findAudioOutputs());
}

#endif  // defined(Q_OS_ANDROID)
