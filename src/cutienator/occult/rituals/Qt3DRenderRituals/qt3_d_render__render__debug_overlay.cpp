//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/debugoverlay_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/debugoverlay_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qdebugoverlay_p.h>
#include <Qt3DRender/private/debugoverlay_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/framegraph/debugoverlay.cpp, line 14, as _ZN10Qt3DRender6Render12DebugOverlayC1Ev
namespace Qt3DRender::Render {
inline DebugOverlay::DebugOverlay()
    : FrameGraphNode(FrameGraphNode::DebugOverlay, QBackendNode::ReadWrite)
{

}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  A Qt3DRender::Render::DebugOverlay that Python can take functions over in. Every Qt3DRender::Render::DebugOverlay
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_DebugOverlayCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_DebugOverlay : public Qt3DRender::Render::DebugOverlay {
public:
  using Qt3DRender::Render::DebugOverlay::DebugOverlay;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::FrameGraphNode::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_DebugOverlayCall0 call = reinterpret_cast<CuteQt3DRender_Render_DebugOverlayCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::FrameGraphNode::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::DebugOverlay::DebugOverlay()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::DebugOverlay *ritual_ZN10Qt3DRender6Render12DebugOverlayC1Ev() {
  return new CuteQt3DRender_Render_DebugOverlay();
}

//  a Python function taken by a CuteQt3DRender_Render_DebugOverlay, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_DebugOverlay(
    Qt3DRender::Render::DebugOverlay *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_DebugOverlay *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::DebugOverlay, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_DebugOverlay() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::DebugOverlay>());
}
