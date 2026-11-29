//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QRenderCaptureReplyForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRenderCaptureReplyForeign24qt_qmlMarker_uncreatableEv(
    QRenderCaptureReplyForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  void QRenderCaptureReplyForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRenderCaptureReplyForeign20qt_qmlMarker_foreignEv(
    QRenderCaptureReplyForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QRenderCaptureReplyForeign::~QRenderCaptureReplyForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRenderCaptureReplyForeignD1Ev(
    QRenderCaptureReplyForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRenderCaptureReplyForeign::QRenderCaptureReplyForeign()
extern "C" Q_DECL_EXPORT
QRenderCaptureReplyForeign *ritual_ZN26QRenderCaptureReplyForeignC1Ev() {
  return new QRenderCaptureReplyForeign();
}

//  QRenderCaptureReplyForeign::QRenderCaptureReplyForeign(const
//      QRenderCaptureReplyForeign &other)
extern "C" Q_DECL_EXPORT
QRenderCaptureReplyForeign *ritual_ZN26QRenderCaptureReplyForeignC1ERKS_(
    const QRenderCaptureReplyForeign *other) {
  return new QRenderCaptureReplyForeign(*other);
}
