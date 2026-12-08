//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/renderstates_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/renderstates_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::SeamlessCubemap::~SeamlessCubemap()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15SeamlessCubemapD1Ev(
    Qt3DRender::Render::SeamlessCubemap *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::SeamlessCubemap::SeamlessCubemap()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SeamlessCubemap *ritual_ZN10Qt3DRender6Render15SeamlessCubemapC1Ev() {
  return new Qt3DRender::Render::SeamlessCubemap();
}

//  Qt3DRender::Render::SeamlessCubemap::SeamlessCubemap(const
//      Qt3DRender::Render::SeamlessCubemap &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SeamlessCubemap *ritual_ZN10Qt3DRender6Render15SeamlessCubemapC1ERKS1_(
    const Qt3DRender::Render::SeamlessCubemap *other) {
  return new Qt3DRender::Render::SeamlessCubemap(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  Kept by hand, 2026-12-08: not on Windows, whose linker refused
//  this QMetaType (four horsemen 47950941158): it needs what Qt's
//  library there does not export.
#if !defined(Q_OS_WIN)
//  the QMetaType of Qt3DRender::Render::SeamlessCubemap, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_SeamlessCubemap() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::SeamlessCubemap>());
}
#endif  // !defined(Q_OS_WIN)
