//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qremoteobjectpendingcall.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtRemoteObjects/qremoteobjectpendingcall.h>
#include <QtCore/qvariant.h>

//  QRemoteObjectPendingCall::QRemoteObjectPendingCall()
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCall *ritual_ZN24QRemoteObjectPendingCallC1Ev() {
  return new QRemoteObjectPendingCall();
}

//  QRemoteObjectPendingCall::QRemoteObjectPendingCall(const
//      QRemoteObjectPendingCall &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCall *ritual_ZN24QRemoteObjectPendingCallC1ERKS_(
    const QRemoteObjectPendingCall *other) {
  return new QRemoteObjectPendingCall(*other);
}

//  QRemoteObjectPendingCall::~QRemoteObjectPendingCall()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QRemoteObjectPendingCallD1Ev(
    QRemoteObjectPendingCall *self) {
  delete self;
}

//  QRemoteObjectPendingCall &QRemoteObjectPendingCall::operator=(const
//      QRemoteObjectPendingCall &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCall *ritual_ZN24QRemoteObjectPendingCallaSERKS_(
    QRemoteObjectPendingCall *self,
    const QRemoteObjectPendingCall *other) {
  return &(self->operator=(*other));
}

//  QVariant QRemoteObjectPendingCall::returnValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK24QRemoteObjectPendingCall11returnValueEv(
    const QRemoteObjectPendingCall *self) {
  return new QVariant(self->returnValue());
}

//  QRemoteObjectPendingCall::Error QRemoteObjectPendingCall::error() const
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCall::Error ritual_ZNK24QRemoteObjectPendingCall5errorEv(
    const QRemoteObjectPendingCall *self) {
  return self->error();
}

//  bool QRemoteObjectPendingCall::isFinished() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QRemoteObjectPendingCall10isFinishedEv(
    const QRemoteObjectPendingCall *self) {
  return self->isFinished();
}

//  bool QRemoteObjectPendingCall::waitForFinished(int timeout)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QRemoteObjectPendingCall15waitForFinishedEi(
    QRemoteObjectPendingCall *self,
    int timeout) {
  return self->waitForFinished(timeout);
}

//  QRemoteObjectPendingCall
//      QRemoteObjectPendingCall::fromCompletedCall(const QVariant
//      &returnValue)
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCall *ritual_ZN24QRemoteObjectPendingCall17fromCompletedCallERK8QVariant(
    const QVariant *returnValue) {
  return new QRemoteObjectPendingCall(
      QRemoteObjectPendingCall::fromCompletedCall(
          *returnValue));
}

//  QRemoteObjectPendingCall::QRemoteObjectPendingCall(QRemoteObjectPendingCa
//      llData *dd)
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCall *ritual_ZN24QRemoteObjectPendingCallC1EP28QRemoteObjectPendingCallData(
    QRemoteObjectPendingCallData *dd) {
  return new QRemoteObjectPendingCall(dd);
}

//  Added by hand on 2026-11-30: the rituals of QHash<int,
//  QRemoteObjectPendingCall>, which the cute class calls; written as the
//  generator writes those of other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, QRemoteObjectPendingCall>: QHash<int, QRemoteObjectPendingCall>()
extern "C" Q_DECL_EXPORT
QHash<int, QRemoteObjectPendingCall> *ritual_map_make_QHash_int_QRemoteObjectPendingCall() {
  return new QHash<int, QRemoteObjectPendingCall>();
}

//  QHash<int, QRemoteObjectPendingCall>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QRemoteObjectPendingCall(
    QHash<int, QRemoteObjectPendingCall> *self,
    int key,
    const QRemoteObjectPendingCall *value) {
  self->insert(key, *value);
}

//  QHash<int, QRemoteObjectPendingCall>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QRemoteObjectPendingCall(
    const QHash<int, QRemoteObjectPendingCall> *self) {
  return self->size();
}

//  QHash<int, QRemoteObjectPendingCall>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QRemoteObjectPendingCall(
    const QHash<int, QRemoteObjectPendingCall> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QRemoteObjectPendingCall>: the value at a place
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCall *ritual_map_value_QHash_int_QRemoteObjectPendingCall(
    const QHash<int, QRemoteObjectPendingCall> *self,
    long long index) {
  return new QRemoteObjectPendingCall(*std::next(self->constBegin(), index));
}

//  QHash<int, QRemoteObjectPendingCall>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QRemoteObjectPendingCall(
    const QHash<int, QRemoteObjectPendingCall> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QRemoteObjectPendingCall>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCall *ritual_map_get_QHash_int_QRemoteObjectPendingCall(
    const QHash<int, QRemoteObjectPendingCall> *self,
    int key) {
  return new QRemoteObjectPendingCall(self->value(key));
}

//  QHash<int, QRemoteObjectPendingCall>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QRemoteObjectPendingCall(QHash<int, QRemoteObjectPendingCall> *self) {
  delete self;
}
