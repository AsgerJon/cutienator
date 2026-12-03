//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qalsaaudiodevices_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(alsa)
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qalsaaudiodevices_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qaudiodevice.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qalsaaudiodevices_p.h>
#include <QtMultimedia/qmediadevices.h>
#include <QtMultimedia/private/qalsaaudiosource_p.h>
#include <QtMultimedia/private/qalsaaudiosink_p.h>
#include <QtMultimedia/private/qalsaaudiodevice_p.h>
#include <alsa/asoundlib.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qvarlengtharray.h>
#include <QtMultimedia/private/qaudiohelpers_p.h>
#include <QtMultimedia/private/qalsaaudiosink_p.h>
#include <QtCore/QLoggingCategory>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qvarlengtharray.h>
#include <QtMultimedia/private/qaudiohelpers_p.h>
#include <QtMultimedia/private/qalsaaudiosource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/multimedia/alsa/qalsaaudiodevices.cpp, line 17, as local:qalsaaudiodevices.cpp:free_char
namespace {
struct free_char
{
    void operator()(char *c) const { ::free(c); }
};
}  // namespace

//  from ../qtmultimedia/src/multimedia/alsa/qalsaaudiodevices.cpp, line 22, as local:qalsaaudiodevices.cpp:unique_str
namespace {
using unique_str = std::unique_ptr<char, free_char>;
}  // namespace

//  from ../qtmultimedia/src/multimedia/alsa/qalsaaudiodevices.cpp, line 121, as _ZN17QAlsaAudioDevices15createAudioSinkERK12QAudioDeviceRK12QAudioFormatP7QObject
inline QPlatformAudioSink *QAlsaAudioDevices::createAudioSink(const QAudioDevice &deviceInfo,
                                                       const QAudioFormat &fmt,
                                                       QObject *parent)
{
    return new QAlsaAudioSink(deviceInfo, fmt, parent);
}

//  from ../qtmultimedia/src/multimedia/alsa/qalsaaudiodevices.cpp, line 114, as _ZN17QAlsaAudioDevices17createAudioSourceERK12QAudioDeviceRK12QAudioFormatP7QObject
inline QPlatformAudioSource *QAlsaAudioDevices::createAudioSource(const QAudioDevice &deviceInfo,
                                                           const QAudioFormat &fmt,
                                                           QObject *parent)
{
    return new QAlsaAudioSource(deviceInfo, fmt, parent);
}

//  from ../qtmultimedia/src/multimedia/alsa/qalsaaudiosink.cpp, line 15, as _ZN14QAlsaAudioSinkC1E12QAudioDeviceRK12QAudioFormatP7QObject
inline QAlsaAudioSink::QAlsaAudioSink(QAudioDevice device, const QAudioFormat &format, QObject *parent)
    : QPlatformAudioSink(std::move(device), format, parent)
{
    timer = new QTimer(this);
    connect(timer, &QTimer::timeout, this, &QAlsaAudioSink::userFeed);
}

//  from ../qtmultimedia/src/multimedia/alsa/qalsaaudiosource.cpp, line 13, as _ZN16QAlsaAudioSourceC1E12QAudioDeviceRK12QAudioFormatP7QObject
inline QAlsaAudioSource::QAlsaAudioSource(QAudioDevice device, const QAudioFormat &fmt, QObject *parent)
    : QPlatformAudioSource(std::move(device), fmt, parent)
{
    bytesAvailable = 0;
    handle = 0;
    access = SND_PCM_ACCESS_RW_INTERLEAVED;
    pcmformat = SND_PCM_FORMAT_S16;
    buffer_size = 0;
    period_size = 0;
    buffer_time = 100000;
    period_time = 20000;
    totalTimeValue = 0;
    deviceState = QAudio::StoppedState;
    audioSource = 0;
    pullMode = true;
    resuming = false;

    timer = new QTimer(this);
    connect(timer, &QTimer::timeout, this, &QAlsaAudioSource::userFeed);
}
//  -----------------------------------------------------------------------

//  A QAlsaAudioDevices that Python can take functions over in. Every QAlsaAudioDevices
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQAlsaAudioDevicesCall0)(const void *, const QAudioDevice *, const QAudioFormat *, QObject *, int *);
typedef void * (*CuteQAlsaAudioDevicesCall1)(const void *, const QAudioDevice *, const QAudioFormat *, QObject *, int *);
typedef const QLatin1String * (*CuteQAlsaAudioDevicesCall2)(const void *, int *);
typedef const QList<QAudioDevice> * (*CuteQAlsaAudioDevicesCall3)(const void *, int *);
typedef const QList<QAudioDevice> * (*CuteQAlsaAudioDevicesCall4)(const void *, int *);
typedef bool (*CuteQAlsaAudioDevicesCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAlsaAudioDevicesCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAlsaAudioDevicesCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAlsaAudioDevicesCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAlsaAudioDevicesCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAlsaAudioDevicesCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAlsaAudioDevicesCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAlsaAudioDevicesCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAlsaAudioDevices : public QAlsaAudioDevices {
public:
  using QAlsaAudioDevices::QAlsaAudioDevices;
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
    if (!std::strcmp(key, "_ZNK21QPlatformAudioDevices15findAudioInputsEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformAudioDevices16findAudioOutputsEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformAudioDevices14hasCallbackApiEv")) {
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

  //  QPlatformAudioSource *QAlsaAudioDevices::createAudioSource(const
  //      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
  QPlatformAudioSource *createAudioSource(
      const QAudioDevice &a0,
      const QAudioFormat &a1,
      QObject *parent) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAlsaAudioDevicesCall0 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &a0, &a1, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformAudioSource *>(cuteGiven);
    }
    return QAlsaAudioDevices::createAudioSource(a0, a1, parent);
  }

  //  QPlatformAudioSink *QAlsaAudioDevices::createAudioSink(const
  //      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
  QPlatformAudioSink *createAudioSink(
      const QAudioDevice &a0,
      const QAudioFormat &a1,
      QObject *parent) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAlsaAudioDevicesCall1 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &a0, &a1, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformAudioSink *>(cuteGiven);
    }
    return QAlsaAudioDevices::createAudioSink(a0, a1, parent);
  }

  //  QLatin1String QAlsaAudioDevices::backendName() const
  QLatin1String backendName() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAlsaAudioDevicesCall2 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall2>(taken[2]);
      const QLatin1String * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAlsaAudioDevices::backendName();
  }

  //  QList<QAudioDevice> QAlsaAudioDevices::findAudioInputs() const
  QList<QAudioDevice> findAudioInputs() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAlsaAudioDevicesCall3 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall3>(taken[3]);
      const QList<QAudioDevice> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAlsaAudioDevices::findAudioInputs();
  }

  //  QList<QAudioDevice> QAlsaAudioDevices::findAudioOutputs() const
  QList<QAudioDevice> findAudioOutputs() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAlsaAudioDevicesCall4 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall4>(taken[4]);
      const QList<QAudioDevice> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAlsaAudioDevices::findAudioOutputs();
  }

  //  bool QPlatformAudioDevices::hasCallbackApi() const
  bool hasCallbackApi() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAlsaAudioDevicesCall5 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPlatformAudioDevices::hasCallbackApi();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAlsaAudioDevicesCall6 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall6>(taken[6]);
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
      CuteQAlsaAudioDevicesCall7 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall7>(taken[7]);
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
      CuteQAlsaAudioDevicesCall8 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall8>(taken[8]);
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
      CuteQAlsaAudioDevicesCall9 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall9>(taken[9]);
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
      CuteQAlsaAudioDevicesCall10 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall10>(taken[10]);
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
      CuteQAlsaAudioDevicesCall11 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall11>(taken[11]);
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
      CuteQAlsaAudioDevicesCall12 cuteCall = reinterpret_cast<CuteQAlsaAudioDevicesCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QAlsaAudioDevices::metaObject();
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
    return QAlsaAudioDevices::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QPlatformAudioSource *QAlsaAudioDevices::createAudioSource(const
//      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformAudioSource *ritual_ZN17QAlsaAudioDevices17createAudioSourceERK12QAudioDeviceRK12QAudioFormatP7QObject(
    QAlsaAudioDevices *self,
    const QAudioDevice *a0,
    const QAudioFormat *a1,
    QObject *parent) {
  return self->createAudioSource(*a0, *a1, parent);
}

//  QPlatformAudioSink *QAlsaAudioDevices::createAudioSink(const QAudioDevice
//      &a0, const QAudioFormat &a1, QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformAudioSink *ritual_ZN17QAlsaAudioDevices15createAudioSinkERK12QAudioDeviceRK12QAudioFormatP7QObject(
    QAlsaAudioDevices *self,
    const QAudioDevice *a0,
    const QAudioFormat *a1,
    QObject *parent) {
  return self->createAudioSink(*a0, *a1, parent);
}

//  QLatin1String QAlsaAudioDevices::backendName() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_ZNK17QAlsaAudioDevices11backendNameEv(
    const QAlsaAudioDevices *self) {
  return new QLatin1String(self->backendName());
}

//  QList<QAudioDevice> QAlsaAudioDevices::findAudioInputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_ZNK17QAlsaAudioDevices15findAudioInputsEv(
    const QAlsaAudioDevices *self) {
  return new QList<QAudioDevice>(self->findAudioInputs());
}

//  QList<QAudioDevice> QAlsaAudioDevices::findAudioOutputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_ZNK17QAlsaAudioDevices16findAudioOutputsEv(
    const QAlsaAudioDevices *self) {
  return new QList<QAudioDevice>(self->findAudioOutputs());
}

//  a Python function taken by a CuteQAlsaAudioDevices, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAlsaAudioDevices(
    QAlsaAudioDevices *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAlsaAudioDevices *>(self)->take(key, call);
}

//  the method list moc wrote for QAlsaAudioDevices, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAlsaAudioDevices() {
  return &QAlsaAudioDevices::staticMetaObject;
}

//  QLatin1String QAlsaAudioDevices::backendName() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_own_ZNK17QAlsaAudioDevices11backendNameEv(
    const QAlsaAudioDevices *self) {
  return new QLatin1String(self->QAlsaAudioDevices::backendName());
}

#endif  // QT_CONFIG(alsa)
