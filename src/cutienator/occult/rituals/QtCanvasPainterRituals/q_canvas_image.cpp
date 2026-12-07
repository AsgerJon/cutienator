//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/qcanvasimage.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/qcanvasimage.h>
#include <QtCore/qvariant.h>
#include <QtCore/qsize.h>
#include <QtGui/qcolor.h>
#include <QtCore/qdebug.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/qcanvasimage.h>
#include <QtCanvasPainter/private/qcanvasimage_p.h>
#include <QtCore/qvariant.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasimage.cpp, line 305, as _ZN19QCanvasImagePrivateC1Ev
inline QCanvasImagePrivate::QCanvasImagePrivate()
    : id(0)
    , width(0)
    , height(0)
    , devicePixelRatio(1.0)
    , type(DataType::Unknown)
    , sizeInBytes(0)
    , tintColor(QColorConstants::White)
{
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvasimage.cpp, line 295, as _ZN12QCanvasImage6detachEv
inline void QCanvasImage::detach()
{
    if (d)
        d.detach();
    else
        d = new QCanvasImagePrivate();
}
//  -----------------------------------------------------------------------

//  QCanvasImage::QCanvasImage()
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_ZN12QCanvasImageC1Ev() {
  return new QCanvasImage();
}

//  QCanvasImage::QCanvasImage(const QCanvasImage &image)
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_ZN12QCanvasImageC1ERKS_(const QCanvasImage *image) {
  return new QCanvasImage(*image);
}

//  QCanvasImage::~QCanvasImage()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanvasImageD1Ev(QCanvasImage *self) {
  delete self;
}

//  QCanvasImage &QCanvasImage::operator=(const QCanvasImage &image)
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_ZN12QCanvasImageaSERKS_(
    QCanvasImage *self,
    const QCanvasImage *image) {
  return &(self->operator=(*image));
}

//  QCanvasImage::QCanvasImage(QCanvasImage &&other)
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_ZN12QCanvasImageC1EOS_(QCanvasImage *other) {
  return new QCanvasImage(std::move(*other));
}

//  QCanvasImage &QCanvasImage::operator=(QCanvasImage &&other)
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_ZN12QCanvasImageaSEOS_(
    QCanvasImage *self,
    QCanvasImage *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QCanvasImage::swap(QCanvasImage &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanvasImage4swapERS_(
    QCanvasImage *self,
    QCanvasImage *other) {
  self->swap(*other);
}

//  QVariant QCanvasImage::operator QVariant() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK12QCanvasImagecv8QVariantEv(const QCanvasImage *self) {
  return new QVariant(self->operator QVariant());
}

//  int QCanvasImage::id() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QCanvasImage2idEv(const QCanvasImage *self) {
  return self->id();
}

//  int QCanvasImage::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QCanvasImage5widthEv(const QCanvasImage *self) {
  return self->width();
}

//  int QCanvasImage::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QCanvasImage6heightEv(const QCanvasImage *self) {
  return self->height();
}

//  QSize QCanvasImage::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK12QCanvasImage4sizeEv(const QCanvasImage *self) {
  return new QSize(self->size());
}

//  qsizetype QCanvasImage::sizeInBytes() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK12QCanvasImage11sizeInBytesEv(const QCanvasImage *self) {
  return self->sizeInBytes();
}

//  qreal QCanvasImage::devicePixelRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK12QCanvasImage16devicePixelRatioEv(
    const QCanvasImage *self) {
  return self->devicePixelRatio();
}

//  bool QCanvasImage::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QCanvasImage6isNullEv(const QCanvasImage *self) {
  return self->isNull();
}

//  QColor QCanvasImage::tintColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK12QCanvasImage9tintColorEv(const QCanvasImage *self) {
  return new QColor(self->tintColor());
}

//  void QCanvasImage::setTintColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanvasImage12setTintColorE6QColor(
    QCanvasImage *self,
    const QColor *color) {
  self->setTintColor(*color);
}

//  bool operator==(const QCanvasImage &lhs, const QCanvasImage &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK12QCanvasImageS1_(
    const QCanvasImage *lhs,
    const QCanvasImage *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QCanvasImage &lhs, const QCanvasImage &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK12QCanvasImageS1_(
    const QCanvasImage *lhs,
    const QCanvasImage *rhs) {
  return operator!=(*lhs, *rhs);
}

//  void QCanvasImage::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanvasImage6detachEv(QCanvasImage *self) {
  self->detach();
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug a0, const QCanvasImage &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK12QCanvasImage(
    const QDebug *a0,
    const QCanvasImage *a1) {
  return new QDebug(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QCanvasImage>::QList()
extern "C" Q_DECL_EXPORT
QList<QCanvasImage> *ritual_list_make_QCanvasImage() {
  return new QList<QCanvasImage>();
}

//  void QList<QCanvasImage>::append(const QCanvasImage &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCanvasImage(
    QList<QCanvasImage> *self,
    const QCanvasImage *element) {
  self->append(*element);
}

//  qsizetype QList<QCanvasImage>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCanvasImage(const QList<QCanvasImage> *self) {
  return self->size();
}

//  const QCanvasImage &QList<QCanvasImage>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_list_at_QCanvasImage(
    const QList<QCanvasImage> *self,
    long long index) {
  return new QCanvasImage(self->at(index));
}

//  QList<QCanvasImage>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCanvasImage(QList<QCanvasImage> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<qint64, QCanvasImage>: QHash<qint64, QCanvasImage>()
extern "C" Q_DECL_EXPORT
QHash<qint64, QCanvasImage> *ritual_map_make_QHash_qint64_QCanvasImage() {
  return new QHash<qint64, QCanvasImage>();
}

//  QHash<qint64, QCanvasImage>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_qint64_QCanvasImage(
    QHash<qint64, QCanvasImage> *self,
    qint64 key,
    const QCanvasImage *value) {
  self->insert(key, *value);
}

//  QHash<qint64, QCanvasImage>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_qint64_QCanvasImage(
    const QHash<qint64, QCanvasImage> *self) {
  return self->size();
}

//  QHash<qint64, QCanvasImage>: the key at a place
extern "C" Q_DECL_EXPORT
qint64 ritual_map_key_QHash_qint64_QCanvasImage(
    const QHash<qint64, QCanvasImage> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<qint64, QCanvasImage>: the value at a place
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_map_value_QHash_qint64_QCanvasImage(
    const QHash<qint64, QCanvasImage> *self,
    long long index) {
  return new QCanvasImage(*std::next(self->constBegin(), index));
}

//  QHash<qint64, QCanvasImage>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_qint64_QCanvasImage(
    const QHash<qint64, QCanvasImage> *self,
    qint64 key) {
  return self->contains(key);
}

//  QHash<qint64, QCanvasImage>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_map_get_QHash_qint64_QCanvasImage(
    const QHash<qint64, QCanvasImage> *self,
    qint64 key) {
  return new QCanvasImage(self->value(key));
}

//  QHash<qint64, QCanvasImage>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_qint64_QCanvasImage(
    QHash<qint64, QCanvasImage> *self) {
  delete self;
}

//  QHash<quint64, QCanvasImage>: QHash<quint64, QCanvasImage>()
extern "C" Q_DECL_EXPORT
QHash<quint64, QCanvasImage> *ritual_map_make_QHash_quint64_QCanvasImage() {
  return new QHash<quint64, QCanvasImage>();
}

//  QHash<quint64, QCanvasImage>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_quint64_QCanvasImage(
    QHash<quint64, QCanvasImage> *self,
    quint64 key,
    const QCanvasImage *value) {
  self->insert(key, *value);
}

//  QHash<quint64, QCanvasImage>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_quint64_QCanvasImage(
    const QHash<quint64, QCanvasImage> *self) {
  return self->size();
}

//  QHash<quint64, QCanvasImage>: the key at a place
extern "C" Q_DECL_EXPORT
quint64 ritual_map_key_QHash_quint64_QCanvasImage(
    const QHash<quint64, QCanvasImage> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<quint64, QCanvasImage>: the value at a place
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_map_value_QHash_quint64_QCanvasImage(
    const QHash<quint64, QCanvasImage> *self,
    long long index) {
  return new QCanvasImage(*std::next(self->constBegin(), index));
}

//  QHash<quint64, QCanvasImage>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_quint64_QCanvasImage(
    const QHash<quint64, QCanvasImage> *self,
    quint64 key) {
  return self->contains(key);
}

//  QHash<quint64, QCanvasImage>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_map_get_QHash_quint64_QCanvasImage(
    const QHash<quint64, QCanvasImage> *self,
    quint64 key) {
  return new QCanvasImage(self->value(key));
}

//  QHash<quint64, QCanvasImage>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_quint64_QCanvasImage(
    QHash<quint64, QCanvasImage> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasImage, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasImage() {
  return new QMetaType(QMetaType::fromType<QCanvasImage>());
}

//  the meta-object moc wrote for QCanvasImage, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCanvasImage() {
  return &QCanvasImage::staticMetaObject;
}

//  the QMetaType of QList<QCanvasImage>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCanvasImage() {
  return new QMetaType(QMetaType::fromType<QList<QCanvasImage>>());
}

//  the QMetaSequence of QList<QCanvasImage>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCanvasImage() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCanvasImage>>());
}

//  the QMetaType of QHash<qint64, QCanvasImage>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_qint64_QCanvasImage() {
  return new QMetaType(QMetaType::fromType<QHash<qint64, QCanvasImage>>());
}

//  the QMetaAssociation of QHash<qint64, QCanvasImage>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_qint64_QCanvasImage() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<qint64, QCanvasImage>>());
}

//  the QMetaType of QHash<quint64, QCanvasImage>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_quint64_QCanvasImage() {
  return new QMetaType(QMetaType::fromType<QHash<quint64, QCanvasImage>>());
}

//  the QMetaAssociation of QHash<quint64, QCanvasImage>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_quint64_QCanvasImage() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<quint64, QCanvasImage>>());
}
