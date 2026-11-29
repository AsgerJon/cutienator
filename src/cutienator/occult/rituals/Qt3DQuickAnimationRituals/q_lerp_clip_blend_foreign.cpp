//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QLerpClipBlendForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QLerpClipBlendForeign20qt_qmlMarker_foreignEv(
    QLerpClipBlendForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QLerpClipBlendForeign::~QLerpClipBlendForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QLerpClipBlendForeignD1Ev(QLerpClipBlendForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLerpClipBlendForeign::QLerpClipBlendForeign()
extern "C" Q_DECL_EXPORT
QLerpClipBlendForeign *ritual_ZN21QLerpClipBlendForeignC1Ev() {
  return new QLerpClipBlendForeign();
}

//  QLerpClipBlendForeign::QLerpClipBlendForeign(const QLerpClipBlendForeign
//      &other)
extern "C" Q_DECL_EXPORT
QLerpClipBlendForeign *ritual_ZN21QLerpClipBlendForeignC1ERKS_(
    const QLerpClipBlendForeign *other) {
  return new QLerpClipBlendForeign(*other);
}
