//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QRenderStateSetForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRenderStateSetForeign20qt_qmlMarker_foreignEv(
    QRenderStateSetForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QRenderStateSetForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRenderStateSetForeign21qt_qmlMarker_extendedEv(
    QRenderStateSetForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QRenderStateSetForeign::~QRenderStateSetForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRenderStateSetForeignD1Ev(QRenderStateSetForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRenderStateSetForeign::QRenderStateSetForeign()
extern "C" Q_DECL_EXPORT
QRenderStateSetForeign *ritual_ZN22QRenderStateSetForeignC1Ev() {
  return new QRenderStateSetForeign();
}

//  QRenderStateSetForeign::QRenderStateSetForeign(const
//      QRenderStateSetForeign &other)
extern "C" Q_DECL_EXPORT
QRenderStateSetForeign *ritual_ZN22QRenderStateSetForeignC1ERKS_(
    const QRenderStateSetForeign *other) {
  return new QRenderStateSetForeign(*other);
}
