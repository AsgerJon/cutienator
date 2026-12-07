//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const uchar *QTextureData::scanLine(int y) const
extern "C" Q_DECL_EXPORT
const uchar *ritual_ZNK12QTextureData8scanLineEi(
    const QTextureData *self,
    int y) {
  return self->scanLine(y);
}

//  QTextureData::~QTextureData()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTextureDataD1Ev(QTextureData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextureData::QTextureData()
extern "C" Q_DECL_EXPORT
QTextureData *ritual_ZN12QTextureDataC1Ev() {
  return new QTextureData();
}

//  QTextureData::QTextureData(const QTextureData &other)
extern "C" Q_DECL_EXPORT
QTextureData *ritual_ZN12QTextureDataC1ERKS_(const QTextureData *other) {
  return new QTextureData(*other);
}

//  reads the data member const uchar * QTextureData::imageData
extern "C" Q_DECL_EXPORT
const uchar *ritual_get_12QTextureData9imageData(QTextureData *self) {
  return self->imageData;
}

//  writes the data member const uchar * QTextureData::imageData
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData9imageData(
    QTextureData *self,
    const uchar *value) {
  self->imageData = value;
}

//  reads the data member int QTextureData::width
extern "C" Q_DECL_EXPORT
int ritual_get_12QTextureData5width(QTextureData *self) {
  return self->width;
}

//  writes the data member int QTextureData::width
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData5width(QTextureData *self, int value) {
  self->width = value;
}

//  reads the data member int QTextureData::height
extern "C" Q_DECL_EXPORT
int ritual_get_12QTextureData6height(QTextureData *self) {
  return self->height;
}

//  writes the data member int QTextureData::height
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData6height(QTextureData *self, int value) {
  self->height = value;
}

//  reads the data member int QTextureData::x1
extern "C" Q_DECL_EXPORT
int ritual_get_12QTextureData2x1(QTextureData *self) {
  return self->x1;
}

//  writes the data member int QTextureData::x1
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData2x1(QTextureData *self, int value) {
  self->x1 = value;
}

//  reads the data member int QTextureData::y1
extern "C" Q_DECL_EXPORT
int ritual_get_12QTextureData2y1(QTextureData *self) {
  return self->y1;
}

//  writes the data member int QTextureData::y1
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData2y1(QTextureData *self, int value) {
  self->y1 = value;
}

//  reads the data member int QTextureData::x2
extern "C" Q_DECL_EXPORT
int ritual_get_12QTextureData2x2(QTextureData *self) {
  return self->x2;
}

//  writes the data member int QTextureData::x2
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData2x2(QTextureData *self, int value) {
  self->x2 = value;
}

//  reads the data member int QTextureData::y2
extern "C" Q_DECL_EXPORT
int ritual_get_12QTextureData2y2(QTextureData *self) {
  return self->y2;
}

//  writes the data member int QTextureData::y2
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData2y2(QTextureData *self, int value) {
  self->y2 = value;
}

//  reads the data member qsizetype QTextureData::bytesPerLine
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_12QTextureData12bytesPerLine(QTextureData *self) {
  return self->bytesPerLine;
}

//  writes the data member qsizetype QTextureData::bytesPerLine
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData12bytesPerLine(
    QTextureData *self,
    qsizetype value) {
  self->bytesPerLine = value;
}

//  reads the data member QImage::Format QTextureData::format
extern "C" Q_DECL_EXPORT
QImage::Format ritual_get_12QTextureData6format(QTextureData *self) {
  return self->format;
}

//  writes the data member QImage::Format QTextureData::format
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData6format(
    QTextureData *self,
    QImage::Format value) {
  self->format = value;
}

//  reads the data member const QList<QRgb> * QTextureData::colorTable
extern "C" Q_DECL_EXPORT
const QList<QRgb> *ritual_get_12QTextureData10colorTable(
    QTextureData *self) {
  return self->colorTable;
}

//  writes the data member const QList<QRgb> * QTextureData::colorTable
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData10colorTable(
    QTextureData *self,
    const QList<QRgb> *value) {
  self->colorTable = value;
}

//  reads the data member bool QTextureData::hasAlpha
extern "C" Q_DECL_EXPORT
bool ritual_get_12QTextureData8hasAlpha(QTextureData *self) {
  return self->hasAlpha;
}

//  writes the data member bool QTextureData::hasAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData8hasAlpha(QTextureData *self, bool value) {
  self->hasAlpha = value;
}

//  reads the data member Type QTextureData::type
extern "C" Q_DECL_EXPORT
QTextureData::Type ritual_get_12QTextureData4type(QTextureData *self) {
  return self->type;
}

//  writes the data member Type QTextureData::type
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData4type(
    QTextureData *self,
    QTextureData::Type value) {
  self->type = value;
}

//  reads the data member int QTextureData::const_alpha
extern "C" Q_DECL_EXPORT
int ritual_get_12QTextureData11const_alpha(QTextureData *self) {
  return self->const_alpha;
}

//  writes the data member int QTextureData::const_alpha
extern "C" Q_DECL_EXPORT
void ritual_set_12QTextureData11const_alpha(QTextureData *self, int value) {
  self->const_alpha = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextureData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextureData() {
  return new QMetaType(QMetaType::fromType<QTextureData>());
}
