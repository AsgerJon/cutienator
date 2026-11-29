//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QRasterModeForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRasterModeForeign20qt_qmlMarker_foreignEv(
    QRasterModeForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QRasterModeForeign::~QRasterModeForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRasterModeForeignD1Ev(QRasterModeForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRasterModeForeign::QRasterModeForeign()
extern "C" Q_DECL_EXPORT
QRasterModeForeign *ritual_ZN18QRasterModeForeignC1Ev() {
  return new QRasterModeForeign();
}

//  QRasterModeForeign::QRasterModeForeign(const QRasterModeForeign &other)
extern "C" Q_DECL_EXPORT
QRasterModeForeign *ritual_ZN18QRasterModeForeignC1ERKS_(
    const QRasterModeForeign *other) {
  return new QRasterModeForeign(*other);
}
