//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qpulseaudiodevices_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands also under
//  '__has_include(<pulse/pulseaudio.h>)', because Qt's header it needs
//  includes the header of PulseAudio, which a machine with Qt's kit but
//  without the development headers of PulseAudio lacks. Kept as it is when
//  the generator runs again.
//  Edited by hand on 2026-12-05: the rituals
//  ritual_own_ZNK18QPulseAudioDevices15findAudioInputsEv and
//  ritual_own_ZNK18QPulseAudioDevices16findAudioOutputsEv, added by the
//  generator on 2026-12-02 under 'QT_CONFIG(pulseaudio)' alone, now stand
//  under the same '__has_include(<pulse/pulseaudio.h>)' as the rest of
//  the file, since QPulseAudioDevices is declared only when PulseAudio's
//  headers are there.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(pulseaudio) && __has_include(<pulse/pulseaudio.h>)
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qpulseaudiodevices_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qaudiodevice.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qpulseaudiodevices_p.h>
#include <QtMultimedia/qmediadevices.h>
#include <QtMultimedia/private/qcameradevice_p.h>
#include <QtMultimedia/private/qpulseaudiosource_p.h>
#include <QtMultimedia/private/qpulseaudiosink_p.h>
#include <QtMultimedia/private/qpulseaudio_contextmanager_p.h>
#include <QtMultimedia/private/qpulseaudio_contextmanager_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qtimer.h>
#include <QtCore/private/qflatmap_p.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qicon.h>
#include <QtMultimedia/qaudiodevice.h>
#include <QtMultimedia/private/qaudiodevice_p.h>
#include <QtMultimedia/private/qpulsehelpers_p.h>
#include <QtMultimedia/private/qpulseaudiodevice_p.h>
#include <sys/types.h>
#include <unistd.h>
#include <mutex> // for lock_guard
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/multimedia/pulseaudio/qpulseaudiodevices.cpp, line 26, as _ZN18QPulseAudioDevicesD1Ev
inline QPulseAudioDevices::~QPulseAudioDevices()
{
    delete pulseEngine;
}

//  from ../qtmultimedia/src/multimedia/pulseaudio/qpulseaudiodevices.cpp, line 41, as _ZN18QPulseAudioDevices17createAudioSourceERK12QAudioDeviceRK12QAudioFormatP7QObject
inline QPlatformAudioSource *QPulseAudioDevices::createAudioSource(const QAudioDevice &deviceInfo,
                                                            const QAudioFormat &fmt,
                                                            QObject *parent)
{
    return new QPulseAudioInternal::QPulseAudioSource(deviceInfo, fmt, parent);
}

//  from ../qtmultimedia/src/multimedia/pulseaudio/qpulseaudiodevices.cpp, line 48, as _ZN18QPulseAudioDevices15createAudioSinkERK12QAudioDeviceRK12QAudioFormatP7QObject
inline QPlatformAudioSink *QPulseAudioDevices::createAudioSink(const QAudioDevice &deviceInfo,
                                                        const QAudioFormat &fmt,
                                                        QObject *parent)
{
    return new QPulseAudioInternal::QPulseAudioSink(deviceInfo, fmt, parent);
}

//  from ../qtmultimedia/src/multimedia/pulseaudio/qpulseaudiodevices.cpp, line 31, as _ZNK18QPulseAudioDevices15findAudioInputsEv
inline QList<QAudioDevice> QPulseAudioDevices::findAudioInputs() const
{
    return pulseEngine->availableDevices(QAudioDevice::Input);
}

//  from ../qtmultimedia/src/multimedia/pulseaudio/qpulseaudiodevices.cpp, line 36, as _ZNK18QPulseAudioDevices16findAudioOutputsEv
inline QList<QAudioDevice> QPulseAudioDevices::findAudioOutputs() const
{
    return pulseEngine->availableDevices(QAudioDevice::Output);
}

//  from ../qtmultimedia/src/multimedia/pulseaudio/qpulseaudio_contextmanager.cpp, line 578, as _ZNK25QPulseAudioContextManager16availableDevicesEN12QAudioDevice4ModeE
inline QList<QAudioDevice> QPulseAudioContextManager::availableDevices(QAudioDevice::Mode mode) const
{
    if (mode == QAudioDevice::Output) {
        QReadLocker locker(&m_sinkLock);
        return m_sinks.values();
    }

    if (mode == QAudioDevice::Input) {
        QReadLocker locker(&m_sourceLock);
        return m_sources.values();
    }

    return {};
}
//  -----------------------------------------------------------------------

//  Only a class built on QPulseAudioDevices may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQPulseAudioDevices : QPulseAudioDevices {
  using QPulseAudioDevices::findAudioInputs;
  using QPulseAudioDevices::findAudioOutputs;
};

//  A QPulseAudioDevices that Python can take functions over in. Every QPulseAudioDevices
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQPulseAudioDevicesCall0)(const void *, const QAudioDevice *, const QAudioFormat *, QObject *, int *);
typedef void * (*CuteQPulseAudioDevicesCall1)(const void *, const QAudioDevice *, const QAudioFormat *, QObject *, int *);
typedef const QLatin1String * (*CuteQPulseAudioDevicesCall2)(const void *, int *);
typedef bool (*CuteQPulseAudioDevicesCall3)(const void *, int *);
typedef const QList<QAudioDevice> * (*CuteQPulseAudioDevicesCall4)(const void *, int *);
typedef const QList<QAudioDevice> * (*CuteQPulseAudioDevicesCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPulseAudioDevicesCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPulseAudioDevicesCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPulseAudioDevicesCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPulseAudioDevicesCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPulseAudioDevicesCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPulseAudioDevicesCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPulseAudioDevicesCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPulseAudioDevices : public QPulseAudioDevices {
public:
  using QPulseAudioDevices::QPulseAudioDevices;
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

  //  QPlatformAudioSource *QPulseAudioDevices::createAudioSource(const
  //      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
  QPlatformAudioSource *createAudioSource(
      const QAudioDevice &a0,
      const QAudioFormat &a1,
      QObject *parent) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPulseAudioDevicesCall0 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &a0, &a1, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformAudioSource *>(cuteGiven);
    }
    return QPulseAudioDevices::createAudioSource(a0, a1, parent);
  }

  //  QPlatformAudioSink *QPulseAudioDevices::createAudioSink(const
  //      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
  QPlatformAudioSink *createAudioSink(
      const QAudioDevice &a0,
      const QAudioFormat &a1,
      QObject *parent) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPulseAudioDevicesCall1 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &a0, &a1, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformAudioSink *>(cuteGiven);
    }
    return QPulseAudioDevices::createAudioSink(a0, a1, parent);
  }

  //  QLatin1String QPulseAudioDevices::backendName() const
  QLatin1String backendName() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPulseAudioDevicesCall2 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall2>(taken[2]);
      const QLatin1String * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPulseAudioDevices::backendName();
  }

  //  bool QPulseAudioDevices::hasCallbackApi() const
  bool hasCallbackApi() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPulseAudioDevicesCall3 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPulseAudioDevices::hasCallbackApi();
  }

  //  QList<QAudioDevice> QPulseAudioDevices::findAudioInputs() const
  QList<QAudioDevice> findAudioInputs() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPulseAudioDevicesCall4 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall4>(taken[4]);
      const QList<QAudioDevice> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPulseAudioDevices::findAudioInputs();
  }

  //  QList<QAudioDevice> QPulseAudioDevices::findAudioOutputs() const
  QList<QAudioDevice> findAudioOutputs() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPulseAudioDevicesCall5 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall5>(taken[5]);
      const QList<QAudioDevice> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPulseAudioDevices::findAudioOutputs();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPulseAudioDevicesCall6 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall6>(taken[6]);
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
      CuteQPulseAudioDevicesCall7 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall7>(taken[7]);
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
      CuteQPulseAudioDevicesCall8 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall8>(taken[8]);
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
      CuteQPulseAudioDevicesCall9 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall9>(taken[9]);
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
      CuteQPulseAudioDevicesCall10 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall10>(taken[10]);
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
      CuteQPulseAudioDevicesCall11 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall11>(taken[11]);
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
      CuteQPulseAudioDevicesCall12 cuteCall = reinterpret_cast<CuteQPulseAudioDevicesCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QPulseAudioDevices::metaObject();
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
    return QPulseAudioDevices::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QPulseAudioDevices::~QPulseAudioDevices()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPulseAudioDevicesD1Ev(QPulseAudioDevices *self) {
  delete self;
}

//  QPlatformAudioSource *QPulseAudioDevices::createAudioSource(const
//      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformAudioSource *ritual_ZN18QPulseAudioDevices17createAudioSourceERK12QAudioDeviceRK12QAudioFormatP7QObject(
    QPulseAudioDevices *self,
    const QAudioDevice *a0,
    const QAudioFormat *a1,
    QObject *parent) {
  return self->createAudioSource(*a0, *a1, parent);
}

//  QPlatformAudioSink *QPulseAudioDevices::createAudioSink(const
//      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformAudioSink *ritual_ZN18QPulseAudioDevices15createAudioSinkERK12QAudioDeviceRK12QAudioFormatP7QObject(
    QPulseAudioDevices *self,
    const QAudioDevice *a0,
    const QAudioFormat *a1,
    QObject *parent) {
  return self->createAudioSink(*a0, *a1, parent);
}

//  QLatin1String QPulseAudioDevices::backendName() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_ZNK18QPulseAudioDevices11backendNameEv(
    const QPulseAudioDevices *self) {
  return new QLatin1String(self->backendName());
}

//  bool QPulseAudioDevices::hasCallbackApi() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QPulseAudioDevices14hasCallbackApiEv(
    const QPulseAudioDevices *self) {
  return self->hasCallbackApi();
}

//  QList<QAudioDevice> QPulseAudioDevices::findAudioInputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_ZNK18QPulseAudioDevices15findAudioInputsEv(
    const QPulseAudioDevices *self) {
  return new QList<QAudioDevice>(self->findAudioInputs());
}

//  QList<QAudioDevice> QPulseAudioDevices::findAudioOutputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_ZNK18QPulseAudioDevices16findAudioOutputsEv(
    const QPulseAudioDevices *self) {
  return new QList<QAudioDevice>(self->findAudioOutputs());
}

//  a Python function taken by a CuteQPulseAudioDevices, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPulseAudioDevices(
    QPulseAudioDevices *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPulseAudioDevices *>(self)->take(key, call);
}

//  the method list moc wrote for QPulseAudioDevices, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPulseAudioDevices() {
  return &QPulseAudioDevices::staticMetaObject;
}

//  QLatin1String QPulseAudioDevices::backendName() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_own_ZNK18QPulseAudioDevices11backendNameEv(
    const QPulseAudioDevices *self) {
  return new QLatin1String(self->QPulseAudioDevices::backendName());
}

//  bool QPulseAudioDevices::hasCallbackApi() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18QPulseAudioDevices14hasCallbackApiEv(
    const QPulseAudioDevices *self) {
  return self->QPulseAudioDevices::hasCallbackApi();
}

#endif  // QT_CONFIG(pulseaudio) && __has_include(<pulse/pulseaudio.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(pulseaudio) && __has_include(<pulse/pulseaudio.h>)
#if QT_CONFIG(pulseaudio)

//  reads the data member QPulseAudioContextManager *
//      QPulseAudioDevices::pulseEngine
extern "C" Q_DECL_EXPORT
QPulseAudioContextManager *ritual_get_18QPulseAudioDevices11pulseEngine(
    QPulseAudioDevices *self) {
  return self->pulseEngine;
}

//  writes the data member QPulseAudioContextManager *
//      QPulseAudioDevices::pulseEngine
extern "C" Q_DECL_EXPORT
void ritual_set_18QPulseAudioDevices11pulseEngine(
    QPulseAudioDevices *self,
    QPulseAudioContextManager *value) {
  self->pulseEngine = value;
}

#endif  // QT_CONFIG(pulseaudio)
#endif  // QT_CONFIG(pulseaudio) && __has_include(<pulse/pulseaudio.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(pulseaudio) && __has_include(<pulse/pulseaudio.h>)

//  QList<QAudioDevice> QPulseAudioDevices::findAudioInputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_own_ZNK18QPulseAudioDevices15findAudioInputsEv(
    const QPulseAudioDevices *self) {
  return new QList<QAudioDevice>(
      static_cast<const OwnQPulseAudioDevices *>(self)->OwnQPulseAudioDevices::findAudioInputs());
}

//  QList<QAudioDevice> QPulseAudioDevices::findAudioOutputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_own_ZNK18QPulseAudioDevices16findAudioOutputsEv(
    const QPulseAudioDevices *self) {
  return new QList<QAudioDevice>(
      static_cast<const OwnQPulseAudioDevices *>(self)->OwnQPulseAudioDevices::findAudioOutputs());
}

#endif  // QT_CONFIG(pulseaudio) && __has_include(<pulse/pulseaudio.h>)
