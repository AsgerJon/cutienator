//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/customrenderitem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/customrenderitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/abstractrenderitem_p.h>
#include <QtDataVisualization/private/customrenderitem_p.h>
#include <QtDataVisualization/private/meshloader_p.h>
#include <QtDataVisualization/private/vertexindexer_p.h>
#include <QtDataVisualization/private/objecthelper_p.h>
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

//  from ../qtdatavis3d/src/datavisualization/data/abstractrenderitem.cpp, line 8, as _ZN18AbstractRenderItemC2Ev
inline AbstractRenderItem::AbstractRenderItem()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 40, as _ZN16CustomRenderItemD1Ev
inline CustomRenderItem::~CustomRenderItem()
{
    ObjectHelper::releaseObjectHelper(m_renderer, m_object);
}

//  from ../qtdatavis3d/src/datavisualization/utils/objecthelper.cpp, line 28, as _ZN12ObjectHelper17resetObjectHelperEPK18Abstract3DRendererRPS_RK7QString
inline void ObjectHelper::resetObjectHelper(const Abstract3DRenderer *cacheId, ObjectHelper *&obj,
                                     const QString &meshFile)
{
    Q_ASSERT(cacheId);

    if (obj) {
        const QString &oldFile = obj->objectFile();
        if (meshFile == oldFile)
            return; // same file, do nothing
        releaseObjectHelper(cacheId, obj);
    }
    obj = getObjectHelper(cacheId, meshFile);
}

//  from ../qtdatavis3d/src/datavisualization/data/abstractrenderitem.cpp, line 18, as _ZN18AbstractRenderItemD2Ev
inline AbstractRenderItem::~AbstractRenderItem()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 51, as _ZN16CustomRenderItem13setColorTableERK5QListIjE
inline void CustomRenderItem::setColorTable(const QList<QRgb> &colors)
{
    m_colorTable.resize(256);
    for (int i = 0; i < 256; i++) {
        if (i < colors.size()) {
            const QRgb &rgb = colors.at(i);
            m_colorTable[i] = QVector4D(float(qRed(rgb)) / 255.0f,
                                        float(qGreen(rgb)) / 255.0f,
                                        float(qBlue(rgb)) / 255.0f,
                                        float(qAlpha(rgb)) / 255.0f);
        } else {
            m_colorTable[i] = QVector4D(0.0f, 0.0f, 0.0f, 0.0f);
        }
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 67, as _ZN16CustomRenderItem12setMinBoundsERK9QVector3D
inline void CustomRenderItem::setMinBounds(const QVector3D &bounds)
{
    m_minBounds = bounds;
    m_minBoundsNormal = m_minBounds;
    m_minBoundsNormal.setY(-m_minBoundsNormal.y());
    m_minBoundsNormal.setZ(-m_minBoundsNormal.z());
    m_minBoundsNormal = 0.5f * (m_minBoundsNormal + oneVector);
}

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 76, as _ZN16CustomRenderItem12setMaxBoundsERK9QVector3D
inline void CustomRenderItem::setMaxBounds(const QVector3D &bounds)
{
    m_maxBounds = bounds;
    m_maxBoundsNormal = m_maxBounds;
    m_maxBoundsNormal.setY(-m_maxBoundsNormal.y());
    m_maxBoundsNormal.setZ(-m_maxBoundsNormal.z());
    m_maxBoundsNormal = 0.5f * (m_maxBoundsNormal + oneVector);
}

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 85, as _ZN16CustomRenderItem18setSliceFrameColorERK6QColor
inline void CustomRenderItem::setSliceFrameColor(const QColor &color)
{
    const QRgb &rgb = color.rgba();
    m_sliceFrameColor = QVector4D(float(qRed(rgb)) / 255.0f,
                                  float(qGreen(rgb)) / 255.0f,
                                  float(qBlue(rgb)) / 255.0f,
                                  float(1.0f)); // Alpha not supported for frames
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

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 8, as _ZN16CustomRenderItemC1Ev
inline CustomRenderItem::CustomRenderItem()
    : AbstractRenderItem(),
      m_texture(0),
      m_positionAbsolute(false),
      m_scalingAbsolute(true),
      m_object(0),
      m_needBlend(true),
      m_visible(true),
      m_valid(true),
      m_index(0),
      m_shadowCasting(false),
      m_isFacingCamera(false),
      m_item(0),
      m_renderer(0),
      m_labelItem(false),
      m_textureWidth(0),
      m_textureHeight(0),
      m_textureDepth(0),
      m_isVolume(false),
      m_textureFormat(QImage::Format_ARGB32),
      m_sliceIndexX(-1),
      m_sliceIndexY(-1),
      m_sliceIndexZ(-1),
      m_alphaMultiplier(1.0f),
      m_preserveOpacity(true),
      m_useHighDefShader(true),
      m_drawSlices(false),
      m_drawSliceFrames(false)

{
}
//  -----------------------------------------------------------------------

//  CustomRenderItem::~CustomRenderItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItemD1Ev(CustomRenderItem *self) {
  delete self;
}

//  void CustomRenderItem::setTexture(GLuint texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem10setTextureEj(
    CustomRenderItem *self,
    GLuint texture) {
  self->setTexture(texture);
}

//  GLuint CustomRenderItem::texture() const
extern "C" Q_DECL_EXPORT
GLuint ritual_ZNK16CustomRenderItem7textureEv(const CustomRenderItem *self) {
  return self->texture();
}

//  ObjectHelper *CustomRenderItem::mesh() const
extern "C" Q_DECL_EXPORT
ObjectHelper *ritual_ZNK16CustomRenderItem4meshEv(
    const CustomRenderItem *self) {
  return self->mesh();
}

//  void CustomRenderItem::setScaling(const QVector3D &scaling)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem10setScalingERK9QVector3D(
    CustomRenderItem *self,
    const QVector3D *scaling) {
  self->setScaling(*scaling);
}

//  const QVector3D &CustomRenderItem::scaling() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem7scalingEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->scaling());
}

//  void CustomRenderItem::setOrigScaling(const QVector3D &scaling)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem14setOrigScalingERK9QVector3D(
    CustomRenderItem *self,
    const QVector3D *scaling) {
  self->setOrigScaling(*scaling);
}

//  const QVector3D &CustomRenderItem::origScaling() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem11origScalingEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->origScaling());
}

//  void CustomRenderItem::setPosition(const QVector3D &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem11setPositionERK9QVector3D(
    CustomRenderItem *self,
    const QVector3D *position) {
  self->setPosition(*position);
}

//  const QVector3D &CustomRenderItem::position() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem8positionEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->position());
}

//  void CustomRenderItem::setOrigPosition(const QVector3D &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem15setOrigPositionERK9QVector3D(
    CustomRenderItem *self,
    const QVector3D *position) {
  self->setOrigPosition(*position);
}

//  const QVector3D &CustomRenderItem::origPosition() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem12origPositionEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->origPosition());
}

//  void CustomRenderItem::setPositionAbsolute(bool absolute)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem19setPositionAbsoluteEb(
    CustomRenderItem *self,
    bool absolute) {
  self->setPositionAbsolute(absolute);
}

//  bool CustomRenderItem::isPositionAbsolute() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem18isPositionAbsoluteEv(
    const CustomRenderItem *self) {
  return self->isPositionAbsolute();
}

//  void CustomRenderItem::setScalingAbsolute(bool absolute)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem18setScalingAbsoluteEb(
    CustomRenderItem *self,
    bool absolute) {
  self->setScalingAbsolute(absolute);
}

//  bool CustomRenderItem::isScalingAbsolute() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem17isScalingAbsoluteEv(
    const CustomRenderItem *self) {
  return self->isScalingAbsolute();
}

//  void CustomRenderItem::setBlendNeeded(bool blend)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem14setBlendNeededEb(
    CustomRenderItem *self,
    bool blend) {
  self->setBlendNeeded(blend);
}

//  bool CustomRenderItem::isBlendNeeded() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem13isBlendNeededEv(
    const CustomRenderItem *self) {
  return self->isBlendNeeded();
}

//  void CustomRenderItem::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem10setVisibleEb(
    CustomRenderItem *self,
    bool visible) {
  self->setVisible(visible);
}

//  bool CustomRenderItem::isVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem9isVisibleEv(const CustomRenderItem *self) {
  return self->isVisible();
}

//  void CustomRenderItem::setItemPointer(QCustom3DItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem14setItemPointerEP13QCustom3DItem(
    CustomRenderItem *self,
    QCustom3DItem *item) {
  self->setItemPointer(item);
}

//  QCustom3DItem *CustomRenderItem::itemPointer() const
extern "C" Q_DECL_EXPORT
QCustom3DItem *ritual_ZNK16CustomRenderItem11itemPointerEv(
    const CustomRenderItem *self) {
  return self->itemPointer();
}

//  void CustomRenderItem::setValid(bool valid)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem8setValidEb(
    CustomRenderItem *self,
    bool valid) {
  self->setValid(valid);
}

//  bool CustomRenderItem::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem7isValidEv(const CustomRenderItem *self) {
  return self->isValid();
}

//  void CustomRenderItem::setIndex(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem8setIndexEi(
    CustomRenderItem *self,
    int index) {
  self->setIndex(index);
}

//  int CustomRenderItem::index() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16CustomRenderItem5indexEv(const CustomRenderItem *self) {
  return self->index();
}

//  void CustomRenderItem::setShadowCasting(bool shadowCasting)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem16setShadowCastingEb(
    CustomRenderItem *self,
    bool shadowCasting) {
  self->setShadowCasting(shadowCasting);
}

//  bool CustomRenderItem::isShadowCasting() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem15isShadowCastingEv(
    const CustomRenderItem *self) {
  return self->isShadowCasting();
}

//  void CustomRenderItem::setFacingCamera(bool facing)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem15setFacingCameraEb(
    CustomRenderItem *self,
    bool facing) {
  self->setFacingCamera(facing);
}

//  bool CustomRenderItem::isFacingCamera() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem14isFacingCameraEv(
    const CustomRenderItem *self) {
  return self->isFacingCamera();
}

//  void CustomRenderItem::setRenderer(Abstract3DRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem11setRendererEP18Abstract3DRenderer(
    CustomRenderItem *self,
    Abstract3DRenderer *renderer) {
  self->setRenderer(renderer);
}

//  void CustomRenderItem::setLabelItem(bool isLabel)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem12setLabelItemEb(
    CustomRenderItem *self,
    bool isLabel) {
  self->setLabelItem(isLabel);
}

//  bool CustomRenderItem::isLabel() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem7isLabelEv(const CustomRenderItem *self) {
  return self->isLabel();
}

//  void CustomRenderItem::setTextureWidth(int width)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem15setTextureWidthEi(
    CustomRenderItem *self,
    int width) {
  self->setTextureWidth(width);
}

//  int CustomRenderItem::textureWidth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16CustomRenderItem12textureWidthEv(
    const CustomRenderItem *self) {
  return self->textureWidth();
}

//  void CustomRenderItem::setTextureHeight(int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem16setTextureHeightEi(
    CustomRenderItem *self,
    int height) {
  self->setTextureHeight(height);
}

//  int CustomRenderItem::textureHeight() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16CustomRenderItem13textureHeightEv(
    const CustomRenderItem *self) {
  return self->textureHeight();
}

//  void CustomRenderItem::setTextureDepth(int depth)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem15setTextureDepthEi(
    CustomRenderItem *self,
    int depth) {
  self->setTextureDepth(depth);
}

//  int CustomRenderItem::textureDepth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16CustomRenderItem12textureDepthEv(
    const CustomRenderItem *self) {
  return self->textureDepth();
}

//  int CustomRenderItem::textureSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16CustomRenderItem11textureSizeEv(
    const CustomRenderItem *self) {
  return self->textureSize();
}

//  void CustomRenderItem::setColorTable(const QList<QVector4D> &colors)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem13setColorTableERK5QListI9QVector4DE(
    CustomRenderItem *self,
    const QList<QVector4D> *colors) {
  self->setColorTable(*colors);
}

//  void CustomRenderItem::setColorTable(const QList<QRgb> &colors)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem13setColorTableERK5QListIjE(
    CustomRenderItem *self,
    const QList<QRgb> *colors) {
  self->setColorTable(*colors);
}

//  const QList<QVector4D> &CustomRenderItem::colorTable() const
extern "C" Q_DECL_EXPORT
QList<QVector4D> *ritual_ZNK16CustomRenderItem10colorTableEv(
    const CustomRenderItem *self) {
  return new QList<QVector4D>(self->colorTable());
}

//  void CustomRenderItem::setVolume(bool volume)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem9setVolumeEb(
    CustomRenderItem *self,
    bool volume) {
  self->setVolume(volume);
}

//  bool CustomRenderItem::isVolume() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem8isVolumeEv(const CustomRenderItem *self) {
  return self->isVolume();
}

//  void CustomRenderItem::setTextureFormat(QImage::Format format)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem16setTextureFormatEN6QImage6FormatE(
    CustomRenderItem *self,
    QImage::Format format) {
  self->setTextureFormat(format);
}

//  QImage::Format CustomRenderItem::textureFormat() const
extern "C" Q_DECL_EXPORT
QImage::Format ritual_ZNK16CustomRenderItem13textureFormatEv(
    const CustomRenderItem *self) {
  return self->textureFormat();
}

//  void CustomRenderItem::setSliceIndexX(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem14setSliceIndexXEi(
    CustomRenderItem *self,
    int index) {
  self->setSliceIndexX(index);
}

//  void CustomRenderItem::setSliceIndexY(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem14setSliceIndexYEi(
    CustomRenderItem *self,
    int index) {
  self->setSliceIndexY(index);
}

//  void CustomRenderItem::setSliceIndexZ(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem14setSliceIndexZEi(
    CustomRenderItem *self,
    int index) {
  self->setSliceIndexZ(index);
}

//  const QVector3D &CustomRenderItem::sliceFractions() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem14sliceFractionsEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->sliceFractions());
}

//  int CustomRenderItem::sliceIndexX() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16CustomRenderItem11sliceIndexXEv(
    const CustomRenderItem *self) {
  return self->sliceIndexX();
}

//  int CustomRenderItem::sliceIndexY() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16CustomRenderItem11sliceIndexYEv(
    const CustomRenderItem *self) {
  return self->sliceIndexY();
}

//  int CustomRenderItem::sliceIndexZ() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16CustomRenderItem11sliceIndexZEv(
    const CustomRenderItem *self) {
  return self->sliceIndexZ();
}

//  void CustomRenderItem::setAlphaMultiplier(float mult)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem18setAlphaMultiplierEf(
    CustomRenderItem *self,
    float mult) {
  self->setAlphaMultiplier(mult);
}

//  float CustomRenderItem::alphaMultiplier() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16CustomRenderItem15alphaMultiplierEv(
    const CustomRenderItem *self) {
  return self->alphaMultiplier();
}

//  void CustomRenderItem::setPreserveOpacity(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem18setPreserveOpacityEb(
    CustomRenderItem *self,
    bool enable) {
  self->setPreserveOpacity(enable);
}

//  bool CustomRenderItem::preserveOpacity() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem15preserveOpacityEv(
    const CustomRenderItem *self) {
  return self->preserveOpacity();
}

//  void CustomRenderItem::setUseHighDefShader(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem19setUseHighDefShaderEb(
    CustomRenderItem *self,
    bool enable) {
  self->setUseHighDefShader(enable);
}

//  bool CustomRenderItem::useHighDefShader() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem16useHighDefShaderEv(
    const CustomRenderItem *self) {
  return self->useHighDefShader();
}

//  void CustomRenderItem::setMinBounds(const QVector3D &bounds)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem12setMinBoundsERK9QVector3D(
    CustomRenderItem *self,
    const QVector3D *bounds) {
  self->setMinBounds(*bounds);
}

//  const QVector3D &CustomRenderItem::minBounds() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem9minBoundsEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->minBounds());
}

//  void CustomRenderItem::setMaxBounds(const QVector3D &bounds)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem12setMaxBoundsERK9QVector3D(
    CustomRenderItem *self,
    const QVector3D *bounds) {
  self->setMaxBounds(*bounds);
}

//  const QVector3D &CustomRenderItem::maxBounds() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem9maxBoundsEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->maxBounds());
}

//  const QVector3D &CustomRenderItem::minBoundsNormal() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem15minBoundsNormalEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->minBoundsNormal());
}

//  const QVector3D &CustomRenderItem::maxBoundsNormal() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem15maxBoundsNormalEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->maxBoundsNormal());
}

//  void CustomRenderItem::setDrawSlices(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem13setDrawSlicesEb(
    CustomRenderItem *self,
    bool enable) {
  self->setDrawSlices(enable);
}

//  bool CustomRenderItem::drawSlices() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem10drawSlicesEv(
    const CustomRenderItem *self) {
  return self->drawSlices();
}

//  void CustomRenderItem::setDrawSliceFrames(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem18setDrawSliceFramesEb(
    CustomRenderItem *self,
    bool enable) {
  self->setDrawSliceFrames(enable);
}

//  bool CustomRenderItem::drawSliceFrames() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16CustomRenderItem15drawSliceFramesEv(
    const CustomRenderItem *self) {
  return self->drawSliceFrames();
}

//  void CustomRenderItem::setSliceFrameColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem18setSliceFrameColorERK6QColor(
    CustomRenderItem *self,
    const QColor *color) {
  self->setSliceFrameColor(*color);
}

//  const QVector4D &CustomRenderItem::sliceFrameColor() const
extern "C" Q_DECL_EXPORT
QVector4D *ritual_ZNK16CustomRenderItem15sliceFrameColorEv(
    const CustomRenderItem *self) {
  return new QVector4D(self->sliceFrameColor());
}

//  void CustomRenderItem::setSliceFrameWidths(const QVector3D &widths)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem19setSliceFrameWidthsERK9QVector3D(
    CustomRenderItem *self,
    const QVector3D *widths) {
  self->setSliceFrameWidths(*widths);
}

//  const QVector3D &CustomRenderItem::sliceFrameWidths() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem16sliceFrameWidthsEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->sliceFrameWidths());
}

//  void CustomRenderItem::setSliceFrameGaps(const QVector3D &gaps)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem17setSliceFrameGapsERK9QVector3D(
    CustomRenderItem *self,
    const QVector3D *gaps) {
  self->setSliceFrameGaps(*gaps);
}

//  const QVector3D &CustomRenderItem::sliceFrameGaps() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem14sliceFrameGapsEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->sliceFrameGaps());
}

//  void CustomRenderItem::setSliceFrameThicknesses(const QVector3D
//      &thicknesses)
extern "C" Q_DECL_EXPORT
void ritual_ZN16CustomRenderItem24setSliceFrameThicknessesERK9QVector3D(
    CustomRenderItem *self,
    const QVector3D *thicknesses) {
  self->setSliceFrameThicknesses(*thicknesses);
}

//  const QVector3D &CustomRenderItem::sliceFrameThicknesses() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK16CustomRenderItem21sliceFrameThicknessesEv(
    const CustomRenderItem *self) {
  return new QVector3D(self->sliceFrameThicknesses());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member GLuint CustomRenderItem::m_texture
extern "C" Q_DECL_EXPORT
GLuint ritual_get_16CustomRenderItem9m_texture(CustomRenderItem *self) {
  return self->m_texture;
}

//  writes the data member GLuint CustomRenderItem::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem9m_texture(
    CustomRenderItem *self,
    GLuint value) {
  self->m_texture = value;
}

//  reads the data member QVector3D CustomRenderItem::m_scaling
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem9m_scaling(CustomRenderItem *self) {
  return &self->m_scaling;
}

//  writes the data member QVector3D CustomRenderItem::m_scaling
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem9m_scaling(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_scaling = *value;
}

//  reads the data member QVector3D CustomRenderItem::m_origScaling
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem13m_origScaling(
    CustomRenderItem *self) {
  return &self->m_origScaling;
}

//  writes the data member QVector3D CustomRenderItem::m_origScaling
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem13m_origScaling(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_origScaling = *value;
}

//  reads the data member QVector3D CustomRenderItem::m_position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem10m_position(
    CustomRenderItem *self) {
  return &self->m_position;
}

//  writes the data member QVector3D CustomRenderItem::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem10m_position(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_position = *value;
}

//  reads the data member QVector3D CustomRenderItem::m_origPosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem14m_origPosition(
    CustomRenderItem *self) {
  return &self->m_origPosition;
}

//  writes the data member QVector3D CustomRenderItem::m_origPosition
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem14m_origPosition(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_origPosition = *value;
}

//  reads the data member bool CustomRenderItem::m_positionAbsolute
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem18m_positionAbsolute(
    CustomRenderItem *self) {
  return self->m_positionAbsolute;
}

//  writes the data member bool CustomRenderItem::m_positionAbsolute
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem18m_positionAbsolute(
    CustomRenderItem *self,
    bool value) {
  self->m_positionAbsolute = value;
}

//  reads the data member bool CustomRenderItem::m_scalingAbsolute
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem17m_scalingAbsolute(
    CustomRenderItem *self) {
  return self->m_scalingAbsolute;
}

//  writes the data member bool CustomRenderItem::m_scalingAbsolute
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem17m_scalingAbsolute(
    CustomRenderItem *self,
    bool value) {
  self->m_scalingAbsolute = value;
}

//  reads the data member ObjectHelper * CustomRenderItem::m_object
extern "C" Q_DECL_EXPORT
ObjectHelper *ritual_get_16CustomRenderItem8m_object(
    CustomRenderItem *self) {
  return self->m_object;
}

//  writes the data member ObjectHelper * CustomRenderItem::m_object
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem8m_object(
    CustomRenderItem *self,
    ObjectHelper *value) {
  self->m_object = value;
}

//  reads the data member bool CustomRenderItem::m_needBlend
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem11m_needBlend(CustomRenderItem *self) {
  return self->m_needBlend;
}

//  writes the data member bool CustomRenderItem::m_needBlend
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem11m_needBlend(
    CustomRenderItem *self,
    bool value) {
  self->m_needBlend = value;
}

//  reads the data member bool CustomRenderItem::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem9m_visible(CustomRenderItem *self) {
  return self->m_visible;
}

//  writes the data member bool CustomRenderItem::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem9m_visible(
    CustomRenderItem *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member bool CustomRenderItem::m_valid
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem7m_valid(CustomRenderItem *self) {
  return self->m_valid;
}

//  writes the data member bool CustomRenderItem::m_valid
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem7m_valid(
    CustomRenderItem *self,
    bool value) {
  self->m_valid = value;
}

//  reads the data member int CustomRenderItem::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_16CustomRenderItem7m_index(CustomRenderItem *self) {
  return self->m_index;
}

//  writes the data member int CustomRenderItem::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem7m_index(
    CustomRenderItem *self,
    int value) {
  self->m_index = value;
}

//  reads the data member bool CustomRenderItem::m_shadowCasting
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem15m_shadowCasting(CustomRenderItem *self) {
  return self->m_shadowCasting;
}

//  writes the data member bool CustomRenderItem::m_shadowCasting
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem15m_shadowCasting(
    CustomRenderItem *self,
    bool value) {
  self->m_shadowCasting = value;
}

//  reads the data member bool CustomRenderItem::m_isFacingCamera
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem16m_isFacingCamera(
    CustomRenderItem *self) {
  return self->m_isFacingCamera;
}

//  writes the data member bool CustomRenderItem::m_isFacingCamera
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem16m_isFacingCamera(
    CustomRenderItem *self,
    bool value) {
  self->m_isFacingCamera = value;
}

//  reads the data member QCustom3DItem * CustomRenderItem::m_item
extern "C" Q_DECL_EXPORT
QCustom3DItem *ritual_get_16CustomRenderItem6m_item(CustomRenderItem *self) {
  return self->m_item;
}

//  writes the data member QCustom3DItem * CustomRenderItem::m_item
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem6m_item(
    CustomRenderItem *self,
    QCustom3DItem *value) {
  self->m_item = value;
}

//  reads the data member Abstract3DRenderer * CustomRenderItem::m_renderer
extern "C" Q_DECL_EXPORT
Abstract3DRenderer *ritual_get_16CustomRenderItem10m_renderer(
    CustomRenderItem *self) {
  return self->m_renderer;
}

//  writes the data member Abstract3DRenderer * CustomRenderItem::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem10m_renderer(
    CustomRenderItem *self,
    Abstract3DRenderer *value) {
  self->m_renderer = value;
}

//  reads the data member bool CustomRenderItem::m_labelItem
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem11m_labelItem(CustomRenderItem *self) {
  return self->m_labelItem;
}

//  writes the data member bool CustomRenderItem::m_labelItem
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem11m_labelItem(
    CustomRenderItem *self,
    bool value) {
  self->m_labelItem = value;
}

//  reads the data member int CustomRenderItem::m_textureWidth
extern "C" Q_DECL_EXPORT
int ritual_get_16CustomRenderItem14m_textureWidth(CustomRenderItem *self) {
  return self->m_textureWidth;
}

//  writes the data member int CustomRenderItem::m_textureWidth
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem14m_textureWidth(
    CustomRenderItem *self,
    int value) {
  self->m_textureWidth = value;
}

//  reads the data member int CustomRenderItem::m_textureHeight
extern "C" Q_DECL_EXPORT
int ritual_get_16CustomRenderItem15m_textureHeight(CustomRenderItem *self) {
  return self->m_textureHeight;
}

//  writes the data member int CustomRenderItem::m_textureHeight
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem15m_textureHeight(
    CustomRenderItem *self,
    int value) {
  self->m_textureHeight = value;
}

//  reads the data member int CustomRenderItem::m_textureDepth
extern "C" Q_DECL_EXPORT
int ritual_get_16CustomRenderItem14m_textureDepth(CustomRenderItem *self) {
  return self->m_textureDepth;
}

//  writes the data member int CustomRenderItem::m_textureDepth
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem14m_textureDepth(
    CustomRenderItem *self,
    int value) {
  self->m_textureDepth = value;
}

//  reads the data member QList<QVector4D> CustomRenderItem::m_colorTable
extern "C" Q_DECL_EXPORT
QList<QVector4D> *ritual_get_16CustomRenderItem12m_colorTable(
    CustomRenderItem *self) {
  return &self->m_colorTable;
}

//  writes the data member QList<QVector4D> CustomRenderItem::m_colorTable
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem12m_colorTable(
    CustomRenderItem *self,
    const QList<QVector4D> *value) {
  self->m_colorTable = *value;
}

//  reads the data member bool CustomRenderItem::m_isVolume
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem10m_isVolume(CustomRenderItem *self) {
  return self->m_isVolume;
}

//  writes the data member bool CustomRenderItem::m_isVolume
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem10m_isVolume(
    CustomRenderItem *self,
    bool value) {
  self->m_isVolume = value;
}

//  reads the data member QImage::Format CustomRenderItem::m_textureFormat
extern "C" Q_DECL_EXPORT
QImage::Format ritual_get_16CustomRenderItem15m_textureFormat(
    CustomRenderItem *self) {
  return self->m_textureFormat;
}

//  writes the data member QImage::Format CustomRenderItem::m_textureFormat
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem15m_textureFormat(
    CustomRenderItem *self,
    QImage::Format value) {
  self->m_textureFormat = value;
}

//  reads the data member int CustomRenderItem::m_sliceIndexX
extern "C" Q_DECL_EXPORT
int ritual_get_16CustomRenderItem13m_sliceIndexX(CustomRenderItem *self) {
  return self->m_sliceIndexX;
}

//  writes the data member int CustomRenderItem::m_sliceIndexX
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem13m_sliceIndexX(
    CustomRenderItem *self,
    int value) {
  self->m_sliceIndexX = value;
}

//  reads the data member int CustomRenderItem::m_sliceIndexY
extern "C" Q_DECL_EXPORT
int ritual_get_16CustomRenderItem13m_sliceIndexY(CustomRenderItem *self) {
  return self->m_sliceIndexY;
}

//  writes the data member int CustomRenderItem::m_sliceIndexY
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem13m_sliceIndexY(
    CustomRenderItem *self,
    int value) {
  self->m_sliceIndexY = value;
}

//  reads the data member int CustomRenderItem::m_sliceIndexZ
extern "C" Q_DECL_EXPORT
int ritual_get_16CustomRenderItem13m_sliceIndexZ(CustomRenderItem *self) {
  return self->m_sliceIndexZ;
}

//  writes the data member int CustomRenderItem::m_sliceIndexZ
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem13m_sliceIndexZ(
    CustomRenderItem *self,
    int value) {
  self->m_sliceIndexZ = value;
}

//  reads the data member QVector3D CustomRenderItem::m_sliceFractions
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem16m_sliceFractions(
    CustomRenderItem *self) {
  return &self->m_sliceFractions;
}

//  writes the data member QVector3D CustomRenderItem::m_sliceFractions
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem16m_sliceFractions(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_sliceFractions = *value;
}

//  reads the data member float CustomRenderItem::m_alphaMultiplier
extern "C" Q_DECL_EXPORT
float ritual_get_16CustomRenderItem17m_alphaMultiplier(
    CustomRenderItem *self) {
  return self->m_alphaMultiplier;
}

//  writes the data member float CustomRenderItem::m_alphaMultiplier
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem17m_alphaMultiplier(
    CustomRenderItem *self,
    float value) {
  self->m_alphaMultiplier = value;
}

//  reads the data member bool CustomRenderItem::m_preserveOpacity
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem17m_preserveOpacity(
    CustomRenderItem *self) {
  return self->m_preserveOpacity;
}

//  writes the data member bool CustomRenderItem::m_preserveOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem17m_preserveOpacity(
    CustomRenderItem *self,
    bool value) {
  self->m_preserveOpacity = value;
}

//  reads the data member bool CustomRenderItem::m_useHighDefShader
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem18m_useHighDefShader(
    CustomRenderItem *self) {
  return self->m_useHighDefShader;
}

//  writes the data member bool CustomRenderItem::m_useHighDefShader
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem18m_useHighDefShader(
    CustomRenderItem *self,
    bool value) {
  self->m_useHighDefShader = value;
}

//  reads the data member QVector3D CustomRenderItem::m_minBounds
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem11m_minBounds(
    CustomRenderItem *self) {
  return &self->m_minBounds;
}

//  writes the data member QVector3D CustomRenderItem::m_minBounds
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem11m_minBounds(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_minBounds = *value;
}

//  reads the data member QVector3D CustomRenderItem::m_maxBounds
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem11m_maxBounds(
    CustomRenderItem *self) {
  return &self->m_maxBounds;
}

//  writes the data member QVector3D CustomRenderItem::m_maxBounds
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem11m_maxBounds(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_maxBounds = *value;
}

//  reads the data member QVector3D CustomRenderItem::m_minBoundsNormal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem17m_minBoundsNormal(
    CustomRenderItem *self) {
  return &self->m_minBoundsNormal;
}

//  writes the data member QVector3D CustomRenderItem::m_minBoundsNormal
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem17m_minBoundsNormal(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_minBoundsNormal = *value;
}

//  reads the data member QVector3D CustomRenderItem::m_maxBoundsNormal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem17m_maxBoundsNormal(
    CustomRenderItem *self) {
  return &self->m_maxBoundsNormal;
}

//  writes the data member QVector3D CustomRenderItem::m_maxBoundsNormal
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem17m_maxBoundsNormal(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_maxBoundsNormal = *value;
}

//  reads the data member bool CustomRenderItem::m_drawSlices
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem12m_drawSlices(CustomRenderItem *self) {
  return self->m_drawSlices;
}

//  writes the data member bool CustomRenderItem::m_drawSlices
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem12m_drawSlices(
    CustomRenderItem *self,
    bool value) {
  self->m_drawSlices = value;
}

//  reads the data member bool CustomRenderItem::m_drawSliceFrames
extern "C" Q_DECL_EXPORT
bool ritual_get_16CustomRenderItem17m_drawSliceFrames(
    CustomRenderItem *self) {
  return self->m_drawSliceFrames;
}

//  writes the data member bool CustomRenderItem::m_drawSliceFrames
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem17m_drawSliceFrames(
    CustomRenderItem *self,
    bool value) {
  self->m_drawSliceFrames = value;
}

//  reads the data member QVector4D CustomRenderItem::m_sliceFrameColor
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_16CustomRenderItem17m_sliceFrameColor(
    CustomRenderItem *self) {
  return &self->m_sliceFrameColor;
}

//  writes the data member QVector4D CustomRenderItem::m_sliceFrameColor
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem17m_sliceFrameColor(
    CustomRenderItem *self,
    const QVector4D *value) {
  self->m_sliceFrameColor = *value;
}

//  reads the data member QVector3D CustomRenderItem::m_sliceFrameWidths
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem18m_sliceFrameWidths(
    CustomRenderItem *self) {
  return &self->m_sliceFrameWidths;
}

//  writes the data member QVector3D CustomRenderItem::m_sliceFrameWidths
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem18m_sliceFrameWidths(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_sliceFrameWidths = *value;
}

//  reads the data member QVector3D CustomRenderItem::m_sliceFrameGaps
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem16m_sliceFrameGaps(
    CustomRenderItem *self) {
  return &self->m_sliceFrameGaps;
}

//  writes the data member QVector3D CustomRenderItem::m_sliceFrameGaps
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem16m_sliceFrameGaps(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_sliceFrameGaps = *value;
}

//  reads the data member QVector3D CustomRenderItem::m_sliceFrameThicknesses
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16CustomRenderItem23m_sliceFrameThicknesses(
    CustomRenderItem *self) {
  return &self->m_sliceFrameThicknesses;
}

//  writes the data member QVector3D
//      CustomRenderItem::m_sliceFrameThicknesses
extern "C" Q_DECL_EXPORT
void ritual_set_16CustomRenderItem23m_sliceFrameThicknesses(
    CustomRenderItem *self,
    const QVector3D *value) {
  self->m_sliceFrameThicknesses = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QCustom3DItem *, CustomRenderItem *>: QHash<QCustom3DItem *,
//      CustomRenderItem *>()
extern "C" Q_DECL_EXPORT
QHash<QCustom3DItem *, CustomRenderItem *> *ritual_map_make_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr() {
  return new QHash<QCustom3DItem *, CustomRenderItem *>();
}

//  QHash<QCustom3DItem *, CustomRenderItem *>: insert(const Key &key, const
//      T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr(
    QHash<QCustom3DItem *, CustomRenderItem *> *self,
    QCustom3DItem *key,
    CustomRenderItem *value) {
  self->insert(key, value);
}

//  QHash<QCustom3DItem *, CustomRenderItem *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr(
    const QHash<QCustom3DItem *, CustomRenderItem *> *self) {
  return self->size();
}

//  QHash<QCustom3DItem *, CustomRenderItem *>: the key at a place
extern "C" Q_DECL_EXPORT
QCustom3DItem *ritual_map_key_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr(
    const QHash<QCustom3DItem *, CustomRenderItem *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QCustom3DItem *, CustomRenderItem *>: the value at a place
extern "C" Q_DECL_EXPORT
CustomRenderItem *ritual_map_value_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr(
    const QHash<QCustom3DItem *, CustomRenderItem *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QCustom3DItem *, CustomRenderItem *>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr(
    const QHash<QCustom3DItem *, CustomRenderItem *> *self,
    QCustom3DItem *key) {
  return self->contains(key);
}

//  QHash<QCustom3DItem *, CustomRenderItem *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
CustomRenderItem *ritual_map_get_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr(
    const QHash<QCustom3DItem *, CustomRenderItem *> *self,
    QCustom3DItem *key) {
  return self->value(key);
}

//  QHash<QCustom3DItem *, CustomRenderItem *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr(
    QHash<QCustom3DItem *, CustomRenderItem *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of CustomRenderItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CustomRenderItem() {
  return new QMetaType(QMetaType::fromType<CustomRenderItem>());
}

//  the QMetaType of QHash<QCustom3DItem *, CustomRenderItem *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QCustom3DItem *, CustomRenderItem *>>());
}

//  the QMetaAssociation of QHash<QCustom3DItem *, CustomRenderItem *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QCustom3DItem_ptr_CustomRenderItem_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QCustom3DItem *, CustomRenderItem *>>());
}
