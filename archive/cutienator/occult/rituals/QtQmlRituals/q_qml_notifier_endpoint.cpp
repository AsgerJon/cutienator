//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlnotifierendpoint_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlnotifierendpoint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlNotifierEndpoint::QQmlNotifierEndpoint(Callback callback)
extern "C" Q_DECL_EXPORT
QQmlNotifierEndpoint *ritual_ZN20QQmlNotifierEndpointC1ENS_8CallbackE(
    QQmlNotifierEndpoint::Callback callback) {
  return new QQmlNotifierEndpoint(callback);
}

//  QQmlNotifierEndpoint::~QQmlNotifierEndpoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlNotifierEndpointD1Ev(QQmlNotifierEndpoint *self) {
  delete self;
}

//  bool QQmlNotifierEndpoint::isConnected() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQmlNotifierEndpoint11isConnectedEv(
    const QQmlNotifierEndpoint *self) {
  return self->isConnected();
}

//  bool QQmlNotifierEndpoint::isConnected(QObject *source, int sourceSignal)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQmlNotifierEndpoint11isConnectedEP7QObjecti(
    const QQmlNotifierEndpoint *self,
    QObject *source,
    int sourceSignal) {
  return self->isConnected(source, sourceSignal);
}

//  bool QQmlNotifierEndpoint::isConnected(QQmlNotifier *a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQmlNotifierEndpoint11isConnectedEP12QQmlNotifier(
    const QQmlNotifierEndpoint *self,
    QQmlNotifier *a0) {
  return self->isConnected(a0);
}

//  void QQmlNotifierEndpoint::disconnect()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlNotifierEndpoint10disconnectEv(
    QQmlNotifierEndpoint *self) {
  self->disconnect();
}

//  bool QQmlNotifierEndpoint::isNotifying() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQmlNotifierEndpoint11isNotifyingEv(
    const QQmlNotifierEndpoint *self) {
  return self->isNotifying();
}

//  void QQmlNotifierEndpoint::startNotifying(qintptr *originalSenderPtr)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlNotifierEndpoint14startNotifyingEPx(
    QQmlNotifierEndpoint *self,
    qintptr *originalSenderPtr) {
  self->startNotifying(originalSenderPtr);
}

//  void QQmlNotifierEndpoint::stopNotifying(qintptr *originalSenderPtr)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlNotifierEndpoint13stopNotifyingEPx(
    QQmlNotifierEndpoint *self,
    qintptr *originalSenderPtr) {
  self->stopNotifying(originalSenderPtr);
}

//  void QQmlNotifierEndpoint::cancelNotify()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlNotifierEndpoint12cancelNotifyEv(
    QQmlNotifierEndpoint *self) {
  self->cancelNotify();
}

//  int QQmlNotifierEndpoint::signalIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QQmlNotifierEndpoint11signalIndexEv(
    const QQmlNotifierEndpoint *self) {
  return self->signalIndex();
}

//  Callback QQmlNotifierEndpoint::callbackType() const
extern "C" Q_DECL_EXPORT
QQmlNotifierEndpoint::Callback ritual_ZNK20QQmlNotifierEndpoint12callbackTypeEv(
    const QQmlNotifierEndpoint *self) {
  return self->callbackType();
}

//  QQmlNotifierEndpoint *QQmlNotifierEndpoint::nextEndpoint() const
extern "C" Q_DECL_EXPORT
QQmlNotifierEndpoint *ritual_ZNK20QQmlNotifierEndpoint12nextEndpointEv(
    const QQmlNotifierEndpoint *self) {
  return self->nextEndpoint();
}

//  qintptr QQmlNotifierEndpoint::sender() const
extern "C" Q_DECL_EXPORT
qintptr ritual_ZNK20QQmlNotifierEndpoint6senderEv(
    const QQmlNotifierEndpoint *self) {
  return self->sender();
}

//  void QQmlNotifierEndpoint::setSender(qintptr sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlNotifierEndpoint9setSenderEx(
    QQmlNotifierEndpoint *self,
    qintptr sender) {
  self->setSender(sender);
}

//  QObject *QQmlNotifierEndpoint::senderAsObject() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK20QQmlNotifierEndpoint14senderAsObjectEv(
    const QQmlNotifierEndpoint *self) {
  return self->senderAsObject();
}

//  QQmlNotifier *QQmlNotifierEndpoint::senderAsNotifier() const
extern "C" Q_DECL_EXPORT
QQmlNotifier *ritual_ZNK20QQmlNotifierEndpoint16senderAsNotifierEv(
    const QQmlNotifierEndpoint *self) {
  return self->senderAsNotifier();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlNotifierEndpoint::QQmlNotifierEndpoint(const QQmlNotifierEndpoint
//      &other)
extern "C" Q_DECL_EXPORT
QQmlNotifierEndpoint *ritual_ZN20QQmlNotifierEndpointC1ERKS_(
    const QQmlNotifierEndpoint *other) {
  return new QQmlNotifierEndpoint(*other);
}

//  reads the data member QQmlNotifierEndpoint * QQmlNotifierEndpoint::next
extern "C" Q_DECL_EXPORT
QQmlNotifierEndpoint *ritual_get_20QQmlNotifierEndpoint4next(
    QQmlNotifierEndpoint *self) {
  return self->next;
}

//  writes the data member QQmlNotifierEndpoint * QQmlNotifierEndpoint::next
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlNotifierEndpoint4next(
    QQmlNotifierEndpoint *self,
    QQmlNotifierEndpoint *value) {
  self->next = value;
}

//  reads the data member QQmlNotifierEndpoint ** QQmlNotifierEndpoint::prev
extern "C" Q_DECL_EXPORT
QQmlNotifierEndpoint **ritual_get_20QQmlNotifierEndpoint4prev(
    QQmlNotifierEndpoint *self) {
  return self->prev;
}

//  writes the data member QQmlNotifierEndpoint ** QQmlNotifierEndpoint::prev
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlNotifierEndpoint4prev(
    QQmlNotifierEndpoint *self,
    QQmlNotifierEndpoint **value) {
  self->prev = value;
}

//  reads the data member qintptr QQmlNotifierEndpoint::senderPtr
extern "C" Q_DECL_EXPORT
qintptr ritual_get_20QQmlNotifierEndpoint9senderPtr(
    QQmlNotifierEndpoint *self) {
  return self->senderPtr;
}

//  writes the data member qintptr QQmlNotifierEndpoint::senderPtr
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlNotifierEndpoint9senderPtr(
    QQmlNotifierEndpoint *self,
    qintptr value) {
  self->senderPtr = value;
}

//  reads the data member Callback QQmlNotifierEndpoint::callback
extern "C" Q_DECL_EXPORT
QQmlNotifierEndpoint::Callback ritual_get_20QQmlNotifierEndpoint8callback(
    QQmlNotifierEndpoint *self) {
  return self->callback;
}

//  writes the data member Callback QQmlNotifierEndpoint::callback
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlNotifierEndpoint8callback(
    QQmlNotifierEndpoint *self,
    QQmlNotifierEndpoint::Callback value) {
  self->callback = value;
}

//  reads the data member int QQmlNotifierEndpoint::needsConnectNotify
extern "C" Q_DECL_EXPORT
int ritual_get_20QQmlNotifierEndpoint18needsConnectNotify(
    QQmlNotifierEndpoint *self) {
  return self->needsConnectNotify;
}

//  writes the data member int QQmlNotifierEndpoint::needsConnectNotify
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlNotifierEndpoint18needsConnectNotify(
    QQmlNotifierEndpoint *self,
    int value) {
  self->needsConnectNotify = value;
}

//  reads the data member int QQmlNotifierEndpoint::sourceSignal
extern "C" Q_DECL_EXPORT
int ritual_get_20QQmlNotifierEndpoint12sourceSignal(
    QQmlNotifierEndpoint *self) {
  return self->sourceSignal;
}

//  writes the data member int QQmlNotifierEndpoint::sourceSignal
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlNotifierEndpoint12sourceSignal(
    QQmlNotifierEndpoint *self,
    int value) {
  self->sourceSignal = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlNotifierEndpoint, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlNotifierEndpoint() {
  return new QMetaType(QMetaType::fromType<QQmlNotifierEndpoint>());
}
