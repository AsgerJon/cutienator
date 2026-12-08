//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/http2streams_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/http2streams_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Http2::PushPromise::~PushPromise()
extern "C" Q_DECL_EXPORT
void ritual_ZN5Http211PushPromiseD1Ev(Http2::PushPromise *self) {
  delete self;
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)
#if QT_CONFIG(http)

//  Http2::PushPromise::PushPromise()
extern "C" Q_DECL_EXPORT
Http2::PushPromise *ritual_ZN5Http211PushPromiseC1Ev() {
  return new Http2::PushPromise();
}

//  Http2::PushPromise::PushPromise(const Http2::PushPromise &other)
extern "C" Q_DECL_EXPORT
Http2::PushPromise *ritual_ZN5Http211PushPromiseC1ERKS0_(
    const Http2::PushPromise *other) {
  return new Http2::PushPromise(*other);
}

//  reads the data member quint32 Http2::PushPromise::reservedID
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5Http211PushPromise10reservedID(
    Http2::PushPromise *self) {
  return self->reservedID;
}

//  writes the data member quint32 Http2::PushPromise::reservedID
extern "C" Q_DECL_EXPORT
void ritual_set_5Http211PushPromise10reservedID(
    Http2::PushPromise *self,
    quint32 value) {
  self->reservedID = value;
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)
#if QT_CONFIG(http)

//  the QMetaType of Http2::PushPromise, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Http2_PushPromise() {
  return new QMetaType(QMetaType::fromType<Http2::PushPromise>());
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)
