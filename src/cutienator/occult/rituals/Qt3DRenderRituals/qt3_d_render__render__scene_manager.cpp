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
#include <QtCore/qbytearray.h>
#include <vector>

//  Qt3DRender::Render::SceneManager::SceneManager()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SceneManager *ritual_ZN10Qt3DRender6Render12SceneManagerC1Ev() {
  return new Qt3DRender::Render::SceneManager();
}

//  Qt3DRender::Render::SceneManager::~SceneManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12SceneManagerD1Ev(
    Qt3DRender::Render::SceneManager *self) {
  delete self;
}

//  void Qt3DRender::Render::SceneManager::setDownloadService(Qt3DCore::QDown
//      loadHelperService *service)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12SceneManager18setDownloadServiceEPN8Qt3DCore22QDownloadHelperServiceE(
    Qt3DRender::Render::SceneManager *self,
    Qt3DCore::QDownloadHelperService *service) {
  self->setDownloadService(service);
}

//  void Qt3DRender::Render::SceneManager::addSceneData(const QUrl &source,
//      Qt3DCore::QNodeId sceneUuid, const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12SceneManager12addSceneDataERK4QUrlN8Qt3DCore7QNodeIdERK10QByteArray(
    Qt3DRender::Render::SceneManager *self,
    const QUrl *source,
    const Qt3DCore::QNodeId *sceneUuid,
    const QByteArray *data) {
  self->addSceneData(*source, *sceneUuid, *data);
}

//  std::vector<LoadSceneJobPtr>
//      Qt3DRender::Render::SceneManager::takePendingSceneLoaderJobs()
extern "C" Q_DECL_EXPORT
std::vector<Qt3DRender::Render::LoadSceneJobPtr> *ritual_ZN10Qt3DRender6Render12SceneManager26takePendingSceneLoaderJobsEv(
    Qt3DRender::Render::SceneManager *self) {
  return new std::vector<Qt3DRender::Render::LoadSceneJobPtr>(
      self->takePendingSceneLoaderJobs());
}

//  void Qt3DRender::Render::SceneManager::startSceneDownload(const QUrl
//      &source, Qt3DCore::QNodeId sceneUuid)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12SceneManager18startSceneDownloadERK4QUrlN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::SceneManager *self,
    const QUrl *source,
    const Qt3DCore::QNodeId *sceneUuid) {
  self->startSceneDownload(*source, *sceneUuid);
}

//  void Qt3DRender::Render::SceneManager::clearSceneDownload(SceneDownloader
//      *downloader)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12SceneManager18clearSceneDownloadEPNS0_15SceneDownloaderE(
    Qt3DRender::Render::SceneManager *self,
    Qt3DRender::Render::SceneDownloader *downloader) {
  self->clearSceneDownload(downloader);
}

//  a std::vector<Qt3DRender::Render::LoadSceneJobPtr> a ritual of
//      Qt3DRender::Render::SceneManager gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_SceneManager__std_vector_Qt3DRender_Render_LoadSceneJobPtr(
    std::vector<Qt3DRender::Render::LoadSceneJobPtr> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DCore::QDownloadHelperService *
//      Qt3DRender::Render::SceneManager::m_service
extern "C" Q_DECL_EXPORT
Qt3DCore::QDownloadHelperService *ritual_get_10Qt3DRender6Render12SceneManager9m_service(
    Qt3DRender::Render::SceneManager *self) {
  return self->m_service;
}

//  writes the data member Qt3DCore::QDownloadHelperService *
//      Qt3DRender::Render::SceneManager::m_service
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12SceneManager9m_service(
    Qt3DRender::Render::SceneManager *self,
    Qt3DCore::QDownloadHelperService *value) {
  self->m_service = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::SceneManager, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_SceneManager() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::SceneManager>());
}
