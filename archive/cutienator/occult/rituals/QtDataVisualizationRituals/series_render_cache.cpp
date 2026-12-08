//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/seriesrendercache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/seriesrendercache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qquaternion.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qimage.h>
#include <QtCore/qstring.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from ../qtdatavis3d/src/datavisualization/engine/seriesrendercache.cpp, line 30, as _ZN17SeriesRenderCacheD2Ev
inline SeriesRenderCache::~SeriesRenderCache()
{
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

//  A SeriesRenderCache that Python can take functions over in. Every SeriesRenderCache
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteSeriesRenderCacheCall0)(const void *, bool, int *);
typedef void (*CuteSeriesRenderCacheCall1)(const void *, TextureHelper *, int *);
class CuteSeriesRenderCache : public SeriesRenderCache {
public:
  using SeriesRenderCache::SeriesRenderCache;
  CuteSeriesRenderCache(const SeriesRenderCache & other) : SeriesRenderCache(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17SeriesRenderCache8populateEb")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17SeriesRenderCache7cleanupEP13TextureHelper")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void SeriesRenderCache::populate(bool newSeries)
  void populate(bool newSeries) override {
    if (taken[0]) {
      int handled = 0;
      CuteSeriesRenderCacheCall0 call = reinterpret_cast<CuteSeriesRenderCacheCall0>(taken[0]);
      call(this, newSeries, &handled);
      if (handled) return;
    }
    SeriesRenderCache::populate(newSeries);
  }

  //  void SeriesRenderCache::cleanup(TextureHelper *texHelper)
  void cleanup(TextureHelper *texHelper) override {
    if (taken[1]) {
      int handled = 0;
      CuteSeriesRenderCacheCall1 call = reinterpret_cast<CuteSeriesRenderCacheCall1>(taken[1]);
      call(this, texHelper, &handled);
      if (handled) return;
    }
    SeriesRenderCache::cleanup(texHelper);
  }
};

//  SeriesRenderCache::~SeriesRenderCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN17SeriesRenderCacheD1Ev(SeriesRenderCache *self) {
  delete self;
}

//  void SeriesRenderCache::populate(bool newSeries)
extern "C" Q_DECL_EXPORT
void ritual_ZN17SeriesRenderCache8populateEb(
    SeriesRenderCache *self,
    bool newSeries) {
  self->populate(newSeries);
}

//  void SeriesRenderCache::cleanup(TextureHelper *texHelper)
extern "C" Q_DECL_EXPORT
void ritual_ZN17SeriesRenderCache7cleanupEP13TextureHelper(
    SeriesRenderCache *self,
    TextureHelper *texHelper) {
  self->cleanup(texHelper);
}

//  QAbstract3DSeries *SeriesRenderCache::series() const
extern "C" Q_DECL_EXPORT
QAbstract3DSeries *ritual_ZNK17SeriesRenderCache6seriesEv(
    const SeriesRenderCache *self) {
  return self->series();
}

//  const QAbstract3DSeries::Mesh &SeriesRenderCache::mesh() const
extern "C" Q_DECL_EXPORT
const QAbstract3DSeries::Mesh *ritual_ZNK17SeriesRenderCache4meshEv(
    const SeriesRenderCache *self) {
  return &(self->mesh());
}

//  const QQuaternion &SeriesRenderCache::meshRotation() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK17SeriesRenderCache12meshRotationEv(
    const SeriesRenderCache *self) {
  return new QQuaternion(self->meshRotation());
}

//  void SeriesRenderCache::setMeshRotation(const QQuaternion &rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN17SeriesRenderCache15setMeshRotationERK11QQuaternion(
    SeriesRenderCache *self,
    const QQuaternion *rotation) {
  self->setMeshRotation(*rotation);
}

//  ObjectHelper *SeriesRenderCache::object() const
extern "C" Q_DECL_EXPORT
ObjectHelper *ritual_ZNK17SeriesRenderCache6objectEv(
    const SeriesRenderCache *self) {
  return self->object();
}

//  const Q3DTheme::ColorStyle &SeriesRenderCache::colorStyle() const
extern "C" Q_DECL_EXPORT
const Q3DTheme::ColorStyle *ritual_ZNK17SeriesRenderCache10colorStyleEv(
    const SeriesRenderCache *self) {
  return &(self->colorStyle());
}

//  const QVector4D &SeriesRenderCache::baseColor() const
extern "C" Q_DECL_EXPORT
QVector4D *ritual_ZNK17SeriesRenderCache9baseColorEv(
    const SeriesRenderCache *self) {
  return new QVector4D(self->baseColor());
}

//  const GLuint &SeriesRenderCache::baseUniformTexture() const
extern "C" Q_DECL_EXPORT
GLuint ritual_ZNK17SeriesRenderCache18baseUniformTextureEv(
    const SeriesRenderCache *self) {
  return self->baseUniformTexture();
}

//  const GLuint &SeriesRenderCache::baseGradientTexture() const
extern "C" Q_DECL_EXPORT
GLuint ritual_ZNK17SeriesRenderCache19baseGradientTextureEv(
    const SeriesRenderCache *self) {
  return self->baseGradientTexture();
}

//  const QImage &SeriesRenderCache::gradientImage() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK17SeriesRenderCache13gradientImageEv(
    const SeriesRenderCache *self) {
  return new QImage(self->gradientImage());
}

//  const QVector4D &SeriesRenderCache::singleHighlightColor() const
extern "C" Q_DECL_EXPORT
QVector4D *ritual_ZNK17SeriesRenderCache20singleHighlightColorEv(
    const SeriesRenderCache *self) {
  return new QVector4D(self->singleHighlightColor());
}

//  const GLuint &SeriesRenderCache::singleHighlightGradientTexture() const
extern "C" Q_DECL_EXPORT
GLuint ritual_ZNK17SeriesRenderCache30singleHighlightGradientTextureEv(
    const SeriesRenderCache *self) {
  return self->singleHighlightGradientTexture();
}

//  const QVector4D &SeriesRenderCache::multiHighlightColor() const
extern "C" Q_DECL_EXPORT
QVector4D *ritual_ZNK17SeriesRenderCache19multiHighlightColorEv(
    const SeriesRenderCache *self) {
  return new QVector4D(self->multiHighlightColor());
}

//  const GLuint &SeriesRenderCache::multiHighlightGradientTexture() const
extern "C" Q_DECL_EXPORT
GLuint ritual_ZNK17SeriesRenderCache29multiHighlightGradientTextureEv(
    const SeriesRenderCache *self) {
  return self->multiHighlightGradientTexture();
}

//  const QString &SeriesRenderCache::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17SeriesRenderCache4nameEv(
    const SeriesRenderCache *self) {
  return new QString(self->name());
}

//  const QString &SeriesRenderCache::itemLabel() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17SeriesRenderCache9itemLabelEv(
    const SeriesRenderCache *self) {
  return new QString(self->itemLabel());
}

//  void SeriesRenderCache::setValid(bool valid)
extern "C" Q_DECL_EXPORT
void ritual_ZN17SeriesRenderCache8setValidEb(
    SeriesRenderCache *self,
    bool valid) {
  self->setValid(valid);
}

//  bool SeriesRenderCache::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17SeriesRenderCache7isValidEv(const SeriesRenderCache *self) {
  return self->isValid();
}

//  bool SeriesRenderCache::isVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17SeriesRenderCache9isVisibleEv(
    const SeriesRenderCache *self) {
  return self->isVisible();
}

//  void SeriesRenderCache::setDataDirty(bool state)
extern "C" Q_DECL_EXPORT
void ritual_ZN17SeriesRenderCache12setDataDirtyEb(
    SeriesRenderCache *self,
    bool state) {
  self->setDataDirty(state);
}

//  bool SeriesRenderCache::dataDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17SeriesRenderCache9dataDirtyEv(
    const SeriesRenderCache *self) {
  return self->dataDirty();
}

//  void SeriesRenderCache::setStaticObjectUVDirty(bool state)
extern "C" Q_DECL_EXPORT
void ritual_ZN17SeriesRenderCache22setStaticObjectUVDirtyEb(
    SeriesRenderCache *self,
    bool state) {
  self->setStaticObjectUVDirty(state);
}

//  bool SeriesRenderCache::staticObjectUVDirty()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17SeriesRenderCache19staticObjectUVDirtyEv(
    SeriesRenderCache *self) {
  return self->staticObjectUVDirty();
}

//  a Python function taken by a CuteSeriesRenderCache, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_SeriesRenderCache(
    SeriesRenderCache *self,
    const char *key,
    void *call) {
  return static_cast<CuteSeriesRenderCache *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QAbstract3DSeries * SeriesRenderCache::m_series
extern "C" Q_DECL_EXPORT
QAbstract3DSeries *ritual_get_17SeriesRenderCache8m_series(
    SeriesRenderCache *self) {
  return self->m_series;
}

//  writes the data member QAbstract3DSeries * SeriesRenderCache::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache8m_series(
    SeriesRenderCache *self,
    QAbstract3DSeries *value) {
  self->m_series = value;
}

//  reads the data member ObjectHelper * SeriesRenderCache::m_object
extern "C" Q_DECL_EXPORT
ObjectHelper *ritual_get_17SeriesRenderCache8m_object(
    SeriesRenderCache *self) {
  return self->m_object;
}

//  writes the data member ObjectHelper * SeriesRenderCache::m_object
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache8m_object(
    SeriesRenderCache *self,
    ObjectHelper *value) {
  self->m_object = value;
}

//  reads the data member QAbstract3DSeries::Mesh SeriesRenderCache::m_mesh
extern "C" Q_DECL_EXPORT
QAbstract3DSeries::Mesh ritual_get_17SeriesRenderCache6m_mesh(
    SeriesRenderCache *self) {
  return self->m_mesh;
}

//  writes the data member QAbstract3DSeries::Mesh SeriesRenderCache::m_mesh
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache6m_mesh(
    SeriesRenderCache *self,
    QAbstract3DSeries::Mesh value) {
  self->m_mesh = value;
}

//  reads the data member QQuaternion SeriesRenderCache::m_meshRotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_17SeriesRenderCache14m_meshRotation(
    SeriesRenderCache *self) {
  return &self->m_meshRotation;
}

//  writes the data member QQuaternion SeriesRenderCache::m_meshRotation
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache14m_meshRotation(
    SeriesRenderCache *self,
    const QQuaternion *value) {
  self->m_meshRotation = *value;
}

//  reads the data member Q3DTheme::ColorStyle
//      SeriesRenderCache::m_colorStyle
extern "C" Q_DECL_EXPORT
Q3DTheme::ColorStyle ritual_get_17SeriesRenderCache12m_colorStyle(
    SeriesRenderCache *self) {
  return self->m_colorStyle;
}

//  writes the data member Q3DTheme::ColorStyle
//      SeriesRenderCache::m_colorStyle
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache12m_colorStyle(
    SeriesRenderCache *self,
    Q3DTheme::ColorStyle value) {
  self->m_colorStyle = value;
}

//  reads the data member QVector4D SeriesRenderCache::m_baseColor
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_17SeriesRenderCache11m_baseColor(
    SeriesRenderCache *self) {
  return &self->m_baseColor;
}

//  writes the data member QVector4D SeriesRenderCache::m_baseColor
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache11m_baseColor(
    SeriesRenderCache *self,
    const QVector4D *value) {
  self->m_baseColor = *value;
}

//  reads the data member GLuint SeriesRenderCache::m_baseUniformTexture
extern "C" Q_DECL_EXPORT
GLuint ritual_get_17SeriesRenderCache20m_baseUniformTexture(
    SeriesRenderCache *self) {
  return self->m_baseUniformTexture;
}

//  writes the data member GLuint SeriesRenderCache::m_baseUniformTexture
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache20m_baseUniformTexture(
    SeriesRenderCache *self,
    GLuint value) {
  self->m_baseUniformTexture = value;
}

//  reads the data member GLuint SeriesRenderCache::m_baseGradientTexture
extern "C" Q_DECL_EXPORT
GLuint ritual_get_17SeriesRenderCache21m_baseGradientTexture(
    SeriesRenderCache *self) {
  return self->m_baseGradientTexture;
}

//  writes the data member GLuint SeriesRenderCache::m_baseGradientTexture
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache21m_baseGradientTexture(
    SeriesRenderCache *self,
    GLuint value) {
  self->m_baseGradientTexture = value;
}

//  reads the data member QImage SeriesRenderCache::m_gradientImage
extern "C" Q_DECL_EXPORT
QImage *ritual_get_17SeriesRenderCache15m_gradientImage(
    SeriesRenderCache *self) {
  return &self->m_gradientImage;
}

//  writes the data member QImage SeriesRenderCache::m_gradientImage
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache15m_gradientImage(
    SeriesRenderCache *self,
    const QImage *value) {
  self->m_gradientImage = *value;
}

//  reads the data member QVector4D SeriesRenderCache::m_singleHighlightColor
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_17SeriesRenderCache22m_singleHighlightColor(
    SeriesRenderCache *self) {
  return &self->m_singleHighlightColor;
}

//  writes the data member QVector4D
//      SeriesRenderCache::m_singleHighlightColor
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache22m_singleHighlightColor(
    SeriesRenderCache *self,
    const QVector4D *value) {
  self->m_singleHighlightColor = *value;
}

//  reads the data member GLuint
//      SeriesRenderCache::m_singleHighlightGradientTexture
extern "C" Q_DECL_EXPORT
GLuint ritual_get_17SeriesRenderCache32m_singleHighlightGradientTexture(
    SeriesRenderCache *self) {
  return self->m_singleHighlightGradientTexture;
}

//  writes the data member GLuint
//      SeriesRenderCache::m_singleHighlightGradientTexture
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache32m_singleHighlightGradientTexture(
    SeriesRenderCache *self,
    GLuint value) {
  self->m_singleHighlightGradientTexture = value;
}

//  reads the data member QVector4D SeriesRenderCache::m_multiHighlightColor
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_17SeriesRenderCache21m_multiHighlightColor(
    SeriesRenderCache *self) {
  return &self->m_multiHighlightColor;
}

//  writes the data member QVector4D SeriesRenderCache::m_multiHighlightColor
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache21m_multiHighlightColor(
    SeriesRenderCache *self,
    const QVector4D *value) {
  self->m_multiHighlightColor = *value;
}

//  reads the data member GLuint
//      SeriesRenderCache::m_multiHighlightGradientTexture
extern "C" Q_DECL_EXPORT
GLuint ritual_get_17SeriesRenderCache31m_multiHighlightGradientTexture(
    SeriesRenderCache *self) {
  return self->m_multiHighlightGradientTexture;
}

//  writes the data member GLuint
//      SeriesRenderCache::m_multiHighlightGradientTexture
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache31m_multiHighlightGradientTexture(
    SeriesRenderCache *self,
    GLuint value) {
  self->m_multiHighlightGradientTexture = value;
}

//  reads the data member QString SeriesRenderCache::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_17SeriesRenderCache6m_name(SeriesRenderCache *self) {
  return new QString(self->m_name);
}

//  writes the data member QString SeriesRenderCache::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache6m_name(
    SeriesRenderCache *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QString SeriesRenderCache::m_itemLabel
extern "C" Q_DECL_EXPORT
QString *ritual_get_17SeriesRenderCache11m_itemLabel(
    SeriesRenderCache *self) {
  return new QString(self->m_itemLabel);
}

//  writes the data member QString SeriesRenderCache::m_itemLabel
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache11m_itemLabel(
    SeriesRenderCache *self,
    const QString *value) {
  self->m_itemLabel = *value;
}

//  reads the data member bool SeriesRenderCache::m_valid
extern "C" Q_DECL_EXPORT
bool ritual_get_17SeriesRenderCache7m_valid(SeriesRenderCache *self) {
  return self->m_valid;
}

//  writes the data member bool SeriesRenderCache::m_valid
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache7m_valid(
    SeriesRenderCache *self,
    bool value) {
  self->m_valid = value;
}

//  reads the data member bool SeriesRenderCache::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_17SeriesRenderCache9m_visible(SeriesRenderCache *self) {
  return self->m_visible;
}

//  writes the data member bool SeriesRenderCache::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache9m_visible(
    SeriesRenderCache *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member Abstract3DRenderer * SeriesRenderCache::m_renderer
extern "C" Q_DECL_EXPORT
Abstract3DRenderer *ritual_get_17SeriesRenderCache10m_renderer(
    SeriesRenderCache *self) {
  return self->m_renderer;
}

//  writes the data member Abstract3DRenderer * SeriesRenderCache::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache10m_renderer(
    SeriesRenderCache *self,
    Abstract3DRenderer *value) {
  self->m_renderer = value;
}

//  reads the data member bool SeriesRenderCache::m_objectDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_17SeriesRenderCache13m_objectDirty(SeriesRenderCache *self) {
  return self->m_objectDirty;
}

//  writes the data member bool SeriesRenderCache::m_objectDirty
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache13m_objectDirty(
    SeriesRenderCache *self,
    bool value) {
  self->m_objectDirty = value;
}

//  reads the data member bool SeriesRenderCache::m_staticObjectUVDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_17SeriesRenderCache21m_staticObjectUVDirty(
    SeriesRenderCache *self) {
  return self->m_staticObjectUVDirty;
}

//  writes the data member bool SeriesRenderCache::m_staticObjectUVDirty
extern "C" Q_DECL_EXPORT
void ritual_set_17SeriesRenderCache21m_staticObjectUVDirty(
    SeriesRenderCache *self,
    bool value) {
  self->m_staticObjectUVDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QAbstract3DSeries *, SeriesRenderCache *>: QHash<QAbstract3DSeries
//      *, SeriesRenderCache *>()
extern "C" Q_DECL_EXPORT
QHash<QAbstract3DSeries *, SeriesRenderCache *> *ritual_map_make_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr() {
  return new QHash<QAbstract3DSeries *, SeriesRenderCache *>();
}

//  QHash<QAbstract3DSeries *, SeriesRenderCache *>: insert(const Key &key,
//      const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr(
    QHash<QAbstract3DSeries *, SeriesRenderCache *> *self,
    QAbstract3DSeries *key,
    SeriesRenderCache *value) {
  self->insert(key, value);
}

//  QHash<QAbstract3DSeries *, SeriesRenderCache *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr(
    const QHash<QAbstract3DSeries *, SeriesRenderCache *> *self) {
  return self->size();
}

//  QHash<QAbstract3DSeries *, SeriesRenderCache *>: the key at a place
extern "C" Q_DECL_EXPORT
QAbstract3DSeries *ritual_map_key_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr(
    const QHash<QAbstract3DSeries *, SeriesRenderCache *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QAbstract3DSeries *, SeriesRenderCache *>: the value at a place
extern "C" Q_DECL_EXPORT
SeriesRenderCache *ritual_map_value_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr(
    const QHash<QAbstract3DSeries *, SeriesRenderCache *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QAbstract3DSeries *, SeriesRenderCache *>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr(
    const QHash<QAbstract3DSeries *, SeriesRenderCache *> *self,
    QAbstract3DSeries *key) {
  return self->contains(key);
}

//  QHash<QAbstract3DSeries *, SeriesRenderCache *>: value(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
SeriesRenderCache *ritual_map_get_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr(
    const QHash<QAbstract3DSeries *, SeriesRenderCache *> *self,
    QAbstract3DSeries *key) {
  return self->value(key);
}

//  QHash<QAbstract3DSeries *, SeriesRenderCache *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr(
    QHash<QAbstract3DSeries *, SeriesRenderCache *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHash<QAbstract3DSeries *, SeriesRenderCache *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QAbstract3DSeries *, SeriesRenderCache *>>());
}

//  the QMetaAssociation of QHash<QAbstract3DSeries *, SeriesRenderCache *>,
//      as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QAbstract3DSeries_ptr_SeriesRenderCache_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QAbstract3DSeries *, SeriesRenderCache *>>());
}
