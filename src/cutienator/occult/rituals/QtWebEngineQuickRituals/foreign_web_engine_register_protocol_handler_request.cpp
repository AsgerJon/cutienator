//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void
//      ForeignWebEngineRegisterProtocolHandlerRequest::qt_qmlMarker_foreign(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN46ForeignWebEngineRegisterProtocolHandlerRequest20qt_qmlMarker_foreignEv(
    ForeignWebEngineRegisterProtocolHandlerRequest *self) {
  self->qt_qmlMarker_foreign();
}

//  ForeignWebEngineRegisterProtocolHandlerRequest::~ForeignWebEngineRegister
//      ProtocolHandlerRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN46ForeignWebEngineRegisterProtocolHandlerRequestD1Ev(
    ForeignWebEngineRegisterProtocolHandlerRequest *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeignWebEngineRegisterProtocolHandlerRequest::ForeignWebEngineRegisterP
//      rotocolHandlerRequest()
extern "C" Q_DECL_EXPORT
ForeignWebEngineRegisterProtocolHandlerRequest *ritual_ZN46ForeignWebEngineRegisterProtocolHandlerRequestC1Ev() {
  return new ForeignWebEngineRegisterProtocolHandlerRequest();
}

//  ForeignWebEngineRegisterProtocolHandlerRequest::ForeignWebEngineRegisterP
//      rotocolHandlerRequest(const
//      ForeignWebEngineRegisterProtocolHandlerRequest &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineRegisterProtocolHandlerRequest *ritual_ZN46ForeignWebEngineRegisterProtocolHandlerRequestC1ERKS_(
    const ForeignWebEngineRegisterProtocolHandlerRequest *other) {
  return new ForeignWebEngineRegisterProtocolHandlerRequest(*other);
}
