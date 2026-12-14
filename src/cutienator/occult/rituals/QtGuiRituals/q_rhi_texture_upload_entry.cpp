//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiTextureUploadEntry, one layer and one level of a texture with the
//  pixels that go there. Qt declares it in 'rhi/qrhi.h' and takes its
//  objects in QRhiTextureUploadDescription. The dev tooling writes no ritual
//  file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiTextureUploadEntry::QRhiTextureUploadEntry()
extern "C" Q_DECL_EXPORT
QRhiTextureUploadEntry *ritual_cute_rhi_upload_entry_new() {
  return new QRhiTextureUploadEntry();
}

//  QRhiTextureUploadEntry::QRhiTextureUploadEntry(int layer, int level,
//      const QRhiTextureSubresourceUploadDescription &desc)
extern "C" Q_DECL_EXPORT
QRhiTextureUploadEntry *ritual_cute_rhi_upload_entry_new_of(
    int layer,
    int level,
    const QRhiTextureSubresourceUploadDescription *desc) {
  return new QRhiTextureUploadEntry(layer, level, *desc);
}

//  QRhiTextureUploadEntry::QRhiTextureUploadEntry(const
//      QRhiTextureUploadEntry &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiTextureUploadEntry *ritual_cute_rhi_upload_entry_copy(
    const QRhiTextureUploadEntry *other) {
  return new QRhiTextureUploadEntry(*other);
}

//  QRhiTextureUploadEntry::~QRhiTextureUploadEntry(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_upload_entry_drop(QRhiTextureUploadEntry *self) {
  delete self;
}

//  int QRhiTextureUploadEntry::layer() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_upload_entry_layer(const QRhiTextureUploadEntry *self) {
  return self->layer();
}

//  void QRhiTextureUploadEntry::setLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_upload_entry_set_layer(
    QRhiTextureUploadEntry *self,
    int layer) {
  self->setLayer(layer);
}

//  int QRhiTextureUploadEntry::level() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_upload_entry_level(const QRhiTextureUploadEntry *self) {
  return self->level();
}

//  void QRhiTextureUploadEntry::setLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_upload_entry_set_level(
    QRhiTextureUploadEntry *self,
    int level) {
  self->setLevel(level);
}

//  QRhiTextureSubresourceUploadDescription
//      QRhiTextureUploadEntry::description() const
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *
ritual_cute_rhi_upload_entry_description(
    const QRhiTextureUploadEntry *self) {
  return new QRhiTextureSubresourceUploadDescription(self->description());
}

//  void QRhiTextureUploadEntry::setDescription(const
//      QRhiTextureSubresourceUploadDescription &desc)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_upload_entry_set_description(
    QRhiTextureUploadEntry *self,
    const QRhiTextureSubresourceUploadDescription *desc) {
  self->setDescription(*desc);
}
