//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTextureBufferForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextureBufferForeign20qt_qmlMarker_foreignEv(
    QTextureBufferForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QTextureBufferForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextureBufferForeign21qt_qmlMarker_extendedEv(
    QTextureBufferForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QTextureBufferForeign::~QTextureBufferForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextureBufferForeignD1Ev(QTextureBufferForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextureBufferForeign::QTextureBufferForeign()
extern "C" Q_DECL_EXPORT
QTextureBufferForeign *ritual_ZN21QTextureBufferForeignC1Ev() {
  return new QTextureBufferForeign();
}

//  QTextureBufferForeign::QTextureBufferForeign(const QTextureBufferForeign
//      &other)
extern "C" Q_DECL_EXPORT
QTextureBufferForeign *ritual_ZN21QTextureBufferForeignC1ERKS_(
    const QTextureBufferForeign *other) {
  return new QTextureBufferForeign(*other);
}
