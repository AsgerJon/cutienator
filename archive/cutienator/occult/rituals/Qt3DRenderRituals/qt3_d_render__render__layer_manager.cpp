//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/managers_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/managers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/layer_p.h>
#include <Qt3DRender/qlayer.h>
#include <Qt3DRender/private/qlayer_p.h>
#include <Qt3DRender/private/stringtoint_p.h>
#include <QtCore/QVariant>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/backend/layer.cpp, line 24, as _ZN10Qt3DRender6Render5LayerD1Ev
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline Layer::~Layer()
{
    cleanup();
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/layer.cpp, line 34, as _ZN10Qt3DRender6Render5Layer16syncFromFrontEndEPKN8Qt3DCore5QNodeEb
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline void Layer::syncFromFrontEnd(const Qt3DCore::QNode *frontEnd, bool firstTime)
{
    const QLayer *node = qobject_cast<const QLayer *>(frontEnd);
    if (!node)
        return;

    const bool oldEnabled = isEnabled();
    BackendNode::syncFromFrontEnd(frontEnd, firstTime);

    if (isEnabled() != oldEnabled || firstTime)
        markDirty(AbstractRenderer::LayersDirty);

    if (node->recursive() != m_recursive) {
        m_recursive = node->recursive();
        markDirty(AbstractRenderer::LayersDirty);
    }
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/backend/layer.cpp, line 29, as _ZN10Qt3DRender6Render5Layer7cleanupEv
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline void Layer::cleanup()
{
    QBackendNode::setEnabled(false);
}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::LayerManager::LayerManager()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::LayerManager *ritual_ZN10Qt3DRender6Render12LayerManagerC1Ev() {
  return new Qt3DRender::Render::LayerManager();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::LayerManager, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_LayerManager() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::LayerManager>());
}
