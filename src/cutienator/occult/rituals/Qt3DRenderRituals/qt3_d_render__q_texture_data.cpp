//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qtexturedata.h, Qt 6.12.0. Edited by hand on 2026-11-25:
//  QTextureDataPrivate is written Qt3DRender::QTextureDataPrivate in the two
//  d_func rituals, as Qt declares it. Kept as it is when the generator runs
//  again. Edited by hand on 2026-12-06:
//  ritual_cute_texture_data_add_image_data,
//  ritual_cute_texture_image_data_list_size and
//  ritual_cute_texture_image_data_list_at, for QTextureData.addImageData
//  and QTextureData.imageData.
#include <Qt3DRender/qtexturedata.h>

//  Qt3DRender::QTextureDataPrivate *Qt3DRender::QTextureData::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureDataPrivate *ritual_ZN10Qt3DRender12QTextureData6d_funcEv(
    Qt3DRender::QTextureData *self) {
  return self->d_func();
}

//  const Qt3DRender::QTextureDataPrivate
//      *Qt3DRender::QTextureData::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QTextureDataPrivate *ritual_ZNK10Qt3DRender12QTextureData6d_funcEv(
    const Qt3DRender::QTextureData *self) {
  return self->d_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QTextureData::QTextureData(const Qt3DRender::QTextureData
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureData *ritual_ZN10Qt3DRender12QTextureDataC1ERKS0_(
    const Qt3DRender::QTextureData *other) {
  return new Qt3DRender::QTextureData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  Qt3DRender::QTextureData::QTextureData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureData *ritual_ZN10Qt3DRender12QTextureDataC1Ev() {
  return new Qt3DRender::QTextureData();
}

//  Qt3DRender::QTextureData::~QTextureData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureDataD1Ev(
    Qt3DRender::QTextureData *self) {
  delete self;
}

//  QAbstractTexture::Target Qt3DRender::QTextureData::target() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::Target ritual_ZNK10Qt3DRender12QTextureData6targetEv(
    const Qt3DRender::QTextureData *self) {
  return self->target();
}

//  void Qt3DRender::QTextureData::setTarget(QAbstractTexture::Target target)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData9setTargetENS_16QAbstractTexture6TargetE(
    Qt3DRender::QTextureData *self,
    Qt3DRender::QAbstractTexture::Target target) {
  self->setTarget(target);
}

//  QAbstractTexture::TextureFormat Qt3DRender::QTextureData::format() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::TextureFormat ritual_ZNK10Qt3DRender12QTextureData6formatEv(
    const Qt3DRender::QTextureData *self) {
  return self->format();
}

//  void Qt3DRender::QTextureData::setFormat(QAbstractTexture::TextureFormat
//      a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData9setFormatENS_16QAbstractTexture13TextureFormatE(
    Qt3DRender::QTextureData *self,
    Qt3DRender::QAbstractTexture::TextureFormat a0) {
  self->setFormat(a0);
}

//  int Qt3DRender::QTextureData::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender12QTextureData5widthEv(
    const Qt3DRender::QTextureData *self) {
  return self->width();
}

//  void Qt3DRender::QTextureData::setWidth(int width)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData8setWidthEi(
    Qt3DRender::QTextureData *self,
    int width) {
  self->setWidth(width);
}

//  int Qt3DRender::QTextureData::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender12QTextureData6heightEv(
    const Qt3DRender::QTextureData *self) {
  return self->height();
}

//  void Qt3DRender::QTextureData::setHeight(int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData9setHeightEi(
    Qt3DRender::QTextureData *self,
    int height) {
  self->setHeight(height);
}

//  int Qt3DRender::QTextureData::depth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender12QTextureData5depthEv(
    const Qt3DRender::QTextureData *self) {
  return self->depth();
}

//  void Qt3DRender::QTextureData::setDepth(int depth)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData8setDepthEi(
    Qt3DRender::QTextureData *self,
    int depth) {
  self->setDepth(depth);
}

//  int Qt3DRender::QTextureData::layers() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender12QTextureData6layersEv(
    const Qt3DRender::QTextureData *self) {
  return self->layers();
}

//  void Qt3DRender::QTextureData::setLayers(int layers)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData9setLayersEi(
    Qt3DRender::QTextureData *self,
    int layers) {
  self->setLayers(layers);
}

//  bool Qt3DRender::QTextureData::isAutoMipMapGenerationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender12QTextureData29isAutoMipMapGenerationEnabledEv(
    const Qt3DRender::QTextureData *self) {
  return self->isAutoMipMapGenerationEnabled();
}

//  void Qt3DRender::QTextureData::setAutoMipMapGenerationEnabled(bool
//      isAutoMipMapGenerationEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData30setAutoMipMapGenerationEnabledEb(
    Qt3DRender::QTextureData *self,
    bool isAutoMipMapGenerationEnabled) {
  self->setAutoMipMapGenerationEnabled(isAutoMipMapGenerationEnabled);
}

//  float Qt3DRender::QTextureData::maximumAnisotropy() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender12QTextureData17maximumAnisotropyEv(
    const Qt3DRender::QTextureData *self) {
  return self->maximumAnisotropy();
}

//  void Qt3DRender::QTextureData::setMaximumAnisotropy(float
//      maximumAnisotropy)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData20setMaximumAnisotropyEf(
    Qt3DRender::QTextureData *self,
    float maximumAnisotropy) {
  self->setMaximumAnisotropy(maximumAnisotropy);
}

//  QAbstractTexture::Filter Qt3DRender::QTextureData::minificationFilter()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::Filter ritual_ZNK10Qt3DRender12QTextureData18minificationFilterEv(
    const Qt3DRender::QTextureData *self) {
  return self->minificationFilter();
}

//  void
//      Qt3DRender::QTextureData::setMinificationFilter(QAbstractTexture::Fil
//      ter filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData21setMinificationFilterENS_16QAbstractTexture6FilterE(
    Qt3DRender::QTextureData *self,
    Qt3DRender::QAbstractTexture::Filter filter) {
  self->setMinificationFilter(filter);
}

//  QAbstractTexture::Filter Qt3DRender::QTextureData::magnificationFilter()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::Filter ritual_ZNK10Qt3DRender12QTextureData19magnificationFilterEv(
    const Qt3DRender::QTextureData *self) {
  return self->magnificationFilter();
}

//  void
//      Qt3DRender::QTextureData::setMagnificationFilter(QAbstractTexture::Fi
//      lter filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData22setMagnificationFilterENS_16QAbstractTexture6FilterE(
    Qt3DRender::QTextureData *self,
    Qt3DRender::QAbstractTexture::Filter filter) {
  self->setMagnificationFilter(filter);
}

//  QTextureWrapMode::WrapMode Qt3DRender::QTextureData::wrapModeX() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureWrapMode::WrapMode ritual_ZNK10Qt3DRender12QTextureData9wrapModeXEv(
    const Qt3DRender::QTextureData *self) {
  return self->wrapModeX();
}

//  void Qt3DRender::QTextureData::setWrapModeX(QTextureWrapMode::WrapMode
//      wrapModeX)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData12setWrapModeXENS_16QTextureWrapMode8WrapModeE(
    Qt3DRender::QTextureData *self,
    Qt3DRender::QTextureWrapMode::WrapMode wrapModeX) {
  self->setWrapModeX(wrapModeX);
}

//  QTextureWrapMode::WrapMode Qt3DRender::QTextureData::wrapModeY() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureWrapMode::WrapMode ritual_ZNK10Qt3DRender12QTextureData9wrapModeYEv(
    const Qt3DRender::QTextureData *self) {
  return self->wrapModeY();
}

//  void Qt3DRender::QTextureData::setWrapModeY(QTextureWrapMode::WrapMode
//      wrapModeY)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData12setWrapModeYENS_16QTextureWrapMode8WrapModeE(
    Qt3DRender::QTextureData *self,
    Qt3DRender::QTextureWrapMode::WrapMode wrapModeY) {
  self->setWrapModeY(wrapModeY);
}

//  QTextureWrapMode::WrapMode Qt3DRender::QTextureData::wrapModeZ() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureWrapMode::WrapMode ritual_ZNK10Qt3DRender12QTextureData9wrapModeZEv(
    const Qt3DRender::QTextureData *self) {
  return self->wrapModeZ();
}

//  void Qt3DRender::QTextureData::setWrapModeZ(QTextureWrapMode::WrapMode
//      wrapModeZ)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData12setWrapModeZENS_16QTextureWrapMode8WrapModeE(
    Qt3DRender::QTextureData *self,
    Qt3DRender::QTextureWrapMode::WrapMode wrapModeZ) {
  self->setWrapModeZ(wrapModeZ);
}

//  QAbstractTexture::ComparisonFunction
//      Qt3DRender::QTextureData::comparisonFunction() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::ComparisonFunction ritual_ZNK10Qt3DRender12QTextureData18comparisonFunctionEv(
    const Qt3DRender::QTextureData *self) {
  return self->comparisonFunction();
}

//  void Qt3DRender::QTextureData::setComparisonFunction(QAbstractTexture::Co
//      mparisonFunction comparisonFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData21setComparisonFunctionENS_16QAbstractTexture18ComparisonFunctionE(
    Qt3DRender::QTextureData *self,
    Qt3DRender::QAbstractTexture::ComparisonFunction comparisonFunction) {
  self->setComparisonFunction(comparisonFunction);
}

//  QAbstractTexture::ComparisonMode
//      Qt3DRender::QTextureData::comparisonMode() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::ComparisonMode ritual_ZNK10Qt3DRender12QTextureData14comparisonModeEv(
    const Qt3DRender::QTextureData *self) {
  return self->comparisonMode();
}

//  void Qt3DRender::QTextureData::setComparisonMode(QAbstractTexture::Compar
//      isonMode comparisonMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData17setComparisonModeENS_16QAbstractTexture14ComparisonModeE(
    Qt3DRender::QTextureData *self,
    Qt3DRender::QAbstractTexture::ComparisonMode comparisonMode) {
  self->setComparisonMode(comparisonMode);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QTextureImageDataPtr> Qt3DRender::QTextureData::imageData() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QTextureImageDataPtr> *ritual_ZNK10Qt3DRender12QTextureData9imageDataEv(
    const Qt3DRender::QTextureData *self) {
  return new QList<Qt3DRender::QTextureImageDataPtr>(self->imageData());
}

//  void Qt3DRender::QTextureData::addImageData(const QTextureImageDataPtr
//      &imageData)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender12QTextureData12addImageDataERK14QSharedPointerINS_17QTextureImageDataEE(
    Qt3DRender::QTextureData *self,
    const Qt3DRender::QTextureImageDataPtr *imageData) {
  self->addImageData(*imageData);
}

//  a QList<Qt3DRender::QTextureImageDataPtr> a ritual of
//      Qt3DRender::QTextureData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QTextureData__QList_Qt3DRender_QTextureImageDataPtr(
    QList<Qt3DRender::QTextureImageDataPtr> *self) {
  delete self;
}

//  Written by hand on 2026-12-06, for QTextureData.addImageData: Qt's
//  'void Qt3DRender::QTextureData::addImageData(const QTextureImageDataPtr
//  &imageData)' with the QSharedPointer Python hands over, as the ritual
//  of RitualGenerator above, and with a pointer to none where Python hands
//  None (no address), which that ritual would read through.
extern "C" Q_DECL_EXPORT
void ritual_cute_texture_data_add_image_data(
    Qt3DRender::QTextureData *self,
    const Qt3DRender::QTextureImageDataPtr *imageData) {
  self->addImageData(
      imageData ? *imageData : Qt3DRender::QTextureImageDataPtr());
}

//  Written by hand on 2026-12-06, for QTextureData.imageData: how many
//  QTextureImageDataPtr the QList the ritual of 'imageData()' gave holds.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_texture_image_data_list_size(
    const QList<Qt3DRender::QTextureImageDataPtr> *list) {
  return list->size();
}

//  Written by hand on 2026-12-06, for QTextureData.imageData: a new copy
//  of one QTextureImageDataPtr of that QList, which Python holds, so the
//  image data lives as long as Python holds it once the list is removed.
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataPtr *ritual_cute_texture_image_data_list_at(
    const QList<Qt3DRender::QTextureImageDataPtr> *list,
    qsizetype index) {
  return new Qt3DRender::QTextureImageDataPtr(list->at(index));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QTextureData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QTextureData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QTextureData>());
}
