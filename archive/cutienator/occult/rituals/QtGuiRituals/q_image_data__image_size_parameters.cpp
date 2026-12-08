//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qimage_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qimage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QImageData::ImageSizeParameters::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QImageData19ImageSizeParameters7isValidEv(
    const QImageData::ImageSizeParameters *self) {
  return self->isValid();
}

//  QImageData::ImageSizeParameters::~ImageSizeParameters()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QImageData19ImageSizeParametersD1Ev(
    QImageData::ImageSizeParameters *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QImageData::ImageSizeParameters::ImageSizeParameters()
extern "C" Q_DECL_EXPORT
QImageData::ImageSizeParameters *ritual_ZN10QImageData19ImageSizeParametersC1Ev() {
  return new QImageData::ImageSizeParameters();
}

//  QImageData::ImageSizeParameters::ImageSizeParameters(const
//      QImageData::ImageSizeParameters &other)
extern "C" Q_DECL_EXPORT
QImageData::ImageSizeParameters *ritual_ZN10QImageData19ImageSizeParametersC1ERKS0_(
    const QImageData::ImageSizeParameters *other) {
  return new QImageData::ImageSizeParameters(*other);
}

//  reads the data member qsizetype
//      QImageData::ImageSizeParameters::bytesPerLine
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_10QImageData19ImageSizeParameters12bytesPerLine(
    QImageData::ImageSizeParameters *self) {
  return self->bytesPerLine;
}

//  writes the data member qsizetype
//      QImageData::ImageSizeParameters::bytesPerLine
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData19ImageSizeParameters12bytesPerLine(
    QImageData::ImageSizeParameters *self,
    qsizetype value) {
  self->bytesPerLine = value;
}

//  reads the data member qsizetype
//      QImageData::ImageSizeParameters::totalSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_10QImageData19ImageSizeParameters9totalSize(
    QImageData::ImageSizeParameters *self) {
  return self->totalSize;
}

//  writes the data member qsizetype
//      QImageData::ImageSizeParameters::totalSize
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData19ImageSizeParameters9totalSize(
    QImageData::ImageSizeParameters *self,
    qsizetype value) {
  self->totalSize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QImageData::ImageSizeParameters, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QImageData_ImageSizeParameters() {
  return new QMetaType(QMetaType::fromType<QImageData::ImageSizeParameters>());
}
