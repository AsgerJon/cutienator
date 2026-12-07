//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderlibraryman
//  ager_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershaderlibrarymanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  QString QSSGShaderLibraryManager::getShaderCodeLibraryDirectory()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QSSGShaderLibraryManager29getShaderCodeLibraryDirectoryEv() {
  return new QString(
      QSSGShaderLibraryManager::getShaderCodeLibraryDirectory());
}

//  QSSGShaderLibraryManager::QSSGShaderLibraryManager()
extern "C" Q_DECL_EXPORT
QSSGShaderLibraryManager *ritual_ZN24QSSGShaderLibraryManagerC1Ev() {
  return new QSSGShaderLibraryManager();
}

//  QSSGShaderLibraryManager::~QSSGShaderLibraryManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGShaderLibraryManagerD1Ev(
    QSSGShaderLibraryManager *self) {
  delete self;
}

//  QQsbCollection::EntryMap
//      QSSGShaderLibraryManager::getParticleShaderEntries() const
extern "C" Q_DECL_EXPORT
QQsbCollection::EntryMap *ritual_ZNK24QSSGShaderLibraryManager24getParticleShaderEntriesEv(
    const QSSGShaderLibraryManager *self) {
  return new QQsbCollection::EntryMap(self->getParticleShaderEntries());
}

//  void QSSGShaderLibraryManager::setShaderSource(const QByteArray
//      &inShaderPathKey, QSSGShaderCache::ShaderType type, const QByteArray
//      &inSource, const QSSGCustomShaderMetaData &meta)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGShaderLibraryManager15setShaderSourceERK10QByteArrayN15QSSGShaderCache10ShaderTypeES2_RK24QSSGCustomShaderMetaData(
    QSSGShaderLibraryManager *self,
    const QByteArray *inShaderPathKey,
    QSSGShaderCache::ShaderType type,
    const QByteArray *inSource,
    const QSSGCustomShaderMetaData *meta) {
  self->setShaderSource(*inShaderPathKey, type, *inSource, *meta);
}

//  void QSSGShaderLibraryManager::loadPregeneratedShaderInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGShaderLibraryManager26loadPregeneratedShaderInfoEv(
    QSSGShaderLibraryManager *self) {
  self->loadPregeneratedShaderInfo();
}

//  void QSSGShaderLibraryManager::resolveIncludeFiles(QByteArray
//      &theReadBuffer, const QByteArray &inMaterialInfoString)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGShaderLibraryManager19resolveIncludeFilesER10QByteArrayRKS0_(
    QSSGShaderLibraryManager *self,
    QByteArray *theReadBuffer,
    const QByteArray *inMaterialInfoString) {
  self->resolveIncludeFiles(*theReadBuffer, *inMaterialInfoString);
}

//  QByteArray QSSGShaderLibraryManager::getIncludeContents(const QByteArray
//      &inShaderPathKey)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN24QSSGShaderLibraryManager18getIncludeContentsERK10QByteArray(
    QSSGShaderLibraryManager *self,
    const QByteArray *inShaderPathKey) {
  return new QByteArray(self->getIncludeContents(*inShaderPathKey));
}

//  QByteArray QSSGShaderLibraryManager::getShaderSource(const QByteArray
//      &inShaderPathKey, QSSGShaderCache::ShaderType type)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN24QSSGShaderLibraryManager15getShaderSourceERK10QByteArrayN15QSSGShaderCache10ShaderTypeE(
    QSSGShaderLibraryManager *self,
    const QByteArray *inShaderPathKey,
    QSSGShaderCache::ShaderType type) {
  return new QByteArray(self->getShaderSource(*inShaderPathKey, type));
}

//  QSSGCustomShaderMetaData
//      QSSGShaderLibraryManager::getShaderMetaData(const QByteArray
//      &inShaderPathKey, QSSGShaderCache::ShaderType type)
extern "C" Q_DECL_EXPORT
QSSGCustomShaderMetaData *ritual_ZN24QSSGShaderLibraryManager17getShaderMetaDataERK10QByteArrayN15QSSGShaderCache10ShaderTypeE(
    QSSGShaderLibraryManager *self,
    const QByteArray *inShaderPathKey,
    QSSGShaderCache::ShaderType type) {
  return new QSSGCustomShaderMetaData(
      self->getShaderMetaData(
          *inShaderPathKey,
          type));
}

//  bool QSSGShaderLibraryManager::compare(const QSSGShaderDefaultMaterialKey
//      &key1, const QSSGShaderDefaultMaterialKey &key2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QSSGShaderLibraryManager7compareERK25QSSGShaderBaseMaterialKeyI38QSSGShaderDefaultMaterialKeyPropertiesLm25EES4_(
    const QSSGShaderDefaultMaterialKey *key1,
    const QSSGShaderDefaultMaterialKey *key2) {
  return QSSGShaderLibraryManager::compare(*key1, *key2);
}

//  a QQsbCollection::EntryMap a ritual of QSSGShaderLibraryManager gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGShaderLibraryManager__QQsbCollection_EntryMap(
    QQsbCollection::EntryMap *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray QSSGShaderLibraryManager::m_vertShader
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGShaderLibraryManager12m_vertShader(
    QSSGShaderLibraryManager *self) {
  return &self->m_vertShader;
}

//  writes the data member QByteArray QSSGShaderLibraryManager::m_vertShader
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGShaderLibraryManager12m_vertShader(
    QSSGShaderLibraryManager *self,
    const QByteArray *value) {
  self->m_vertShader = *value;
}

//  reads the data member QByteArray QSSGShaderLibraryManager::m_fragShader
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGShaderLibraryManager12m_fragShader(
    QSSGShaderLibraryManager *self) {
  return &self->m_fragShader;
}

//  writes the data member QByteArray QSSGShaderLibraryManager::m_fragShader
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGShaderLibraryManager12m_fragShader(
    QSSGShaderLibraryManager *self,
    const QByteArray *value) {
  self->m_fragShader = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/private/qqsbcollection_p.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member TPathDataMap
//      QSSGShaderLibraryManager::m_expandedFiles
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QByteArray> *ritual_get_24QSSGShaderLibraryManager15m_expandedFiles(
    QSSGShaderLibraryManager *self) {
  return &self->m_expandedFiles;
}

//  writes the data member TPathDataMap
//      QSSGShaderLibraryManager::m_expandedFiles
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGShaderLibraryManager15m_expandedFiles(
    QSSGShaderLibraryManager *self,
    const QHash<QByteArray, QByteArray> *value) {
  self->m_expandedFiles = *value;
}

//  reads the data member QHash<QByteArray, QSSGCustomShaderMetaData>
//      QSSGShaderLibraryManager::m_metadata
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QSSGCustomShaderMetaData> *ritual_get_24QSSGShaderLibraryManager10m_metadata(
    QSSGShaderLibraryManager *self) {
  return &self->m_metadata;
}

//  writes the data member QHash<QByteArray, QSSGCustomShaderMetaData>
//      QSSGShaderLibraryManager::m_metadata
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGShaderLibraryManager10m_metadata(
    QSSGShaderLibraryManager *self,
    const QHash<QByteArray, QSSGCustomShaderMetaData> *value) {
  self->m_metadata = *value;
}

//  reads the data member QQsbCollection::EntryMap
//      QSSGShaderLibraryManager::m_preGeneratedShaderEntries
extern "C" Q_DECL_EXPORT
QSet<QQsbCollection::Entry> *ritual_get_24QSSGShaderLibraryManager27m_preGeneratedShaderEntries(
    QSSGShaderLibraryManager *self) {
  return &self->m_preGeneratedShaderEntries;
}

//  writes the data member QQsbCollection::EntryMap
//      QSSGShaderLibraryManager::m_preGeneratedShaderEntries
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGShaderLibraryManager27m_preGeneratedShaderEntries(
    QSSGShaderLibraryManager *self,
    const QSet<QQsbCollection::Entry> *value) {
  self->m_preGeneratedShaderEntries = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderLibraryManager, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderLibraryManager() {
  return new QMetaType(QMetaType::fromType<QSSGShaderLibraryManager>());
}
