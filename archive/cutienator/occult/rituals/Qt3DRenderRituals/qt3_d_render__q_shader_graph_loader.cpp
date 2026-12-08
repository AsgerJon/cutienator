//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshadergraphloader_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshadergraphloader_p.h>
#include <Qt3DRender/private/qshadergraph_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QHash>
#include <QtCore/QString>

//  Qt3DRender::QShaderGraphLoader::QShaderGraphLoader()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraphLoader *ritual_ZN10Qt3DRender18QShaderGraphLoaderC1Ev() {
  return new Qt3DRender::QShaderGraphLoader();
}

//  Status Qt3DRender::QShaderGraphLoader::status() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraphLoader::Status ritual_ZNK10Qt3DRender18QShaderGraphLoader6statusEv(
    const Qt3DRender::QShaderGraphLoader *self) {
  return self->status();
}

//  QShaderGraph Qt3DRender::QShaderGraphLoader::graph() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraph *ritual_ZNK10Qt3DRender18QShaderGraphLoader5graphEv(
    const Qt3DRender::QShaderGraphLoader *self) {
  return new Qt3DRender::QShaderGraph(self->graph());
}

//  QIODevice *Qt3DRender::QShaderGraphLoader::device() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK10Qt3DRender18QShaderGraphLoader6deviceEv(
    const Qt3DRender::QShaderGraphLoader *self) {
  return self->device();
}

//  void Qt3DRender::QShaderGraphLoader::setDevice(QIODevice *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QShaderGraphLoader9setDeviceEP9QIODevice(
    Qt3DRender::QShaderGraphLoader *self,
    QIODevice *device) {
  self->setDevice(device);
}

//  QHash<QString, QShaderNode> Qt3DRender::QShaderGraphLoader::prototypes()
//      const
extern "C" Q_DECL_EXPORT
QHash<QString, Qt3DRender::QShaderNode> *ritual_ZNK10Qt3DRender18QShaderGraphLoader10prototypesEv(
    const Qt3DRender::QShaderGraphLoader *self) {
  return new QHash<QString, Qt3DRender::QShaderNode>(self->prototypes());
}

//  void Qt3DRender::QShaderGraphLoader::setPrototypes(const QHash<QString,
//      QShaderNode> &prototypes)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QShaderGraphLoader13setPrototypesERK5QHashI7QStringNS_11QShaderNodeEE(
    Qt3DRender::QShaderGraphLoader *self,
    const QHash<QString, Qt3DRender::QShaderNode> *prototypes) {
  self->setPrototypes(*prototypes);
}

//  void Qt3DRender::QShaderGraphLoader::load()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QShaderGraphLoader4loadEv(
    Qt3DRender::QShaderGraphLoader *self) {
  self->load();
}

//  Qt3DRender::QShaderGraphLoader::~QShaderGraphLoader()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QShaderGraphLoaderD1Ev(
    Qt3DRender::QShaderGraphLoader *self) {
  delete self;
}

//  a QHash<QString, Qt3DRender::QShaderNode> a ritual of
//      Qt3DRender::QShaderGraphLoader gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QShaderGraphLoader__QHash_QString_Qt3DRender_QShaderNode(
    QHash<QString, Qt3DRender::QShaderNode> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QShaderGraphLoader::QShaderGraphLoader(const
//      Qt3DRender::QShaderGraphLoader &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraphLoader *ritual_ZN10Qt3DRender18QShaderGraphLoaderC1ERKS0_(
    const Qt3DRender::QShaderGraphLoader *other) {
  return new Qt3DRender::QShaderGraphLoader(*other);
}

//  reads the data member Status Qt3DRender::QShaderGraphLoader::m_status
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraphLoader::Status ritual_get_10Qt3DRender18QShaderGraphLoader8m_status(
    Qt3DRender::QShaderGraphLoader *self) {
  return self->m_status;
}

//  writes the data member Status Qt3DRender::QShaderGraphLoader::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QShaderGraphLoader8m_status(
    Qt3DRender::QShaderGraphLoader *self,
    Qt3DRender::QShaderGraphLoader::Status value) {
  self->m_status = value;
}

//  reads the data member QIODevice *
//      Qt3DRender::QShaderGraphLoader::m_device
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_10Qt3DRender18QShaderGraphLoader8m_device(
    Qt3DRender::QShaderGraphLoader *self) {
  return self->m_device;
}

//  writes the data member QIODevice *
//      Qt3DRender::QShaderGraphLoader::m_device
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QShaderGraphLoader8m_device(
    Qt3DRender::QShaderGraphLoader *self,
    QIODevice *value) {
  self->m_device = value;
}

//  reads the data member QShaderGraph
//      Qt3DRender::QShaderGraphLoader::m_graph
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraph *ritual_get_10Qt3DRender18QShaderGraphLoader7m_graph(
    Qt3DRender::QShaderGraphLoader *self) {
  return &self->m_graph;
}

//  writes the data member QShaderGraph
//      Qt3DRender::QShaderGraphLoader::m_graph
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QShaderGraphLoader7m_graph(
    Qt3DRender::QShaderGraphLoader *self,
    const Qt3DRender::QShaderGraph *value) {
  self->m_graph = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderGraphLoader, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderGraphLoader() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderGraphLoader>());
}
