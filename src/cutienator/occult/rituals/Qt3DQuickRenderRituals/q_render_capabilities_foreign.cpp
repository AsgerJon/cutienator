//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QRenderCapabilitiesForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRenderCapabilitiesForeign20qt_qmlMarker_foreignEv(
    QRenderCapabilitiesForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QRenderCapabilitiesForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRenderCapabilitiesForeign24qt_qmlMarker_uncreatableEv(
    QRenderCapabilitiesForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QRenderCapabilitiesForeign::~QRenderCapabilitiesForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRenderCapabilitiesForeignD1Ev(
    QRenderCapabilitiesForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRenderCapabilitiesForeign::QRenderCapabilitiesForeign()
extern "C" Q_DECL_EXPORT
QRenderCapabilitiesForeign *ritual_ZN26QRenderCapabilitiesForeignC1Ev() {
  return new QRenderCapabilitiesForeign();
}

//  QRenderCapabilitiesForeign::QRenderCapabilitiesForeign(const
//      QRenderCapabilitiesForeign &other)
extern "C" Q_DECL_EXPORT
QRenderCapabilitiesForeign *ritual_ZN26QRenderCapabilitiesForeignC1ERKS_(
    const QRenderCapabilitiesForeign *other) {
  return new QRenderCapabilitiesForeign(*other);
}
