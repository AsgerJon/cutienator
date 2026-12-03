//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qpipewire_audiodevices_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(pipewire)
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qpipewire_audiodevices_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qaudiodevice.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qpipewire_audiodevices_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/multimedia/pipewire/qpipewire_audiodevices.cpp, line 47, as _ZNK10QtPipeWire13QAudioDevices15findAudioInputsEv
namespace QtPipeWire {
inline QList<QAudioDevice> QAudioDevices::findAudioInputs() const
{
    return m_sourceDeviceList;
}
}  // namespace QtPipeWire

//  from ../qtmultimedia/src/multimedia/pipewire/qpipewire_audiodevices.cpp, line 52, as _ZNK10QtPipeWire13QAudioDevices16findAudioOutputsEv
namespace QtPipeWire {
inline QList<QAudioDevice> QAudioDevices::findAudioOutputs() const
{
    return m_sinkDeviceList;
}
}  // namespace QtPipeWire
//  -----------------------------------------------------------------------

//  A QtPipeWire::QAudioDevices that Python can take functions over in. Every QtPipeWire::QAudioDevices
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QAudioDevice> * (*CuteQtPipeWire_QAudioDevicesCall0)(const void *, int *);
typedef const QList<QAudioDevice> * (*CuteQtPipeWire_QAudioDevicesCall1)(const void *, int *);
typedef void * (*CuteQtPipeWire_QAudioDevicesCall2)(const void *, const QAudioDevice *, const QAudioFormat *, QObject *, int *);
typedef void * (*CuteQtPipeWire_QAudioDevicesCall3)(const void *, const QAudioDevice *, const QAudioFormat *, QObject *, int *);
typedef const QLatin1String * (*CuteQtPipeWire_QAudioDevicesCall4)(const void *, int *);
typedef bool (*CuteQtPipeWire_QAudioDevicesCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtPipeWire_QAudioDevicesCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtPipeWire_QAudioDevicesCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtPipeWire_QAudioDevicesCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtPipeWire_QAudioDevicesCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtPipeWire_QAudioDevicesCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtPipeWire_QAudioDevicesCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtPipeWire_QAudioDevicesCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtPipeWire_QAudioDevices : public QtPipeWire::QAudioDevices {
public:
  using QtPipeWire::QAudioDevices::QAudioDevices;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK21QPlatformAudioDevices15findAudioInputsEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformAudioDevices16findAudioOutputsEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformAudioDevices17createAudioSourceERK12QAudioDeviceRK12QAudioFormatP7QObject")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformAudioDevices15createAudioSinkERK12QAudioDeviceRK12QAudioFormatP7QObject")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformAudioDevices11backendNameEv")) {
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

  //  QList<QAudioDevice> QtPipeWire::QAudioDevices::findAudioInputs()
  //      const
  QList<QAudioDevice> findAudioInputs() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQtPipeWire_QAudioDevicesCall0 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall0>(taken[0]);
      const QList<QAudioDevice> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QtPipeWire::QAudioDevices::findAudioInputs();
  }

  //  QList<QAudioDevice> QtPipeWire::QAudioDevices::findAudioOutputs()
  //      const
  QList<QAudioDevice> findAudioOutputs() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQtPipeWire_QAudioDevicesCall1 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall1>(taken[1]);
      const QList<QAudioDevice> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QtPipeWire::QAudioDevices::findAudioOutputs();
  }

  //  QPlatformAudioSource
  //      *QtPipeWire::QAudioDevices::createAudioSource(const QAudioDevice
  //      &a0, const QAudioFormat &a1, QObject *parent)
  QPlatformAudioSource *createAudioSource(
      const QAudioDevice &a0,
      const QAudioFormat &a1,
      QObject *parent) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQtPipeWire_QAudioDevicesCall2 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &a0, &a1, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformAudioSource *>(cuteGiven);
    }
    return QtPipeWire::QAudioDevices::createAudioSource(a0, a1, parent);
  }

  //  QPlatformAudioSink *QtPipeWire::QAudioDevices::createAudioSink(const
  //      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
  QPlatformAudioSink *createAudioSink(
      const QAudioDevice &a0,
      const QAudioFormat &a1,
      QObject *parent) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQtPipeWire_QAudioDevicesCall3 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &a0, &a1, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformAudioSink *>(cuteGiven);
    }
    return QtPipeWire::QAudioDevices::createAudioSink(a0, a1, parent);
  }

  //  QLatin1String QtPipeWire::QAudioDevices::backendName() const
  QLatin1String backendName() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQtPipeWire_QAudioDevicesCall4 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall4>(taken[4]);
      const QLatin1String * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QtPipeWire::QAudioDevices::backendName();
  }

  //  bool QtPipeWire::QAudioDevices::hasCallbackApi() const
  bool hasCallbackApi() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQtPipeWire_QAudioDevicesCall5 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QtPipeWire::QAudioDevices::hasCallbackApi();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQtPipeWire_QAudioDevicesCall6 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall6>(taken[6]);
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
      CuteQtPipeWire_QAudioDevicesCall7 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall7>(taken[7]);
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
      CuteQtPipeWire_QAudioDevicesCall8 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall8>(taken[8]);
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
      CuteQtPipeWire_QAudioDevicesCall9 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall9>(taken[9]);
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
      CuteQtPipeWire_QAudioDevicesCall10 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall10>(taken[10]);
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
      CuteQtPipeWire_QAudioDevicesCall11 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall11>(taken[11]);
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
      CuteQtPipeWire_QAudioDevicesCall12 cuteCall = reinterpret_cast<CuteQtPipeWire_QAudioDevicesCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QtPipeWire::QAudioDevices::metaObject();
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
    return QtPipeWire::QAudioDevices::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QtPipeWire::QAudioDevices::~QAudioDevices()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtPipeWire13QAudioDevicesD1Ev(
    QtPipeWire::QAudioDevices *self) {
  delete self;
}

//  QList<QAudioDevice> QtPipeWire::QAudioDevices::findAudioInputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_ZNK10QtPipeWire13QAudioDevices15findAudioInputsEv(
    const QtPipeWire::QAudioDevices *self) {
  return new QList<QAudioDevice>(self->findAudioInputs());
}

//  QList<QAudioDevice> QtPipeWire::QAudioDevices::findAudioOutputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_ZNK10QtPipeWire13QAudioDevices16findAudioOutputsEv(
    const QtPipeWire::QAudioDevices *self) {
  return new QList<QAudioDevice>(self->findAudioOutputs());
}

//  QPlatformAudioSource *QtPipeWire::QAudioDevices::createAudioSource(const
//      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformAudioSource *ritual_ZN10QtPipeWire13QAudioDevices17createAudioSourceERK12QAudioDeviceRK12QAudioFormatP7QObject(
    QtPipeWire::QAudioDevices *self,
    const QAudioDevice *a0,
    const QAudioFormat *a1,
    QObject *parent) {
  return self->createAudioSource(*a0, *a1, parent);
}

//  QPlatformAudioSink *QtPipeWire::QAudioDevices::createAudioSink(const
//      QAudioDevice &a0, const QAudioFormat &a1, QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformAudioSink *ritual_ZN10QtPipeWire13QAudioDevices15createAudioSinkERK12QAudioDeviceRK12QAudioFormatP7QObject(
    QtPipeWire::QAudioDevices *self,
    const QAudioDevice *a0,
    const QAudioFormat *a1,
    QObject *parent) {
  return self->createAudioSink(*a0, *a1, parent);
}

//  QLatin1String QtPipeWire::QAudioDevices::backendName() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_ZNK10QtPipeWire13QAudioDevices11backendNameEv(
    const QtPipeWire::QAudioDevices *self) {
  return new QLatin1String(self->backendName());
}

//  bool QtPipeWire::QAudioDevices::hasCallbackApi() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QtPipeWire13QAudioDevices14hasCallbackApiEv(
    const QtPipeWire::QAudioDevices *self) {
  return self->hasCallbackApi();
}

//  a Python function taken by a CuteQtPipeWire_QAudioDevices, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtPipeWire_QAudioDevices(
    QtPipeWire::QAudioDevices *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtPipeWire_QAudioDevices *>(self)->take(key, call);
}

//  the method list moc wrote for QtPipeWire::QAudioDevices, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtPipeWire_QAudioDevices() {
  return &QtPipeWire::QAudioDevices::staticMetaObject;
}

//  QLatin1String QtPipeWire::QAudioDevices::backendName() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_own_ZNK10QtPipeWire13QAudioDevices11backendNameEv(
    const QtPipeWire::QAudioDevices *self) {
  return new QLatin1String(self->QtPipeWire::QAudioDevices::backendName());
}

//  bool QtPipeWire::QAudioDevices::hasCallbackApi() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QtPipeWire13QAudioDevices14hasCallbackApiEv(
    const QtPipeWire::QAudioDevices *self) {
  return self->QtPipeWire::QAudioDevices::hasCallbackApi();
}

#endif  // QT_CONFIG(pipewire)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(pipewire)

//  reads the data member QList<QAudioDevice>
//      QtPipeWire::QAudioDevices::m_sourceDeviceList
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_get_10QtPipeWire13QAudioDevices18m_sourceDeviceList(
    QtPipeWire::QAudioDevices *self) {
  return &self->m_sourceDeviceList;
}

//  writes the data member QList<QAudioDevice>
//      QtPipeWire::QAudioDevices::m_sourceDeviceList
extern "C" Q_DECL_EXPORT
void ritual_set_10QtPipeWire13QAudioDevices18m_sourceDeviceList(
    QtPipeWire::QAudioDevices *self,
    const QList<QAudioDevice> *value) {
  self->m_sourceDeviceList = *value;
}

//  reads the data member QList<QAudioDevice>
//      QtPipeWire::QAudioDevices::m_sinkDeviceList
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_get_10QtPipeWire13QAudioDevices16m_sinkDeviceList(
    QtPipeWire::QAudioDevices *self) {
  return &self->m_sinkDeviceList;
}

//  writes the data member QList<QAudioDevice>
//      QtPipeWire::QAudioDevices::m_sinkDeviceList
extern "C" Q_DECL_EXPORT
void ritual_set_10QtPipeWire13QAudioDevices16m_sinkDeviceList(
    QtPipeWire::QAudioDevices *self,
    const QList<QAudioDevice> *value) {
  self->m_sinkDeviceList = *value;
}

#endif  // QT_CONFIG(pipewire)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(pipewire)

//  QList<QAudioDevice> QtPipeWire::QAudioDevices::findAudioInputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_own_ZNK10QtPipeWire13QAudioDevices15findAudioInputsEv(
    const QtPipeWire::QAudioDevices *self) {
  return new QList<QAudioDevice>(
      self->QtPipeWire::QAudioDevices::findAudioInputs());
}

//  QList<QAudioDevice> QtPipeWire::QAudioDevices::findAudioOutputs() const
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_own_ZNK10QtPipeWire13QAudioDevices16findAudioOutputsEv(
    const QtPipeWire::QAudioDevices *self) {
  return new QList<QAudioDevice>(
      self->QtPipeWire::QAudioDevices::findAudioOutputs());
}

#endif  // QT_CONFIG(pipewire)
