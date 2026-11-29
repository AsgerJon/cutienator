//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTexture2DMultisampleForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QTexture2DMultisampleForeign20qt_qmlMarker_foreignEv(
    QTexture2DMultisampleForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QTexture2DMultisampleForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QTexture2DMultisampleForeign21qt_qmlMarker_extendedEv(
    QTexture2DMultisampleForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QTexture2DMultisampleForeign::~QTexture2DMultisampleForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QTexture2DMultisampleForeignD1Ev(
    QTexture2DMultisampleForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTexture2DMultisampleForeign::QTexture2DMultisampleForeign()
extern "C" Q_DECL_EXPORT
QTexture2DMultisampleForeign *ritual_ZN28QTexture2DMultisampleForeignC1Ev() {
  return new QTexture2DMultisampleForeign();
}

//  QTexture2DMultisampleForeign::QTexture2DMultisampleForeign(const
//      QTexture2DMultisampleForeign &other)
extern "C" Q_DECL_EXPORT
QTexture2DMultisampleForeign *ritual_ZN28QTexture2DMultisampleForeignC1ERKS_(
    const QTexture2DMultisampleForeign *other) {
  return new QTexture2DMultisampleForeign(*other);
}
