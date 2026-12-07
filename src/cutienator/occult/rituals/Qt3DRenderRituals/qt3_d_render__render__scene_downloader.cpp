//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/scenemanager_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/scenemanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <Qt3DCore/qnodeid.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/scenemanager_p.h>
#include <Qt3DCore/private/vector_helper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/io/scenemanager.cpp, line 71, as _ZN10Qt3DRender6Render15SceneDownloaderC1ERK4QUrlN8Qt3DCore7QNodeIdEPNS0_12SceneManagerE
namespace Qt3DRender::Render {
inline SceneDownloader::SceneDownloader(const QUrl &source, Qt3DCore::QNodeId sceneComponent, SceneManager *manager)
    : Qt3DCore::QDownloadRequest(source)
    , m_sceneComponent(sceneComponent)
    , m_manager(manager)
{

}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/io/scenemanager.cpp, line 79, as _ZN10Qt3DRender6Render15SceneDownloader11onCompletedEv
namespace Qt3DRender::Render {
inline void SceneDownloader::onCompleted()
{
    if (!m_manager)
        return;
    if (succeeded())
        m_manager->addSceneData(url(), m_sceneComponent, m_data);
    else
        qWarning() << "Failed to download scene at" << url();
    m_manager->clearSceneDownload(this);
}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::SceneDownloader::SceneDownloader(const QUrl &source,
//      Qt3DCore::QNodeId sceneComponent, SceneManager *manager)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SceneDownloader *ritual_ZN10Qt3DRender6Render15SceneDownloaderC1ERK4QUrlN8Qt3DCore7QNodeIdEPNS0_12SceneManagerE(
    const QUrl *source,
    const Qt3DCore::QNodeId *sceneComponent,
    Qt3DRender::Render::SceneManager *manager) {
  return new Qt3DRender::Render::SceneDownloader(
      *source,
      *sceneComponent,
      manager);
}

//  void Qt3DRender::Render::SceneDownloader::onCompleted()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15SceneDownloader11onCompletedEv(
    Qt3DRender::Render::SceneDownloader *self) {
  self->onCompleted();
}

//  Qt3DRender::Render::SceneDownloader::~SceneDownloader()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15SceneDownloaderD1Ev(
    Qt3DRender::Render::SceneDownloader *self) {
  delete self;
}

//  void Qt3DRender::Render::SceneDownloader::onCompleted()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render15SceneDownloader11onCompletedEv(
    Qt3DRender::Render::SceneDownloader *self) {
  self->Qt3DRender::Render::SceneDownloader::onCompleted();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::SceneDownloader::SceneDownloader(const
//      Qt3DRender::Render::SceneDownloader &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SceneDownloader *ritual_ZN10Qt3DRender6Render15SceneDownloaderC1ERKS1_(
    const Qt3DRender::Render::SceneDownloader *other) {
  return new Qt3DRender::Render::SceneDownloader(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::SceneDownloader::m_sceneComponent
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render15SceneDownloader16m_sceneComponent(
    Qt3DRender::Render::SceneDownloader *self) {
  return &self->m_sceneComponent;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::SceneDownloader::m_sceneComponent
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15SceneDownloader16m_sceneComponent(
    Qt3DRender::Render::SceneDownloader *self,
    const Qt3DCore::QNodeId *value) {
  self->m_sceneComponent = *value;
}

//  reads the data member SceneManager *
//      Qt3DRender::Render::SceneDownloader::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SceneManager *ritual_get_10Qt3DRender6Render15SceneDownloader9m_manager(
    Qt3DRender::Render::SceneDownloader *self) {
  return self->m_manager;
}

//  writes the data member SceneManager *
//      Qt3DRender::Render::SceneDownloader::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15SceneDownloader9m_manager(
    Qt3DRender::Render::SceneDownloader *self,
    Qt3DRender::Render::SceneManager *value) {
  self->m_manager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::SceneDownloader, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_SceneDownloader() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::SceneDownloader>());
}
