//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qversionnumber.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qversionnumber.h>
#include <QtCore/qlist.h>
#include <QtCore/QSpan>

//  QVersionNumber::SegmentStorage::SegmentStorage()
extern "C" Q_DECL_EXPORT
QVersionNumber::SegmentStorage *ritual_ZN14QVersionNumber14SegmentStorageC1Ev() {
  return new QVersionNumber::SegmentStorage();
}

//  QVersionNumber::SegmentStorage::SegmentStorage(const QList<int> &seg)
extern "C" Q_DECL_EXPORT
QVersionNumber::SegmentStorage *ritual_ZN14QVersionNumber14SegmentStorageC1ERK5QListIiE(
    const QList<int> *seg) {
  return new QVersionNumber::SegmentStorage(*seg);
}

//  void QVersionNumber::SegmentStorage::setListData(const QList<int> &seg)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber14SegmentStorage11setListDataERK5QListIiE(
    QVersionNumber::SegmentStorage *self,
    const QList<int> *seg) {
  self->setListData(*seg);
}

//  QVersionNumber::SegmentStorage::SegmentStorage(const SegmentStorage
//      &other)
extern "C" Q_DECL_EXPORT
QVersionNumber::SegmentStorage *ritual_ZN14QVersionNumber14SegmentStorageC1ERKS0_(
    const QVersionNumber::SegmentStorage *other) {
  return new QVersionNumber::SegmentStorage(*other);
}

//  SegmentStorage &QVersionNumber::SegmentStorage::operator=(const
//      SegmentStorage &other)
extern "C" Q_DECL_EXPORT
QVersionNumber::SegmentStorage *ritual_ZN14QVersionNumber14SegmentStorageaSERKS0_(
    QVersionNumber::SegmentStorage *self,
    const QVersionNumber::SegmentStorage *other) {
  return &(self->operator=(*other));
}

//  QVersionNumber::SegmentStorage::SegmentStorage(SegmentStorage &&other)
extern "C" Q_DECL_EXPORT
QVersionNumber::SegmentStorage *ritual_ZN14QVersionNumber14SegmentStorageC1EOS0_(
    QVersionNumber::SegmentStorage *other) {
  return new QVersionNumber::SegmentStorage(std::move(*other));
}

//  SegmentStorage &QVersionNumber::SegmentStorage::operator=(SegmentStorage
//      &&other)
extern "C" Q_DECL_EXPORT
QVersionNumber::SegmentStorage *ritual_ZN14QVersionNumber14SegmentStorageaSEOS0_(
    QVersionNumber::SegmentStorage *self,
    QVersionNumber::SegmentStorage *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QVersionNumber::SegmentStorage::swap(SegmentStorage &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber14SegmentStorage4swapERS0_(
    QVersionNumber::SegmentStorage *self,
    QVersionNumber::SegmentStorage *other) {
  self->swap(*other);
}

//  QVersionNumber::SegmentStorage::SegmentStorage(QList<int> &&seg)
extern "C" Q_DECL_EXPORT
QVersionNumber::SegmentStorage *ritual_ZN14QVersionNumber14SegmentStorageC1EO5QListIiE(
    QList<int> *seg) {
  return new QVersionNumber::SegmentStorage(std::move(*seg));
}

//  void QVersionNumber::SegmentStorage::setListData(QList<int> &&seg)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber14SegmentStorage11setListDataEO5QListIiE(
    QVersionNumber::SegmentStorage *self,
    QList<int> *seg) {
  self->setListData(std::move(*seg));
}

//  QVersionNumber::SegmentStorage::SegmentStorage(QSpan<const int> args)
extern "C" Q_DECL_EXPORT
QVersionNumber::SegmentStorage *ritual_ZN14QVersionNumber14SegmentStorageC1E5QSpanIKiLm18446744073709551615EE(
    const QSpan<const int> *args) {
  return new QVersionNumber::SegmentStorage(*args);
}

//  QVersionNumber::SegmentStorage::SegmentStorage(const int *first, const
//      int *last)
extern "C" Q_DECL_EXPORT
QVersionNumber::SegmentStorage *ritual_ZN14QVersionNumber14SegmentStorageC1EPKiS2_(
    const int *first,
    const int *last) {
  return new QVersionNumber::SegmentStorage(first, last);
}

//  void QVersionNumber::SegmentStorage::setListData(const int *first, const
//      int *last)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber14SegmentStorage11setListDataEPKiS2_(
    QVersionNumber::SegmentStorage *self,
    const int *first,
    const int *last) {
  self->setListData(first, last);
}

//  QVersionNumber::SegmentStorage::~SegmentStorage()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber14SegmentStorageD1Ev(
    QVersionNumber::SegmentStorage *self) {
  delete self;
}

//  bool QVersionNumber::SegmentStorage::isUsingPointer() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QVersionNumber14SegmentStorage14isUsingPointerEv(
    const QVersionNumber::SegmentStorage *self) {
  return self->isUsingPointer();
}

//  qsizetype QVersionNumber::SegmentStorage::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK14QVersionNumber14SegmentStorage4sizeEv(
    const QVersionNumber::SegmentStorage *self) {
  return self->size();
}

//  void QVersionNumber::SegmentStorage::setInlineSize(qsizetype len)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber14SegmentStorage13setInlineSizeEx(
    QVersionNumber::SegmentStorage *self,
    qsizetype len) {
  self->setInlineSize(len);
}

//  void QVersionNumber::SegmentStorage::resize(qsizetype len)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber14SegmentStorage6resizeEx(
    QVersionNumber::SegmentStorage *self,
    qsizetype len) {
  self->resize(len);
}

//  int QVersionNumber::SegmentStorage::at(qsizetype index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QVersionNumber14SegmentStorage2atEx(
    const QVersionNumber::SegmentStorage *self,
    qsizetype index) {
  return self->at(index);
}

//  void QVersionNumber::SegmentStorage::setSegments(int len, int maj, int
//      min, int mic)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber14SegmentStorage11setSegmentsEiiii(
    QVersionNumber::SegmentStorage *self,
    int len,
    int maj,
    int min,
    int mic) {
  self->setSegments(len, maj, min, mic);
}

//  bool QVersionNumber::SegmentStorage::dataFitsInline(const int *data,
//      qsizetype len)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QVersionNumber14SegmentStorage14dataFitsInlineEPKix(
    const int *data,
    qsizetype len) {
  return QVersionNumber::SegmentStorage::dataFitsInline(data, len);
}

//  void QVersionNumber::SegmentStorage::setInlineData(const int *data,
//      qsizetype len)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber14SegmentStorage13setInlineDataEPKix(
    QVersionNumber::SegmentStorage *self,
    const int *data,
    qsizetype len) {
  self->setInlineData(data, len);
}

//  void QVersionNumber::SegmentStorage::setVector(int len, int maj, int min,
//      int mic)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVersionNumber14SegmentStorage9setVectorEiiii(
    QVersionNumber::SegmentStorage *self,
    int len,
    int maj,
    int min,
    int mic) {
  self->setVector(len, maj, min, mic);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVersionNumber::SegmentStorage, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVersionNumber_SegmentStorage() {
  return new QMetaType(QMetaType::fromType<QVersionNumber::SegmentStorage>());
}
