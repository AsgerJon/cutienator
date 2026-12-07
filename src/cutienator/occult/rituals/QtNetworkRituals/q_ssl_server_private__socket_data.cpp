//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qsslserver_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qsslserver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qobjectdefs.h>

//  QSslServerPrivate::SocketData::SocketData(QMetaObject::Connection
//      readyRead, QMetaObject::Connection destroyed, std::shared_ptr<QTimer>
//      &&timer)
extern "C" Q_DECL_EXPORT
QSslServerPrivate::SocketData *ritual_ZN17QSslServerPrivate10SocketDataC1EN11QMetaObject10ConnectionES2_OSt10shared_ptrI6QTimerE(
    const QMetaObject::Connection *readyRead,
    const QMetaObject::Connection *destroyed,
    std::shared_ptr<QTimer> *timer) {
  return new QSslServerPrivate::SocketData(
      *readyRead,
      *destroyed,
      std::move(*timer));
}

//  void QSslServerPrivate::SocketData::disconnectSignals()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSslServerPrivate10SocketData17disconnectSignalsEv(
    QSslServerPrivate::SocketData *self) {
  self->disconnectSignals();
}

//  QSslServerPrivate::SocketData::~SocketData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSslServerPrivate10SocketDataD1Ev(
    QSslServerPrivate::SocketData *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(ssl)

//  QSslServerPrivate::SocketData::SocketData(const
//      QSslServerPrivate::SocketData &other)
extern "C" Q_DECL_EXPORT
QSslServerPrivate::SocketData *ritual_ZN17QSslServerPrivate10SocketDataC1ERKS0_(
    const QSslServerPrivate::SocketData *other) {
  return new QSslServerPrivate::SocketData(*other);
}

//  reads the data member QMetaObject::Connection
//      QSslServerPrivate::SocketData::readyReadConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_17QSslServerPrivate10SocketData19readyReadConnection(
    QSslServerPrivate::SocketData *self) {
  return &self->readyReadConnection;
}

//  writes the data member QMetaObject::Connection
//      QSslServerPrivate::SocketData::readyReadConnection
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslServerPrivate10SocketData19readyReadConnection(
    QSslServerPrivate::SocketData *self,
    const QMetaObject::Connection *value) {
  self->readyReadConnection = *value;
}

//  reads the data member QMetaObject::Connection
//      QSslServerPrivate::SocketData::destroyedConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_17QSslServerPrivate10SocketData19destroyedConnection(
    QSslServerPrivate::SocketData *self) {
  return &self->destroyedConnection;
}

//  writes the data member QMetaObject::Connection
//      QSslServerPrivate::SocketData::destroyedConnection
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslServerPrivate10SocketData19destroyedConnection(
    QSslServerPrivate::SocketData *self,
    const QMetaObject::Connection *value) {
  self->destroyedConnection = *value;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qtimer.h>

#if QT_CONFIG(ssl)

//  reads the data member std::shared_ptr<QTimer>
//      QSslServerPrivate::SocketData::timeoutTimer
extern "C" Q_DECL_EXPORT
std::shared_ptr<QTimer> *ritual_get_17QSslServerPrivate10SocketData12timeoutTimer(
    QSslServerPrivate::SocketData *self) {
  return new std::shared_ptr<QTimer>(self->timeoutTimer);
}

//  writes the data member std::shared_ptr<QTimer>
//      QSslServerPrivate::SocketData::timeoutTimer
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslServerPrivate10SocketData12timeoutTimer(
    QSslServerPrivate::SocketData *self,
    const std::shared_ptr<QTimer> *value) {
  self->timeoutTimer = value ? *value : std::shared_ptr<QTimer>();
}

//  a std::shared_ptr<QTimer> Python holds (get)
extern "C" Q_DECL_EXPORT
QTimer *ritual_get_QSslServerPrivate_SocketData__ssp_QTimer(
    std::shared_ptr<QTimer> *self) {
  return self->get();
}

//  a std::shared_ptr<QTimer> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QTimer> *ritual_share_QSslServerPrivate_SocketData__ssp_QTimer(
    QTimer *self) {
  return new std::shared_ptr<QTimer>(self);
}

//  a std::shared_ptr<QTimer> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSslServerPrivate_SocketData__ssp_QTimer(
    std::shared_ptr<QTimer> *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(ssl)

//  the QMetaType of QSslServerPrivate::SocketData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSslServerPrivate_SocketData() {
  return new QMetaType(QMetaType::fromType<QSslServerPrivate::SocketData>());
}

#endif  // QT_CONFIG(ssl)
