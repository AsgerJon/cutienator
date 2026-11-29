//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QRenderPassForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRenderPassForeign20qt_qmlMarker_foreignEv(
    QRenderPassForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QRenderPassForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRenderPassForeign21qt_qmlMarker_extendedEv(
    QRenderPassForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QRenderPassForeign::~QRenderPassForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRenderPassForeignD1Ev(QRenderPassForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRenderPassForeign::QRenderPassForeign()
extern "C" Q_DECL_EXPORT
QRenderPassForeign *ritual_ZN18QRenderPassForeignC1Ev() {
  return new QRenderPassForeign();
}

//  QRenderPassForeign::QRenderPassForeign(const QRenderPassForeign &other)
extern "C" Q_DECL_EXPORT
QRenderPassForeign *ritual_ZN18QRenderPassForeignC1ERKS_(
    const QRenderPassForeign *other) {
  return new QRenderPassForeign(*other);
}
