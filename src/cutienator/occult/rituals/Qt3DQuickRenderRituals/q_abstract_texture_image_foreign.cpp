//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAbstractTextureImageForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QAbstractTextureImageForeign24qt_qmlMarker_uncreatableEv(
    QAbstractTextureImageForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  void QAbstractTextureImageForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QAbstractTextureImageForeign20qt_qmlMarker_foreignEv(
    QAbstractTextureImageForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QAbstractTextureImageForeign::~QAbstractTextureImageForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QAbstractTextureImageForeignD1Ev(
    QAbstractTextureImageForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractTextureImageForeign::QAbstractTextureImageForeign()
extern "C" Q_DECL_EXPORT
QAbstractTextureImageForeign *ritual_ZN28QAbstractTextureImageForeignC1Ev() {
  return new QAbstractTextureImageForeign();
}

//  QAbstractTextureImageForeign::QAbstractTextureImageForeign(const
//      QAbstractTextureImageForeign &other)
extern "C" Q_DECL_EXPORT
QAbstractTextureImageForeign *ritual_ZN28QAbstractTextureImageForeignC1ERKS_(
    const QAbstractTextureImageForeign *other) {
  return new QAbstractTextureImageForeign(*other);
}
