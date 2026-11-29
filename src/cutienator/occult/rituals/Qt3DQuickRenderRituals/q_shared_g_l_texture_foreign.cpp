//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSharedGLTextureForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSharedGLTextureForeign20qt_qmlMarker_foreignEv(
    QSharedGLTextureForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QSharedGLTextureForeign::~QSharedGLTextureForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSharedGLTextureForeignD1Ev(QSharedGLTextureForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSharedGLTextureForeign::QSharedGLTextureForeign()
extern "C" Q_DECL_EXPORT
QSharedGLTextureForeign *ritual_ZN23QSharedGLTextureForeignC1Ev() {
  return new QSharedGLTextureForeign();
}

//  QSharedGLTextureForeign::QSharedGLTextureForeign(const
//      QSharedGLTextureForeign &other)
extern "C" Q_DECL_EXPORT
QSharedGLTextureForeign *ritual_ZN23QSharedGLTextureForeignC1ERKS_(
    const QSharedGLTextureForeign *other) {
  return new QSharedGLTextureForeign(*other);
}
