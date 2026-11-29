//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qxpmhandler_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_IMAGEFORMAT_XPM)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qxpmhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qvariant.h>

//  bool QXpmHandler::canRead() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QXpmHandler7canReadEv(const QXpmHandler *self) {
  return self->canRead();
}

//  bool QXpmHandler::read(QImage *image)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QXpmHandler4readEP6QImage(QXpmHandler *self, QImage *image) {
  return self->read(image);
}

//  bool QXpmHandler::write(const QImage &image)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QXpmHandler5writeERK6QImage(
    QXpmHandler *self,
    const QImage *image) {
  return self->write(*image);
}

//  QVariant QXpmHandler::option(ImageOption option) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK11QXpmHandler6optionEN15QImageIOHandler11ImageOptionE(
    const QXpmHandler *self,
    QImageIOHandler::ImageOption option) {
  return new QVariant(self->option(option));
}

//  void QXpmHandler::setOption(ImageOption option, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QXpmHandler9setOptionEN15QImageIOHandler11ImageOptionERK8QVariant(
    QXpmHandler *self,
    QImageIOHandler::ImageOption option,
    const QVariant *value) {
  self->setOption(option, *value);
}

//  bool QXpmHandler::supportsOption(ImageOption option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QXpmHandler14supportsOptionEN15QImageIOHandler11ImageOptionE(
    const QXpmHandler *self,
    QImageIOHandler::ImageOption option) {
  return self->supportsOption(option);
}

#endif  // !defined(QT_NO_IMAGEFORMAT_XPM)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_IMAGEFORMAT_XPM)
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>

//  reads the data member State QXpmHandler::state
extern "C" Q_DECL_EXPORT
QXpmHandler::State ritual_get_11QXpmHandler5state(QXpmHandler *self) {
  return self->state;
}

//  writes the data member State QXpmHandler::state
extern "C" Q_DECL_EXPORT
void ritual_set_11QXpmHandler5state(
    QXpmHandler *self,
    QXpmHandler::State value) {
  self->state = value;
}

//  reads the data member int QXpmHandler::width
extern "C" Q_DECL_EXPORT
int ritual_get_11QXpmHandler5width(QXpmHandler *self) {
  return self->width;
}

//  writes the data member int QXpmHandler::width
extern "C" Q_DECL_EXPORT
void ritual_set_11QXpmHandler5width(QXpmHandler *self, int value) {
  self->width = value;
}

//  reads the data member int QXpmHandler::height
extern "C" Q_DECL_EXPORT
int ritual_get_11QXpmHandler6height(QXpmHandler *self) {
  return self->height;
}

//  writes the data member int QXpmHandler::height
extern "C" Q_DECL_EXPORT
void ritual_set_11QXpmHandler6height(QXpmHandler *self, int value) {
  self->height = value;
}

//  reads the data member int QXpmHandler::ncols
extern "C" Q_DECL_EXPORT
int ritual_get_11QXpmHandler5ncols(QXpmHandler *self) {
  return self->ncols;
}

//  writes the data member int QXpmHandler::ncols
extern "C" Q_DECL_EXPORT
void ritual_set_11QXpmHandler5ncols(QXpmHandler *self, int value) {
  self->ncols = value;
}

//  reads the data member int QXpmHandler::cpp
extern "C" Q_DECL_EXPORT
int ritual_get_11QXpmHandler3cpp(QXpmHandler *self) {
  return self->cpp;
}

//  writes the data member int QXpmHandler::cpp
extern "C" Q_DECL_EXPORT
void ritual_set_11QXpmHandler3cpp(QXpmHandler *self, int value) {
  self->cpp = value;
}

//  reads the data member QByteArray QXpmHandler::buffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_11QXpmHandler6buffer(QXpmHandler *self) {
  return &self->buffer;
}

//  writes the data member QByteArray QXpmHandler::buffer
extern "C" Q_DECL_EXPORT
void ritual_set_11QXpmHandler6buffer(
    QXpmHandler *self,
    const QByteArray *value) {
  self->buffer = *value;
}

//  reads the data member int QXpmHandler::index
extern "C" Q_DECL_EXPORT
int ritual_get_11QXpmHandler5index(QXpmHandler *self) {
  return self->index;
}

//  writes the data member int QXpmHandler::index
extern "C" Q_DECL_EXPORT
void ritual_set_11QXpmHandler5index(QXpmHandler *self, int value) {
  self->index = value;
}

//  reads the data member QString QXpmHandler::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QXpmHandler8fileName(QXpmHandler *self) {
  return new QString(self->fileName);
}

//  writes the data member QString QXpmHandler::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_11QXpmHandler8fileName(
    QXpmHandler *self,
    const QString *value) {
  self->fileName = *value;
}

#endif  // !defined(QT_NO_IMAGEFORMAT_XPM)
