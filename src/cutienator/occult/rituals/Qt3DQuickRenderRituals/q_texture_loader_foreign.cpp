//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTextureLoaderForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextureLoaderForeign20qt_qmlMarker_foreignEv(
    QTextureLoaderForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QTextureLoaderForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextureLoaderForeign21qt_qmlMarker_extendedEv(
    QTextureLoaderForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QTextureLoaderForeign::~QTextureLoaderForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextureLoaderForeignD1Ev(QTextureLoaderForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextureLoaderForeign::QTextureLoaderForeign()
extern "C" Q_DECL_EXPORT
QTextureLoaderForeign *ritual_ZN21QTextureLoaderForeignC1Ev() {
  return new QTextureLoaderForeign();
}

//  QTextureLoaderForeign::QTextureLoaderForeign(const QTextureLoaderForeign
//      &other)
extern "C" Q_DECL_EXPORT
QTextureLoaderForeign *ritual_ZN21QTextureLoaderForeignC1ERKS_(
    const QTextureLoaderForeign *other) {
  return new QTextureLoaderForeign(*other);
}
