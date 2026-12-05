//  Written by hand on 2026-11-25 from
//  QtNfc/6.12.0/QtNfc/private/qnearfieldtarget_pcsc_p.h, Qt 6.12.0,
//  from Qt's source. Kept as it is when the generator runs again.
//  Qt's library offers nothing of this class by name: only its
//  virtual functions are called, through the object ('metaObject'
//  included). Qt builds it only with the feature 'pcsclite'.
//  Not written: the constructor and 'tr', the slots and signals, which
//  are not virtual, and 'writeNdefMessages', which takes a 'QList'.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtNfc/qtnfcglobal.h>
#include <QtNfc/qtnfc-config.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(pcsclite)
#include <QtNfc/6.12.0/QtNfc/private/qnearfieldtarget_pcsc_p.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>

//  const QMetaObject *QNearFieldTargetPrivateImpl::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QNearFieldTargetPrivateImpl10metaObjectEv(
    const QNearFieldTargetPrivateImpl *self) {
  return self->metaObject();
}

//  QNearFieldTargetPrivateImpl::~QNearFieldTargetPrivateImpl()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QNearFieldTargetPrivateImplD1Ev(
    QNearFieldTargetPrivateImpl *self) {
  delete self;
}

//  QByteArray QNearFieldTargetPrivateImpl::uid() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK27QNearFieldTargetPrivateImpl3uidEv(
    const QNearFieldTargetPrivateImpl *self) {
  return new QByteArray(self->uid());
}

//  QNearFieldTarget::Type QNearFieldTargetPrivateImpl::type() const
extern "C" Q_DECL_EXPORT
QNearFieldTarget::Type ritual_ZNK27QNearFieldTargetPrivateImpl4typeEv(
    const QNearFieldTargetPrivateImpl *self) {
  return self->type();
}

//  QNearFieldTarget::AccessMethods
//      QNearFieldTargetPrivateImpl::accessMethods() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK27QNearFieldTargetPrivateImpl13accessMethodsEv(
    const QNearFieldTargetPrivateImpl *self) {
  return static_cast<int>(self->accessMethods().toInt());
}

//  bool QNearFieldTargetPrivateImpl::disconnect()
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QNearFieldTargetPrivateImpl10disconnectEv(
    QNearFieldTargetPrivateImpl *self) {
  return self->disconnect();
}

//  int QNearFieldTargetPrivateImpl::maxCommandLength() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK27QNearFieldTargetPrivateImpl16maxCommandLengthEv(
    const QNearFieldTargetPrivateImpl *self) {
  return self->maxCommandLength();
}

//  QNearFieldTarget::RequestId
//      QNearFieldTargetPrivateImpl::sendCommand(const QByteArray &command)
extern "C" Q_DECL_EXPORT
QNearFieldTarget::RequestId *ritual_ZN27QNearFieldTargetPrivateImpl11sendCommandERK10QByteArray(
    QNearFieldTargetPrivateImpl *self,
    const QByteArray *command) {
  return new QNearFieldTarget::RequestId(self->sendCommand(*command));
}

//  QNearFieldTarget::RequestId
//      QNearFieldTargetPrivateImpl::readNdefMessages()
extern "C" Q_DECL_EXPORT
QNearFieldTarget::RequestId *ritual_ZN27QNearFieldTargetPrivateImpl16readNdefMessagesEv(
    QNearFieldTargetPrivateImpl *self) {
  return new QNearFieldTarget::RequestId(self->readNdefMessages());
}

#endif  // QT_CONFIG(pcsclite)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

//  Edited by hand on 2026-11-30: the list of switches the line below
//  asks, which no header pulled in before it names.
#include <QtNfc/qtnfc-config.h>
#if QT_CONFIG(pcsclite)
#include <QtNfc/qnearfieldtarget.h>
#include <QtCore/qvariant.h>
#include <QtNfc/qndefmessage.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QNearFieldTargetPrivateImpl that Python can take functions over in. Every QNearFieldTargetPrivateImpl
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QByteArray * (*CuteQNearFieldTargetPrivateImplCall0)(const void *, int *);
typedef int (*CuteQNearFieldTargetPrivateImplCall1)(const void *, int *);
typedef int (*CuteQNearFieldTargetPrivateImplCall2)(const void *, int *);
typedef bool (*CuteQNearFieldTargetPrivateImplCall3)(const void *, int *);
typedef int (*CuteQNearFieldTargetPrivateImplCall4)(const void *, int *);
typedef const QNearFieldTarget::RequestId * (*CuteQNearFieldTargetPrivateImplCall5)(const void *, const QByteArray *, int *);
typedef const QNearFieldTarget::RequestId * (*CuteQNearFieldTargetPrivateImplCall6)(const void *, int *);
typedef const QNearFieldTarget::RequestId * (*CuteQNearFieldTargetPrivateImplCall7)(const void *, const QList<QNdefMessage> *, int *);
typedef bool (*CuteQNearFieldTargetPrivateImplCall8)(const void *, int *);
typedef void (*CuteQNearFieldTargetPrivateImplCall9)(const void *, const QNearFieldTarget::RequestId *, const QVariant *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNearFieldTargetPrivateImplCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNearFieldTargetPrivateImplCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNearFieldTargetPrivateImplCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNearFieldTargetPrivateImplCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNearFieldTargetPrivateImplCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNearFieldTargetPrivateImplCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNearFieldTargetPrivateImplCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNearFieldTargetPrivateImpl : public QNearFieldTargetPrivateImpl {
public:
  using QNearFieldTargetPrivateImpl::QNearFieldTargetPrivateImpl;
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
    if (!std::strcmp(key, "_ZNK23QNearFieldTargetPrivate16maxCommandLengthEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QNearFieldTargetPrivate11sendCommandERK10QByteArray")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QNearFieldTargetPrivate16readNdefMessagesEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QNearFieldTargetPrivate17writeNdefMessagesERK5QListI12QNdefMessageE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QNearFieldTargetPrivate14hasNdefMessageEv")) {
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

  //  QByteArray QNearFieldTargetPrivateImpl::uid() const
  QByteArray uid() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateImplCall0 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall0>(taken[0]);
      const QByteArray * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNearFieldTargetPrivateImpl::uid();
  }

  //  QNearFieldTarget::Type QNearFieldTargetPrivateImpl::type() const
  QNearFieldTarget::Type type() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateImplCall1 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QNearFieldTarget::Type>(cuteGiven);
    }
    return QNearFieldTargetPrivateImpl::type();
  }

  //  QNearFieldTarget::AccessMethods
  //      QNearFieldTargetPrivateImpl::accessMethods() const
  QNearFieldTarget::AccessMethods accessMethods() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateImplCall2 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QNearFieldTarget::AccessMethod>::fromInt(cuteGiven);
    }
    return QNearFieldTargetPrivateImpl::accessMethods();
  }

  //  bool QNearFieldTargetPrivateImpl::disconnect()
  bool disconnect() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateImplCall3 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNearFieldTargetPrivateImpl::disconnect();
  }

  //  int QNearFieldTargetPrivateImpl::maxCommandLength() const
  int maxCommandLength() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateImplCall4 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNearFieldTargetPrivateImpl::maxCommandLength();
  }

  //  QNearFieldTarget::RequestId
  //      QNearFieldTargetPrivateImpl::sendCommand(const QByteArray
  //      &command)
  QNearFieldTarget::RequestId sendCommand(
      const QByteArray &command) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateImplCall5 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall5>(taken[5]);
      const QNearFieldTarget::RequestId * cuteGiven = cuteCall(this, &command, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNearFieldTargetPrivateImpl::sendCommand(command);
  }

  //  QNearFieldTarget::RequestId
  //      QNearFieldTargetPrivateImpl::readNdefMessages()
  QNearFieldTarget::RequestId readNdefMessages() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateImplCall6 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall6>(taken[6]);
      const QNearFieldTarget::RequestId * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNearFieldTargetPrivateImpl::readNdefMessages();
  }

  //  QNearFieldTarget::RequestId
  //      QNearFieldTargetPrivateImpl::writeNdefMessages(const
  //      QList<QNdefMessage> &messages)
  QNearFieldTarget::RequestId writeNdefMessages(
      const QList<QNdefMessage> &messages) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateImplCall7 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall7>(taken[7]);
      const QNearFieldTarget::RequestId * cuteGiven = cuteCall(this, &messages, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNearFieldTargetPrivateImpl::writeNdefMessages(messages);
  }

  //  bool QNearFieldTargetPrivate::hasNdefMessage()
  bool hasNdefMessage() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQNearFieldTargetPrivateImplCall8 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNearFieldTargetPrivate::hasNdefMessage();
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
      CuteQNearFieldTargetPrivateImplCall9 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall9>(taken[9]);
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
      CuteQNearFieldTargetPrivateImplCall10 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall10>(taken[10]);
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
      CuteQNearFieldTargetPrivateImplCall11 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall11>(taken[11]);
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
      CuteQNearFieldTargetPrivateImplCall12 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall12>(taken[12]);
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
      CuteQNearFieldTargetPrivateImplCall13 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall13>(taken[13]);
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
      CuteQNearFieldTargetPrivateImplCall14 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall14>(taken[14]);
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
      CuteQNearFieldTargetPrivateImplCall15 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall15>(taken[15]);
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
      CuteQNearFieldTargetPrivateImplCall16 cuteCall = reinterpret_cast<CuteQNearFieldTargetPrivateImplCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QNearFieldTargetPrivateImpl::metaObject();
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
    return QNearFieldTargetPrivateImpl::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QNearFieldTarget::RequestId
//      QNearFieldTargetPrivateImpl::writeNdefMessages(const
//      QList<QNdefMessage> &messages)
extern "C" Q_DECL_EXPORT
QNearFieldTarget::RequestId *ritual_ZN27QNearFieldTargetPrivateImpl17writeNdefMessagesERK5QListI12QNdefMessageE(
    QNearFieldTargetPrivateImpl *self,
    const QList<QNdefMessage> *messages) {
  return new QNearFieldTarget::RequestId(self->writeNdefMessages(*messages));
}

//  void QNearFieldTargetPrivateImpl::onDisconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QNearFieldTargetPrivateImpl14onDisconnectedEv(
    QNearFieldTargetPrivateImpl *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivateImpl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "onDisconnected()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "onDisconnected()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivateImpl::onInvalidated()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QNearFieldTargetPrivateImpl13onInvalidatedEv(
    QNearFieldTargetPrivateImpl *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivateImpl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "onInvalidated()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "onInvalidated()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivateImpl::onRequestCompleted(const
//      QNearFieldTarget::RequestId &request, QNearFieldTarget::Error reason,
//      const QVariant &result)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QNearFieldTargetPrivateImpl18onRequestCompletedERKN16QNearFieldTarget9RequestIdENS0_5ErrorERK8QVariant(
    QNearFieldTargetPrivateImpl *self,
    const QNearFieldTarget::RequestId *request,
    QNearFieldTarget::Error reason,
    const QVariant *result) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivateImpl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "onRequestCompleted(const QNearFieldTarget::RequestId &,QNearFieldTarget::Error,const QVariant &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "onRequestCompleted(const QNearFieldTarget::RequestId &,QNearFieldTarget::Error,const QVariant &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(request)),
      const_cast<void *>(static_cast<const void *>(&reason)),
      const_cast<void *>(static_cast<const void *>(result)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivateImpl::onNdefMessageRead(const QNdefMessage
//      &message)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QNearFieldTargetPrivateImpl17onNdefMessageReadERK12QNdefMessage(
    QNearFieldTargetPrivateImpl *self,
    const QNdefMessage *message) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivateImpl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "onNdefMessageRead(const QNdefMessage &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "onNdefMessageRead(const QNdefMessage &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(message)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivateImpl::disconnectRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QNearFieldTargetPrivateImpl17disconnectRequestEv(
    QNearFieldTargetPrivateImpl *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivateImpl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "disconnectRequest()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "disconnectRequest()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivateImpl::sendCommandRequest(const
//      QNearFieldTarget::RequestId &request, const QByteArray &command)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QNearFieldTargetPrivateImpl18sendCommandRequestERKN16QNearFieldTarget9RequestIdERK10QByteArray(
    QNearFieldTargetPrivateImpl *self,
    const QNearFieldTarget::RequestId *request,
    const QByteArray *command) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivateImpl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "sendCommandRequest(const QNearFieldTarget::RequestId &,const QByteArray &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "sendCommandRequest(const QNearFieldTarget::RequestId &,const QByteArray &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(request)),
      const_cast<void *>(static_cast<const void *>(command)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivateImpl::readNdefMessagesRequest(const
//      QNearFieldTarget::RequestId &request)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QNearFieldTargetPrivateImpl23readNdefMessagesRequestERKN16QNearFieldTarget9RequestIdE(
    QNearFieldTargetPrivateImpl *self,
    const QNearFieldTarget::RequestId *request) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivateImpl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "readNdefMessagesRequest(const QNearFieldTarget::RequestId &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "readNdefMessagesRequest(const QNearFieldTarget::RequestId &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(request)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivateImpl::writeNdefMessagesRequest(const
//      QNearFieldTarget::RequestId &request, const QList<QNdefMessage>
//      &messages)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QNearFieldTargetPrivateImpl24writeNdefMessagesRequestERKN16QNearFieldTarget9RequestIdERK5QListI12QNdefMessageE(
    QNearFieldTargetPrivateImpl *self,
    const QNearFieldTarget::RequestId *request,
    const QList<QNdefMessage> *messages) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivateImpl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "writeNdefMessagesRequest(const QNearFieldTarget::RequestId &,const QList<QNdefMessage> &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "writeNdefMessagesRequest(const QNearFieldTarget::RequestId &,const QList<QNdefMessage> &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(request)),
      const_cast<void *>(static_cast<const void *>(messages)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QNearFieldTargetPrivateImpl::targetLost(QNearFieldTargetPrivate
//      *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QNearFieldTargetPrivateImpl10targetLostEP23QNearFieldTargetPrivate(
    QNearFieldTargetPrivateImpl *self,
    QNearFieldTargetPrivate *target) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QNearFieldTargetPrivateImpl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "targetLost(QNearFieldTargetPrivate *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "targetLost(QNearFieldTargetPrivate *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&target)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  reads the data member const QByteArray QNearFieldTargetPrivateImpl::m_uid
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_27QNearFieldTargetPrivateImpl5m_uid(
    QNearFieldTargetPrivateImpl *self) {
  return new QByteArray(self->m_uid);
}

//  reads the data member QNearFieldTarget::AccessMethods
//      QNearFieldTargetPrivateImpl::m_accessMethods
extern "C" Q_DECL_EXPORT
int ritual_get_27QNearFieldTargetPrivateImpl15m_accessMethods(
    QNearFieldTargetPrivateImpl *self) {
  return static_cast<int>(self->m_accessMethods.toInt());
}

//  writes the data member QNearFieldTarget::AccessMethods
//      QNearFieldTargetPrivateImpl::m_accessMethods
extern "C" Q_DECL_EXPORT
void ritual_set_27QNearFieldTargetPrivateImpl15m_accessMethods(
    QNearFieldTargetPrivateImpl *self,
    int value) {
  self->m_accessMethods = QFlags<QNearFieldTarget::AccessMethod>::fromInt(value);
}

//  reads the data member int QNearFieldTargetPrivateImpl::m_maxInputLength
extern "C" Q_DECL_EXPORT
int ritual_get_27QNearFieldTargetPrivateImpl16m_maxInputLength(
    QNearFieldTargetPrivateImpl *self) {
  return self->m_maxInputLength;
}

//  writes the data member int QNearFieldTargetPrivateImpl::m_maxInputLength
extern "C" Q_DECL_EXPORT
void ritual_set_27QNearFieldTargetPrivateImpl16m_maxInputLength(
    QNearFieldTargetPrivateImpl *self,
    int value) {
  self->m_maxInputLength = value;
}

//  reads the data member bool QNearFieldTargetPrivateImpl::m_connected
extern "C" Q_DECL_EXPORT
bool ritual_get_27QNearFieldTargetPrivateImpl11m_connected(
    QNearFieldTargetPrivateImpl *self) {
  return self->m_connected;
}

//  writes the data member bool QNearFieldTargetPrivateImpl::m_connected
extern "C" Q_DECL_EXPORT
void ritual_set_27QNearFieldTargetPrivateImpl11m_connected(
    QNearFieldTargetPrivateImpl *self,
    bool value) {
  self->m_connected = value;
}

//  reads the data member bool QNearFieldTargetPrivateImpl::m_isValid
extern "C" Q_DECL_EXPORT
bool ritual_get_27QNearFieldTargetPrivateImpl9m_isValid(
    QNearFieldTargetPrivateImpl *self) {
  return self->m_isValid;
}

//  writes the data member bool QNearFieldTargetPrivateImpl::m_isValid
extern "C" Q_DECL_EXPORT
void ritual_set_27QNearFieldTargetPrivateImpl9m_isValid(
    QNearFieldTargetPrivateImpl *self,
    bool value) {
  self->m_isValid = value;
}

//  a Python function taken by a CuteQNearFieldTargetPrivateImpl, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNearFieldTargetPrivateImpl(
    QNearFieldTargetPrivateImpl *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNearFieldTargetPrivateImpl *>(self)->take(key, call);
}

//  the method list moc wrote for QNearFieldTargetPrivateImpl, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNearFieldTargetPrivateImpl() {
  return &QNearFieldTargetPrivateImpl::staticMetaObject;
}

#endif  // QT_CONFIG(pcsclite)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(pcsclite)

//  void *QNearFieldTargetPrivateImpl::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QNearFieldTargetPrivateImpl11qt_metacastEPKc(
    QNearFieldTargetPrivateImpl *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QNearFieldTargetPrivateImpl::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QNearFieldTargetPrivateImpl11qt_metacallEN11QMetaObject4CallEiPPv(
    QNearFieldTargetPrivateImpl *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

#endif  // QT_CONFIG(pcsclite)
