//  Written by dev_tooling.RitualGenerator from the records of
//  QtNfc/6.12.0/QtNfc/private/qnearfieldtarget_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QNearFieldTargetPrivate'
//  is pasted in, cut from what the moc of Qt 6.12.0 writes for its header:
//  Qt's library keeps it to itself; added are 7 rituals that lean on what
//  moc writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtNfc/6.12.0/QtNfc/private/qtnfcglobal_p.h>
#include <QtNfc/QtNfc>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNfc/6.12.0/QtNfc/private/qnearfieldtarget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtNfc/qnearfieldtarget.h>
#include <QtNfc/qndefmessage.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtNfc/private/qnearfieldtarget_p.h>
#include <QtCore/QCoreApplication>
#include <QtCore/QElapsedTimer>
#include <QtCore/QPointer>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtNfc__QNearFieldTargetPrivate.cpp, line 1, as moc:QNearFieldTargetPrivate
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN23QNearFieldTargetPrivateE_t {};
} // unnamed namespace

template <> constexpr inline auto QNearFieldTargetPrivate::qt_create_metaobjectdata<qt_meta_tag_ZN23QNearFieldTargetPrivateE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QNearFieldTargetPrivate",
        "disconnected",
        "",
        "ndefMessageRead",
        "QNdefMessage",
        "message",
        "requestCompleted",
        "QNearFieldTarget::RequestId",
        "id",
        "error",
        "QNearFieldTarget::Error"
    };

    QtMocHelpers::UintData qt_methods {
        // Signal 'disconnected'
        QtMocHelpers::SignalData<void()>(1, 2, QMC::AccessPublic, QMetaType::Void),
        // Signal 'ndefMessageRead'
        QtMocHelpers::SignalData<void(const QNdefMessage &)>(3, 2, QMC::AccessPublic, QMetaType::Void, {{
            { 0x80000000 | 4, 5 },
        }}),
        // Signal 'requestCompleted'
        QtMocHelpers::SignalData<void(const QNearFieldTarget::RequestId &)>(6, 2, QMC::AccessPublic, QMetaType::Void, {{
            { 0x80000000 | 7, 8 },
        }}),
        // Signal 'error'
        QtMocHelpers::SignalData<void(QNearFieldTarget::Error, const QNearFieldTarget::RequestId &)>(9, 2, QMC::AccessPublic, QMetaType::Void, {{
            { 0x80000000 | 10, 9 }, { 0x80000000 | 7, 8 },
        }}),
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QNearFieldTargetPrivate, qt_meta_tag_ZN23QNearFieldTargetPrivateE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QNearFieldTargetPrivate::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23QNearFieldTargetPrivateE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23QNearFieldTargetPrivateE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN23QNearFieldTargetPrivateE_t>.metaTypes,
    nullptr
} };

void QNearFieldTargetPrivate::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QNearFieldTargetPrivate *>(_o);
    if (_c == QMetaObject::InvokeMetaMethod) {
        switch (_id) {
        case 0: _t->disconnected(); break;
        case 1: _t->ndefMessageRead((*reinterpret_cast<std::add_pointer_t<QNdefMessage>>(_a[1]))); break;
        case 2: _t->requestCompleted((*reinterpret_cast<std::add_pointer_t<QNearFieldTarget::RequestId>>(_a[1]))); break;
        case 3: _t->error((*reinterpret_cast<std::add_pointer_t<QNearFieldTarget::Error>>(_a[1])),(*reinterpret_cast<std::add_pointer_t<QNearFieldTarget::RequestId>>(_a[2]))); break;
        default: ;
        }
    }
    if (_c == QMetaObject::RegisterMethodArgumentMetaType) {
        switch (_id) {
        default: *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType(); break;
        case 2:
            switch (*reinterpret_cast<int*>(_a[1])) {
            default: *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType(); break;
            case 0:
                *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType::fromType< QNearFieldTarget::RequestId >(); break;
            }
            break;
        case 3:
            switch (*reinterpret_cast<int*>(_a[1])) {
            default: *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType(); break;
            case 1:
                *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType::fromType< QNearFieldTarget::RequestId >(); break;
            }
            break;
        }
    }
    if (_c == QMetaObject::IndexOfMethod) {
        if (QtMocHelpers::indexOfMethod<void (QNearFieldTargetPrivate::*)()>(_a, &QNearFieldTargetPrivate::disconnected, 0))
            return;
        if (QtMocHelpers::indexOfMethod<void (QNearFieldTargetPrivate::*)(const QNdefMessage & )>(_a, &QNearFieldTargetPrivate::ndefMessageRead, 1))
            return;
        if (QtMocHelpers::indexOfMethod<void (QNearFieldTargetPrivate::*)(const QNearFieldTarget::RequestId & )>(_a, &QNearFieldTargetPrivate::requestCompleted, 2))
            return;
        if (QtMocHelpers::indexOfMethod<void (QNearFieldTargetPrivate::*)(QNearFieldTarget::Error , const QNearFieldTarget::RequestId & )>(_a, &QNearFieldTargetPrivate::error, 3))
            return;
    }
}

const QMetaObject *QNearFieldTargetPrivate::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QNearFieldTargetPrivate::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23QNearFieldTargetPrivateE_t>.strings))
        return static_cast<void*>(this);
    return QObject::qt_metacast(_clname);
}

int QNearFieldTargetPrivate::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    if (_id < 0)
        return _id;
    if (_c == QMetaObject::InvokeMetaMethod) {
        if (_id < 4)
            qt_static_metacall(this, _c, _id, _a);
        _id -= 4;
    }
    if (_c == QMetaObject::RegisterMethodArgumentMetaType) {
        if (_id < 4)
            qt_static_metacall(this, _c, _id, _a);
        _id -= 4;
    }
    return _id;
}

// SIGNAL 0
void QNearFieldTargetPrivate::disconnected()
{
    QMetaObject::activate(this, &staticMetaObject, 0, nullptr);
}

// SIGNAL 1
void QNearFieldTargetPrivate::ndefMessageRead(const QNdefMessage & _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 1, nullptr, _t1);
}

// SIGNAL 2
void QNearFieldTargetPrivate::requestCompleted(const QNearFieldTarget::RequestId & _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 2, nullptr, _t1);
}

// SIGNAL 3
void QNearFieldTargetPrivate::error(QNearFieldTarget::Error _t1, const QNearFieldTarget::RequestId & _t2)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 3, nullptr, _t1, _t2);
}
QT_WARNING_POP

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 34, as _ZN23QNearFieldTargetPrivate10disconnectEv
inline bool QNearFieldTargetPrivate::disconnect()
{
    return false;
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 68, as _ZN23QNearFieldTargetPrivate11sendCommandERK10QByteArray
inline QNearFieldTarget::RequestId QNearFieldTargetPrivate::sendCommand(const QByteArray &command)
{
    Q_UNUSED(command);

    const QNearFieldTarget::RequestId id;
    Q_EMIT error(QNearFieldTarget::UnsupportedError, id);
    return id;
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 40, as _ZN23QNearFieldTargetPrivate14hasNdefMessageEv
inline bool QNearFieldTargetPrivate::hasNdefMessage()
{
    return false;
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 45, as _ZN23QNearFieldTargetPrivate16readNdefMessagesEv
inline QNearFieldTarget::RequestId QNearFieldTargetPrivate::readNdefMessages()
{
    const QNearFieldTarget::RequestId id;
    Q_EMIT error(QNearFieldTarget::UnsupportedError, id);
    return id;
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 52, as _ZN23QNearFieldTargetPrivate17writeNdefMessagesERK5QListI12QNdefMessageE
inline QNearFieldTarget::RequestId
QNearFieldTargetPrivate::writeNdefMessages(const QList<QNdefMessage> &messages)
{
    Q_UNUSED(messages);

    const QNearFieldTarget::RequestId id;
    Q_EMIT error(QNearFieldTarget::UnsupportedError, id);
    return id;
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 105, as _ZN23QNearFieldTargetPrivate21setResponseForRequestERKN16QNearFieldTarget9RequestIdERK8QVariantb
inline void QNearFieldTargetPrivate::setResponseForRequest(const QNearFieldTarget::RequestId &id,
                                                    const QVariant &response,
                                                    bool emitRequestCompleted)
{
    for (auto i = m_decodedResponses.begin(), end = m_decodedResponses.end(); i != end; /* erasing */) {
        // no more external references
        if (i.key().refCount() == 1)
            i = m_decodedResponses.erase(i);
        else
            ++i;
    }

    m_decodedResponses.insert(id, response);

    if (emitRequestCompleted)
        Q_EMIT requestCompleted(id);
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 29, as _ZNK23QNearFieldTargetPrivate13accessMethodsEv
inline QNearFieldTarget::AccessMethods QNearFieldTargetPrivate::accessMethods() const
{
    return QNearFieldTarget::AccessMethod::UnknownAccess;
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 63, as _ZNK23QNearFieldTargetPrivate16maxCommandLengthEv
inline int QNearFieldTargetPrivate::maxCommandLength() const
{
    return 0;
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 19, as _ZNK23QNearFieldTargetPrivate3uidEv
inline QByteArray QNearFieldTargetPrivate::uid() const
{
    return QByteArray();
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 24, as _ZNK23QNearFieldTargetPrivate4typeEv
inline QNearFieldTarget::Type QNearFieldTargetPrivate::type() const
{
    return QNearFieldTarget::Type::ProprietaryTag;
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 13, as _ZN23QNearFieldTargetPrivateC1EP7QObject
inline QNearFieldTargetPrivate::QNearFieldTargetPrivate(QObject *parent)
:   QObject(parent)
,   q_ptr(nullptr)
{
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 77, as _ZN23QNearFieldTargetPrivate23waitForRequestCompletedERKN16QNearFieldTarget9RequestIdEi
inline bool QNearFieldTargetPrivate::waitForRequestCompleted(const QNearFieldTarget::RequestId &id,
                                                      int msecs)
{
    QElapsedTimer timer;
    timer.start();

    const QPointer<QNearFieldTargetPrivate> weakThis = this;

    do {
        if (!weakThis)
            return false;

        if (m_decodedResponses.contains(id))
            return true;
        else
            QCoreApplication::processEvents(QEventLoop::WaitForMoreEvents, 1);
    } while (timer.elapsed() <= msecs);

    reportError(QNearFieldTarget::TimeoutError, id);

    return false;
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 100, as _ZNK23QNearFieldTargetPrivate15requestResponseERKN16QNearFieldTarget9RequestIdE
inline QVariant QNearFieldTargetPrivate::requestResponse(const QNearFieldTarget::RequestId &id) const
{
    return m_decodedResponses.value(id);
}

//  from ../qtconnectivity/src/nfc/qnearfieldtarget_p.cpp, line 123, as _ZN23QNearFieldTargetPrivate11reportErrorEN16QNearFieldTarget5ErrorERKNS0_9RequestIdE
inline void QNearFieldTargetPrivate::reportError(QNearFieldTarget::Error error,
                                          const QNearFieldTarget::RequestId &id)
{
    setResponseForRequest(id, QVariant(), false);
    QMetaObject::invokeMethod(this, [this, error, id]() {
        Q_EMIT this->error(error, id);
    }, Qt::QueuedConnection);
}
//  -----------------------------------------------------------------------

//  Only a class built on QNearFieldTargetPrivate may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQNearFieldTargetPrivate : QNearFieldTargetPrivate {
  using QNearFieldTargetPrivate::setResponseForRequest;
};

//  A QNearFieldTargetPrivate that Python can take functions over in. Every QNearFieldTargetPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QByteArray * (*CuteQNearFieldTargetPrivateCall0)(const void *, int *);
typedef int (*CuteQNearFieldTargetPrivateCall1)(const void *, int *);
typedef int (*CuteQNearFieldTargetPrivateCall2)(const void *, int *);
typedef bool (*CuteQNearFieldTargetPrivateCall3)(const void *, int *);
typedef bool (*CuteQNearFieldTargetPrivateCall4)(const void *, int *);
typedef const QNearFieldTarget::RequestId * (*CuteQNearFieldTargetPrivateCall5)(const void *, int *);
typedef const QNearFieldTarget::RequestId * (*CuteQNearFieldTargetPrivateCall6)(const void *, const QList<QNdefMessage> *, int *);
typedef int (*CuteQNearFieldTargetPrivateCall7)(const void *, int *);
typedef const QNearFieldTarget::RequestId * (*CuteQNearFieldTargetPrivateCall8)(const void *, const QByteArray *, int *);
typedef void (*CuteQNearFieldTargetPrivateCall9)(const void *, const QNearFieldTarget::RequestId *, const QVariant *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNearFieldTargetPrivateCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNearFieldTargetPrivateCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNearFieldTargetPrivateCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNearFieldTargetPrivateCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNearFieldTargetPrivateCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNearFieldTargetPrivateCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNearFieldTargetPrivateCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNearFieldTargetPrivate : public QNearFieldTargetPrivate {
public:
  using QNearFieldTargetPrivate::QNearFieldTargetPrivate;
  void *taken[17] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK23QNearFieldTargetPrivate3uidEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QNearFieldTargetPrivate4typeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QNearFieldTargetPrivate13accessMethodsEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QNearFieldTargetPrivate10disconnectEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QNearFieldTargetPrivate14hasNdefMessageEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QNearFieldTargetPrivate16readNdefMessagesEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QNearFieldTargetPrivate17writeNdefMessagesERK5QListI12QNdefMessageE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QNearFieldTargetPrivate16maxCommandLengthEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QNearFieldTargetPrivate11sendCommandERK10QByteArray")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QNearFieldTargetPrivate21setResponseForRequestERKN16QNearFieldTarget9RequestIdERK8QVariantb")) {
      taken[9] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QByteArray QNearFieldTargetPrivate::uid() const
  QByteArray uid() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall0 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall0>(taken[0]);
      const QByteArray * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNearFieldTargetPrivate::uid();
  }

  //  QNearFieldTarget::Type QNearFieldTargetPrivate::type() const
  QNearFieldTarget::Type type() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall1 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QNearFieldTarget::Type>(cuteGiven);
    }
    return QNearFieldTargetPrivate::type();
  }

  //  QNearFieldTarget::AccessMethods
  //      QNearFieldTargetPrivate::accessMethods() const
  QNearFieldTarget::AccessMethods accessMethods() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall2 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QNearFieldTarget::AccessMethod>::fromInt(cuteGiven);
    }
    return QNearFieldTargetPrivate::accessMethods();
  }

  //  bool QNearFieldTargetPrivate::disconnect()
  bool disconnect() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall3 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNearFieldTargetPrivate::disconnect();
  }

  //  bool QNearFieldTargetPrivate::hasNdefMessage()
  bool hasNdefMessage() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall4 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNearFieldTargetPrivate::hasNdefMessage();
  }

  //  QNearFieldTarget::RequestId
  //      QNearFieldTargetPrivate::readNdefMessages()
  QNearFieldTarget::RequestId readNdefMessages() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall5 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall5>(taken[5]);
      const QNearFieldTarget::RequestId * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNearFieldTargetPrivate::readNdefMessages();
  }

  //  QNearFieldTarget::RequestId
  //      QNearFieldTargetPrivate::writeNdefMessages(const
  //      QList<QNdefMessage> &messages)
  QNearFieldTarget::RequestId writeNdefMessages(
      const QList<QNdefMessage> &messages) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall6 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall6>(taken[6]);
      const QNearFieldTarget::RequestId * cuteGiven = cuteCall(this, &messages, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNearFieldTargetPrivate::writeNdefMessages(messages);
  }

  //  int QNearFieldTargetPrivate::maxCommandLength() const
  int maxCommandLength() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall7 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall7>(taken[7]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNearFieldTargetPrivate::maxCommandLength();
  }

  //  QNearFieldTarget::RequestId
  //      QNearFieldTargetPrivate::sendCommand(const QByteArray &command)
  QNearFieldTarget::RequestId sendCommand(
      const QByteArray &command) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall8 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall8>(taken[8]);
      const QNearFieldTarget::RequestId * cuteGiven = cuteCall(this, &command, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNearFieldTargetPrivate::sendCommand(command);
  }

  //  void QNearFieldTargetPrivate::setResponseForRequest(const
  //      QNearFieldTarget::RequestId &id, const QVariant &response, bool
  //      emitRequestCompleted)
  void setResponseForRequest(
      const QNearFieldTarget::RequestId &id,
      const QVariant &response,
      bool emitRequestCompleted) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall9 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall9>(taken[9]);
      cuteCall(this, &id, &response, emitRequestCompleted, &cuteHandled);
      if (cuteHandled) return;
    }
    QNearFieldTargetPrivate::setResponseForRequest(id, response, emitRequestCompleted);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall10 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall11 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall12 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall13 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall14 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall15 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall15>(taken[15]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateCall16 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QNearFieldTargetPrivate::metaObject();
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
    return QNearFieldTargetPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QNearFieldTargetPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QNearFieldTargetPrivate10metaObjectEv(
    const QNearFieldTargetPrivate *self) {
  return self->metaObject();
}

//  void *QNearFieldTargetPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QNearFieldTargetPrivate11qt_metacastEPKc(
    QNearFieldTargetPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QNearFieldTargetPrivate::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QNearFieldTargetPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QNearFieldTargetPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QNearFieldTargetPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QNearFieldTargetPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QNearFieldTargetPrivate::tr(s, c, n));
}

//  QNearFieldTargetPrivate::QNearFieldTargetPrivate(QObject *parent)
extern "C" Q_DECL_EXPORT
QNearFieldTargetPrivate *ritual_ZN23QNearFieldTargetPrivateC1EP7QObject(
    QObject *parent) {
  return new CuteQNearFieldTargetPrivate(parent);
}

//  QNearFieldTargetPrivate::~QNearFieldTargetPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNearFieldTargetPrivateD1Ev(QNearFieldTargetPrivate *self) {
  delete self;
}

//  QByteArray QNearFieldTargetPrivate::uid() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK23QNearFieldTargetPrivate3uidEv(
    const QNearFieldTargetPrivate *self) {
  return new QByteArray(self->uid());
}

//  QNearFieldTarget::Type QNearFieldTargetPrivate::type() const
extern "C" Q_DECL_EXPORT
QNearFieldTarget::Type ritual_ZNK23QNearFieldTargetPrivate4typeEv(
    const QNearFieldTargetPrivate *self) {
  return self->type();
}

//  QNearFieldTarget::AccessMethods QNearFieldTargetPrivate::accessMethods()
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QNearFieldTargetPrivate13accessMethodsEv(
    const QNearFieldTargetPrivate *self) {
  return static_cast<int>(self->accessMethods().toInt());
}

//  bool QNearFieldTargetPrivate::disconnect()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QNearFieldTargetPrivate10disconnectEv(
    QNearFieldTargetPrivate *self) {
  return self->disconnect();
}

//  bool QNearFieldTargetPrivate::hasNdefMessage()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QNearFieldTargetPrivate14hasNdefMessageEv(
    QNearFieldTargetPrivate *self) {
  return self->hasNdefMessage();
}

//  QNearFieldTarget::RequestId QNearFieldTargetPrivate::readNdefMessages()
extern "C" Q_DECL_EXPORT
QNearFieldTarget::RequestId *ritual_ZN23QNearFieldTargetPrivate16readNdefMessagesEv(
    QNearFieldTargetPrivate *self) {
  return new QNearFieldTarget::RequestId(self->readNdefMessages());
}

//  QNearFieldTarget::RequestId
//      QNearFieldTargetPrivate::writeNdefMessages(const QList<QNdefMessage>
//      &messages)
extern "C" Q_DECL_EXPORT
QNearFieldTarget::RequestId *ritual_ZN23QNearFieldTargetPrivate17writeNdefMessagesERK5QListI12QNdefMessageE(
    QNearFieldTargetPrivate *self,
    const QList<QNdefMessage> *messages) {
  return new QNearFieldTarget::RequestId(self->writeNdefMessages(*messages));
}

//  int QNearFieldTargetPrivate::maxCommandLength() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QNearFieldTargetPrivate16maxCommandLengthEv(
    const QNearFieldTargetPrivate *self) {
  return self->maxCommandLength();
}

//  QNearFieldTarget::RequestId QNearFieldTargetPrivate::sendCommand(const
//      QByteArray &command)
extern "C" Q_DECL_EXPORT
QNearFieldTarget::RequestId *ritual_ZN23QNearFieldTargetPrivate11sendCommandERK10QByteArray(
    QNearFieldTargetPrivate *self,
    const QByteArray *command) {
  return new QNearFieldTarget::RequestId(self->sendCommand(*command));
}

//  bool QNearFieldTargetPrivate::waitForRequestCompleted(const
//      QNearFieldTarget::RequestId &id, int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QNearFieldTargetPrivate23waitForRequestCompletedERKN16QNearFieldTarget9RequestIdEi(
    QNearFieldTargetPrivate *self,
    const QNearFieldTarget::RequestId *id,
    int msecs) {
  return self->waitForRequestCompleted(*id, msecs);
}

//  QVariant QNearFieldTargetPrivate::requestResponse(const
//      QNearFieldTarget::RequestId &id) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK23QNearFieldTargetPrivate15requestResponseERKN16QNearFieldTarget9RequestIdE(
    const QNearFieldTargetPrivate *self,
    const QNearFieldTarget::RequestId *id) {
  return new QVariant(self->requestResponse(*id));
}

//  void QNearFieldTargetPrivate::disconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNearFieldTargetPrivate12disconnectedEv(
    QNearFieldTargetPrivate *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivate")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "disconnected()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "disconnected()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivate::ndefMessageRead(const QNdefMessage
//      &message)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNearFieldTargetPrivate15ndefMessageReadERK12QNdefMessage(
    QNearFieldTargetPrivate *self,
    const QNdefMessage *message) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivate")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "ndefMessageRead(const QNdefMessage &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "ndefMessageRead(const QNdefMessage &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(message)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivate::requestCompleted(const
//      QNearFieldTarget::RequestId &id)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNearFieldTargetPrivate16requestCompletedERKN16QNearFieldTarget9RequestIdE(
    QNearFieldTargetPrivate *self,
    const QNearFieldTarget::RequestId *id) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivate")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "requestCompleted(const QNearFieldTarget::RequestId &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "requestCompleted(const QNearFieldTarget::RequestId &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(id)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivate::error(QNearFieldTarget::Error error, const
//      QNearFieldTarget::RequestId &id)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNearFieldTargetPrivate5errorEN16QNearFieldTarget5ErrorERKNS0_9RequestIdE(
    QNearFieldTargetPrivate *self,
    QNearFieldTarget::Error error,
    const QNearFieldTarget::RequestId *id) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivate")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "error(QNearFieldTarget::Error,const QNearFieldTarget::RequestId &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "error(QNearFieldTarget::Error,const QNearFieldTarget::RequestId &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&error)),
      const_cast<void *>(static_cast<const void *>(id)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivate::setResponseForRequest(const
//      QNearFieldTarget::RequestId &id, const QVariant &response, bool
//      emitRequestCompleted)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNearFieldTargetPrivate21setResponseForRequestERKN16QNearFieldTarget9RequestIdERK8QVariantb(
    QNearFieldTargetPrivate *self,
    const QNearFieldTarget::RequestId *id,
    const QVariant *response,
    bool emitRequestCompleted) {
  self->setResponseForRequest(*id, *response, emitRequestCompleted);
}

//  void QNearFieldTargetPrivate::reportError(QNearFieldTarget::Error error,
//      const QNearFieldTarget::RequestId &id)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNearFieldTargetPrivate11reportErrorEN16QNearFieldTarget5ErrorERKNS0_9RequestIdE(
    QNearFieldTargetPrivate *self,
    QNearFieldTarget::Error error,
    const QNearFieldTarget::RequestId *id) {
  self->reportError(error, *id);
}

//  a Python function taken by a CuteQNearFieldTargetPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNearFieldTargetPrivate(
    QNearFieldTargetPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNearFieldTargetPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QNearFieldTargetPrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNearFieldTargetPrivate() {
  return &QNearFieldTargetPrivate::staticMetaObject;
}

//  QByteArray QNearFieldTargetPrivate::uid() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_own_ZNK23QNearFieldTargetPrivate3uidEv(
    const QNearFieldTargetPrivate *self) {
  return new QByteArray(self->QNearFieldTargetPrivate::uid());
}

//  QNearFieldTarget::Type QNearFieldTargetPrivate::type() const
extern "C" Q_DECL_EXPORT
QNearFieldTarget::Type ritual_own_ZNK23QNearFieldTargetPrivate4typeEv(
    const QNearFieldTargetPrivate *self) {
  return self->QNearFieldTargetPrivate::type();
}

//  QNearFieldTarget::AccessMethods QNearFieldTargetPrivate::accessMethods()
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QNearFieldTargetPrivate13accessMethodsEv(
    const QNearFieldTargetPrivate *self) {
  return static_cast<int>(
      self->QNearFieldTargetPrivate::accessMethods().toInt());
}

//  bool QNearFieldTargetPrivate::disconnect()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN23QNearFieldTargetPrivate10disconnectEv(
    QNearFieldTargetPrivate *self) {
  return self->QNearFieldTargetPrivate::disconnect();
}

//  bool QNearFieldTargetPrivate::hasNdefMessage()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN23QNearFieldTargetPrivate14hasNdefMessageEv(
    QNearFieldTargetPrivate *self) {
  return self->QNearFieldTargetPrivate::hasNdefMessage();
}

//  QNearFieldTarget::RequestId QNearFieldTargetPrivate::readNdefMessages()
extern "C" Q_DECL_EXPORT
QNearFieldTarget::RequestId *ritual_own_ZN23QNearFieldTargetPrivate16readNdefMessagesEv(
    QNearFieldTargetPrivate *self) {
  return new QNearFieldTarget::RequestId(
      self->QNearFieldTargetPrivate::readNdefMessages());
}

//  int QNearFieldTargetPrivate::maxCommandLength() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QNearFieldTargetPrivate16maxCommandLengthEv(
    const QNearFieldTargetPrivate *self) {
  return self->QNearFieldTargetPrivate::maxCommandLength();
}

//  QNearFieldTarget::RequestId QNearFieldTargetPrivate::sendCommand(const
//      QByteArray &command)
extern "C" Q_DECL_EXPORT
QNearFieldTarget::RequestId *ritual_own_ZN23QNearFieldTargetPrivate11sendCommandERK10QByteArray(
    QNearFieldTargetPrivate *self,
    const QByteArray *command) {
  return new QNearFieldTarget::RequestId(
      self->QNearFieldTargetPrivate::sendCommand(
          *command));
}

//  void QNearFieldTargetPrivate::setResponseForRequest(const
//      QNearFieldTarget::RequestId &id, const QVariant &response, bool
//      emitRequestCompleted)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QNearFieldTargetPrivate21setResponseForRequestERKN16QNearFieldTarget9RequestIdERK8QVariantb(
    QNearFieldTargetPrivate *self,
    const QNearFieldTarget::RequestId *id,
    const QVariant *response,
    bool emitRequestCompleted) {
  static_cast<OwnQNearFieldTargetPrivate *>(self)->OwnQNearFieldTargetPrivate::setResponseForRequest(
      *id,
      *response,
      emitRequestCompleted);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QNearFieldTarget * QNearFieldTargetPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QNearFieldTarget *ritual_get_23QNearFieldTargetPrivate5q_ptr(
    QNearFieldTargetPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QNearFieldTarget * QNearFieldTargetPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_23QNearFieldTargetPrivate5q_ptr(
    QNearFieldTargetPrivate *self,
    QNearFieldTarget *value) {
  self->q_ptr = value;
}
