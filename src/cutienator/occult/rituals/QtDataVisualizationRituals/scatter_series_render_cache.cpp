//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/scatterseriesrendercache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/scatterseriesrendercache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/scatterseriesrendercache_p.h>
#include <QtDataVisualization/private/scatterobjectbufferhelper_p.h>
#include <QtDataVisualization/private/scatterpointbufferhelper_p.h>
#include <QtDataVisualization/private/seriesrendercache_p.h>
#include <QtDataVisualization/private/abstract3drenderer_p.h>
#include <QtDataVisualization/private/texturehelper_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtDataVisualization/private/meshloader_p.h>
#include <QtDataVisualization/private/vertexindexer_p.h>
#include <QtDataVisualization/private/objecthelper_p.h>
#include <QtDataVisualization/private/texturehelper_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtGui/QImage>
#include <QtGui/QPainter>
#include <QtCore/QTime>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/utils/objecthelper.cpp, line 16, as local:objecthelper.cpp:ObjectHelperRef
struct ObjectHelperRef {
    int refCount;
    ObjectHelper *obj;
};

//  from ../qtdatavis3d/src/datavisualization/engine/seriesrendercache.cpp, line 13, as _ZN17SeriesRenderCacheC2EP17QAbstract3DSeriesP18Abstract3DRenderer
inline SeriesRenderCache::SeriesRenderCache(QAbstract3DSeries *series, Abstract3DRenderer *renderer)
    : m_series(series),
      m_object(0),
      m_mesh(QAbstract3DSeries::MeshCube),
      m_baseUniformTexture(0),
      m_baseGradientTexture(0),
      m_gradientImage(0),
      m_singleHighlightGradientTexture(0),
      m_multiHighlightGradientTexture(0),
      m_valid(false),
      m_visible(false),
      m_renderer(renderer),
      m_objectDirty(true),
      m_staticObjectUVDirty(false)
{
}

//  from ../qtdatavis3d/src/datavisualization/engine/scatterseriesrendercache.cpp, line 30, as _ZN24ScatterSeriesRenderCache7cleanupEP13TextureHelper
inline void ScatterSeriesRenderCache::cleanup(TextureHelper *texHelper)
{
    m_renderArray.clear();

    SeriesRenderCache::cleanup(texHelper);
}

//  from ../qtdatavis3d/src/datavisualization/engine/scatterseriesrendercache.cpp, line 24, as _ZN24ScatterSeriesRenderCacheD2Ev
inline ScatterSeriesRenderCache::~ScatterSeriesRenderCache()
{
    delete m_scatterBufferObj;
    delete m_scatterBufferPoints;
}

//  from ../qtdatavis3d/src/datavisualization/engine/seriesrendercache.cpp, line 172, as _ZN17SeriesRenderCache7cleanupEP13TextureHelper
inline void SeriesRenderCache::cleanup(TextureHelper *texHelper)
{
    ObjectHelper::releaseObjectHelper(m_renderer, m_object);
    if (QOpenGLContext::currentContext()) {
        texHelper->deleteTexture(&m_baseUniformTexture);
        texHelper->deleteTexture(&m_baseGradientTexture);
        texHelper->deleteTexture(&m_singleHighlightGradientTexture);
        texHelper->deleteTexture(&m_multiHighlightGradientTexture);
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 325, as _ZN13TextureHelper13deleteTextureEPj
inline void TextureHelper::deleteTexture(GLuint *texture)
{
    if (texture && *texture) {
        if (QOpenGLContext::currentContext())
            glDeleteTextures(1, texture);
        *texture = 0;
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/objecthelper.cpp, line 22, as local:objecthelper.cpp:cacheTable
static QHash<const Abstract3DRenderer *, QHash<QString, ObjectHelperRef *> *> cacheTable;

//  from ../qtdatavis3d/src/datavisualization/utils/objecthelper.cpp, line 42, as _ZN12ObjectHelper19releaseObjectHelperEPK18Abstract3DRendererRPS_
inline void ObjectHelper::releaseObjectHelper(const Abstract3DRenderer *cacheId, ObjectHelper *&obj)
{
    Q_ASSERT(cacheId);

    if (obj) {
        QHash<QString, ObjectHelperRef *> *objectTable = cacheTable.value(cacheId, 0);
        if (objectTable) {
            // Delete object if last reference is released
            ObjectHelperRef *objRef = objectTable->value(obj->m_objectFile, 0);
            if (objRef) {
                objRef->refCount--;
                if (objRef->refCount <= 0) {
                    objectTable->remove(obj->m_objectFile);
                    delete objRef->obj;
                    delete objRef;
                }
            }
            if (objectTable->isEmpty()) {
                // Remove the entire cache if last object was removed
                cacheTable.remove(cacheId);
                delete objectTable;
            }
        } else {
            // Just delete the object if unknown cache
            delete obj;
        }
        obj = 0;
    }
}
//  -----------------------------------------------------------------------

//  A ScatterSeriesRenderCache that Python can take functions over in. Every ScatterSeriesRenderCache
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteScatterSeriesRenderCacheCall0)(const void *, TextureHelper *, int *);
typedef void (*CuteScatterSeriesRenderCacheCall1)(const void *, bool, int *);
class CuteScatterSeriesRenderCache : public ScatterSeriesRenderCache {
public:
  using ScatterSeriesRenderCache::ScatterSeriesRenderCache;
  CuteScatterSeriesRenderCache(const ScatterSeriesRenderCache & other) : ScatterSeriesRenderCache(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17SeriesRenderCache7cleanupEP13TextureHelper")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17SeriesRenderCache8populateEb")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void ScatterSeriesRenderCache::cleanup(TextureHelper *texHelper)
  void cleanup(TextureHelper *texHelper) override {
    if (taken[0]) {
      int handled = 0;
      CuteScatterSeriesRenderCacheCall0 call = reinterpret_cast<CuteScatterSeriesRenderCacheCall0>(taken[0]);
      call(this, texHelper, &handled);
      if (handled) return;
    }
    ScatterSeriesRenderCache::cleanup(texHelper);
  }

  //  void SeriesRenderCache::populate(bool newSeries)
  void populate(bool newSeries) override {
    if (taken[1]) {
      int handled = 0;
      CuteScatterSeriesRenderCacheCall1 call = reinterpret_cast<CuteScatterSeriesRenderCacheCall1>(taken[1]);
      call(this, newSeries, &handled);
      if (handled) return;
    }
    SeriesRenderCache::populate(newSeries);
  }
};

//  ScatterSeriesRenderCache::~ScatterSeriesRenderCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN24ScatterSeriesRenderCacheD1Ev(
    ScatterSeriesRenderCache *self) {
  delete self;
}

//  void ScatterSeriesRenderCache::cleanup(TextureHelper *texHelper)
extern "C" Q_DECL_EXPORT
void ritual_ZN24ScatterSeriesRenderCache7cleanupEP13TextureHelper(
    ScatterSeriesRenderCache *self,
    TextureHelper *texHelper) {
  self->cleanup(texHelper);
}

//  ScatterRenderItemArray &ScatterSeriesRenderCache::renderArray()
extern "C" Q_DECL_EXPORT
ScatterRenderItemArray *ritual_ZN24ScatterSeriesRenderCache11renderArrayEv(
    ScatterSeriesRenderCache *self) {
  return &(self->renderArray());
}

//  QScatter3DSeries *ScatterSeriesRenderCache::series() const
extern "C" Q_DECL_EXPORT
QScatter3DSeries *ritual_ZNK24ScatterSeriesRenderCache6seriesEv(
    const ScatterSeriesRenderCache *self) {
  return self->series();
}

//  void ScatterSeriesRenderCache::setItemSize(float size)
extern "C" Q_DECL_EXPORT
void ritual_ZN24ScatterSeriesRenderCache11setItemSizeEf(
    ScatterSeriesRenderCache *self,
    float size) {
  self->setItemSize(size);
}

//  float ScatterSeriesRenderCache::itemSize() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK24ScatterSeriesRenderCache8itemSizeEv(
    const ScatterSeriesRenderCache *self) {
  return self->itemSize();
}

//  void ScatterSeriesRenderCache::setSelectionIndexOffset(int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN24ScatterSeriesRenderCache23setSelectionIndexOffsetEi(
    ScatterSeriesRenderCache *self,
    int offset) {
  self->setSelectionIndexOffset(offset);
}

//  int ScatterSeriesRenderCache::selectionIndexOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24ScatterSeriesRenderCache20selectionIndexOffsetEv(
    const ScatterSeriesRenderCache *self) {
  return self->selectionIndexOffset();
}

//  void ScatterSeriesRenderCache::setStaticBufferDirty(bool state)
extern "C" Q_DECL_EXPORT
void ritual_ZN24ScatterSeriesRenderCache20setStaticBufferDirtyEb(
    ScatterSeriesRenderCache *self,
    bool state) {
  self->setStaticBufferDirty(state);
}

//  bool ScatterSeriesRenderCache::staticBufferDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24ScatterSeriesRenderCache17staticBufferDirtyEv(
    const ScatterSeriesRenderCache *self) {
  return self->staticBufferDirty();
}

//  int ScatterSeriesRenderCache::oldArraySize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24ScatterSeriesRenderCache12oldArraySizeEv(
    const ScatterSeriesRenderCache *self) {
  return self->oldArraySize();
}

//  void ScatterSeriesRenderCache::setOldArraySize(int size)
extern "C" Q_DECL_EXPORT
void ritual_ZN24ScatterSeriesRenderCache15setOldArraySizeEi(
    ScatterSeriesRenderCache *self,
    int size) {
  self->setOldArraySize(size);
}

//  const QString &ScatterSeriesRenderCache::oldMeshFileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24ScatterSeriesRenderCache15oldMeshFileNameEv(
    const ScatterSeriesRenderCache *self) {
  return new QString(self->oldMeshFileName());
}

//  void ScatterSeriesRenderCache::setOldMeshFileName(const QString
//      &meshFileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN24ScatterSeriesRenderCache18setOldMeshFileNameERK7QString(
    ScatterSeriesRenderCache *self,
    const QString *meshFileName) {
  self->setOldMeshFileName(*meshFileName);
}

//  void ScatterSeriesRenderCache::setBufferObject(ScatterObjectBufferHelper
//      *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN24ScatterSeriesRenderCache15setBufferObjectEP25ScatterObjectBufferHelper(
    ScatterSeriesRenderCache *self,
    ScatterObjectBufferHelper *object) {
  self->setBufferObject(object);
}

//  ScatterObjectBufferHelper *ScatterSeriesRenderCache::bufferObject() const
extern "C" Q_DECL_EXPORT
ScatterObjectBufferHelper *ritual_ZNK24ScatterSeriesRenderCache12bufferObjectEv(
    const ScatterSeriesRenderCache *self) {
  return self->bufferObject();
}

//  void ScatterSeriesRenderCache::setBufferPoints(ScatterPointBufferHelper
//      *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN24ScatterSeriesRenderCache15setBufferPointsEP24ScatterPointBufferHelper(
    ScatterSeriesRenderCache *self,
    ScatterPointBufferHelper *object) {
  self->setBufferPoints(object);
}

//  ScatterPointBufferHelper *ScatterSeriesRenderCache::bufferPoints() const
extern "C" Q_DECL_EXPORT
ScatterPointBufferHelper *ritual_ZNK24ScatterSeriesRenderCache12bufferPointsEv(
    const ScatterSeriesRenderCache *self) {
  return self->bufferPoints();
}

//  QList<int> &ScatterSeriesRenderCache::updateIndices()
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZN24ScatterSeriesRenderCache13updateIndicesEv(
    ScatterSeriesRenderCache *self) {
  return &(self->updateIndices());
}

//  QList<int> &ScatterSeriesRenderCache::bufferIndices()
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZN24ScatterSeriesRenderCache13bufferIndicesEv(
    ScatterSeriesRenderCache *self) {
  return &(self->bufferIndices());
}

//  void ScatterSeriesRenderCache::setVisibilityChanged(bool changed)
extern "C" Q_DECL_EXPORT
void ritual_ZN24ScatterSeriesRenderCache20setVisibilityChangedEb(
    ScatterSeriesRenderCache *self,
    bool changed) {
  self->setVisibilityChanged(changed);
}

//  bool ScatterSeriesRenderCache::visibilityChanged() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24ScatterSeriesRenderCache17visibilityChangedEv(
    const ScatterSeriesRenderCache *self) {
  return self->visibilityChanged();
}

//  a Python function taken by a CuteScatterSeriesRenderCache, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_ScatterSeriesRenderCache(
    ScatterSeriesRenderCache *self,
    const char *key,
    void *call) {
  return static_cast<CuteScatterSeriesRenderCache *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtDataVisualization/6.12.0/QtDataVisualization/private/scatterrenderitem_p.h>
#include <QtCore/qlist.h>

//  reads the data member ScatterRenderItemArray
//      ScatterSeriesRenderCache::m_renderArray
extern "C" Q_DECL_EXPORT
QList<ScatterRenderItem> *ritual_get_24ScatterSeriesRenderCache13m_renderArray(
    ScatterSeriesRenderCache *self) {
  return &self->m_renderArray;
}

//  writes the data member ScatterRenderItemArray
//      ScatterSeriesRenderCache::m_renderArray
extern "C" Q_DECL_EXPORT
void ritual_set_24ScatterSeriesRenderCache13m_renderArray(
    ScatterSeriesRenderCache *self,
    const QList<ScatterRenderItem> *value) {
  self->m_renderArray = *value;
}

//  reads the data member float ScatterSeriesRenderCache::m_itemSize
extern "C" Q_DECL_EXPORT
float ritual_get_24ScatterSeriesRenderCache10m_itemSize(
    ScatterSeriesRenderCache *self) {
  return self->m_itemSize;
}

//  writes the data member float ScatterSeriesRenderCache::m_itemSize
extern "C" Q_DECL_EXPORT
void ritual_set_24ScatterSeriesRenderCache10m_itemSize(
    ScatterSeriesRenderCache *self,
    float value) {
  self->m_itemSize = value;
}

//  reads the data member int
//      ScatterSeriesRenderCache::m_selectionIndexOffset
extern "C" Q_DECL_EXPORT
int ritual_get_24ScatterSeriesRenderCache22m_selectionIndexOffset(
    ScatterSeriesRenderCache *self) {
  return self->m_selectionIndexOffset;
}

//  writes the data member int
//      ScatterSeriesRenderCache::m_selectionIndexOffset
extern "C" Q_DECL_EXPORT
void ritual_set_24ScatterSeriesRenderCache22m_selectionIndexOffset(
    ScatterSeriesRenderCache *self,
    int value) {
  self->m_selectionIndexOffset = value;
}

//  reads the data member bool ScatterSeriesRenderCache::m_staticBufferDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_24ScatterSeriesRenderCache19m_staticBufferDirty(
    ScatterSeriesRenderCache *self) {
  return self->m_staticBufferDirty;
}

//  writes the data member bool ScatterSeriesRenderCache::m_staticBufferDirty
extern "C" Q_DECL_EXPORT
void ritual_set_24ScatterSeriesRenderCache19m_staticBufferDirty(
    ScatterSeriesRenderCache *self,
    bool value) {
  self->m_staticBufferDirty = value;
}

//  reads the data member int ScatterSeriesRenderCache::m_oldRenderArraySize
extern "C" Q_DECL_EXPORT
int ritual_get_24ScatterSeriesRenderCache20m_oldRenderArraySize(
    ScatterSeriesRenderCache *self) {
  return self->m_oldRenderArraySize;
}

//  writes the data member int ScatterSeriesRenderCache::m_oldRenderArraySize
extern "C" Q_DECL_EXPORT
void ritual_set_24ScatterSeriesRenderCache20m_oldRenderArraySize(
    ScatterSeriesRenderCache *self,
    int value) {
  self->m_oldRenderArraySize = value;
}

//  reads the data member QString ScatterSeriesRenderCache::m_oldMeshFileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_24ScatterSeriesRenderCache17m_oldMeshFileName(
    ScatterSeriesRenderCache *self) {
  return new QString(self->m_oldMeshFileName);
}

//  writes the data member QString
//      ScatterSeriesRenderCache::m_oldMeshFileName
extern "C" Q_DECL_EXPORT
void ritual_set_24ScatterSeriesRenderCache17m_oldMeshFileName(
    ScatterSeriesRenderCache *self,
    const QString *value) {
  self->m_oldMeshFileName = *value;
}

//  reads the data member ScatterObjectBufferHelper *
//      ScatterSeriesRenderCache::m_scatterBufferObj
extern "C" Q_DECL_EXPORT
ScatterObjectBufferHelper *ritual_get_24ScatterSeriesRenderCache18m_scatterBufferObj(
    ScatterSeriesRenderCache *self) {
  return self->m_scatterBufferObj;
}

//  writes the data member ScatterObjectBufferHelper *
//      ScatterSeriesRenderCache::m_scatterBufferObj
extern "C" Q_DECL_EXPORT
void ritual_set_24ScatterSeriesRenderCache18m_scatterBufferObj(
    ScatterSeriesRenderCache *self,
    ScatterObjectBufferHelper *value) {
  self->m_scatterBufferObj = value;
}

//  reads the data member ScatterPointBufferHelper *
//      ScatterSeriesRenderCache::m_scatterBufferPoints
extern "C" Q_DECL_EXPORT
ScatterPointBufferHelper *ritual_get_24ScatterSeriesRenderCache21m_scatterBufferPoints(
    ScatterSeriesRenderCache *self) {
  return self->m_scatterBufferPoints;
}

//  writes the data member ScatterPointBufferHelper *
//      ScatterSeriesRenderCache::m_scatterBufferPoints
extern "C" Q_DECL_EXPORT
void ritual_set_24ScatterSeriesRenderCache21m_scatterBufferPoints(
    ScatterSeriesRenderCache *self,
    ScatterPointBufferHelper *value) {
  self->m_scatterBufferPoints = value;
}

//  reads the data member QList<int>
//      ScatterSeriesRenderCache::m_updateIndices
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_24ScatterSeriesRenderCache15m_updateIndices(
    ScatterSeriesRenderCache *self) {
  return &self->m_updateIndices;
}

//  writes the data member QList<int>
//      ScatterSeriesRenderCache::m_updateIndices
extern "C" Q_DECL_EXPORT
void ritual_set_24ScatterSeriesRenderCache15m_updateIndices(
    ScatterSeriesRenderCache *self,
    const QList<int> *value) {
  self->m_updateIndices = *value;
}

//  reads the data member QList<int>
//      ScatterSeriesRenderCache::m_bufferIndices
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_24ScatterSeriesRenderCache15m_bufferIndices(
    ScatterSeriesRenderCache *self) {
  return &self->m_bufferIndices;
}

//  writes the data member QList<int>
//      ScatterSeriesRenderCache::m_bufferIndices
extern "C" Q_DECL_EXPORT
void ritual_set_24ScatterSeriesRenderCache15m_bufferIndices(
    ScatterSeriesRenderCache *self,
    const QList<int> *value) {
  self->m_bufferIndices = *value;
}

//  reads the data member bool ScatterSeriesRenderCache::m_visibilityChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24ScatterSeriesRenderCache19m_visibilityChanged(
    ScatterSeriesRenderCache *self) {
  return self->m_visibilityChanged;
}

//  writes the data member bool ScatterSeriesRenderCache::m_visibilityChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24ScatterSeriesRenderCache19m_visibilityChanged(
    ScatterSeriesRenderCache *self,
    bool value) {
  self->m_visibilityChanged = value;
}
