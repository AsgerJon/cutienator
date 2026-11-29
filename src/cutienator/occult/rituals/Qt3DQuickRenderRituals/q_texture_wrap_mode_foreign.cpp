//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTextureWrapModeForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QTextureWrapModeForeign20qt_qmlMarker_foreignEv(
    QTextureWrapModeForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QTextureWrapModeForeign::~QTextureWrapModeForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QTextureWrapModeForeignD1Ev(QTextureWrapModeForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextureWrapModeForeign::QTextureWrapModeForeign()
extern "C" Q_DECL_EXPORT
QTextureWrapModeForeign *ritual_ZN23QTextureWrapModeForeignC1Ev() {
  return new QTextureWrapModeForeign();
}

//  QTextureWrapModeForeign::QTextureWrapModeForeign(const
//      QTextureWrapModeForeign &other)
extern "C" Q_DECL_EXPORT
QTextureWrapModeForeign *ritual_ZN23QTextureWrapModeForeignC1ERKS_(
    const QTextureWrapModeForeign *other) {
  return new QTextureWrapModeForeign(*other);
}
