//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebChannel/6.12.0/QtWebChannel/private/qwebchannel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtWebChannel/qwebchannel.h>
#include <QtWebChannel/QtWebChannel>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebChannel/6.12.0/QtWebChannel/private/qwebchannel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWebChannel *QWebChannelPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWebChannel *ritual_ZN18QWebChannelPrivate6q_funcEv(
    QWebChannelPrivate *self) {
  return self->q_func();
}

//  const QWebChannel *QWebChannelPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWebChannel *ritual_ZNK18QWebChannelPrivate6q_funcEv(
    const QWebChannelPrivate *self) {
  return self->q_func();
}

//  void QWebChannelPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWebChannelPrivate4initEv(QWebChannelPrivate *self) {
  self->init();
}

//  void QWebChannelPrivate::_q_transportDestroyed(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWebChannelPrivate21_q_transportDestroyedEP7QObject(
    QWebChannelPrivate *self,
    QObject *object) {
  self->_q_transportDestroyed(object);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtWebChannel/qwebchannelabstracttransport.h>
#include <QtCore/qlist.h>

//  QWebChannelPrivate::QWebChannelPrivate()
extern "C" Q_DECL_EXPORT
QWebChannelPrivate *ritual_ZN18QWebChannelPrivateC1Ev() {
  return new QWebChannelPrivate();
}

//  reads the data member QList<QWebChannelAbstractTransport *>
//      QWebChannelPrivate::transports
extern "C" Q_DECL_EXPORT
QList<QWebChannelAbstractTransport *> *ritual_get_18QWebChannelPrivate10transports(
    QWebChannelPrivate *self) {
  return &self->transports;
}

//  writes the data member QList<QWebChannelAbstractTransport *>
//      QWebChannelPrivate::transports
extern "C" Q_DECL_EXPORT
void ritual_set_18QWebChannelPrivate10transports(
    QWebChannelPrivate *self,
    const QList<QWebChannelAbstractTransport *> *value) {
  self->transports = *value;
}

//  reads the data member QMetaObjectPublisher *
//      QWebChannelPrivate::publisher
extern "C" Q_DECL_EXPORT
QMetaObjectPublisher *ritual_get_18QWebChannelPrivate9publisher(
    QWebChannelPrivate *self) {
  return self->publisher;
}

//  writes the data member QMetaObjectPublisher *
//      QWebChannelPrivate::publisher
extern "C" Q_DECL_EXPORT
void ritual_set_18QWebChannelPrivate9publisher(
    QWebChannelPrivate *self,
    QMetaObjectPublisher *value) {
  self->publisher = value;
}
