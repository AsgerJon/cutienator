//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiTextureUploadDescription, all a program uploads into one texture at
//  once: an entry for each layer and level. Qt declares it in 'rhi/qrhi.h'
//  and takes its objects in 'QRhiResourceUpdateBatch::uploadTexture'. The
//  dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qvarlengtharray.h>

//  QRhiTextureUploadDescription::QRhiTextureUploadDescription()
extern "C" Q_DECL_EXPORT
QRhiTextureUploadDescription *ritual_cute_rhi_upload_description_new() {
  return new QRhiTextureUploadDescription();
}

//  QRhiTextureUploadDescription::QRhiTextureUploadDescription(const
//      QRhiTextureUploadEntry &entry)
extern "C" Q_DECL_EXPORT
QRhiTextureUploadDescription *
ritual_cute_rhi_upload_description_new_of_entry(
    const QRhiTextureUploadEntry *entry) {
  return new QRhiTextureUploadDescription(*entry);
}

//  QRhiTextureUploadDescription::QRhiTextureUploadDescription(const
//      QRhiTextureUploadDescription &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiTextureUploadDescription *ritual_cute_rhi_upload_description_copy(
    const QRhiTextureUploadDescription *other) {
  return new QRhiTextureUploadDescription(*other);
}

//  QRhiTextureUploadDescription::~QRhiTextureUploadDescription(), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_upload_description_drop(
    QRhiTextureUploadDescription *self) {
  delete self;
}

//  template<typename InputIterator> void
//      QRhiTextureUploadDescription::setEntries(InputIterator first,
//      InputIterator last)
//  Python hands the addresses of 'count' entries in an array; a copy of each
//  goes into the description. Qt's constructor of a list in braces does the
//  same, so Python makes an empty description and calls this.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_upload_description_set_entries(
    QRhiTextureUploadDescription *self,
    const QRhiTextureUploadEntry *const *list,
    int count) {
  QVarLengthArray<QRhiTextureUploadEntry, 16> entries;
  entries.reserve(count);
  for (int i = 0; i < count; ++i)
    entries.append(*list[i]);
  self->setEntries(entries.cbegin(), entries.cend());
}

//  const QRhiTextureUploadEntry
//      *QRhiTextureUploadDescription::entryAt(qsizetype index) const
//  Gives a copy, which Python owns: Qt's pointer is into the description,
//  and is good only until its entries change. Python has made sure of
//  'index'.
extern "C" Q_DECL_EXPORT
QRhiTextureUploadEntry *ritual_cute_rhi_upload_description_entry_at(
    const QRhiTextureUploadDescription *self,
    qsizetype index) {
  return new QRhiTextureUploadEntry(*self->entryAt(index));
}

//  qsizetype QRhiTextureUploadDescription::entryCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_rhi_upload_description_entry_count(
    const QRhiTextureUploadDescription *self) {
  return self->entryCount();
}
