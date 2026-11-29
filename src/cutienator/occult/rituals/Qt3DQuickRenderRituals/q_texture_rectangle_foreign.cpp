//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTextureRectangleForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QTextureRectangleForeign20qt_qmlMarker_foreignEv(
    QTextureRectangleForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QTextureRectangleForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QTextureRectangleForeign21qt_qmlMarker_extendedEv(
    QTextureRectangleForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QTextureRectangleForeign::~QTextureRectangleForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QTextureRectangleForeignD1Ev(
    QTextureRectangleForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextureRectangleForeign::QTextureRectangleForeign()
extern "C" Q_DECL_EXPORT
QTextureRectangleForeign *ritual_ZN24QTextureRectangleForeignC1Ev() {
  return new QTextureRectangleForeign();
}

//  QTextureRectangleForeign::QTextureRectangleForeign(const
//      QTextureRectangleForeign &other)
extern "C" Q_DECL_EXPORT
QTextureRectangleForeign *ritual_ZN24QTextureRectangleForeignC1ERKS_(
    const QTextureRectangleForeign *other) {
  return new QTextureRectangleForeign(*other);
}
