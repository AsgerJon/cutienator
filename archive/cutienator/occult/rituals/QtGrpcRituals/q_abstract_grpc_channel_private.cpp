//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/6.12.0/QtGrpc/private/qabstractgrpcchannel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtGrpc/QtGrpc>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGrpc/private/qabstractgrpcchannel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGrpc/qgrpcchanneloptions.h>

//  QAbstractGrpcChannelPrivate::QAbstractGrpcChannelPrivate(const
//      QGrpcChannelOptions &options, QAbstractGrpcChannel *parent)
extern "C" Q_DECL_EXPORT
QAbstractGrpcChannelPrivate *ritual_ZN27QAbstractGrpcChannelPrivateC1ERK19QGrpcChannelOptionsP20QAbstractGrpcChannel(
    const QGrpcChannelOptions *options,
    QAbstractGrpcChannel *parent) {
  return new QAbstractGrpcChannelPrivate(*options, parent);
}

//  const QAbstractGrpcChannelPrivate *QAbstractGrpcChannelPrivate::get(const
//      QAbstractGrpcChannel *ch)
extern "C" Q_DECL_EXPORT
const QAbstractGrpcChannelPrivate *ritual_ZN27QAbstractGrpcChannelPrivate3getEPK20QAbstractGrpcChannel(
    const QAbstractGrpcChannel *ch) {
  return QAbstractGrpcChannelPrivate::get(ch);
}

//  QAbstractGrpcChannelPrivate
//      *QAbstractGrpcChannelPrivate::get(QAbstractGrpcChannel *ch)
extern "C" Q_DECL_EXPORT
QAbstractGrpcChannelPrivate *ritual_ZN27QAbstractGrpcChannelPrivate3getEP20QAbstractGrpcChannel(
    QAbstractGrpcChannel *ch) {
  return QAbstractGrpcChannelPrivate::get(ch);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const Qt::HANDLE
//      QAbstractGrpcChannelPrivate::threadId
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_get_27QAbstractGrpcChannelPrivate8threadId(
    QAbstractGrpcChannelPrivate *self) {
  return self->threadId;
}

//  reads the data member QGrpcChannelOptions
//      QAbstractGrpcChannelPrivate::channelOptions
extern "C" Q_DECL_EXPORT
QGrpcChannelOptions *ritual_get_27QAbstractGrpcChannelPrivate14channelOptions(
    QAbstractGrpcChannelPrivate *self) {
  return &self->channelOptions;
}

//  writes the data member QGrpcChannelOptions
//      QAbstractGrpcChannelPrivate::channelOptions
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractGrpcChannelPrivate14channelOptions(
    QAbstractGrpcChannelPrivate *self,
    const QGrpcChannelOptions *value) {
  self->channelOptions = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractGrpcChannelPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractGrpcChannelPrivate() {
  return new QMetaType(QMetaType::fromType<QAbstractGrpcChannelPrivate>());
}
