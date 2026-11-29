//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QRenderPassFilterForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QRenderPassFilterForeign20qt_qmlMarker_foreignEv(
    QRenderPassFilterForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QRenderPassFilterForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QRenderPassFilterForeign21qt_qmlMarker_extendedEv(
    QRenderPassFilterForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QRenderPassFilterForeign::~QRenderPassFilterForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QRenderPassFilterForeignD1Ev(
    QRenderPassFilterForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRenderPassFilterForeign::QRenderPassFilterForeign()
extern "C" Q_DECL_EXPORT
QRenderPassFilterForeign *ritual_ZN24QRenderPassFilterForeignC1Ev() {
  return new QRenderPassFilterForeign();
}

//  QRenderPassFilterForeign::QRenderPassFilterForeign(const
//      QRenderPassFilterForeign &other)
extern "C" Q_DECL_EXPORT
QRenderPassFilterForeign *ritual_ZN24QRenderPassFilterForeignC1ERKS_(
    const QRenderPassFilterForeign *other) {
  return new QRenderPassFilterForeign(*other);
}
